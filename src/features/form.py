"""Rolling form features: average points and goals over recent matches."""
import pandas as pd

FORM_COLS = ["form_points", "form_goals_for", "form_goals_against"]

def _team_match_log(df: pd.DataFrame) -> pd.DataFrame:
    """Reshape matches into one row per team per match (long format)."""
    home = pd.DataFrame({
        "match_id": df.index,
        "Date": df["Date"],
        "league": df["league"],
        "team": df["HomeTeam"],
        "goals_for": df["FTHG"],
        "goals_against": df["FTAG"],
        "points": df["FTR"].map({"H": 3, "D": 1, "A": 0}),
        "side": "home",
    })
    away = pd.DataFrame({
        "match_id": df.index,
        "Date": df["Date"],
        "league": df["league"],
        "team": df["AwayTeam"],
        "goals_for": df["FTAG"],
        "goals_against": df["FTHG"],
        "points": df["FTR"].map({"H": 0, "D": 1, "A": 3}),
        "side": "away",
    })
    return pd.concat([home, away], ignore_index=True)

def add_form_features(df: pd.DataFrame, window: int) -> pd.DataFrame:
    """Add pre-match rolling form columns for both teams.

    For each team the form is the mean of its last `window` matches
    played strictly before the current one (shift(1) excludes the
    match itself — the no-leakage guard). A team's very first match
    has no history, so its form values are NaN.

    Args:
        df: Match DataFrame with Date, league, HomeTeam, AwayTeam,
            FTHG, FTAG, FTR.
        window: Number of past matches the form is averaged over.

    Returns:
        Copy of df sorted by date with home_form_* and away_form_* columns.
    """
    df = df.sort_values("Date", kind="stable").reset_index(drop=True).copy()

    log = _team_match_log(df).sort_values("Date", kind="stable")
    grouped = log.groupby(["league", "team"], sort=False)
    for col in ["points", "goals_for", "goals_against"]:
        log[f"form_{col}"] = grouped[col].transform(lambda s: s.shift(1).rolling(window, min_periods=1).mean())
    
    for side in ["home","away"]:
        sub = log.loc[log["side"] == side, ["match_id", *FORM_COLS]]
        sub = sub.rename(columns={c: f"{side}_{c}" for c in FORM_COLS})
        df = df.join(sub.set_index("match_id"))
    
    return df