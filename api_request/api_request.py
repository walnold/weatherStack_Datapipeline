import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")

api_url=f"http://api.weatherstack.com/current?access_key={API_KEY}&query=New York "

def fetch_data():
    try:
        response = requests.get(api_url)
        response.raise_for_status()
        print("API response received successfully.")
        return response.json()

    except requests.exceptions.RequestException as e:
        print(f"An Error ocured: {e}")
        raise



fetch_data()