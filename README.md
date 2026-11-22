# Real Madrid La Liga Stats Scraper

A simple Python script that scrapes Real Madrid player statistics from the official [LaLiga website](https://www.laliga.com/en-GB/clubs/real-madrid/stats) using **pandas** and generates a clean text report.

## Features

- Fetches the live player statistics table directly from the official LaLiga website
- Uses `pandas.read_html` for easy table extraction
- Performs basic analysis (total goals, top scorer, most minutes, etc.)
- Saves a readable report to a `.txt` file

## Requirements

- Python 3.8+
- pandas
- requests
- lxml (or html5lib)

Install the dependencies:

```bash
pip install pandas requests lxml
