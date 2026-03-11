# Lab 6: APIs and Web Scraping

**Course:** STAT 386 – Data Science Process

## Overview

Practice collecting data programmatically through REST APIs and static web scraping with Beautiful Soup. Covers authentication, response parsing, and saving extracted data to CSV.

## Topics Covered

### REST API Integration
- Authenticating with an API key (exchange rate API)
- Sending GET requests and parsing JSON responses
- Converting API data into Pandas DataFrames
- Saving results as CSV (`currency_exchange.csv`, `my_api_data.csv`)

### Web Scraping with Beautiful Soup
- Sending HTTP requests and parsing HTML
- Extracting structured data from web pages
- Scraping and filtering movie data (`action_movies.csv`)

## Files

- `lab6_code.py` – Main lab code (API calls and scraping)
- `More_practice.py` – Additional scraping exercises
- `answers.txt` – Written answers to lab questions
- `currency_exchange.csv` – Exchange rate data from API
- `my_api_data.csv` – Additional API data
- `action_movies.csv` – Scraped movie data
- `README.md` – This file

> **Note:** API keys are excluded from this repository. Set your own key in an environment variable or local config file before running.

## Skills Practiced

- REST API authentication and data retrieval
- HTML parsing with Beautiful Soup
- Data collection pipelines ending in structured CSVs
