import requests
import pandas as pd

# Define the API URL
api_url = "https://opentdb.com/api.php?amount=50&difficulty=medium&type=multiple"

# Make a GET request to the API
response = requests.get(api_url)

# Check if the request was successful
if response.status_code == 200:
    data = response.json()
    
    # Extract the 'results' field from the JSON data
    results = data.get('results', [])
    
    if results:
        df = pd.DataFrame(results)
        
        # Save the DataFrame as a CSV file
        df.to_csv('my_api_data.csv', index=False)
        print("Dataset saved as my_api_data.csv")
    else:
        print("No results found in the API response.")
else:
    print("Failed to retrieve data from the API. Status code:", response.status_code)
