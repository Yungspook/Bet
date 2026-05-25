from copy import deepcopy
from datetime import datetime, timedelta

from arb_bot import DEMO_DATA_ENABLED, matches_data


EXTRA_SAMPLE_MATCHES = {
    "Kansas City Chiefs vs Buffalo Bills": {
        "sport": "American Football",
        "league": "NFL",
        "match_winner": {
            "betika": {"home": 1.92, "away": 1.98},
            "1xbet": {"home": 2.05, "away": 1.88},
            "sportpesa": {"home": 1.95, "away": 1.94},
            "stake": {"home": 2.00, "away": 1.91},
            "bet365": {"home": 1.97, "away": 1.93},
            "dafabet": {"home": 1.88, "away": 2.08},
        },
        "over_under": {
            "betika": {"over": 1.90, "under": 1.90},
            "1xbet": {"over": 2.02, "under": 1.82},
            "sportpesa": {"over": 1.96, "under": 1.88},
            "stake": {"over": 1.98, "under": 1.86},
            "dafabet": {"over": 1.84, "under": 2.04},
        },
    },
    "India vs Australia": {
        "sport": "Cricket",
        "league": "T20 International",
        "match_winner": {
            "betika": {"home": 1.78, "away": 2.08},
            "1xbet": {"home": 1.88, "away": 1.98},
            "sportpesa": {"home": 1.82, "away": 2.04},
            "stake": {"home": 1.85, "away": 2.00},
            "dafabet": {"home": 1.75, "away": 2.15},
        },
    },
    "Fury vs Usyk": {
        "sport": "Boxing",
        "league": "Heavyweight",
        "match_winner": {
            "betika": {"home": 2.35, "away": 1.62},
            "1xbet": {"home": 2.55, "away": 1.52},
            "sportpesa": {"home": 2.42, "away": 1.58},
            "stake": {"home": 2.48, "away": 1.55},
            "dafabet": {"home": 2.28, "away": 1.68},
        },
    },
    "Yankees vs Dodgers": {
        "sport": "Baseball",
        "league": "MLB",
        "match_winner": {
            "betika": {"home": 1.86, "away": 2.02},
            "1xbet": {"home": 1.96, "away": 1.92},
            "sportpesa": {"home": 1.90, "away": 1.98},
            "stake": {"home": 1.94, "away": 1.94},
            "dafabet": {"home": 1.82, "away": 2.10},
        },
    },
}


def _sample_time(index: int) -> str:
    base = datetime.now().replace(second=0, microsecond=0)
    return (base + timedelta(hours=2 + index * 3)).strftime("%Y-%m-%d %H:%M")


def get_sample_matches():
    if not DEMO_DATA_ENABLED:
        return {}

    all_matches = deepcopy(matches_data)
    all_matches.update(deepcopy(EXTRA_SAMPLE_MATCHES))
    sample_matches = {}

    for index, (name, data) in enumerate(all_matches.items()):
        sample_matches[name] = {
            **data,
            "time": _sample_time(index),
            "data_source": "demo",
        }
    return sample_matches


def get_matches(sport: str = ""):
    matches = get_sample_matches()
    if sport and sport != "all":
        return {
            name: data
            for name, data in matches.items()
            if data.get("sport", "").lower() == sport.lower()
        }
    return matches


def get_sports():
    sports = {
        match.get("sport")
        for match in get_sample_matches().values()
        if match.get("sport")
    }
    return sorted(sports)


def get_data_status():
    return {
        "source": "demo" if DEMO_DATA_ENABLED else "none",
        "demo_enabled": DEMO_DATA_ENABLED,
        "demo_fixture_count": len(get_sample_matches()),
        "message": "Showing sample live-style fixtures. No verified live fixture feed is connected.",
    }
