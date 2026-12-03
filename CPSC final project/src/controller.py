#the coordinator for when I run the program

from pathlib import Path
from main import Batter, Pitcher, Roster
from view import ConsoleView

def resolve_csv_path(filename: str = "sample_players.csv") -> Path:
    """
    Find sample_players.csv inside the parent folder
    """
    src_dir = Path(__file__).resolve().parent
    candidates = [
        src_dir / filename,
        src_dir.parent / filename,
        src_dir.parent / "data" / filename
    ]
    for path in candidates:
        if path.exists():
            return path
    return candidates[0]  # Default to the first candidate if none exist

class SabermetricsController:
    """
    Controller class for the baseball statistics application.
    """
    def __init__(self, roster: Roster, view: ConsoleView) -> None:
        self.roster = roster
        self.view = view

    def load_players(self, csv_path:Path) -> bool:
        """
        Load players from a CSV file into the roster.
        """
        if not csv_path.exists():
            self.view.show_error(f"CSV file not found: {csv_path}")
            return False
        try:
            self.roster.load_data_from_csv(str(csv_path))
            return True
        except Exception as e:
            self.view.show_error(f"Failed to load players: {e}")
            return False

    def run(self, top_n: int = 5) -> None:
        """
        Run the main application logic.
        """
        csv_path = resolve_csv_path("sample_players.csv")
        if not self.load_players(csv_path):
            return

        batters = [p for p in self.roster.players.get("Batter", []) if isinstance(p, Batter)]
        pitchers = [p for p in self.roster.players.get("Pitcher", []) if isinstance(p, Pitcher)]
        total_players = len(batters) + len(pitchers)

        self.view.show_header(self.roster.club_name, total_players)
        self.view.show_leaderboard(f"Top {top_n} Batters (OPS)", self.roster.top_batters(top_n), "OPS")
        self.view.show_leaderboard(f"Top {top_n} Pitchers (ERA)", self.roster.top_pitchers(top_n), "ERA")
        self.view.show_batter_stats(batters)
        self.view.show_pitcher_stats(pitchers)

def main() -> None:
    """
    Main entry point for the application.
    """
    roster = Roster("MLB Sabermetrics Roster")
    view = ConsoleView()
    controller = SabermetricsController(roster, view)
    controller.run(top_n=5)

if __name__ == "__main__":
    main()
        