import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

# ---------- 1. Load & clean ----------
path = r"C:\Users\brian\Downloads\kobebryant.csv"
df = pd.read_csv(path, sep=None, engine="python", na_values=["Null", "null", ""])

df["date"] = pd.to_datetime(df["date"], format="%m/%d/%Y", errors="coerce")

def to_minutes(x):
    if pd.isna(x):
        return np.nan
    try:
        m, s = str(x).split(":")[:2]
        return int(m) + int(s) / 60
    except ValueError:
        return np.nan

df["minutes_played"] = df["minutes_played"].apply(to_minutes)

num_cols = [c for c in df.columns if c not in
            ["date", "team_played", "game_type", "venue", "opponent", "win_lose"]]
df[num_cols] = df[num_cols].apply(pd.to_numeric, errors="coerce")

df["win_lose"] = df["win_lose"].str.lower().str.strip()
df["game_type"] = df["game_type"].str.lower().str.strip()
df["venue"] = df["venue"].str.lower().str.strip()

played = df.dropna(subset=["minutes_played"]).copy()   # games he actually played
print(f"Total rows: {len(df)} | Games played: {len(played)}")
print(df.isna().sum()[lambda s: s > 0])

# ---------- 2. Season-level aggregates ----------
season = played.groupby("season").agg(
    games=("points", "count"),
    ppg=("points", "mean"),
    rpg=("total_rebounds", "mean"),
    apg=("assists", "mean"),
    spg=("steals", "mean"),
    bpg=("blocks", "mean"),
    tov=("turnovers", "mean"),
    mpg=("minutes_played", "mean"),
    age=("age", "max"),
    fg=("fieldgoal", "sum"), fga=("fieldgoal_attempts", "sum"),
    tp=("3pointers", "sum"), tpa=("3pointers_attempts", "sum"),
    ft=("freethrows", "sum"), fta=("freethrows_attempt", "sum"),
)
# Shooting % from totals (more accurate than averaging per-game percentages)
season["FG%"] = season.fg / season.fga
season["3P%"] = season.tp / season.tpa
season["FT%"] = season.ft / season.fta

# ---------- 3. Dashboard ----------
fig, axes = plt.subplots(4, 3, figsize=(22, 24))
fig.suptitle("Kobe Bryant – Career Game Log Overview", fontsize=24, fontweight="bold", y=0.995)
ax = axes.ravel()

# 1. Points per game by season
ax[0].plot(season.index, season.ppg, marker="o", color="#552583")
ax[0].set(title="Points per Game by Season", xlabel="Season", ylabel="PPG")

# 2. Every game's points with rolling average
p = played.sort_values("date")
ax[1].scatter(p["date"], p["points"], s=6, alpha=0.3, color="#FDB927")
ax[1].plot(p["date"], p["points"].rolling(82, min_periods=10).mean(),
           color="#552583", lw=2, label="82-game rolling avg")
ax[1].set(title="Points in Every Game", xlabel="Date", ylabel="Points")
ax[1].legend()

# 3. Points distribution
sns.histplot(played["points"].dropna(), bins=range(0, 85, 3), color="#552583", ax=ax[2])
ax[2].set(title="Distribution of Points per Game", xlabel="Points")

# 4. Shooting efficiency by season
season[["FG%", "3P%", "FT%"]].plot(ax=ax[3], marker="o")
ax[3].set(title="Shooting Percentages by Season", xlabel="Season", ylabel="Percentage")

# 5. Other stats per game
season[["rpg", "apg", "spg", "bpg", "tov"]].plot(ax=ax[4], marker="o")
ax[4].set(title="Rebounds, Assists, Steals, Blocks, Turnovers per Game",
          xlabel="Season", ylabel="Per game")

# 6. Minutes vs points
sns.scatterplot(data=played, x="minutes_played", y="points",
                hue="win_lose", alpha=0.5, s=18, ax=ax[5])
ax[5].set(title="Minutes Played vs Points", xlabel="Minutes", ylabel="Points")

# 7. Wins and losses by season
wl = played.groupby(["season", "win_lose"]).size().unstack(fill_value=0)
wl.plot(kind="bar", stacked=True, ax=ax[6], color={"w": "#2e8b57", "l": "#c0392b"})
ax[6].set(title="Wins / Losses by Season (games he played)", xlabel="Season", ylabel="Games")

# 8. Home vs away, regular season vs other game types
comp = played.groupby(["game_type", "venue"])["points"].mean().unstack()
comp.plot(kind="bar", ax=ax[7], color=["#552583", "#FDB927"])
ax[7].set(title="Avg Points: Game Type × Venue", xlabel="", ylabel="Avg points")
ax[7].tick_params(axis="x", rotation=0)

# 9. Top / bottom opponents by avg points (min 10 games)
opp = played.groupby("opponent")["points"].agg(["mean", "count"])
opp = opp[opp["count"] >= 10].sort_values("mean")
top = pd.concat([opp.head(8), opp.tail(8)])
ax[8].barh(top.index, top["mean"], color=["#c0392b"] * 8 + ["#2e8b57"] * 8)
ax[8].set(title="Avg Points vs Opponents (best 8 / worst 8, ≥10 games)", xlabel="Avg points")

# 10. Games played per season
ax[9].bar(season.index, season.games, color="#552583")
ax[9].set(title="Games Played per Season", xlabel="Season", ylabel="Games")

# 11. Points by age
age_ppg = played.groupby("age")["points"].mean()
ax[10].plot(age_ppg.index, age_ppg.values, marker="o", color="#FDB927")
ax[10].set(title="Average Points by Age", xlabel="Age", ylabel="PPG")

# 12. Correlation heatmap
corr_cols = ["minutes_played", "fieldgoal_attempts", "3pointers_attempts",
             "freethrows_attempt", "total_rebounds", "assists", "steals",
             "blocks", "turnovers", "personal_fouls", "point_difference", "points"]
sns.heatmap(played[corr_cols].corr(), annot=True, fmt=".2f", cmap="coolwarm",
            center=0, ax=ax[11], cbar=False, annot_kws={"size": 7})
ax[11].set_title("Correlation Heatmap")

plt.tight_layout()
plt.show()
