import requests
import pandas as pd

URL = "https://api.worldbank.org/v2/country/IND/indicator/SP.POP.TOTL?format=json&per_page=100"

def extract_data():
    print("Extracting data from World Bank API...")

    response = requests.get(URL)
    response.raise_for_status()

    data = response.json()

    records = data[1]

    df = pd.DataFrame(records)

    return df