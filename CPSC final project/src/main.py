from abc import ABC, abstractmethod
from collections import defaultdict
import csv
from typing import Protocol
from exceptions import InvalidStatError
import sys



# 1. Protocol (structural typing & duck typing)
class RankablePlayer(Protocol):
    """
    Structural protocol for any player object that can be scored and ranked
    Args:
        name: The name of the player
        team: The team the player belongs to
    Returns:
        The primary metric used for ranking the player
    """

    name:str
    team:str

    def primary_metric(self) -> float:
        """
        Returns the primary metric used for ranking the player
        """
        ...


#2. Abstract Base Class (ABC) for Player
class Player(ABC):
    """
    Abstract base class for a player object
    Args:
        name: The name of the player
        team: The team the player belongs to
    """

    def __init__(self, name: str, team: str, games_played: int) -> None:
        self.name = name
        self.team = team
        self.games_played = games_played

    @property
    def games_played(self) -> int:
        return self._games_played
    
    @games_played.setter
    def games_played(self, value: int) -> None:
        """
        Sets the number of games played by the player
        Raises InvalidModelError: If the number of games played is negative
        """
        if value < 0:
            raise InvalidStatError("Games played cannot be negative")
        self._games_played = value

    @abstractmethod
    def primary_metric(self) -> float:
        """
        Abstract method to return the primary metric used for ranking the player
        - Batters return OPS (On-Base Plus Slugging)
        - Pitchers return ERA (Earned Run Average)
        """
        ...

    #Dunder methods
    def __str__(self) -> str:
        return f"{self.name} ({self.team}) - Metric:{self.primary_metric():.3f}"

    def __repr__(self) -> str:
        return f"Player(name={self.name}, team={self.team}, games_played={self.games_played})"

    def __eq__(self, other) -> bool:
        if not isinstance(other, Player):
            return NotImplemented
        return self.name == other.name and self.team == other.team and self.games_played == other.games_played


# 3. Inheritance and Polymorphism (Batters and Pitchers)
class Batter(Player):
    """
    Class representing a batter, inheriting from Player
    Args:
        name: The name of the batter
        team: The team the batter belongs to
        games_played: The number of games played by the batter
        hits: The number of hits by the batter
        at_bats: The number of at-bats by the batter
        walks: The number of walks by the batter
        total_bases: The total bases achieved by the batter
    Return:
        Calculates traditional and sabermetric statistics for batters, including batting average, on-base percentage, slugging percentage, and OPS (On-Base Plus Slugging)
    """

    def __init__(self, name: str, team: str, games_played: int, hits: int, at_bats: int, walks: int, total_bases: int, plate_appearances: int) -> None:
        super().__init__(name, team, games_played)
        self.hits = hits
        self.at_bats = at_bats
        self.walks = walks
        self.total_bases = total_bases
        self.plate_appearances = plate_appearances


    @property
    def hits(self) -> int:
        return self._hits
    
    @hits.setter
    def hits(self, value: int) -> None:
        if value < 0:
            raise InvalidStatError("Hits cannot be negative")
        self._hits = value


    @property
    def at_bats(self) -> int:
        return self._at_bats
    
    @at_bats.setter
    def at_bats(self, value: int) -> None:
        if value < 0:
            raise InvalidStatError("At-bats cannot be negative")
        self._at_bats = value


    @property
    def walks(self) -> int:
        return self._walks
    
    @walks.setter
    def walks(self, value: int) -> None:
        if value < 0:
            raise InvalidStatError("Walks cannot be negative")
        self._walks = value


    @property
    def total_bases(self) -> int:
        return self._total_bases
    
    @total_bases.setter
    def total_bases(self, value: int) -> None:
        if value < 0:
            raise InvalidStatError("Total bases cannot be negative")
        self._total_bases = value


    @property
    def plate_appearances(self) -> int:
        return self._plate_appearances

    @plate_appearances.setter
    def plate_appearances(self, value: int) -> None:
        if value < 0:
            raise InvalidStatError("Plate appearances cannot be negative")
        self._plate_appearances = value

    
    def batting_average(self) -> float:
        #AVG = H / AB (returns 0.0 if at_bats is 0 t avoid ZeroDivisionError)
        if self.at_bats == 0:
            return 0.0
        return self.hits / self.at_bats

    def on_base_percentage(self) -> float:
        #OBP = (H + BB) / (AB + BB) (returns 0.0 if plate_appearances is 0 to avoid ZeroDivisionError)
        if self.plate_appearances == 0:
            return 0.0
        return (self.hits + self.walks) / self.plate_appearances

    def slugging_percentage(self) -> float:
        #SLG = Total Bases / AB (returns 0.0 if at_bats is 0 to avoid ZeroDivisionError)
        if self.at_bats == 0:
            return 0.0
        return self.total_bases / self.at_bats

    def primary_metric(self) -> float:
        # overrides player's primary_metric method to return OPS for batters
        # OPS = OBP + SLG
        return self.on_base_percentage() + self.slugging_percentage()

    def __str__(self) -> str:
        """
        Extends Player.__str__() by calling `super().__str__()` first and appending
        batter-specific AVG and OPS details[cite: 10].
        """
        return f"Batter: {super().__str__()} - AVG:{self.batting_average():.3f}, OBP:{self.on_base_percentage():.3f}, SLG:{self.slugging_percentage():.3f}, OPS:{self.primary_metric():.3f}"


