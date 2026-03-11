# Lab 8: Data Wrangling and Cleaning

**Course:** STAT 386 – Data Science Process

## Overview

Four real-world data cleaning projects using Pandas and regular expressions. Each dataset presents different messiness challenges — from unstructured text fields to wide-format tables requiring reshaping.

## Datasets and Tasks

### 1. Employee Data (`employee_clean.csv`)
Clean a CSV with poorly formatted fields:
- Extract first/last name, area code, birth year, height (in inches), email domain, and age from raw strings using regex
- Extract city, state, and zip code from mailing addresses
- Output: 10-column cleaned DataFrame

### 2. Weather Data (`clean_weather.csv`)
Reshape and validate a wide-format daily weather dataset (2006–2023):
- Pivot/melt to produce one row per date with `tmax`, `tmin`, `prcp` columns
- Replace sentinel value 9999 with NaN
- Remove nonsensical dates (e.g., April 31)
- Aggregate duplicate dates by mean

### 3. Tuberculosis Cases (`TB2022_clean.csv`)
Tidy WHO tuberculosis data by country, year, sex, and age group:
- Reshape from wide to long format
- Sort by country → year → sex → age
- Fill missing values using both forward-fill and backward-fill methods

### 4. US Cities (`uscities.csv`)
Scrape and clean a Wikipedia table of US cities by population:
- Extract decimal latitude/longitude from mixed-format coordinate strings using regex
- Clean population, land area, and population density fields
- Remove footnote references (e.g., `[d]`)

## Files

- `lab8_code.py` – All cleaning code
- `lab08_answers.txt` – Answers to analytical questions
- `employee_clean.csv`, `clean_weather.csv`, `TB2022_clean.csv`, `uscities.csv` – Cleaned output files
- `README.md` – This file

## Skills Practiced

- Regular expressions for text extraction
- `pivot`, `melt`, `ffill`, `bfill` in Pandas
- Handling missing values and sentinel codes
- Scraping and cleaning web table data
