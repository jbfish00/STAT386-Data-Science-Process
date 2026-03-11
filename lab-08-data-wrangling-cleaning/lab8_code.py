import pandas as pd
import re
import numpy as np

url = 'https://github.com/esnt/Data/raw/main/MessyData/employeedata.csv'
df = pd.read_csv(url)

#extract first and last name
df[['first_name', 'last_name']] = df['name'].str.extract(r'^(.*?)\s(.*?)$')
df = df[['first_name', 'last_name'] + [col for col in df.columns if col not in ['first_name', 'last_name', 'name']]]

# Extract area code
df['phone_number'] = df['phone_number'].apply(lambda x: re.search(r'\d{3}', x).group() if pd.notna(x) else None)
df = df.rename(columns={'phone_number': 'area_code'})

#Birthyear
df['birthdate'] = df['birthdate'].str.extract(r'\/(\d{2})$')
df['birthdate'] = '19' + df['birthdate'] 
df = df.rename(columns={'birthdate': 'birthyear'})

#Height in Inches
def height_to_inches(height):
    feet, inches = map(int, re.findall(r'\d+', height))
    return (feet * 12) + inches

df['height'] = df['height'].apply(height_to_inches)
df = df.rename(columns={'height': 'ht_in'})

#Domain
df['email_address'] = df['email_address'].str.extract(r'@(.+)$')
df = df.rename(columns={'email_address': 'domain'})

#Age
df['startdate'] = pd.to_datetime(df['startdate'])
reference_year = df['startdate'].dt.year
df['age'] = reference_year - df['birthyear'].astype(int)


#City, State, Zip
def extract_city(address):
    match = re.search(r'(.*?),|[A-Z]{2}\s\d+|(.*?),', address)
    if match:
        return match.group(1) if match.group(1) else match.group(2)
    return None
df['city'] = df['mailing_address'].apply(extract_city)

df['state'] = df['mailing_address'].str.extract(r'([A-Z]{2})\s\d+')
df['zipcode'] = df['mailing_address'].str.extract(r'(\d+)$')

# Reorder the columns as specified
df = df[['first_name', 'last_name', 'area_code', 'birthyear', 'ht_in', 'domain', 'age', 'city', 'state', 'zipcode']]

df.to_csv("employee_clean.csv", index=None)

############
#Question 2#
############
url = 'https://github.com/esnt/Data/raw/main/MessyData/messy_weather.csv'
df = pd.read_csv(url)

df = df.rename(columns={
    "YEAR": "year",
    "MONTH": "month",
    "METRIC": "metric",
    "d1": "1",
    "d2": "2",
    "d3": "3",
    "d4": "4",
    "d5": "5",
    "d6": "6",
    "d7": "7",
    "d8": "8",
    "d9": "9",
    "d10": "10",
    "d11": "11",
    "d12": "12",
    "d13": "13",
    "d14": "14",
    "d15": "15",
    "d16": "16",
    "d17": "17",
    "d18": "18",
    "d19": "19",
    "d20": "20",
    "d21": "21",
    "d22": "22",
    "d23": "23",
    "d24": "24",
    "d25": "25",
    "d26": "26",
    "d27": "27",
    "d28": "28",
    "d29": "29",
    "d30": "30",
    "d31": "31"
})

# Melt the dataset to have a single "day" column
df = pd.melt(df, id_vars=["year", "month", "metric"], var_name="day", value_name="value")

# Convert day to integer and replace missing values with NaN
df['day'] = pd.to_numeric(df['day'], errors='coerce')

# Drop rows with missing values in the "value" column
df = df.dropna(subset=["value"])

# Pivot the "metric" column to have separate columns for TMAX, TMIN, and PRCP
df = df.pivot_table(index=["year", "month", "day"], columns="metric", values="value").reset_index()

# Rename columns to lowercase
df.columns = map(str.lower, df.columns)

# Calculate the mean for duplicate dates
df = df.groupby(["year", "month", "day"]).mean().reset_index()

# Save the cleaned data to "clean_weather.csv"
df.to_csv("clean_weather.csv", index=False)

# Answering the questions
# a. How many rows are there in the tidy dataset?
num_rows = df.shape[0]

