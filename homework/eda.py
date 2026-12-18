import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATASET = "f1_champions.csv"
FIGURES = "figures"
NUMERIC = ["age", "poles", "wins", "podiums", "fastest_laps", "points", "pct_points",
           "total_rounds", "win_share", "margin", "pct_margin"]

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 30)
os.makedirs(FIGURES, exist_ok=True)
sns.set_theme(style="whitegrid")


def title(text):
    print()
    print("=" * 70)
    print(text)
    print("=" * 70)


def save(name):
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES, name), dpi=120)
    plt.close()


df = pd.read_csv(DATASET)
df["constructor_title"] = df["constructor_title"].astype("boolean")
for col in ("nationality", "tyres"):
    df[col] = df[col].astype("category")
teams = df.assign(team=df["chassis"].str.split(", ")).explode("team")

title("1. Первичный осмотр")
print("Размер:", df.shape)
print(df[["season", "driver", "nationality", "chassis", "wins", "points", "decade"]].head().to_string(index=False))
print()
print(df.dtypes.to_string())

title("2. Качество данных")
print("Пропуски по столбцам:")
print(df.isna().sum()[df.isna().sum() > 0].to_string())
print("Доля пропусков constructor_title:", round(df["constructor_title"].isna().mean(), 3))
print("Сезоны с пропуском:", df.loc[df["constructor_title"].isna(), "season"].tolist())
print("Полных дубликатов строк:", df.duplicated().sum())
print("Повторов сезона:", df["season"].duplicated().sum())
print("Повторов пилота:", df["driver"].duplicated().sum())
print("Постоянных столбцов:", [c for c in df.columns if df[c].nunique() == 1])
print("Раунд + осталось = всего:", (df["clinched_round"] + df["rounds_remaining"] == df["total_rounds"]).all())
print("Побед не больше раундов:", (df["wins"] <= df["total_rounds"]).all())
print("Процент очков от 0 до 100:", df["pct_points"].between(0, 100).all())

title("3. Описательная статистика")
print(df[NUMERIC].describe().round(2).to_string())
print()
print(df[["driver", "nationality", "chassis", "engine", "tyres"]].describe().to_string())
print()
print("Асимметрия:")
print(df[NUMERIC].skew().round(2).to_string())

title("4. Титулы по странам и командам")
print(df["nationality"].value_counts().to_string())
print()
print(teams["team"].value_counts().head(10).to_string())
print()
print(df["driver"].value_counts().head(8).to_string())

plt.figure(figsize=(8, 5))
order = df["nationality"].value_counts().index
sns.countplot(data=df, y="nationality", order=order, color="steelblue")
plt.title("Число титулов по странам пилотов")
plt.xlabel("Титулов")
plt.ylabel("Страна")
save("fig1_nationality.png")

plt.figure(figsize=(8, 5))
top = teams["team"].value_counts().head(12)
sns.barplot(x=top.values, y=top.index, color="indianred")
plt.title("Число титулов по командам (шасси)")
plt.xlabel("Титулов")
plt.ylabel("Команда")
save("fig2_constructors.png")

title("5. Распределения и выбросы")
cols = ["age", "wins", "win_share", "pct_points", "pct_margin", "total_rounds"]
fig, axes = plt.subplots(2, 3, figsize=(13, 7))
for ax, col in zip(axes.flat, cols):
    sns.histplot(df[col], bins=12, ax=ax, color="steelblue")
    ax.set_title(col)
save("fig3_hist.png")

fig, axes = plt.subplots(1, 6, figsize=(14, 4))
for ax, col in zip(axes, cols):
    sns.boxplot(y=df[col], ax=ax, color="lightgray")
    ax.set_title(col)
    ax.set_ylabel("")
save("fig4_box.png")

