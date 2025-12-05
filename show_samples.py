import pandas as pd

files = [
    "Advanced.csv",
    "All-Star Selections.csv",
    "Draft Pick History.csv",
    "End of Season Teams (Voting).csv",
    "End of Season Teams.csv",
    "Opponent Stats Per 100 Poss.csv",
    "Opponent Stats Per Game.csv",
    "Opponent Totals.csv",
    "Per 36 Minutes.csv",
    "Per 100 Poss.csv",
    "Player Award Shares.csv",
    "Player Career Info.csv",
    "Player Per Game.csv",
    "Player Play By Play.csv",
    "Player Season Info.csv",
    "Player Shooting.csv",
    "Player Totals.csv",
    "Team Abbrev.csv",
    "Team Stats Per 100 Poss.csv",
    "Team Stats Per Game.csv",
    "Team Summaries.csv",
    "Team Totals.csv",
]

for f in files:
    print(f"\n=== {f} ===")
    df = pd.read_csv(f"data/{f}", nrows=5)
    print(df.head())
    print("Shape:", df.shape)
    print("-" * 50)