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