class Pitcher(Player):
    """
    Class representing a pitcher, inheriting from Player
    Args:
        name: The name of the pitcher
        team: The team the pitcher belongs to
        games_played: The number of games played by the pitcher
        earned_runs: The number of earned runs allowed by the pitcher
        innings_pitched: The number of innings pitched by the pitcher
    Return:
        Calculates traditional and sabermetric statistics for pitchers, including ERA (Earned Run Average) and WHIP (Walks plus Hits per Inning Pitched)
    """

    def __init__(self, name: str, team: str, games_played: int, earned_runs: int, innings_pitched: float, walks: int, hits_allowed: int) -> None:
        self.earned_runs = earned_runs
        self.innings_pitched = innings_pitched
        self.walks = walks
        self.hits_allowed = hits_allowed
        super().__init__(name, team, games_played)

    
    @property
    def earned_runs(self) -> int:
        return self._earned_runs
    
    @earned_runs.setter
    def earned_runs(self, value: int) -> None:
        if value < 0:
            raise InvalidStatError("Earned runs cannot be negative")
        self._earned_runs = value

    
    @property
    def innings_pitched(self) -> float:
        return self._innings_pitched
    
    @innings_pitched.setter
    def innings_pitched(self, value: float) -> None:
        if value < 0:
            raise InvalidStatError("Innings pitched cannot be negative")
        self._innings_pitched = value

    
    @property
    def walks(self) -> int:
        return self._walks

    @walks.setter
    def walks(self, value: int) -> None:
        if value < 0:
            raise InvalidStatError(f"Walks cannot be negative: value = {value}")
        self._walks = value

    
    @property
    def hits_allowed(self) -> int:
        return self._hits_allowed

    @hits_allowed.setter
    def hits_allowed(self, value: int) -> None:
        if value < 0:
            raise InvalidStatError("Hits allowed cannot be negative")
        self._hits_allowed = value


    def era(self) -> float:
        # ERA = (Earned Runs * 9) / Innings Pitched (returns 0.0 if innings_pitched is 0 to avoid ZeroDivisionError)
        if self.innings_pitched == 0:
            return 0.0
        return (self.earned_runs * 9) / self.innings_pitched


    def whip(self) -> float:
        # WHIP = (Walks + Hits) / Innings Pitched (returns 0.0 if innings_pitched is 0 to avoid ZeroDivisionError)
        if self.innings_pitched == 0:
            return 0.0
        return (self.walks + self.hits_allowed) / self.innings_pitched
    

    def primary_metric(self) -> float:
        # overrides player's primary_metric method to return ERA for pitchers
        return self.era()

    
    def __str__(self) -> str:
        """
        Extends Player.__str__() by calling `super().__str__()` first and appending
        pitcher-specific ERA details.
        """
        return (f"Pitcher: {super().__str__()} - ERA:{self.primary_metric():.3f}")


