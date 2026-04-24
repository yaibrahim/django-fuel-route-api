import requests
import os
from dotenv import load_dotenv

load_dotenv()

ORS_API_KEY = os.getenv("ORS_API_KEY")

def get_coordinates(city):
    url = f"https://api.openrouteservice.org/geocode/search?api_key={ORS_API_KEY}&text={city}"
    res = requests.get(url).json()

    coords = res['features'][0]['geometry']['coordinates']
    return coords  # [lon, lat]