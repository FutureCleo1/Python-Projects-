#!/usr/bin/env python3==
"""
F1 Scoreboard — powered by Jolpica-F1 API (https://api.jolpi.ca/ergast)
Shows current season driver standings + latest race results.
No API key required.
"""

try:
    import requests
except ImportError:
    raise SystemExit("Missing dependency: run  pip install requests")

BASE = "https://api.jolpi.ca/ergast/f1"


def fetch(url):
    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        return r.json()
    except requests.RequestException as e:
        print(f"  [error] {e}")
        return None


def driver_standings():
    data = fetch(f"{BASE}/current/driverStandings.json")
    if not data:
        return

    standings_list = data["MRData"]["StandingsTable"]["StandingsLists"]
    if not standings_list:
        print("No standings data available yet.")
        return

    season = standings_list[0]["season"]
    round_num = standings_list[0]["round"]
    entries = standings_list[0]["DriverStandings"]

    print("=" * 65)
    print(f"  🏆  F1 {season} DRIVER STANDINGS  |  After Round {round_num}")
    print("=" * 65)
    print(f"  {'POS':<5} {'DRIVER':<25} {'TEAM':<25} {'PTS'}")
    print("-" * 65)

    for e in entries:
        pos = e["position"]
        driver = e["Driver"]
        name = f"{driver['givenName']} {driver['familyName']}"
        team = e["Constructors"][0]["name"] if e["Constructors"] else "—"
        pts = e["points"]
        wins = e["wins"]
        print(f"  {pos:<5} {name:<25} {team:<25} {pts}  ({wins} wins)")

    print("=" * 65)


def constructor_standings():
    data = fetch(f"{BASE}/current/constructorStandings.json")
    if not data:
        return

    standings_list = data["MRData"]["StandingsTable"]["StandingsLists"]
    if not standings_list:
        return

    entries = standings_list[0]["ConstructorStandings"]

    print()
    print("=" * 55)
    print("  🏗️  CONSTRUCTOR STANDINGS")
    print("=" * 55)
    print(f"  {'POS':<5} {'TEAM':<30} {'PTS'}")
    print("-" * 55)

    for e in entries:
        pos = e["position"]
        team = e["Constructor"]["name"]
        pts = e["points"]
        wins = e["wins"]
        print(f"  {pos:<5} {team:<30} {pts}  ({wins} wins)")

    print("=" * 55)


def latest_race_results():
    data = fetch(f"{BASE}/current/last/results.json")
    if not data:
        return

    races = data["MRData"]["RaceTable"]["Races"]
    if not races:
        print("No race results available yet.")
        return

    race = races[0]
    name = race["raceName"]
    circuit = race["Circuit"]["circuitName"]
    date = race["date"]
    results = race["Results"]

    print()
    print("=" * 65)
    print(f"  🏁  LATEST RACE: {name}")
    print(f"      {circuit}  |  {date}")
    print("=" * 65)
    print(f"  {'POS':<5} {'DRIVER':<25} {'TEAM':<22} {'TIME / STATUS'}")
    print("-" * 65)

    for r in results[:10]:  # top 10
        pos = r["position"]
        driver = r["Driver"]
        name_str = f"{driver['givenName']} {driver['familyName']}"
        team = r["Constructor"]["name"]
        time_str = r.get("Time", {}).get("time") or r.get("status", "—")
        print(f"  {pos:<5} {name_str:<25} {team:<22} {time_str}")

    print("=" * 65)


def main():
    print("\nFetching F1 data...\n")
    latest_race_results()
    driver_standings()
    constructor_standings()
    print()


if __name__ == "__main__":
    main()
