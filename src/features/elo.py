import pandas as pd

def expected_score(rating: float, opponent_rating: float) -> float:
    """Return the expected match score for a team against an opponent.
    
    In ELO terms a match score is 1 (win), 0.5 (draw), 0 (loss).
    The expected score is the long-run average of that value given the rating difference equal ratings give 0.5, a +400 adventage gives roughly 0.91
    
    Args:
        rating: The team's current ELO rating.
        opponent_rating: the opponent's current ELO rating.
        
    Returns:
        Expected score between 0 and 1.
    """
    return 1.0 / (1.0 + 10 ** ((opponent_rating - rating) / 400))

RESULT_SCORES = {"H": 1.0, "D": 0.5, "A": 0.0}

def update_ratings(
        home_rating: float,
        away_rating: float,
        result: str,
        k_factor: float,
        home_advantage: float,
) -> tuple[float,float]:
    """Return updated (home,away) ratings after one match.
    
    The home side gets a temporary home_adventage boost when computing the expectation only - the boost never enters the stored rating. Rating points are transferred between the teams, so their sum is always conversed.
    
    Args:
        home_rating: Home team's rating before the match.
        away_rating: Away team's rating before the match.
        result: Full-time result: "H", "D" or "A".
        k_factor: Maximum rating change per match.
        home_advantage: Rating bonus for the home side in the expectation.
    
    Returns:
        Tuple of (new_home_rating, new_away_rating)
    
    Raises:
        ValueError: If result is not "H", "D" or "A".
    """
    if result not in RESULT_SCORES:
        raise ValueError(f"Invalid result: {result!r} (expected 'H' , 'D' or 'A')")    
    
    home_score = RESULT_SCORES[result]
    expected_home = expected_score(home_rating + home_advantage, away_rating)

    change = k_factor * (home_score - expected_home)
    return home_rating + change, away_rating - change

def add_elo_features(df: pd.DataFrame, config: dict) -> pd.DataFrame:
    """Add pre-match ELO columns (home_elo, away_elo, elo_diff) to matches.

    Ratings are tracked per (league, team) and updated match by match in
    date order, so each row only sees ratings built from matches played
    strictly before it — never its own result (no data leakage).

    Args:
        df: Match DataFrame with Date, league, HomeTeam, AwayTeam, FTR.
        config: Project configuration with features.elo settings.

    Returns:
        Copy of df sorted by date, with home_elo, away_elo and elo_diff.
    """
    elo_cfg = config["features"]["elo"]
    start = elo_cfg["start_rating"]
    k = elo_cfg["k_factor"]
    home_adv = elo_cfg["home_advantage"]

    df = df.sort_values("Date", kind="stable").copy()
    ratings: dict[tuple[str, str],float] = {}

    home_elos: list[float] = []
    away_elos: list[float] = []
    for row in df.itertuples(index=False):
        home_key = (row.league, row.HomeTeam)
        away_key = (row.league, row.AwayTeam)
        home_elo = ratings.get(home_key, start)
        away_elo = ratings.get(away_key, start)

        home_elos.append(home_elo) # pre-match rating recorded BEFORE update
        away_elos.append(away_elo)

        ratings[home_key], ratings[away_key] = update_ratings(home_elo, away_elo, row.FTR, k, home_adv)
    
    df["home_elo"] = home_elos
    df["away_elo"] = away_elos
    df["elo_diff"] = df["home_elo"] - df["away_elo"]
    return df