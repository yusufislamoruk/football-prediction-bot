"""Head-to-head history features for the two teams of a match."""
from collections import defaultdict

import pandas as pd

def add_h2h_features(df: pd.DataFrame) -> pd.DataFrame:
    """Add pre-match head-to-head columns.

    For each match, all earlier meetings of the same two teams in the
    same league (either venue) are summarized as: number of meetings,
    the current home team's share of wins, and the share of draws.
    Rates are NaN when the teams never met before.

    Args:
        df: Match DataFrame with Date, league, HomeTeam, AwayTeam, FTR.

    Returns:
        Copy of df sorted by date with h2h_matches, h2h_home_win_rate
        and h2h_draw_rate columns.
    """
    df = df.sort_values("Date", kind="stable").reset_index(drop=True).copy()

    wins: defaultdict = defaultdict(int) # (pair, team) -> wins
    draws: defaultdict = defaultdict(int) # pair -> draws
    total: defaultdict = defaultdict(int) # pair -> meetings

    n_meetings: list[int] = []
    home_win_rates: list[float] = []
    draw_rates: list[float] = []
    for row in df.itertuples(index=False):
        pair = (row.league, *sorted((row.HomeTeam, row.AwayTeam)))

        n = total[pair]
        n_meetings.append(n)
        if n > 0:
            home_win_rates.append(wins[(pair, row.HomeTeam)] / n)
            draw_rates.append(draws[pair] / n)
        else:
            home_win_rates.append(float("nan"))
            draw_rates.append(float("nan"))
        
        total[pair] += 1
        if row.FTR == "H":
            wins[(pair, row.HomeTeam)] += 1
        elif row.FTR == "A":
            wins[(pair, row.AwayTeam)] += 1
        else:
            draws[pair] += 1
    
    df["h2h_matches"] = n_meetings
    df["h2h_home_win_rate"] = home_win_rates
    df["h2h_draw_rate"] = draw_rates
    return df