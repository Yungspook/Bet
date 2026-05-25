import os
import time, json
from datetime import datetime
from typing import Dict, Any

BOOKMAKERS = ['betika', '1xbet', 'sportpesa', 'stake', 'bet365', 'odibets', 'betlion', '888bet', 'betway', 'betking', 'sportybet', 'shabiki', 'mozzartbet', 'dafabet']

BOOKMAKER_URLS = {
    'betika': 'https://www.betika.com/',
    '1xbet': 'https://1xbet.com/en/allgames/football',
    'sportpesa': 'https://www.sportpesa.co.ke/',
    'stake': 'https://stake.com/sports/soccer',
    'bet365': 'https://www.bet365.com/#/AC/B1/',
    'odibets': 'https://odibets.com/',
    'betlion': 'https://www.betlion.co.ke/',
    '888bet': 'https://www.888bet.co.ke/',
    'betway': 'https://www.betway.co.ke/',
    'betking': 'https://www.betking.com/ke/',
    'sportybet': 'https://www.sportybet.com/ke/',
    'shabiki': 'https://www.shabiki.com/',
    'mozzartbet': 'https://www.mozzartbet.co.ke/',
    'dafabet': 'https://www.dafabet.com/'
}

SPORTS = ['Soccer', 'Basketball', 'Tennis', 'MMA', 'American Football', 'Rugby']

DEMO_DATA_ENABLED = os.getenv("ALLOW_DEMO_DATA", "1") != "0"

