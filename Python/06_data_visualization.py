
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# ==================================================
# 1. PROJECT PATHS
# ==================================================

# This script is expected inside the main Python folder.
PROJECT_DIR = Path(__file__).resolve().parent.parent

DOCS_DIR = PROJECT_DIR / "Documentation"
CHARTS_DIR = PROJECT_DIR / "Dashboard" / "Charts"

CHARTS_DIR.mkdir(parents=True, exist_ok=True)

print("Project directory:", PROJECT_DIR)
print("Documentation directory:", DOCS_DIR)
print("Charts directory:", CHARTS_DIR)


# ==================================================
# 2. CHECK REQUIRED CSV FILES
# ==================================================

required_files = [
    "top_run_scorers.csv",
    "top_wicket_takers.csv",
    "team_performance.csv",
    "batting_first_vs_chasing.csv",
    "toss_analysis.csv"
]

for file_name in required_files:
    file_path = DOCS_DIR / file_name

    if not file_path.exists():
        raise FileNotFoundError(
            f"Missing file: {file_path}\n"
            "Please check your Documentation folder."
        )

print("\nAll required CSV files found.")


# ==================================================
# 3. TOP 10 RUN SCORERS
# ==================================================

runs = pd.read_csv(
    DOCS_DIR / "top_run_scorers.csv",
    index_col=0
)

runs = runs.sort_values(
    "batsman_runs",
    ascending=True
)

plt.figure(figsize=(10, 6))
plt.barh(runs.index, runs["batsman_runs"])

plt.title("Top 10 IPL Run Scorers (2008–2017)")
plt.xlabel("Total Runs")
plt.ylabel("Player")

plt.tight_layout()
plt.savefig(
    CHARTS_DIR / "01_top_run_scorers.png",
    dpi=300
)
plt.close()

print("Chart 1 completed: Top Run Scorers")


# ==================================================
# 4. TOP 10 WICKET TAKERS
# ==================================================

wickets = pd.read_csv(
    DOCS_DIR / "top_wicket_takers.csv",
    index_col=0
)

wicket_values = wickets.iloc[:, 0].sort_values(
    ascending=True
)

plt.figure(figsize=(10, 6))
plt.barh(
    wicket_values.index,
    wicket_values.values
)

plt.title("Top 10 IPL Wicket Takers (2008–2017)")
plt.xlabel("Total Wickets")
plt.ylabel("Bowler")

plt.tight_layout()
plt.savefig(
    CHARTS_DIR / "02_top_wicket_takers.png",
    dpi=300
)
plt.close()

print("Chart 2 completed: Top Wicket Takers")


# ==================================================
# 5. TEAM WIN PERCENTAGE
# ==================================================

teams = pd.read_csv(
    DOCS_DIR / "team_performance.csv",
    index_col=0
)

teams = teams.sort_values(
    "win_percentage",
    ascending=True
)

plt.figure(figsize=(11, 7))
plt.barh(
    teams.index,
    teams["win_percentage"]
)

plt.title("IPL Team Win Percentage (2008–2017)")
plt.xlabel("Win Percentage (%)")
plt.ylabel("Team")

plt.tight_layout()
plt.savefig(
    CHARTS_DIR / "03_team_win_percentage.png",
    dpi=300
)
plt.close()

print("Chart 3 completed: Team Win Percentage")


# ==================================================
# 6. BATTING FIRST VS CHASING
# ==================================================

victories = pd.read_csv(
    DOCS_DIR / "batting_first_vs_chasing.csv"
)

plt.figure(figsize=(8, 8))

plt.pie(
    victories["wins"],
    labels=victories["victory_type"],
    autopct="%1.1f%%",
    startangle=90
)

plt.title("IPL: Batting First vs Chasing")

plt.tight_layout()
plt.savefig(
    CHARTS_DIR / "04_batting_first_vs_chasing.png",
    dpi=300
)
plt.close()

print("Chart 4 completed: Batting First vs Chasing")


# ==================================================
# 7. TOSS DECISION ANALYSIS
# ==================================================

toss = pd.read_csv(
    DOCS_DIR / "toss_analysis.csv",
    index_col=0
)

plt.figure(figsize=(8, 6))

plt.bar(
    toss.index,
    toss["success_percentage"]
)

plt.title("Toss Winner's Match Success by Decision")
plt.xlabel("Toss Decision")
plt.ylabel("Success Percentage (%)")

plt.tight_layout()
plt.savefig(
    CHARTS_DIR / "05_toss_decision_analysis.png",
    dpi=300
)
plt.close()

print("Chart 5 completed: Toss Decision Analysis")


# ==================================================
# 8. FINAL MESSAGE
# ==================================================

print("\n===================================")
print("IPL VISUALIZATION COMPLETED!")
print("===================================")
print("Total charts generated: 5")
print("Saved location:", CHARTS_DIR)
