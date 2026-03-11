# Lab 7: Dynamic Web Scraping with Selenium

**Course:** STAT 386 – Data Science Process

## Overview

Scrape JavaScript-rendered content from Audible.com using Selenium and WebDriver Manager. The goal is to collect 100 bestselling audiobooks and store them in a structured CSV.

## What Was Scraped

The top 100 bestselling audiobooks from Audible, with the following fields:

| Column | Description |
|--------|-------------|
| `title` | Audiobook title |
| `author` | Author name |
| `runtime` | Length of the audiobook |
| `release_date` | Release date |
| `list_number` | Rank on the bestseller list |

## Files

- `lab_7_code.py` – Selenium scraping script
- `audiobooks.csv` – Scraped dataset (100 rows × 5 columns)
- `README.md` – This file

## Skills Practiced

- Browser automation with Selenium 4
- Navigating and waiting for dynamically loaded content
- Extracting structured data from JavaScript-rendered pages
- Exporting results to CSV with Pandas
