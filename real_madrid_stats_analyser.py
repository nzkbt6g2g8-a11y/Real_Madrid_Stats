# real_madrid_pandas_scraper.py
# Scrapes the Real Madrid player statistics table from LaLiga.com using pandas

import pandas as pd
from io import StringIO
import requests
from pathlib import Path


# Fetch the page and extract tables with pandas

url = "https://www.laliga.com/en-GB/clubs/real-madrid/stats"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36"
}

print("Fetching data from LaLiga website...")
response = requests.get(url, headers=headers, timeout=15)
response.raise_for_status()

# pandas.read_html finds all <table> elements
tables = pd.read_html(StringIO(response.text))

# The player statistics table we want is the second one (index 1)
# Columns: DORSAL, POSITION, NAME, MIN, PLD, TIT, SUP, SUST, YC, RC, 2Y, GOALS, PEN, OG, GC
df = tables[1].copy()

# Clean the dataframe
df = df.drop(columns=["Unnamed: 0"], errors="ignore")  # remove empty first column
df = df.dropna(how="all")                              # drop completely empty rows

print(f"Successfully loaded table with shape: {df.shape}")
print(df.head())


# Simple analysis

total_goals = df["GOALS"].sum()
total_minutes = df["MIN"].sum()
total_yellow = df["YC"].sum()
total_red = df["RC"].sum()

top_scorer = df.loc[df["GOALS"].idxmax()]
most_minutes = df.loc[df["MIN"].idxmax()]
scorers = df[df["GOALS"] > 0].sort_values("GOALS", ascending=False)


# Write results to a text file

output_file = Path("real_madrid_stats_report.txt")

with open(output_file, "w", encoding="utf-8") as f:
    f.write("=" * 75 + "\n")
    f.write("REAL MADRID - LA LIGA PLAYER STATISTICS\n")
    f.write(f"Source: {url}\n")
    f.write("Scraped live with pandas\n")
    f.write("=" * 75 + "\n\n")

    # Full table
    f.write("FULL TABLE\n")
    f.write("-" * 75 + "\n")
    f.write(df.to_string(index=False))
    f.write("\n\n")

    # Analysis
    f.write("SIMPLE ANALYSIS\n")
    f.write("-" * 75 + "\n")
    f.write(f"Total goals scored          : {total_goals}\n")
    f.write(f"Total minutes played        : {total_minutes}\n")
    f.write(f"Total yellow cards          : {total_yellow}\n")
    f.write(f"Total red cards             : {total_red}\n\n")

    f.write(f"Top scorer                  : {top_scorer['NAME']} "
            f"({int(top_scorer['GOALS'])} goals)\n")
    f.write(f"Most minutes                : {most_minutes['NAME']} "
            f"({int(most_minutes['MIN'])} min)\n\n")

    f.write("Players who have scored:\n")
    for _, row in scorers.iterrows():
        f.write(f"  - {row['NAME']:<14} : {int(row['GOALS'])} goals\n")

    f.write("\n" + "=" * 75 + "\n")
    f.write("End of report\n")

print(f"\nReport successfully written to: {output_file.resolve()}")
print(f"Top scorer: {top_scorer['NAME']} with {int(top_scorer['GOALS'])} goals")