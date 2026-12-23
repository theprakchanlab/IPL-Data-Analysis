import pandas as pd
from pathlib import Path

# Project directory
project_path = Path(__file__).resolve().parent.parent
dataset_path = project_path / "Dataset"

# Load datasets
matches = pd.read_csv(dataset_path / "matches.csv")
deliveries = pd.read_csv(dataset_path / "deliveries.csv")

# Inspect matches dataset
print("\n========== MATCHES DATASET ==========")
print("Shape:", matches.shape)
print("\nColumn Names:")
print(matches.columns.tolist())
print("\nFirst 5 Rows:")
print(matches.head())
print("\nData Types:")
print(matches.dtypes)
print("\nMissing Values:")
print(matches.isnull().sum())

# Inspect deliveries dataset
print("\n========== DELIVERIES DATASET ==========")
print("Shape:", deliveries.shape)
print("\nColumn Names:")
print(deliveries.columns.tolist())
print("\nFirst 5 Rows:")
print(deliveries.head())
print("\nData Types:")
print(deliveries.dtypes)
print("\nMissing Values:")
print(deliveries.isnull().sum())

print("\n========== MATCHES DATASET ANALYSIS ==========")

print("Total Matches:", len(matches))

print("\nMissing Values:")
print(matches.isnull().sum())

print("\nDuplicate Rows:", matches.duplicated().sum())

print("\nAvailable Seasons:")
print(sorted(matches["season"].dropna().unique()))

print("\nAvailable Teams:")
print(matches["team1"].dropna().unique())


print("\n========== MATCH DATA QUALITY ==========")

print("Total Matches:", len(matches))

print("\nDuplicate Match Records:")
print(matches.duplicated().sum())

print("\nMatch IDs:")
print("Unique Match IDs:", matches["id"].nunique())

print("\nTeam Participation:")
print(matches["team1"].value_counts())

print("\nMatch Results:")
print(matches["result"].value_counts(dropna=False))

print("\nToss Decisions:")
print(matches["toss_decision"].value_counts())

print("\n========== TEAM PARTICIPATION ==========")

team1_count = matches["team1"].value_counts()
team2_count = matches["team2"].value_counts()

total_team_matches = team1_count.add(
    team2_count, fill_value=0
).sort_values(ascending=False)

print(total_team_matches)


print("\n========== TEAM WINS ==========")

team_wins = matches["winner"].value_counts()

print(team_wins)

print("\n========== TEAM PERFORMANCE KPI ==========")

team_performance = pd.DataFrame({
    "Matches_Played": total_team_matches,
    "Wins": team_wins
})

team_performance["Wins"] = team_performance["Wins"].fillna(0)

team_performance["Win_Percentage"] = (
    team_performance["Wins"] /
    team_performance["Matches_Played"]
) * 100

team_performance = team_performance.sort_values(
    by="Win_Percentage",
    ascending=False
)

print(team_performance.round(2))


# Standardize team names
team_name_mapping = {
    "Rising Pune Supergiant": "Rising Pune Supergiants"
}

matches["team1"] = matches["team1"].replace(team_name_mapping)
matches["team2"] = matches["team2"].replace(team_name_mapping)
matches["winner"] = matches["winner"].replace(team_name_mapping)



print("\n========== TOSS IMPACT ANALYSIS ==========")

toss_winner_match_winner = (
    matches["toss_winner"] == matches["winner"]
).sum()

print("Toss Winner Also Won Match:", toss_winner_match_winner)

print(
    "Percentage:",
    round(toss_winner_match_winner / len(matches) * 100, 2),
    "%"
)

print("\nToss Decision Distribution:")
print(matches["toss_decision"].value_counts())


print("\n========== TOSS DECISION VS MATCH WIN ==========")

matches["toss_winner_won"] = (
    matches["toss_winner"] == matches["winner"]
)

toss_analysis = pd.crosstab(
    matches["toss_decision"],
    matches["toss_winner_won"]
)

print(toss_analysis)

print("\nWin percentage by toss decision:")

print(
    matches.groupby("toss_decision")["toss_winner_won"]
    .mean()
    .mul(100)
    .round(2)
)



print("\n========== BATTING FIRST VS CHASING ==========")

matches["win_by_runs"] = matches["win_by_runs"].fillna(0)
matches["win_by_wickets"] = matches["win_by_wickets"].fillna(0)

batting_first_wins = (
    (matches["win_by_runs"] > 0).sum()
)

chasing_wins = (
    (matches["win_by_wickets"] > 0).sum()
)

print("Batting First Wins:", batting_first_wins)
print("Chasing Wins:", chasing_wins)

print("Total:", batting_first_wins + chasing_wins)