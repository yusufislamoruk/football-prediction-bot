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