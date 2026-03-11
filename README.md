# STAT 386 – Data Science Process

**BYU | Jacob Fisher**

This repository contains labs and a course project from STAT 386, an introduction to the data science process at Brigham Young University. The course covers the full data pipeline: collecting raw data from APIs and the web, cleaning and transforming it with Pandas, and communicating findings through visualization and interactive dashboards.

## Labs

| Folder | Topic |
|--------|-------|
| [lab-03-python-fundamentals](lab-03-python-fundamentals/) | Core Python: functions, strings, lists, dictionaries |
| [lab-04-digital-library-oop](lab-04-digital-library-oop/) | Object-oriented programming with Pandas integration |
| [lab-05-pandas-data-analysis](lab-05-pandas-data-analysis/) | Pandas data exploration and `pd.read_html()` |
| [lab-06-api-and-webscraping](lab-06-api-and-webscraping/) | REST APIs and Beautiful Soup web scraping |
| [lab-07-selenium-webscraping](lab-07-selenium-webscraping/) | Dynamic web scraping with Selenium |
| [lab-08-data-wrangling-cleaning](lab-08-data-wrangling-cleaning/) | Regex, reshaping, and cleaning four messy datasets |
| [lab-09-data-visualization](lab-09-data-visualization/) | Seaborn, Matplotlib, and Plotly visualizations |

## Project

| Folder | Topic |
|--------|-------|
| [project-classic-literature-eda](project-classic-literature-eda/) | Web scraping → EDA → interactive Streamlit dashboard on classic literature |

## Skills Covered

- **Python:** functions, OOP, regex, list comprehensions
- **Data Collection:** REST APIs, Beautiful Soup, Selenium, `pd.read_html()`
- **Data Wrangling:** Pandas (merge, melt, pivot, groupby, ffill/bfill), missing value handling
- **Visualization:** Seaborn, Matplotlib, Plotly, GeoPandas
- **Dashboards:** Streamlit

## Setup

Most labs use the following environment:

```bash
conda create --name stat386 python==3.10.12
conda activate stat386
conda install pandas seaborn matplotlib scikit-learn requests beautifulsoup4 selenium jupyter
pip install streamlit plotly
```