# 4. Composition Class (Roster "Has-A" Players)
class Roster:
    """
    Class representing a roster of players, using composition to manage a collection of Player objects
    Args:
        players: A list of Player objects (both Batters and Pitchers)
    Return:
        Provides methods to add players, get players by team, and rank players based on their primary metrics
    """

    def __init__(self, club_name:str) -> None:
        self.club_name = club_name
        # mapping by role name and list of players, using defaultdict to handle missing keys gracefully
        self.players: dict[str, list[Player]] = defaultdict(list)


    def add_player(self, player: Player) -> None:
        """
        Adds a player to the roster
        """
        if not isinstance(player, Player):
            raise InvalidStatError("Only Player instances can be added to the roster")
        role = player.__class__.__name__
        self.players[role].append(player)

    def get_players_by_role(self, role: str) -> list[Player]:
        """
        Returns a list of players in the specified role
        """
        result = list(self.players.get(role, []))
        for player in result:
            if not isinstance(player, Player):
                raise InvalidStatError(f"Invalid player type in roster: {type(player).__name__}")
        return result

    def get_players_by_role_and_team(self, role: str, team: str) -> list[Player]:
        """
        Returns a list of players in the specified role and team
        """
        matching = []
        for player in self.players.get(role, []):
            if player.team == team:
                matching.append(player)
        return matching

    def top_batters(self, n: int) -> list[Batter]:
        """
        Returns the top n batters based on their primary metric (OPS)
        """
        batters:list[Batter] =[]
        for player in self.players.get("Batter", []):
            if isinstance(player, Batter):
                batters.append(player)

        #order batters from highest OPS to lowest OPS
        for i in range(len(batters)):
            for j in range(i + 1, len(batters)):
                if batters[j].primary_metric() > batters[i].primary_metric():
                    temp = batters[i]
                    batters[i] = batters[j]
                    batters[j] = temp

        #take up to n batters
        top_list:list[Batter] = []
        for i in range(n):
            if i < len(batters):
                top_list.append(batters[i])
                
        return top_list
  
            
            

    def top_pitchers(self, n: int) -> list[Pitcher]:
        """
        Returns the top n pitchers based on their primary metric (ERA)
        """
        pitchers:list[Pitcher] = []
        for player in self.players.get("Pitcher", []):
            if isinstance(player, Pitcher):
                pitchers.append(player)

        #order pitchers from lowest ERA to highest ERA
        for i in range(len(pitchers)):
            for j in range(i + 1, len(pitchers)):
                if pitchers[j].primary_metric() < pitchers[i].primary_metric():
                    temp = pitchers[i]
                    pitchers[i] = pitchers[j]
                    pitchers[j] = temp

        #take up to n pitchers
        top_list:list[Pitcher] = []
        for i in range(n):
            if i < len(pitchers):
                top_list.append(pitchers[i])
        
        return top_list


    def load_data_from_csv(self, file_path: str) -> None:
        """
        Loads player data from a CSV file and adds them to the roster
        """
        try:
            with open(file_path, mode='r', newline='') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    role = row.get("role")
                    name = row.get("name")
                    team = row.get("team")
                    games_played = int(row.get("games_played", 0))

                    if role == "Batter":
                        hits = int(row.get("hits", 0))
                        at_bats = int(row.get("at_bats", 0))
                        walks = int(row.get("walks", 0))
                        total_bases = int(row.get("total_bases", 0))
                        plate_appearances = int(row.get("plate_appearances", 0))
                        batter = Batter(name, team, games_played, hits, at_bats, walks, total_bases, plate_appearances)
                        self.add_player(batter)

                    elif role == "Pitcher":
                        earned_runs = int(row.get("earned_runs", 0))
                        innings_pitched = float(row.get("innings_pitched", 0.0))
                        walks = int(row.get("walks", 0))
                        hits_allowed = int(row.get("hits_allowed", 0))
                        pitcher = Pitcher(name, team, games_played, earned_runs, innings_pitched, walks, hits_allowed)
                        self.add_player(pitcher)

                    else:
                        raise InvalidStatError(f"Unknown role: {role}")

        except FileNotFoundError:
            raise
        except InvalidStatError:
            raise
        except Exception as e:
            raise InvalidStatError(f"Error loading data from CSV: {e}") from e

def rank_players(players: list[RankablePlayer], n: int, reverse: bool = True) -> list[RankablePlayer]:
    """
    Ranks players based on their primary metric and returns the top n players
    Args:
        players: A list of RankablePlayer objects
        n: The number of top players to return
        reverse: If True, ranks from highest to lowest; if False, ranks from lowest to highest
        """

    if n <= 0:
        return []
    return sorted(players, key=lambda player: player.primary_metric(), reverse=reverse)[:n]