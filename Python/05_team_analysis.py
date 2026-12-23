
import pandas as pd
from pathlib import Path

# ==================================================
# 1. PROJECT CONFIGURATION
# ==================================================

project_path = Path(__file__).resolve().parent.parent
dataset_path = project_path / "Dataset"
output_path = project_path / "Documentation"

output_path.mkdir(parents=True, exist_ok=True)

file_path = dataset_path / "matches.csv"

print("\n========== PROJECT CONFIGURATION ==========")
print("Project location:", project_path)
print("Dataset location:", dataset_path)

if not file_path.exists():
    raise FileNotFoundError(f"Dataset not found: {file_path}")

# Load match dataset
matches = pd.read_csv(file_path)

print("\nDataset loaded successfully!")
print("Total matches:", len(matches))


# ==================================================
# 2. STANDARDIZE TEAM NAMES
# ==================================================

team_mapping = {
    "Rising Pune Supergiant": "Rising Pune Supergiants"
}

team_columns = ["team1", "team2", "winner", "toss_winner"]

for column in team_columns:
    matches[column] = matches[column].replace(team_mapping)

print("\nTeam names standardized successfully.")


# ==================================================
# 3. CALCULATE MATCHES PLAYED
# ==================================================

print("\n========== MATCHES PLAYED BY EACH TEAM ==========")

team1_matches = matches["team1"].value_counts()
team2_matches = matches["team2"].value_counts()

total_matches = (
    team1_matches.add(team2_matches, fill_value=0)
    .astype(int)
)

print(total_matches.sort_values(ascending=False))


# ==================================================
# 4. CALCULATE TOTAL WINS
# ==================================================

print("\n========== TOTAL WINS BY EACH TEAM ==========")

total_wins = matches["winner"].value_counts()

print(total_wins.sort_values(ascending=False))


# ==================================================
# 5. TEAM PERFORMANCE ANALYSIS
# ==================================================

print("\n========== TEAM PERFORMANCE ANALYSIS ==========")

# Only matches with a decisive result
decided_matches = matches[
    matches["result"] == "normal"
]

# Calculate appearances in decided matches
team1_decided = decided_matches["team1"].value_counts()
team2_decided = decided_matches["team2"].value_counts()

decided_appearances = (
    team1_decided.add(team2_decided, fill_value=0)
)

# Create performance table
team_stats = pd.DataFrame({
    "matches_played": total_matches,
    "decided_matches": decided_appearances,
    "total_wins": total_wins
}).fillna(0)

# Convert count columns to integers
count_columns = [
    "matches_played",
    "decided_matches",
    "total_wins"
]

team_stats[count_columns] = (
    team_stats[count_columns].astype(int)
)

# Calculate win percentage
team_stats["win_percentage"] = (
    team_stats["total_wins"]
    / team_stats["decided_matches"].replace(0, float("nan"))
) * 100

team_stats["win_percentage"] = (
    team_stats["win_percentage"].round(2)
)

# Rank teams by win percentage
team_stats = team_stats.sort_values(
    by="win_percentage",
    ascending=False
)

print(team_stats)


# ==================================================
# 6. TOSS ANALYSIS
# ==================================================

print("\n========== TOSS ANALYSIS ==========")

# Check whether toss winner also won the match
matches["toss_winner_won_match"] = (
    matches["toss_winner"] == matches["winner"]
)

toss_summary = matches[
    matches["winner"].notna()
].groupby("toss_decision").agg(
    total_matches=("id", "count"),
    toss_winner_match_wins=("toss_winner_won_match", "sum")
)

toss_summary["success_percentage"] = (
    toss_summary["toss_winner_match_wins"]
    / toss_summary["total_matches"]
) * 100

toss_summary["success_percentage"] = (
    toss_summary["success_percentage"].round(2)
)

print(toss_summary)

# Overall toss winner success
toss_wins = matches[
    matches["winner"].notna()
]["toss_winner_won_match"].sum()

matches_with_winner = matches["winner"].notna().sum()

print(
    "\nToss winners who also won the match:",
    toss_wins,
    "out of",
    matches_with_winner
)


# ==================================================
# 7. TOSS DECISION ANALYSIS
# ==================================================

print("\n========== TOSS DECISIONS ==========")

toss_decisions = matches["toss_decision"].value_counts()

print(toss_decisions)


# ==================================================
# 8. BATTING FIRST VS CHASING
# ==================================================

print("\n========== BATTING FIRST VS CHASING ==========")

# Winning by runs means batting first
batting_first_wins = (
    matches["win_by_runs"] > 0
).sum()

# Winning by wickets means chasing successfully
chasing_wins = (
    matches["win_by_wickets"] > 0
).sum()

decisive_matches = batting_first_wins + chasing_wins

batting_first_percentage = (
    batting_first_wins / decisive_matches
) * 100

chasing_percentage = (
    chasing_wins / decisive_matches
) * 100

chase_summary = pd.DataFrame({
    "victory_type": ["Batting First", "Chasing"],
    "wins": [batting_first_wins, chasing_wins],
    "percentage": [
        round(batting_first_percentage, 2),
        round(chasing_percentage, 2)
    ]
})

print(chase_summary)


# ==================================================
# 9. SAVE ANALYSIS RESULTS
# ==================================================

print("\n========== SAVING ANALYSIS RESULTS ==========")

team_stats.to_csv(
    output_path / "team_performance.csv",
    index_label="team"
)

toss_summary.to_csv(
    output_path / "toss_analysis.csv",
    index_label="toss_decision"
)

toss_decisions.rename_axis("toss_decision").to_csv(
    output_path / "toss_decisions.csv"
)

chase_summary.to_csv(
    output_path / "batting_first_vs_chasing.csv",
    index=False
)

print("Team performance saved.")
print("Toss analysis saved.")
print("Toss decisions saved.")
print("Batting first vs chasing saved.")

print("Output folder:", output_path)

print("\n========== TEAM ANALYSIS COMPLETED ==========")
