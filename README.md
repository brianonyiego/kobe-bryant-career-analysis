# Kobe Bryant Career Game Log: Exploratory Data Visualization
<img width="2711" height="1805" alt="image" src="https://github.com/user-attachments/assets/bba796b3-796b-43ea-93bf-a19eededbf4d" />
<img width="2184" height="2390" alt="image" src="https://github.com/user-attachments/assets/16f64526-047a-412d-8af1-af0823800316" />

A Python script that cleans Kobe Bryant's game-by-game career data and renders a 12-panel dashboard covering scoring trends, shooting efficiency, wins and losses, opponents, and stat correlations.

## Dataset

- **Source:** [NBA Dataset on Kaggle](https://www.kaggle.com/datasets/salikhussaini49/nba-dataset) by Salik Hussaini
- **File used:** `kobebryant.csv` (one row per game, 1996 to 2016)
- **Credit:** All data belongs to its original author and underlying sources. Check the Kaggle page for the license and terms of use before redistributing.

### Columns

| Column | Description |
|---|---|
| `season` | Career season number (1 to 20), not the calendar year |
| `date` | Game date (`MM/DD/YYYY`) |
| `age` | Player age at the time of the game |
| `team_played` | Team the player played for |
| `game_type` | `season` (regular season) or `playoff` |
| `venue` | `home` or `away` |
| `opponent` | Opposing team |
| `win_lose` | `w` or `l` |
| `point_difference` | Final score margin |
| `game_started` | Whether he started the game |
| `minutes_played` | Minutes played, in `mm:ss` format |
| `fieldgoal`, `fieldgoal_attempts`, `fieldgoal_percent` | Field goals made, attempted and percentage |
| `3pointers`, `3pointers_attempts`, `3pointers_percent` | Three-pointers made, attempted and percentage |
| `freethrows`, `freethrows_attempt`, `freethrow_percent` | Free throws made, attempted and percentage |
| `offensive_rebounds`, `defensive_rebounds`, `total_rebounds` | Rebounds |
| `assists`, `steals`, `blocks`, `turnovers`, `personal_fouls` | Other box score stats |
| `points` | Points scored |

## What the Script Does

### 1. Load and clean
- Reads the CSV with an auto-detected delimiter (`sep=None`).
- Converts the strings `"Null"`, `"null"` and blank cells to `NaN`.
- Parses `date` into a datetime and converts `minutes_played` from `mm:ss` to decimal minutes.
- Coerces numeric columns and normalizes the text columns (`win_lose`, `game_type`, `venue`) to lowercase.
- Builds a `played` DataFrame that drops games with no minutes recorded (for example, games he did not play), so they don't distort per-game averages.

### 2. Season-level aggregates
- Computes per-game averages for points, rebounds, assists, steals, blocks, turnovers and minutes.
- Computes FG%, 3P% and FT% from **total makes divided by total attempts** rather than averaging per-game percentages, which avoids distortion from low-volume games.

### 3. Dashboard (12 panels)

| # | Chart | Purpose |
|---|---|---|
| 1 | Points per game by season | Career scoring arc |
| 2 | Points in every game + 82-game rolling average | Game-level variance and trend |
| 3 | Distribution of points per game | Scoring spread and outliers |
| 4 | Shooting percentages by season | FG%, 3P% and FT% over time |
| 5 | Rebounds, assists, steals, blocks, turnovers per game | Non-scoring contributions |
| 6 | Minutes played vs points | Playing time against output, colored by win/loss |
| 7 | Wins and losses by season | Team results in games he played |
| 8 | Average points by game type and venue | Home/away and regular season/playoff comparison |
| 9 | Best and worst opponents by average points | Matchup effects (minimum 10 games) |
| 10 | Games played per season | Durability and injury seasons |
| 11 | Average points by age | Age curve |
| 12 | Correlation heatmap | Relationships between box score stats |

## Requirements

- Python 3.8+
- `pandas`
- `numpy`
- `matplotlib`
- `seaborn`

```bash
pip install pandas numpy matplotlib seaborn
```

## Usage

1. Download the dataset from the Kaggle link above and save it as `kobebryant.csv`.
2. Update the file path in the script:
   ```python
   path = r"C:\Users\brian\Downloads\kobebryant.csv"
   ```
3. Run the script in Jupyter Notebook, JupyterLab or any Python environment:
   ```bash
   python kobe_dashboard.py
   ```
4. The dashboard renders in a single 22 x 24 inch figure. To save it, add this before `plt.show()`:
   ```python
   plt.savefig("kobe_dashboard.png", dpi=150, bbox_inches="tight")
   ```

## Key Findings

- **Career arc:** PPG rises from about 8 as a rookie to about 29 by season 5, peaks near 35 in season 10 (age 27), holds 25 to 30 for roughly seven years, then falls to about 14 to 22 in the final seasons.
- **Scoring peak:** The highest single-game total in the data is about 81 points, around 2006.
- **Free throws:** FT% stays around 82 to 87% for the entire career, the most stable metric in the data.
- **Field goals:** FG% peaks near 46% in the prime years and declines to about 36% by season 20.
- **Three-pointers:** Mostly between 28% and 38%, never a primary strength.
- **Scoring drivers:** Points correlate most strongly with field goal attempts (0.81), then minutes and free throw attempts (both 0.64). Shot volume and playing time drive scoring.
- **Scoring vs winning:** Points scored show almost no correlation with point difference (0.06), and win and loss dots overlap in the minutes-vs-points plot.
- **Context effects:** Home vs away and playoff vs regular season averages are nearly identical, at about 25 points.
- **Final seasons:** Season 18 has only about 6 games (injury), and season 20 shows a heavy loss record.

## Limitations

- **Small samples:** Seasons 18 and 19 and opponents with few games (for example, Vancouver) produce noisy averages.
- **Playoffs included:** Season averages combine regular-season and playoff games, so they will not exactly match official regular-season PPG.
- **Era effects:** Opponent comparisons are confounded by when teams existed. Early-career games reflect a smaller role, not necessarily a stronger defense.
- **`season` is an index:** It counts career seasons (1 to 20), not calendar years.
- **Correlation is not causation:** For example, the negative link between three-point attempts and point difference likely reflects trailing teams shooting more threes.

## Possible Extensions

- Separate regular-season and playoff analysis.
- Table of career highs and top-10 scoring games.
- Interactive version with Plotly.
- Advanced metrics such as true shooting % and usage rate.

## Project Structure

```
.
├── kobebryant.csv        # dataset (downloaded from Kaggle)
├── kobebryant.py     # analysis and visualization script
└── README.md
```

## License

Code: add your preferred license (for example, MIT).
Data: subject to the license on the original Kaggle dataset.