# b. What is the overall mean of tmax (maximum daily temperature)?
overall_mean_tmax = df['tmax'].mean()

# c. What is the mean across years of tmin (minimum daily temperature) on August 1.
mean_tmin_august1 = df[(df['month'] == 8) & (df['day'] == 1)]['tmin'].mean()

# d. What date (month/day/year) has the largest prcp (daily precipitation)?
max_prcp_row = df[df['prcp'] == df['prcp'].max()]
largest_prcp_date = f"{max_prcp_row['month'].iloc[0]}/{max_prcp_row['day'].iloc[0]}/{max_prcp_row['year'].iloc[0]}"

# e. What is the value of the largest prcp?
largest_prcp_value = max_prcp_row['prcp'].iloc[0]

# f. Which month has the largest average difference between tmin and tmax?
df['tmin_tmax_diff'] = df['tmax'] - df['tmin']
largest_diff_month = df.groupby('month')['tmin_tmax_diff'].mean().idxmax()

# Print the answers
print("a. How many rows are there in the tidy dataset?", num_rows)
print("b. What is the overall mean of tmax (maximum daily temperature)?", overall_mean_tmax)
print("c. What is the mean across years of tmin (minimum daily temperature) on August 1.", mean_tmin_august1)
print("d. What date (month/day/year) has the largest prcp (daily precipitation)?", largest_prcp_date)
print("e. What is the value of the largest prcp?", largest_prcp_value)
print("f. Which month has the largest average difference between tmin and tmax?", largest_diff_month)

############
#Question 3#
############
url = 'https://github.com/esnt/Data/raw/main/MessyData/TB2022.csv'
df = pd.read_csv(url)

column_mapping = {
    'country': 'country',
    'year': 'year',
    'g_whoregion': 'region',
    'newrel_m014': 'cases_m_0-14',
    'newrel_m1519': 'cases_m_15-19',
    'newrel_m2024': 'cases_m_20-24',
    'newrel_m2534': 'cases_m_25-34',
    'newrel_m3544': 'cases_m_35-44',
    'newrel_m4554': 'cases_m_45-54',
    'newrel_m5564': 'cases_m_55-64',
    'newrel_m65': 'cases_m_65+',
    'newrel_f014': 'cases_f_0-14',
    'newrel_f1519': 'cases_f_15-19',
    'newrel_f2024': 'cases_f_20-24',
    'newrel_f2534': 'cases_f_25-34',
    'newrel_f3544': 'cases_f_35-44',
    'newrel_f4554': 'cases_f_45-54',
    'newrel_f5564': 'cases_f_55-64',
    'newrel_f65': 'cases_f_65+',
}

df.rename(columns=column_mapping, inplace=True)
# Define the mapping for age categories

age_mapping = {
    '0-14': '0-14',
    '15-19': '15-19',
    '20-24': '20-24',
    '25-34': '25-34',
    '35-44': '35-44',
    '45-54': '45-54',
    '55-64': '55-64',
    '65+': '65+'
}
# Melt the dataset to make it tidy

df = pd.melt(df, id_vars=['country', 'year', 'region'], var_name='sex_age', value_name='cases')
# Split 'sex_age' column into 'sex' and 'age' columns

df['sex'] = df['sex_age'].str.extract(r'(m|f)')
df['age'] = df['sex_age'].str.extract(r'_(\d+\+|\d+-\d+)')


# Drop the original 'sex_age' column

df.drop(columns='sex_age', inplace=True)
# Sort the data

df.sort_values(by=['country', 'year', 'sex', 'age'], inplace=True)
# Forward-fill missing values

df['cases_ffill'] = df.groupby(['country', 'sex', 'age'])['cases'].ffill()
# Backward-fill missing values

df['cases_bwfill'] = df.groupby(['country', 'sex', 'age'])['cases'].bfill()
# Save the cleaned dataset to a new CSV file

df.to_csv("TB2022_clean.csv", index=False)
# Answer the questions
# a. Mean number of cases for females aged 55-64 using forward-fill

