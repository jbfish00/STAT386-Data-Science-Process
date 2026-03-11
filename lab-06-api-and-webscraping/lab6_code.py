import pandas as pd
import numpy as np
import requests
import re
import urllib.parse
import matplotlib.pyplot as plt
import seaborn as sns
from bs4 import BeautifulSoup
from scipy.stats import pearsonr

with open('exchange_rates_apikey.txt', 'r') as file:
    apikey = file.read()

headers= {
  "apikey": apikey
}

exchange_url = "https://api.apilayer.com/exchangerates_data"
endpoint = '/symbols'
url = exchange_url + endpoint

#Step 1
codes = ['MXN', 'BRL', 'HUF', 'KRW', 'ZAR', 'NZD', 'AED', 'USD']

currency_names = {}

for code in codes:
    params = {
        'symbols': code,
    }
    response = requests.get(url, params=params, headers=headers)
    
    if response.status_code == 200:
        data = response.json()
        currency_name = data['symbols'][code]
        currency_names[code] = currency_name
    else:
        print(f"Failed to fetch currency name for {code}. Status Code: {response.status_code}")

# Print the currency names
for code, name in currency_names.items():
    print(f"{code}: {name}")



start_date = "2023-08-01"
end_date = "2023-10-08"
base_currency = "EUR"  # Rates compared to EUR

exchange_rates_data = requests.get(
    f"https://api.apilayer.com/exchangerates_data/timeseries?start_date={start_date}&end_date={end_date}&base={base_currency}",
    headers= {
  "apikey": apikey
}
).json()


df = pd.DataFrame(exchange_rates_data['rates']).T

# Step 4: Calculate Correlations
correlations = df.corrwith(df['USD'])
highest_positive_corr_currency = correlations.idxmax()
highest_positive_corr = correlations.max()
highest_negative_corr_currency = correlations.idxmin()
highest_negative_corr = correlations.min()

df.to_csv("currency_exchange.csv")


#Part 2
url2 = "https://editorial.rottentomatoes.com/guide/140-essential-action-movies-to-watch-now/"
response = requests.get(url2)
html = response.text

soup = BeautifulSoup(html, "html.parser")

a_tags = soup.find_all('a', href=lambda href: href and href.startswith('https://www.rottentomatoes.com/m/'))
more_titles = [item.text.strip() for item in a_tags]
titles = [name for name in more_titles if name and name != "[More]"]
year_spans = soup.find_all('span', class_='subtle start-year')
years = [item.text.strip('()') for item in year_spans]
score_spans = soup.find_all('span', class_='tMeterScore')
scores = [item.text.strip() for item in score_spans]
rank = list(range(1, 141))
cat_spans = soup.find_all('span', title='subtle start-year')



movies = soup.select(".row.countdown-item")
# Create a list to store the results

movie_data = []

for rank, movie in enumerate(reversed(movies), start=1):
    title = movie.find("h2").find("a").get_text(strip=True)
    year = int(movie.find("span", class_="start-year").get_text(strip=True).strip('()'))
    score = int(re.search(r'\d+', movie.find("span", class_="tMeterScore").text).group())
    freshness_icon = movie.find("span", class_="icon")
    freshness_rating = freshness_icon["title"] if freshness_icon else "Not Rated"
    movie_data.append({
        "Title": title,
        "Year": year,
        "Score": score,
        "Rank": rank,
        "Category": freshness_rating
    })


df = pd.DataFrame(movie_data)




mean_year = df['Year'].mean()
mean_score = df['Score'].mean()
correlation_score_rank, _ = pearsonr(df['Score'], 141 - df['Rank'])  # Calculate the correlation with reversed rank
mean_rank_certified_fresh = df[df['Category'] == 'Certified Fresh']['Rank'].mean()
mean_rank_fresh = df[df['Category'] == 'Fresh']['Rank'].mean()
mean_rank_rotten = df[df['Category'] == 'Rotten']['Rank'].mean()

df.to_csv("action_movies.csv", index=None)