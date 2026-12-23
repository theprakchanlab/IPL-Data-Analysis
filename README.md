# IPL Data Analysis (2008–2017)

## Project Overview

An exploratory cricket analytics project analysing Indian Premier League (IPL) matches and ball-by-ball deliveries across ten seasons, from 2008 to 2017.

Using Python, Pandas and Matplotlib, this project examines team performance, player statistics, match outcomes, toss decisions and batting strategies.

## Interactive Dashboard

Explore the IPL Performance Analytics dashboard built using Google Looker Studio.

[**View Interactive IPL Dashboard →**](https://datastudio.google.com/reporting/3a503fc9-1ac0-4dba-8e4d-6ee33044033b)

The dashboard provides interactive insights into IPL team performance, player statistics, match outcomes, toss decisions and batting strategies across the 2008–2017 seasons.

## Dataset Overview

| Dataset | Records | Columns |
|---|---:|---:|
| Matches | 636 | 18 |
| Deliveries | 150,460 | 21 |

**Coverage:** IPL seasons 2008–2017.

## Project Objectives

- Analyse team participation, wins and win percentages.
- Identify leading run scorers and wicket takers.
- Calculate batting averages and strike rates.
- Examine toss decisions and match outcomes.
- Compare victories while batting first and chasing.
- Generate visualisations to communicate findings.

## Technology Stack

- Python
- Pandas
- NumPy
- Matplotlib
- OpenPyXL

## Project Structure

```text
IPL_Data_Analysis/
├── Dashboard/
│   └── Charts/
├── Dataset/
├── Documentation/
├── Python/
│   ├── 01_dataset_inspection.py
│   ├── 02_convert_to_csv.py
│   ├── 03_dataset_inspection.py
│   ├── 04_player_analysis.py
│   ├── 05_team_analysis.py
│   └── 06_data_visualization.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup and Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd IPL_Data_Analysis
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Analysis

Run the scripts in sequence:

```bash
python Python/01_dataset_inspection.py
python Python/03_dataset_inspection.py
python Python/04_player_analysis.py
python Python/05_team_analysis.py
python Python/06_data_visualization.py
```

To regenerate CSV files from Excel:

```bash
python Python/02_convert_to_csv.py
```

## Key Analysis Areas

### Player Performance
- Top 10 run scorers.
- Top 10 wicket takers.
- Batting average.
- Batting strike rate.

### Team Performance
- Matches played.
- Total wins.
- Win percentage.

### Match and Toss Analysis
- Toss decision distribution.
- Toss winner versus match winner.
- Batting first versus chasing.

## Visualisations

Five charts are generated and saved in `Dashboard/Charts/`:

1. Top IPL run scorers.
2. Top IPL wicket takers.
3. Team win percentage.
4. Batting first versus chasing.
5. Toss decision and match success.

## Limitations

- The analysis covers only the 2008–2017 seasons.
- Historical associations do not establish causation.
- Results depend on the completeness and definitions of the supplied datasets.

## Author

**Prakash Chandra**

Data Analytics Portfolio Project