mean_ffill_female_5564 = df[(df['sex'] == 'f') & (df['age'] == '55-64')]['cases_ffill'].mean()
# b. Mean number of cases for females aged 55-64 using backward-fill

mean_bwfill_female_5564 = df[(df['sex'] == 'f') & (df['age'] == '55-64')]['cases_bwfill'].mean()
# c. Sex/age combination with the largest difference between ffill and bfill

diff_max = (df['cases_ffill'] - df['cases_bwfill']).idxmax()
sex_age_max_diff = df.loc[diff_max, ['sex', 'age']]
# d. Sex/age combination with the smallest difference between ffill and bfill

diff_min = (df['cases_ffill'] - df['cases_bwfill']).idxmin()
sex_age_min_diff = df.loc[diff_min, ['sex', 'age']]

print(f"a. Mean number of cases for females aged 55-64 (ffill): {mean_ffill_female_5564}\n")
print(f"b. Mean number of cases for females aged 55-64 (bfill): {mean_bwfill_female_5564}\n")
print(f"c. Sex/age combination with the largest difference: {sex_age_max_diff['sex']}/{sex_age_max_diff['age']}\n")
print(f"d. Sex/age combination with the smallest difference: {sex_age_min_diff['sex']}/{sex_age_min_diff['age']}\n")

df.to_csv("TB2022_clean.csv", index=False)

############
#Question 4#
############

url = 'https://en.wikipedia.org/wiki/List_of_United_States_cities_by_population'
tables = pd.read_html(url)
df = tables[4]

def clean_and_convert_coordinates(coord_str):
    # Define a regular expression pattern to match degrees, minutes, and seconds
    dms_pattern = r'(\d+)°(\d+)′(\d+)″([NSWE]) (\d+)°(\d+)′(\d+)″([NSWE])'
    
    # Search for the pattern in the coordinate string
    dms_match = re.search(dms_pattern, coord_str)
    
    if dms_match:
        lat_deg, lat_min, lat_sec, lat_dir, lon_deg, lon_min, lon_sec, lon_dir = map(int, dms_match.groups())
        
        # Convert degrees, minutes, and seconds to decimal degrees
        latitude = lat_deg + lat_min/60 + lat_sec/3600
        longitude = lon_deg + lon_min/60 + lon_sec/3600
        
        # Set the appropriate sign for latitude and longitude
        if lat_dir == 'S':
            latitude *= -1
        if lon_dir == 'W':
            longitude *= -1
    else:
        # If the format is already in decimal degrees, split and convert
        decimal_coords = coord_str.split(' / ')[1].split()
        
        # Remove non-breaking space (U+FEFF) and other whitespace characters
        latitude = float(decimal_coords[0].replace('°N', '').replace('°W', '').replace('\ufeff', '').strip())
        longitude = float(decimal_coords[1].replace('°N', '').replace('°W', '').replace('\ufeff', '').strip())
    
    return latitude, longitude

df['Location'] = df['Location'].apply(clean_and_convert_coordinates)


def extract_land_area(land_area_str):
    return ''.join(filter(str.isdigit, str(land_area_str)))

df['2020 land area'] = df['2020 land area'].apply(extract_land_area)


def clean_pop_density(density_str):
    return ''.join(filter(str.isdigit, str(density_str)))

df['2020 population density'] = df['2020 population density'].apply(clean_pop_density)


# Create the cleaned dataset
cleaned_df = pd.DataFrame({
    'city': df['City'],
    'state': df['State[c]'],
    'population': df['2020 census'],
    'land_area': df['2020 land area'].astype(float) * 27878400,  # Convert square miles to square feet
    'pop_density': df['2020 population density'].astype(float) * 27878400,  # Population per square foot
    'longitude': [coords[1] for coords in df['Location']],
    'latitude': [coords[0] for coords in df['Location']]
})

# Remove footnote references from 'city' and 'state' columns
cleaned_df['city'] = cleaned_df['city'].str.replace(r'\[.*\]', '', regex=True)
cleaned_df['state'] = cleaned_df['state'].str.replace(r'\[.*\]', '', regex=True)

# Save the cleaned data to a CSV file
cleaned_df.to_csv('uscities.csv', index=False)


