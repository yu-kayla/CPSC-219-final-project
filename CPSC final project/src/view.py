##Handles formatting and printing text to the terminal—like leaderboards, 
# nobatter/pitcher stat lines, and status or error messages.

from typing import Sequence
from main import Batter, Pitcher, RankablePlayer

class ConsoleView:
    """
    A class to handle the console view of the baseball statistics application.
    """
    def show_header(self, club_name:str, total_players:int) -> None:
        """
        Displays the header information for the club.
        """
        print(f"=== Club: {club_name} | Total Players: {total_players} ===")

    def show_error(self, message:str) -> None:
        """
        Displays an error message.
        """
        print(f"Error: {message}")

    def show_leaderboard(self, title:str, players:Sequence[RankablePlayer], metric_name:str) -> None:
        """
        Displays the leaderboard of players.
        """
        print(f"=== {title} ===")
        for player in players:
            print(f"{player.name} ({player.team}) - {metric_name}: {player.primary_metric():.3f}")

    def show_batter_stats(self, batter:Sequence[Batter]) -> None:
        """
        Displays the statistics for a batter.
        """
        for batter in batter:
            print(f"=== Batter: {batter.name} ({batter.team}) ===")
            print(f"Batting Average (AVG): {batter.batting_average():.3f}")
            print(f"On-base Percentage (OBP): {batter.on_base_percentage():.3f}")
            print(f"Slugging Percentage (SLG): {batter.slugging_percentage():.3f}")
            print(f"On-base Plus Slugging (OPS): {batter.primary_metric():.3f}")


    def show_pitcher_stats(self, pitcher:Sequence[Pitcher]) -> None:
        """
        Displays the statistics for a pitcher.
        """
        for pitcher in pitcher:
            print(f"=== Pitcher: {pitcher.name} ({pitcher.team}) ===")
            print(f"Earned Run Average (ERA): {pitcher.era():.3f}")
            print(f"Walks plus Hits per Inning Pitched (WHIP): {pitcher.whip():.3f}")
        