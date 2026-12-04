import os
import requests
from dotenv import load_dotenv

load_dotenv()

NASA_URL = 'https://api.nasa.gov/planetary/apod'
api_key = os.getenv('NASA_API_KEY')

if not api_key:
    raise ValueError("NASA_API_KEY is missing. Please check your .env file.")


class APODEntry:
    def __init__(self, title, date, explanation, url):
        self.title = title
        self.date = date
        self.explanation = explanation
        self.url = url

    def display_summary(self):
        print("=" * 50)
        print(f"Title      : {self.title}")
        print(f"Date       : {self.date}")
        print(f"URL        : {self.url}")
        print(f"Explanation: {self.explanation}")
        print("=" * 50)


def fetch_apod():
    try:
        response = requests.get(
            NASA_URL,
            params={'api_key': api_key, 'date': '2026-05-05'},
            timeout=60,
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Network or API error: {e}")
        return None


data = fetch_apod()
if data:
    entry = APODEntry(data['title'], data['date'], data['explanation'], data['url'])
    entry.display_summary()


