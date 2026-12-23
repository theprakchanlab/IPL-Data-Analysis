
import pandas as pd
from pathlib import Path

# ==================================================
# 1. PROJECT CONFIGURATION
# ==================================================

# Find the main IPL project directory
project_path = Path(__file__).resolve().parent.parent

# Dataset directory
dataset_path = project_path / "Dataset"

# Input file
file_path = dataset_path / "deliveries.csv"

# Output directory
output_path = project_path / "Documentation"
output_path.mkdir(parents=True, exist_ok=True)

print("\n========== PROJECT CONFIGURATION ==========")
print("Script location:", Path(__file__).resolve())
print("Project location:", project_path)
print("Dataset location:", dataset_path)

# Check whether dataset exists
if not file_path.exists():
    raise FileNotFoundError(f"Dataset not found: {file_path}")

# Load dataset
deliveries = pd.read_csv(file_path)

print("\nDataset loaded successfully!")
print("Total deliveries:", len(deliveries))


# ==================================================
# 2. TOP 10 RUN SCORERS
# ==================================================

print("\n========== TOP 10 RUN SCORERS ==========")

top_batsmen = (
    deliveries.groupby("batsman")["batsman_runs"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_batsmen)


# ==================================================
# 3. TOP 10 WICKET TAKERS
# ==================================================

print("\n========== TOP 10 WICKET TAKERS ==========")

# Dismissals not credited to the bowler
non_bowler_dismissals = [
    "run out",
    "retired hurt",
    "retired out",
    "obstructing the field"
]

dismissals = deliveries[
    deliveries["dismissal_kind"].notna()
    & ~deliveries["dismissal_kind"].isin(
        non_bowler_dismissals
    )
]

top_bowlers = (
    dismissals.groupby("bowler")
    .size()
    .sort_values(ascending=False)
    .head(10)
)

print(top_bowlers)


# ==================================================
# 4. BATSMAN PERFORMANCE STATISTICS
# ==================================================

print("\n========== BATSMAN PERFORMANCE STATISTICS ==========")

# Exclude wides only.
# No-balls count as balls faced.
valid_balls = deliveries[
    deliveries["wide_runs"] == 0
]

balls_faced = valid_balls.groupby("batsman").size()

# Calculate total runs scored by each batsman
total_runs = deliveries.groupby("batsman")[
    "batsman_runs"
].sum()

# Combine runs and balls faced
batting_stats = pd.DataFrame({
    "total_runs": total_runs,
    "balls_faced": balls_faced
})

batting_stats["balls_faced"] = (
    batting_stats["balls_faced"].fillna(0)
)

# Calculate strike rate
batting_stats["strike_rate"] = (
    batting_stats["total_runs"]
    / batting_stats["balls_faced"].replace(0, float("nan"))
) * 100


# ==================================================
# 5. CALCULATE BATTING AVERAGE
# ==================================================

# Count dismissals for each batsman
batsman_dismissals = (
    deliveries[
        deliveries["player_dismissed"].notna()
        & (
            deliveries["player_dismissed"]
            == deliveries["batsman"]
        )
    ]
    .groupby("batsman")
    .size()
)

batting_stats["dismissals"] = (
    batsman_dismissals
    .reindex(batting_stats.index)
    .fillna(0)
)

# Calculate batting average
batting_stats["batting_average"] = (
    batting_stats["total_runs"]
    / batting_stats["dismissals"].replace(0, float("nan"))
)

# Display top 10 batsmen by total runs
print("\n========== TOP 10 BATSMEN BY TOTAL RUNS ==========")

top_run_statistics = batting_stats.sort_values(
    by="total_runs",
    ascending=False
).head(10)

print(top_run_statistics.round(2))


# ==================================================
# 6. TOP 10 BATSMEN BY STRIKE RATE
# ==================================================

print("\n========== TOP 10 BATSMEN BY STRIKE RATE ==========")

# Minimum qualification: 100 balls faced
qualified_batsmen = batting_stats[
    batting_stats["balls_faced"] >= 100
]

top_strike_rate = qualified_batsmen.sort_values(
    by="strike_rate",
    ascending=False
).head(10)

print(top_strike_rate.round(2))


# ==================================================
# 7. SAVE ANALYSIS RESULTS
# ==================================================

print("\n========== SAVING ANALYSIS RESULTS ==========")

# Save complete batting statistics
batting_stats.round(2).to_csv(
    output_path / "batting_statistics.csv"
)

# Save top wicket takers
top_bowlers.rename("wickets").to_csv(
    output_path / "top_wicket_takers.csv"
)

# Save top run scorers
top_batsmen.to_csv(
    output_path / "top_run_scorers.csv"
)

# Save top strike-rate performers
top_strike_rate.round(2).to_csv(
    output_path / "top_strike_rate.csv"
)

print("Batting statistics saved successfully.")
print("Wicket takers saved successfully.")
print("Run scorers saved successfully.")
print("Strike-rate rankings saved successfully.")

print("Output folder:", output_path)

print("\n========== ANALYSIS COMPLETED ==========")