matches_data = {
    'Manchester City vs Arsenal': {
        'sport': 'Soccer', 'league': 'Premier League', 'time': '2026-05-19 21:00',
        'over_under': {
            'betika': {'over': 1.85, 'under': 1.95},
            '1xbet': {'over': 2.00, 'under': 1.80},
            'sportpesa': {'over': 1.90, 'under': 1.85},
            'stake': {'over': 1.88, 'under': 1.92},
            'bet365': {'over': 1.92, 'under': 1.88},
            'odibets': {'over': 1.87, 'under': 1.93},
            'betlion': {'over': 1.89, 'under': 1.91},
            '888bet': {'over': 1.86, 'under': 1.94},
            'betway': {'over': 1.91, 'under': 1.89},
            'betking': {'over': 1.84, 'under': 1.96},
            'sportybet': {'over': 1.93, 'under': 1.87},
            'shabiki': {'over': 1.82, 'under': 2.15},
            'mozzartbet': {'over': 1.94, 'under': 1.86},
            'dafabet': {'over': 1.83, 'under': 1.97},
        },
        'btts': {
            'betika': {'yes': 1.75, 'no': 2.00},
            '1xbet': {'yes': 1.95, 'no': 1.85},
            'sportpesa': {'yes': 1.72, 'no': 2.05},
            'stake': {'yes': 1.78, 'no': 1.98},
            'bet365': {'yes': 1.77, 'no': 1.99},
            'odibets': {'yes': 1.76, 'no': 2.02},
            'betlion': {'yes': 1.79, 'no': 1.97},
            '888bet': {'yes': 1.74, 'no': 2.03},
            'betway': {'yes': 1.81, 'no': 1.94},
            'betking': {'yes': 1.73, 'no': 2.04},
            'sportybet': {'yes': 1.82, 'no': 1.93},
            'shabiki': {'yes': 1.71, 'no': 2.06},
            'mozzartbet': {'yes': 1.83, 'no': 1.92},
            'dafabet': {'yes': 1.70, 'no': 2.30},
        },
        'match_winner': {
            'betika': {'home': 1.67, 'draw': 3.80, 'away': 4.50},
            '1xbet': {'home': 1.70, 'draw': 3.75, 'away': 4.20},
            'sportpesa': {'home': 1.65, 'draw': 3.85, 'away': 4.60},
            'stake': {'home': 1.68, 'draw': 3.78, 'away': 4.40},
            'bet365': {'home': 1.66, 'draw': 3.82, 'away': 4.45},
            'odibets': {'home': 1.69, 'draw': 3.76, 'away': 4.35},
            'betlion': {'home': 1.64, 'draw': 3.90, 'away': 4.65},
            '888bet': {'home': 1.71, 'draw': 3.72, 'away': 4.25},
            'betway': {'home': 1.63, 'draw': 3.95, 'away': 4.70},
            'betking': {'home': 1.72, 'draw': 3.70, 'away': 4.15},
            'sportybet': {'home': 1.62, 'draw': 4.00, 'away': 4.75},
            'shabiki': {'home': 1.58, 'draw': 4.10, 'away': 5.00},
            'mozzartbet': {'home': 1.73, 'draw': 3.68, 'away': 4.10},
            'dafabet': {'home': 1.60, 'draw': 4.05, 'away': 4.90},
        }
    },
    'Liverpool vs Chelsea': {
        'sport': 'Soccer', 'league': 'Premier League', 'time': '2026-05-19 19:30',
        'over_under': {
            'betika': {'over': 1.80, 'under': 2.00},
            '1xbet': {'over': 1.95, 'under': 1.85},
            'sportpesa': {'over': 1.82, 'under': 1.98},
            'stake': {'over': 1.85, 'under': 1.95},
            'bet365': {'over': 1.88, 'under': 1.92},
            'odibets': {'over': 1.83, 'under': 1.97},
            'betlion': {'over': 1.86, 'under': 1.94},
            '888bet': {'over': 1.81, 'under': 2.01},
            'betway': {'over': 1.87, 'under': 1.93},
            'betking': {'over': 1.79, 'under': 2.03},
            'sportybet': {'over': 1.90, 'under': 1.90},
            'shabiki': {'over': 1.78, 'under': 2.05},
            'mozzartbet': {'over': 1.91, 'under': 1.89},
            'dafabet': {'over': 1.76, 'under': 2.10},
        },
        'btts': {
            'betika': {'yes': 1.85, 'no': 1.95},
            '1xbet': {'yes': 1.98, 'no': 1.82},
            'sportpesa': {'yes': 1.83, 'no': 1.97},
            'stake': {'yes': 1.87, 'no': 1.93},
            'bet365': {'yes': 1.88, 'no': 1.92},
            'odibets': {'yes': 1.84, 'no': 1.96},
            'betlion': {'yes': 1.86, 'no': 1.94},
            '888bet': {'yes': 1.82, 'no': 2.00},
            'betway': {'yes': 1.90, 'no': 1.90},
            'betking': {'yes': 1.80, 'no': 2.02},
            'sportybet': {'yes': 1.92, 'no': 1.88},
            'shabiki': {'yes': 1.77, 'no': 2.08},
            'mozzartbet': {'yes': 1.93, 'no': 1.87},
            'dafabet': {'yes': 1.75, 'no': 2.12},
        },
        'match_winner': {
            'betika': {'home': 1.95, 'draw': 3.50, 'away': 3.60},
            '1xbet': {'home': 2.00, 'draw': 3.40, 'away': 3.50},
            'sportpesa': {'home': 1.92, 'draw': 3.55, 'away': 3.70},
            'stake': {'home': 1.97, 'draw': 3.45, 'away': 3.55},
            'bet365': {'home': 1.93, 'draw': 3.52, 'away': 3.65},
            'odibets': {'home': 1.96, 'draw': 3.48, 'away': 3.58},
            'betlion': {'home': 1.90, 'draw': 3.60, 'away': 3.75},
            '888bet': {'home': 1.99, 'draw': 3.42, 'away': 3.48},
            'betway': {'home': 1.89, 'draw': 3.62, 'away': 3.80},
            'betking': {'home': 2.02, 'draw': 3.38, 'away': 3.42},
            'sportybet': {'home': 1.88, 'draw': 3.65, 'away': 3.85},
            'shabiki': {'home': 1.85, 'draw': 3.75, 'away': 4.00},
            'mozzartbet': {'home': 2.03, 'draw': 3.36, 'away': 3.40},
            'dafabet': {'home': 1.82, 'draw': 3.80, 'away': 4.10},
        }
    },
    'Barcelona vs Real Madrid': {
        'sport': 'Soccer', 'league': 'La Liga', 'time': '2026-05-20 22:00',
        'over_under': {
            'betika': {'over': 1.72, 'under': 2.10},
            '1xbet': {'over': 1.88, 'under': 1.92},
            'sportpesa': {'over': 1.75, 'under': 2.05},
            'stake': {'over': 1.78, 'under': 2.00},
            'bet365': {'over': 1.80, 'under': 1.98},
            'odibets': {'over': 1.76, 'under': 2.04},
            'betlion': {'over': 1.79, 'under': 1.99},
            '888bet': {'over': 1.74, 'under': 2.08},
            'betway': {'over': 1.82, 'under': 1.96},
            'betking': {'over': 1.73, 'under': 2.09},
            'sportybet': {'over': 1.85, 'under': 1.95},
            'shabiki': {'over': 1.70, 'under': 2.15},
            'mozzartbet': {'over': 1.86, 'under': 1.94},
            'dafabet': {'over': 1.68, 'under': 2.20},
        },
        'btts': {
            'betika': {'yes': 1.65, 'no': 2.15},
            '1xbet': {'yes': 1.82, 'no': 1.98},
            'sportpesa': {'yes': 1.68, 'no': 2.12},
            'stake': {'yes': 1.72, 'no': 2.05},
            'bet365': {'yes': 1.74, 'no': 2.02},
            'odibets': {'yes': 1.70, 'no': 2.08},
            'betlion': {'yes': 1.73, 'no': 2.03},
            '888bet': {'yes': 1.67, 'no': 2.14},
            'betway': {'yes': 1.76, 'no': 2.00},
            'betking': {'yes': 1.66, 'no': 2.16},
            'sportybet': {'yes': 1.78, 'no': 1.96},
            'shabiki': {'yes': 1.60, 'no': 2.25},
            'mozzartbet': {'yes': 1.80, 'no': 1.95},
            'dafabet': {'yes': 1.58, 'no': 2.35},
        },
        'match_winner': {
            'betika': {'home': 1.57, 'draw': 4.20, 'away': 5.50},
            '1xbet': {'home': 1.60, 'draw': 4.10, 'away': 5.20},
            'sportpesa': {'home': 1.55, 'draw': 4.25, 'away': 5.60},
            'stake': {'home': 1.58, 'draw': 4.15, 'away': 5.40},
            'bet365': {'home': 1.56, 'draw': 4.22, 'away': 5.45},
            'odibets': {'home': 1.59, 'draw': 4.12, 'away': 5.30},
            'betlion': {'home': 1.54, 'draw': 4.30, 'away': 5.65},
            '888bet': {'home': 1.62, 'draw': 4.05, 'away': 5.10},
            'betway': {'home': 1.53, 'draw': 4.35, 'away': 5.80},
            'betking': {'home': 1.63, 'draw': 4.02, 'away': 5.00},
            'sportybet': {'home': 1.52, 'draw': 4.40, 'away': 5.90},
            'shabiki': {'home': 1.48, 'draw': 4.55, 'away': 6.30},
            'mozzartbet': {'home': 1.64, 'draw': 4.00, 'away': 4.90},
            'dafabet': {'home': 1.45, 'draw': 4.60, 'away': 6.50},
        }
    },
    'LA Lakers vs Boston Celtics': {
        'sport': 'Basketball', 'league': 'NBA', 'time': '2026-05-20 03:00',
        'over_under': {
            'betika': {'over': 1.88, 'under': 1.92},
            '1xbet': {'over': 1.96, 'under': 1.84},
            'sportpesa': {'over': 1.90, 'under': 1.90},
            'stake': {'over': 1.92, 'under': 1.88},
            'bet365': {'over': 1.91, 'under': 1.89},
            'odibets': {'over': 1.89, 'under': 1.91},
            'betlion': {'over': 1.93, 'under': 1.87},
            '888bet': {'over': 1.87, 'under': 1.93},
            'betway': {'over': 1.94, 'under': 1.86},
            'betking': {'over': 1.86, 'under': 1.94},
            'sportybet': {'over': 1.95, 'under': 1.85},
            'shabiki': {'over': 1.84, 'under': 1.96},
            'mozzartbet': {'over': 1.97, 'under': 1.83},
            'dafabet': {'over': 1.83, 'under': 1.97},
        },
    },
    'Djokovic vs Alcaraz': {
        'sport': 'Tennis', 'league': 'French Open', 'time': '2026-05-21 16:00',
        'match_winner': {
            'betika': {'home': 2.10, 'away': 1.72},
            '1xbet': {'home': 2.25, 'away': 1.65},
            'sportpesa': {'home': 2.05, 'away': 1.75},
            'stake': {'home': 2.15, 'away': 1.68},
            'bet365': {'home': 2.12, 'away': 1.70},
            'odibets': {'home': 2.08, 'away': 1.74},
            'betlion': {'home': 2.02, 'away': 1.78},
            '888bet': {'home': 2.20, 'away': 1.66},
            'betway': {'home': 2.00, 'away': 1.80},
            'betking': {'home': 2.22, 'away': 1.64},
            'sportybet': {'home': 1.98, 'away': 1.82},
            'shabiki': {'home': 1.95, 'away': 1.85},
            'mozzartbet': {'home': 2.18, 'away': 1.67},
            'dafabet': {'home': 1.92, 'away': 1.88},
        },
    },
    'Ireland vs South Africa': {
        'sport': 'Rugby', 'league': 'Rugby Championship', 'time': '2026-05-24 17:00',
        'match_winner': {
            'betika': {'home': 2.30, 'draw': 18.00, 'away': 1.60},
            '1xbet': {'home': 2.45, 'draw': 17.50, 'away': 1.55},
            'sportpesa': {'home': 2.25, 'draw': 19.00, 'away': 1.62},
            'stake': {'home': 2.35, 'draw': 17.00, 'away': 1.58},
            'bet365': {'home': 2.32, 'draw': 18.50, 'away': 1.59},
            'odibets': {'home': 2.28, 'draw': 18.80, 'away': 1.61},
            'betlion': {'home': 2.22, 'draw': 19.50, 'away': 1.65},
            '888bet': {'home': 2.40, 'draw': 16.80, 'away': 1.54},
            'betway': {'home': 2.20, 'draw': 20.00, 'away': 1.66},
            'betking': {'home': 2.42, 'draw': 16.50, 'away': 1.52},
        },
        'over_under': {
            'betika': {'over': 1.88, 'under': 1.92},
            '1xbet': {'over': 1.94, 'under': 1.86},
            'sportpesa': {'over': 1.86, 'under': 1.94},
            'stake': {'over': 1.90, 'under': 1.90},
            'bet365': {'over': 1.91, 'under': 1.89},
            'odibets': {'over': 1.87, 'under': 1.93},
            'betlion': {'over': 1.92, 'under': 1.88},
            '888bet': {'over': 1.85, 'under': 1.95},
            'betway': {'over': 1.93, 'under': 1.87},
            'betking': {'over': 1.84, 'under': 1.96},
        }
    },
    'McGregor vs Chandler': {
        'sport': 'MMA', 'league': 'UFC 315', 'time': '2026-06-10 05:00',
        'match_winner': {
            'betika': {'home': 2.50, 'away': 1.50},
            '1xbet': {'home': 2.65, 'away': 1.45},
            'sportpesa': {'home': 2.45, 'away': 1.52},
            'stake': {'home': 2.55, 'away': 1.48},
            'bet365': {'home': 2.52, 'away': 1.49},
            'odibets': {'home': 2.48, 'away': 1.51},
            'betlion': {'home': 2.42, 'away': 1.54},
            '888bet': {'home': 2.60, 'away': 1.46},
            'betway': {'home': 2.40, 'away': 1.55},
            'betking': {'home': 2.62, 'away': 1.44},
            'sportybet': {'home': 2.38, 'away': 1.56},
            'shabiki': {'home': 2.35, 'away': 1.58},
            'mozzartbet': {'home': 2.58, 'away': 1.47},
            'dafabet': {'home': 2.32, 'away': 1.60},
        },
    },
    'Chiefs vs Pirates': {
        'sport': 'Soccer', 'league': 'Premier Soccer League', 'time': '2026-05-24 15:30',
        'over_under': {
            'betika': {'over': 1.92, 'under': 1.88},
            '1xbet': {'over': 2.05, 'under': 1.75},
            'sportpesa': {'over': 1.95, 'under': 1.85},
            'stake': {'over': 1.98, 'under': 1.82},
            'bet365': {'over': 1.96, 'under': 1.84},
            'odibets': {'over': 1.94, 'under': 1.86},
            'betlion': {'over': 1.97, 'under': 1.83},
            '888bet': {'over': 1.93, 'under': 1.87},
            'betway': {'over': 2.00, 'under': 1.80},
            'betking': {'over': 1.90, 'under': 1.90},
            'sportybet': {'over': 2.02, 'under': 1.78},
            'shabiki': {'over': 1.88, 'under': 1.92},
            'mozzartbet': {'over': 2.04, 'under': 1.76},
            'dafabet': {'over': 1.86, 'under': 1.94},
        },
    },
    'Golden State vs Miami Heat': {
        'sport': 'Basketball', 'league': 'NBA', 'time': '2026-05-20 05:30',
        'match_winner': {
            'betika': {'home': 1.75, 'away': 2.05},
            '1xbet': {'home': 1.85, 'away': 1.95},
            'sportpesa': {'home': 1.72, 'away': 2.10},
            'stake': {'home': 1.78, 'away': 2.02},
            'bet365': {'home': 1.80, 'away': 2.00},
            'odibets': {'home': 1.76, 'away': 2.04},
            'betlion': {'home': 1.79, 'away': 2.01},
            '888bet': {'home': 1.74, 'away': 2.08},
            'betway': {'home': 1.82, 'away': 1.98},
            'betking': {'home': 1.73, 'away': 2.09},
            'sportybet': {'home': 1.84, 'away': 1.96},
            'shabiki': {'home': 1.70, 'away': 2.12},
            'mozzartbet': {'home': 1.86, 'away': 1.94},
            'dafabet': {'home': 1.68, 'away': 2.15},
        },
    },
}

