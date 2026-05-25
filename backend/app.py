from pathlib import Path
import threading
import time

import os

from flask import Flask, jsonify, request, send_file
from flask_cors import CORS

from arb_bot import (
    BOOKMAKERS,
    BOOKMAKER_COLORS,
    SPORTS,
    arbitrage_calculator,
    find_arbitrage_opportunities,
)
from backend.services.odds_service import get_data_status, get_matches, get_sports
from backend.services.auth_service import current_user, login_user, logout_user, register_user
from backend.services.bet_service import (
    add_watchlist,
    create_simulated_bet,
    list_simulated_bets,
    list_watchlist,
    remove_watchlist,
)
from backend.services.db import init_db


auto_bet_enabled = False
auto_bet_thread = None


def create_app():
    project_root = Path(__file__).resolve().parent.parent
    frontend_dir = project_root / "frontend"

    app = Flask(
        __name__,
        template_folder=str(frontend_dir / "templates"),
        static_folder=str(frontend_dir / "static"),
    )
    app.secret_key = os.getenv("JWT_SECRET", "dev-session-secret-change-me")
    CORS(app)
    init_db()
    register_routes(app)
    return app


def register_routes(app):
    @app.route("/")
    def index():
        return send_file(Path(app.root_path).parent / "frontend" / "index.html")

    @app.route("/api/matches")
    def api_matches():
        return jsonify(get_matches(request.args.get("sport", "")))

    @app.route("/api/arbitrage")
    def api_arbitrage():
        min_p = float(request.args.get("min_profit", 0.0))
        max_p = float(request.args.get("max_profit", 100.0))
        arbs = find_arbitrage_opportunities(
            get_matches(),
            min_profit=min_p,
            max_profit=max_p,
        )
        return jsonify(arbs)

    @app.route("/api/calculator", methods=["POST"])
    def api_calculator():
        data = request.json or {}
        odd1 = float(data.get("odd1", 0))
        odd2 = float(data.get("odd2", 0))
        stake = float(data.get("stake", 10000))
        currency = data.get("currency", "KES")
        result = arbitrage_calculator(odd1, odd2, stake, currency)
        if result is None:
            return jsonify({"error": "No arbitrage opportunity with these odds"}), 400
        return jsonify(result)

    @app.route("/api/bookmakers")
    def api_bookmakers():
        return jsonify(BOOKMAKERS)

    @app.route("/api/sports")
    def api_sports():
        return jsonify(get_sports())

    @app.route("/api/data-status")
    def api_data_status():
        return jsonify(get_data_status())

    @app.route("/api/auth/me")
    def api_auth_me():
        return jsonify({"user": current_user()})

    @app.route("/api/auth/register", methods=["POST"])
    def api_auth_register():
        user, error = register_user(
            (request.json or {}).get("name", ""),
            (request.json or {}).get("email", ""),
            (request.json or {}).get("password", ""),
        )
        if error:
            return jsonify({"error": error}), 400
        return jsonify({"user": user})

    @app.route("/api/auth/login", methods=["POST"])
    def api_auth_login():
        user, error = login_user(
            (request.json or {}).get("email", ""),
            (request.json or {}).get("password", ""),
        )
        if error:
            return jsonify({"error": error}), 401
        return jsonify({"user": user})

    @app.route("/api/auth/logout", methods=["POST"])
    def api_auth_logout():
        logout_user()
        return jsonify({"ok": True})

    @app.route("/api/watchlist", methods=["GET", "POST", "DELETE"])
    def api_watchlist():
        user = current_user()
        if not user:
            return jsonify({"error": "Sign in to use the watchlist."}), 401

        if request.method == "GET":
            return jsonify(list_watchlist(user["id"]))
        if request.method == "POST":
            watchlist, error = add_watchlist(user["id"], (request.json or {}).get("match", ""))
            if error:
                return jsonify({"error": error}), 400
            return jsonify(watchlist)

        return jsonify(remove_watchlist(user["id"], (request.json or {}).get("match", "")))

    @app.route("/api/simulated-bets", methods=["GET", "POST"])
    def api_simulated_bets():
        user = current_user()
        if not user:
            return jsonify({"error": "Sign in to save simulated bets."}), 401

        if request.method == "GET":
            return jsonify(list_simulated_bets(user["id"]))

        bet, error = create_simulated_bet(user["id"], request.json or {})
        if error:
            return jsonify({"error": error}), 400
        return jsonify(bet)

    @app.route("/api/auto-bet/status")
    def auto_bet_status():
        return jsonify({"enabled": auto_bet_enabled})

    @app.route("/api/auto-bet/toggle", methods=["POST"])
    def auto_bet_toggle():
        global auto_bet_enabled, auto_bet_thread
        data = request.json or {}
        auto_bet_enabled = data.get("enabled", False)

        if auto_bet_enabled and (auto_bet_thread is None or not auto_bet_thread.is_alive()):
            auto_bet_thread = threading.Thread(target=auto_bet_loop, daemon=True)
            auto_bet_thread.start()

        return jsonify({"enabled": auto_bet_enabled})


def auto_bet_loop():
    global auto_bet_enabled
    while auto_bet_enabled:
        print("[Auto-Bet] Scanning for arbitrage opportunities...")
        arbs = find_arbitrage_opportunities(get_matches(), min_profit=1.0, max_profit=100.0)

        if arbs:
            top = arbs[0]
            calc = arbitrage_calculator(top["odd1"], top["odd2"], total_stake=5000)
            if calc:
                print(f"[Auto-Bet] SIMULATED BET on {top['match']} | {top['market']}")
                print(f"  Leg 1: {calc['stake1']} {calc['currency']} on {top['leg1']} @ {top['bookie1']} ({top['odd1']})")
                print(f"  Leg 2: {calc['stake2']} {calc['currency']} on {top['leg2']} @ {top['bookie2']} ({top['odd2']})")
                print(f"  Guaranteed profit: {calc['profit']} {calc['currency']} ({calc['profit_pct']}%)")
        else:
            print("[Auto-Bet] No opportunities found this cycle.")

        for _ in range(30):
            if not auto_bet_enabled:
                break
            time.sleep(1)

    print("[Auto-Bet] Stopped.")


app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
