# Project: Classic Literature – Data Collection, EDA, and Streamlit Dashboard

**Course:** STAT 386 – Data Science Process

## Overview

An end-to-end data science project on classic literature. Data was collected via web scraping, cleaned and transformed, analyzed through exploratory data analysis (EDA), and presented in an interactive Streamlit dashboard.

## Project Pipeline

### 1. Data Collection (`data_scraping_wrangling.py`)
- Web scraped classic literature metadata (titles, authors, genres, publication years, rankings)
- Processed raw scraped data into structured DataFrames
- Exported to `master_list.csv` and `books.json`

### 2. Exploratory Data Analysis (`EDA.py`, `lit_EDA/`)
Visualizations produced:
- Genre distribution (bar charts)
- Author rankings and book counts
- Publication year trends by decade
- Bestseller rank analysis
- Geographic distribution of authors (world map)
- Boxplots and scatter plots for ranking vs. other features

### 3. Interactive Dashboard (`main.py`)
A Streamlit web application that allows users to interactively explore the dataset:
- Filter by genre, author, or year range
- View dynamic charts powered by Plotly and Seaborn
- Geographic map of author origins using GeoPandas

## Files

| File | Description |
|------|-------------|
| `data_scraping_wrangling.py` | Web scraping and data cleaning pipeline |
| `EDA.py` | Exploratory data analysis and static visualizations |
| `main.py` | Streamlit dashboard application |
| `master_list.csv` | Final cleaned dataset |
| `books.json` | JSON version of the book data |
| `df_rank_genre.csv` | Genre-rank summary data |
| `lit_EDA/` | Exported EDA visualization PNGs |
| `requirements.txt` | Python dependencies |

## Running the Dashboard

```bash
pip install -r requirements.txt
streamlit run main.py
```

## Skills Practiced

- Web scraping and automated data collection
- Data cleaning and transformation with Pandas
- Exploratory data analysis and statistical visualization
- Building interactive dashboards with Streamlit and Plotly
- Geographic data visualization with GeoPandas
