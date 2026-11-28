
# Real Madrid La Liga Stats Scraper

A Python application that collects Real Madrid player statistics from the official LaLiga website, analyses the data using pandas, and generates a formatted text report.

## Features

- Fetches player statistics directly from the official LaLiga website.
- Extracts HTML tables using `pandas.read_html()`.
- Cleans the extracted data by removing unnecessary columns and empty rows.
- Calculates total goals, minutes played, yellow cards and red cards.
- Identifies the top scorer and the player with the most minutes played.
- Ranks goalscorers by the number of goals scored.
- Automatically generates a formatted text report.

## Technologies Used

- Python
- pandas
- requests
- lxml
- pathlib
- StringIO

## Requirements

- Python 3.10 or newer recommended
- An active internet connection
- pandas
- requests
- lxml

## Installation

Clone the repository:

```bash
git clone https://github.com/nzkbt6g2g8-a11y/Real_Madrid_Stats.git
cd Real_Madrid_Stats
```

Install the required dependencies:

```bash
python -m pip install pandas requests lxml
```

## How to Run

From the root directory of the project, execute:

```bash
python real_madrid_stats_analyser.py
```

The program will fetch the player statistics, process the data and automatically generate a report.

No manual input is required.

## Output

The program creates the following file in the current working directory:

`real_madrid_stats_report.txt`

The report contains:

- The complete player statistics table
- Total goals scored
- Total minutes played
- Total yellow and red cards
- The top goalscorer
- The player with the most minutes played
- A ranked list of players who have scored

The terminal also displays a preview of the extracted data, the location of the generated report and the top goalscorer.

## Data Source

All player statistics are retrieved from the official LaLiga website:

https://www.laliga.com/en-GB/clubs/real-madrid/stats

## Limitations

- The application requires an internet connection.
- The scraper depends on the structure of the LaLiga website.
- Changes to the website's tables or column names may require updates to the script.
- Statistics reflect the data available at the time of execution.

## Future Improvements

- Export statistics to CSV and JSON.
- Add graphical visualisations of player performance.
- Support additional LaLiga teams.
- Add automated tests and improved error handling.
- Support historical season comparisons.

## Project Purpose

This project was developed to practise Python programming, web scraping, data analysis, data cleaning and automated report generation.
