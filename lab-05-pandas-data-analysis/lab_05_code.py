# # Lab 5

# ## Part 1: Flights
# %%
import pandas as pd
import numpy as np

# %%
base_url = 'https://github.com/esnt/Data/raw/main/Flights/'
flights = pd.read_csv(base_url + 'flights.csv')
planes = pd.read_csv(base_url + 'planes.csv')
weather = pd.read_csv(base_url + 'weather.csv')
airlines = pd.read_csv(base_url + 'airlines.csv')


# ## 1. Number of entries
# %%
print(len(flights))

# ## 2. Variable with most missing values
# %%
missing = flights.isnull().sum()
flights == missing 
missing
print(missing.idxmax())
print(missing)

# ## 3. Average airtime
# %%
print(flights['air_time'].mean())

# ## 4. Unique destinations
# %%
# Get the count of each destination and sort in descending order
destination_counts = flights['dest'].value_counts().reset_index()

# Print the five most common destinations
print(destination_counts.head())


# ## 5. Five most common destinations
# %%
destination_counts = flights['dest'].value_counts().reset_index()
print(destination_counts.head())


# ## 6. Max distance
# %%
max_dist = flights['distance'].max()
print(max_dist)

# ## 7. Number flight that flew max distance
# %%
(flights['distance'] == max_dist).sum()

# ## 8. Create cancelled variable
# %%
flights['cancelled'] = flights['air_time'].isnull()

cancelled_flights_by_month = flights.groupby('month')['cancelled'].mean()

max_cancelled_month = cancelled_flights_by_month.idxmax()
max_month_prop = cancelled_flights_by_month.max()

cancelled_flights_by_origin = flights.groupby('origin')['cancelled'].mean()

min_cancelled_origin = cancelled_flights_by_origin.idxmin()
min_origin_prop = cancelled_flights_by_origin.min()

print(max_cancelled_month)
print(max_month_prop)
print(min_cancelled_origin)
print(min_origin_prop)

# ## 9. Date with largest avg arrival delay
# %%
# Assuming you have columns 'year', 'month', and 'day'
flights['date'] = pd.to_datetime(flights[['year', 'month', 'day']], format='%Y-%m-%d')
date_with_largest_avg_delay = flights.groupby('date')['arr_delay'].mean().idxmax()
formatted_date = date_with_largest_avg_delay.strftime('%m/%d')

# b. What is the average from (a.) in minutes?
largest_avg_delay = flights.groupby('date')['arr_delay'].mean().max()

print(formatted_date)
print(largest_avg_delay)

# ## 10. Tail numbers
# %%
most_common_plane = flights['tailnum'].value_counts().idxmax()
times_plane_appeared = flights['tailnum'].value_counts().max()
average_distance_for_common_plane = flights[flights['tailnum'] == most_common_plane]['distance'].mean()

flights['route'] = flights['origin'] + '-' + flights['dest']

common_route = flights[flights['tailnum'] == most_common_plane]['route'].mode().iloc[0]

print(most_common_plane)
print(times_plane_appeared)
print(average_distance_for_common_plane)
print(common_route)

# ## 11. Missing mfg year
# %%
print(planes['year'].isnull().sum())

# ## 12. Oldest plane
# %%
old_plane = planes['year'].min()
print(planes[planes["year"] == old_plane]["tailnum"].values[0])
print(2013-old_plane)


# ## 13. Create DF with carrier code, carrier name, and avg plane age for the carrier
# %%
merged_data = flights.merge(planes[['tailnum', 'year']], on='tailnum', how='inner')

merged_data['plane_age'] = merged_data['year_x'] - merged_data['year_y']

carrier_age = merged_data[['tailnum', 'carrier', 'plane_age']].drop_duplicates(subset=['tailnum', 'carrier'])

avg_plane_age_by_carrier = carrier_age.groupby('carrier')['plane_age'].mean().reset_index()

avg_plane_age_by_carrier = avg_plane_age_by_carrier.merge(airlines, left_on='carrier', right_on='carrier', how='inner')

avg_plane_age_by_carrier = avg_plane_age_by_carrier[['plane_age', 'carrier', 'name']]

avg_plane_age_by_carrier = avg_plane_age_by_carrier.sort_values(by='plane_age')

avg_plane_age_by_carrier = avg_plane_age_by_carrier.reset_index(drop=True)

#avg_plane_age_by_carrier.to_csv('avg_carrier_age.csv', index=None)

print(avg_plane_age_by_carrier['name'].head(1))






# ## 14. Correlation between no. of seats and avg distance
# %%
merged_data = flights.merge(planes, on='tailnum', how='inner')

correlation = merged_data['seats'].corr(merged_data['distance'])

print(correlation)



# ## 15. Days with precip
# %%
precipitation_2013 = weather[(weather['year'] == 2013) & (weather['precip'] > 0)]

precipitation_days_count = len(precipitation_2013[['year', 'month', 'day']].drop_duplicates())

print(precipitation_days_count)




# ## 16. Correlation between precip and avg delay
# %%
precipitation_days = weather[weather['precip'] > 0]

merged_data = flights.merge(precipitation_days, on=['year', 'month', 'day'], how='inner')

average_delay = merged_data.groupby(['year', 'month', 'day'])['dep_delay'].mean().reset_index()

correlation = average_delay['dep_delay'].corr(merged_data['precip'])

print(correlation)




# ## Part 2:  US Cities

# ## 17. Table on webpage
# %%
wiki_url = 'https://en.wikipedia.org/wiki/List_of_United_States_cities_by_population'

tables = pd.read_html(wiki_url)

num_tables = len(tables)

print(num_tables)



# ## 18. Index of table
# %%
for idx, table in enumerate(tables):
    if 'Population' in table.columns and 'Area' in table.columns and 'Location' in table.columns:
        # Found the desired table
        desired_table_index = idx
        break

df = tables[4]

print(df)


# ## 19. Percent of population in cities
# %%
us_population_2020 = 331449281

total_city_population = df['2020 census'].sum()

percentage_decimal = total_city_population / us_population_2020

print(percentage_decimal)



# ## 20.  Percent of land area in cities
# %%
us_total_area = 3_800_000

df['2020 land area'] = df['2020 land area'].str.extract('(\d+\.\d+)').astype(float)

total_city_area = df['2020 land area'].sum()

percentage_decimal = total_city_area / us_total_area

print(percentage_decimal)


# %%