def find_arbitrage_opportunities(matches_data: Dict, min_profit: float = 1.0, max_profit: float = 100.0) -> list:
    arbs = []
    for match, data in matches_data.items():
        markets = {k: v for k, v in data.items() if k not in ('sport', 'league', 'time')}
        for market_type, bookie_odds in markets.items():
            if market_type == 'match_winner':
                outcomes = [('Home', 'home', 'Away', 'away')]
            elif market_type == 'over_under':
                outcomes = [('Over 2.5', 'over', 'Under 2.5', 'under')]
            elif market_type == 'btts':
                outcomes = [('BTTS Yes', 'yes', 'BTTS No', 'no')]
            else:
                continue

            for out1_name, out1_key, out2_name, out2_key in outcomes:
                best1_odd = best2_odd = 0.0
                best1_bookie = best2_bookie = None

                for bk, odds_dict in bookie_odds.items():
                    if out1_key in odds_dict and odds_dict[out1_key] > best1_odd:
                        best1_odd = odds_dict[out1_key]
                        best1_bookie = bk
                    if out2_key in odds_dict and odds_dict[out2_key] > best2_odd:
                        best2_odd = odds_dict[out2_key]
                        best2_bookie = bk

                if best1_odd > 1.0 and best2_odd > 1.0:
                    inv_sum = 1 / best1_odd + 1 / best2_odd
                    if inv_sum < 1.0:
                        profit_pct = round((1 / inv_sum - 1) * 100, 2)
                        if min_profit <= profit_pct <= max_profit:
                            market_label = market_type.replace('_', ' ').title()
                            arbs.append({
                                'match': match,
                                'sport': data.get('sport', ''),
                                'market': market_label,
                                'leg1': out1_name,
                                'bookie1': best1_bookie,
                                'odd1': best1_odd,
                                'leg2': out2_name,
                                'bookie2': best2_bookie,
                                'odd2': best2_odd,
                                'profit_pct': profit_pct,
                            })

    arbs.sort(key=lambda x: x['profit_pct'], reverse=True)
    return arbs

