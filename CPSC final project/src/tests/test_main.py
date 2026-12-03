import pytest
from pathlib import Path
from exceptions import InvalidStatError
from main import Batter, Pitcher, Roster

def test_batter_ops_and_zero_division_edge_case():
    batter = Batter(
        name = "Test Batter",
        team = "TOR",
        games_played = 10,
        hits = 10,
        at_bats = 30,
        walks = 5,
        total_bases = 20,
        plate_appearances = 35
    )

    # Test OPS calculation
    # OBP = 15/35, SLG = 20/30, OPS = OBP + SLG
    expected_ops = (15/35) + (20/30)
    assert batter.primary_metric() == pytest.approx(expected_ops, rel=1e-5)

    zero_ab_batter = Batter("Zero AB", "TOR", 0, 0, 0, 0, 0, 0)

    assert zero_ab_batter.batting_average() == 0.0
    assert zero_ab_batter.slugging_percentage() == 0.0
    assert zero_ab_batter.primary_metric() == 0.0




def test_pitcher_era_and_whip():
    pitcher = Pitcher(
        name = "Test Pitcher",
        team = "SEA",
        games_played = 10,
        earned_runs = 20,
        innings_pitched = 60.0,
        walks = 15,
        hits_allowed = 45
    )

    assert pitcher.era() == pytest.approx(3.0)
    assert pitcher.whip() == pytest.approx(1.0)
    assert pitcher.primary_metric() == pytest.approx(3.0)

def test_negative_stat_raises_invalid_stat_error():
    with pytest.raises(InvalidStatError):
        Batter("Bad Batter", "NYY", 10, -1, 30, 5, 10, 35)

def test_roster_top_batters_and_pitchers():
    roster = Roster("Test Club")
    b1 = Batter("Low OPS", "NYM", 20, 10, 50, 5, 12, 55)
    b2 = Batter("High OPS", "LAD", 20, 20, 50, 10, 40, 60)
    p1 = Pitcher("Ace", "DET", 10, 10, 60.0, 10, 40)      # ERA 1.50
    p2 = Pitcher("Higher ERA", "PHI", 10, 30, 60.0, 20, 50) # ERA 4.50

    roster.add_player(b1)
    roster.add_player(b2)
    roster.add_player(p1)
    roster.add_player(p2)

    assert roster.top_batters(1)[0].name == "High OPS"
    assert roster.top_pitchers(1)[0].name == "Ace"

def test_load_sample_players_csv():
    src_dir = Path (__file__).parent.parent
    csv_path = src_dir /  "sample_players.csv"
    if not csv_path.exists():
        csv_path = src_dir / "data" / "sample_players.csv"

    roster = Roster("Sample Roster")
    roster.load_data_from_csv(str(csv_path))

    batters = roster.players.get("Batter", [])
    pitchers = roster.players.get("Pitcher", [])

    assert len(batters) == 15
    assert len(pitchers) == 10
    assert roster.top_batters(1)[0].name == "Aaron Judge"
    assert roster.top_pitchers(1)[0].name == "Emmanuel Clase"