for col in NUMERIC:
    q1, q3 = df[col].quantile(0.25), df[col].quantile(0.75)
    iqr = q3 - q1
    low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    out = df[(df[col] < low) | (df[col] > high)]
    z = (df[col] - df[col].mean()) / df[col].std()
    print(f"{col}: границы IQR [{low:.2f}; {high:.2f}], выбросов {len(out)} {out['season'].tolist()}, |z| > 3: {int((z.abs() > 3).sum())}")

fig, axes = plt.subplots(3, 1, figsize=(11, 8), sharex=True)
for ax, col, label in zip(axes, ["total_rounds", "wins", "win_share"], ["Этапов в сезоне", "Побед чемпиона", "Доля побед"]):
    ax.plot(df["season"], df[col], marker="o", markersize=3)
    ax.set_ylabel(label)
axes[0].set_title("Число этапов, побед и доля побед чемпиона по сезонам")
axes[2].set_xlabel("Сезон")
save("fig5_seasons.png")

title("6. Показатели по десятилетиям")
by_decade = df.groupby("decade").agg(
    titles=("season", "count"),
    rounds=("total_rounds", "mean"),
    wins=("wins", "mean"),
    win_share=("win_share", "mean"),
    age=("age", "mean"),
    pct_points=("pct_points", "mean"),
    pct_margin=("pct_margin", "median"),
).round(2)
print(by_decade.to_string())
print()
print(pd.crosstab(df["nationality"], df["decade"]).to_string())

fig, axes = plt.subplots(1, 2, figsize=(13, 4.5))
sns.boxplot(data=df, x="decade", y="win_share", ax=axes[0], color="lightsteelblue")
axes[0].set_title("Доля побед чемпиона по десятилетиям")
sns.boxplot(data=df, x="decade", y="age", ax=axes[1], color="wheat")
axes[1].set_title("Возраст чемпиона по десятилетиям")
save("fig6_decades.png")

title("7. Связи между числовыми признаками")
pearson = df[NUMERIC].corr().round(2)
spearman = df[NUMERIC].corr(method="spearman").round(2)
print("Пирсон, связь wins с остальными:")
print(pearson["wins"].drop("wins").sort_values(ascending=False).to_string())
print()
print("Спирмен, связь wins с остальными:")
print(spearman["wins"].drop("wins").sort_values(ascending=False).to_string())

plt.figure(figsize=(10, 8))
sns.heatmap(spearman, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1)
plt.title("Корреляция Спирмена")
save("fig7_corr.png")

fig, axes = plt.subplots(1, 3, figsize=(14, 4.5))
for ax, col in zip(axes, ["poles", "podiums", "pct_points"]):
    sns.scatterplot(data=df, x=col, y="wins", ax=ax)
    ax.set_title(f"wins и {col}")
save("fig8_scatter.png")

title("8. Гипотезы")
r1 = df["season"].rank().corr(df["age"].rank())
first = df.loc[df["season"] < 1988, "age"]
second = df.loc[df["season"] >= 1988, "age"]
print(f"H1 (чемпионы молодеют): Спирмен season–age = {r1:.2f}")
print(f"H1: медиана возраста 1950–1987 = {first.median()}, 1988–2026 = {second.median()}")
r2 = df["win_share"].rank().corr(df["pct_margin"].rank())
r2p = df["win_share"].corr(df["pct_margin"])
print(f"H2 (больше доля побед — больше отрыв): Спирмен = {r2:.2f}, Пирсон = {r2p:.2f}")

fig, axes = plt.subplots(1, 2, figsize=(13, 4.5))
sns.regplot(data=df, x="season", y="age", ax=axes[0], color="darkorange")
axes[0].set_title("H1: возраст чемпиона по сезонам")
sns.regplot(data=df, x="win_share", y="pct_margin", ax=axes[1], color="seagreen")
axes[1].set_title("H2: доля побед и отрыв от второго места, %")
save("fig9_hypotheses.png")

print()
print("Графики сохранены в папку", FIGURES)