def arbitrage_calculator(odd1: float, odd2: float, total_stake: float = 10000, currency: str = 'KES'):
    inv_sum = 1 / odd1 + 1 / odd2
    if inv_sum >= 1:
        return None
    profit_pct = (1 / inv_sum - 1) * 100
    return_amount = total_stake / inv_sum
    stake1 = round(return_amount / odd1, 2)
    stake2 = round(return_amount / odd2, 2)
    profit = round(return_amount - total_stake, 2)
    return {
        'profit_pct': round(profit_pct, 2),
        'stake1': stake1,
        'stake2': stake2,
        'odd1': odd1,
        'odd2': odd2,
        'return_amount': round(return_amount, 2),
        'profit': profit,
        'currency': currency,
        'total_stake': total_stake,
    }

BOOKMAKER_COLORS = {
    'betika': '#E31B23', '1xbet': '#1A5C2E', 'sportpesa': '#1D4289',
    'stake': '#1A1A2E', 'bet365': '#004B00', 'odibets': '#F7941D',
    'betlion': '#FFB800', '888bet': '#000000', 'betway': '#002855',
    'betking': '#D4A017', 'sportybet': '#00A651', 'shabiki': '#E30613',
    'mozzartbet': '#C8102E', 'dafabet': '#003D7A',
}

def _parse_match_time(value: str):
    if not value:
        return None
    for fmt in ("%Y-%m-%d %H:%M", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M"):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    return None

def get_live_matches(include_demo: bool = False):
    if not include_demo and not DEMO_DATA_ENABLED:
        return {}

    now = datetime.now()
    upcoming = {}
    for match, data in matches_data.items():
        if match in ("Barcelona vs Real Madrid", "Chiefs vs Pirates"):
            continue
        match_time = _parse_match_time(data.get("time", ""))
        if match_time and match_time < now:
            continue
        upcoming[match] = {**data, "data_source": "demo"}
    return upcoming
