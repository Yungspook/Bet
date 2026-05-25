from arb_bot import arbitrage_calculator
from backend.services.db import get_connection


def list_watchlist(user_id: int):
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT match_name, created_at FROM watchlist WHERE user_id = ? ORDER BY created_at DESC",
            (user_id,),
        ).fetchall()
    return [dict(row) for row in rows]


def add_watchlist(user_id: int, match_name: str):
    match_name = (match_name or "").strip()
    if not match_name:
        return None, "Match name is required."
    with get_connection() as conn:
        conn.execute(
            "INSERT OR IGNORE INTO watchlist (user_id, match_name) VALUES (?, ?)",
            (user_id, match_name),
        )
    return list_watchlist(user_id), None


def remove_watchlist(user_id: int, match_name: str):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM watchlist WHERE user_id = ? AND match_name = ?",
            (user_id, match_name),
        )
    return list_watchlist(user_id)


def list_simulated_bets(user_id: int):
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT * FROM simulated_bets
            WHERE user_id = ?
            ORDER BY created_at DESC
            LIMIT 50
            """,
            (user_id,),
        ).fetchall()
    return [dict(row) for row in rows]


def create_simulated_bet(user_id: int, payload: dict):
    required = ["match", "market", "leg1", "bookie1", "odd1", "leg2", "bookie2", "odd2"]
    missing = [key for key in required if payload.get(key) in (None, "")]
    if missing:
        return None, f"Missing required fields: {', '.join(missing)}."

    total_stake = float(payload.get("total_stake") or 10000)
    currency = payload.get("currency") or "KES"
    odd1 = float(payload["odd1"])
    odd2 = float(payload["odd2"])
    calc = arbitrage_calculator(odd1, odd2, total_stake, currency)
    if not calc:
        return None, "These odds do not create an arbitrage opportunity."

    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO simulated_bets (
                user_id, match_name, sport, market, leg1, bookie1, odd1, stake1,
                leg2, bookie2, odd2, stake2, total_stake, expected_profit,
                profit_pct, currency
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                user_id,
                payload["match"],
                payload.get("sport", ""),
                payload["market"],
                payload["leg1"],
                payload["bookie1"],
                odd1,
                calc["stake1"],
                payload["leg2"],
                payload["bookie2"],
                odd2,
                calc["stake2"],
                calc["total_stake"],
                calc["profit"],
                calc["profit_pct"],
                currency,
            ),
        )
        bet_id = cursor.lastrowid
        row = conn.execute("SELECT * FROM simulated_bets WHERE id = ?", (bet_id,)).fetchone()
    return dict(row), None
