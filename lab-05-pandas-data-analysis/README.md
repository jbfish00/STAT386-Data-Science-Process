# Lab 5: Pandas Data Analysis – Flights and Web Tables

**Course:** STAT 386 – Data Science Process

## Overview

Two-part Pandas lab covering data exploration with a real-world flights dataset and table extraction from the web using `pd.read_html()`.

## Part 1: Flights Data Analysis

Exploratory analysis of a flight dataset using Pandas:
- Dataset dimensions and structure (`.info()`, `.shape`)
- Aggregations: means, groupby, value counts
- Filtering rows by conditions
- Computing derived columns (e.g., average carrier age)
- Exporting results to CSV (`avg_carrier_age.csv`)

## Part 2: Web Table Scraping with `pd.read_html()`

Practice extracting structured HTML tables from web pages directly into DataFrames without writing any HTML parsing code.

## Files

- `lab_05_code.py` – All analysis and scraping code
- `answers.txt` – Written answers to lab questions
- `avg_carrier_age.csv` – Output from Part 1 aggregation
- `README.md` – This file

## Skills Practiced

- Pandas data exploration and aggregation
- Filtering, grouping, and transforming DataFrames
- Loading web tables with `pd.read_html()`
