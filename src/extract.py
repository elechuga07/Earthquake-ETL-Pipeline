import requests #allows us to communicate with websites and APIs

API_URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"

def extract_earthquake_data(start_date, end_date):

    params = {
        "format": "geojson",
        "starttime": start_date,
        "endtime": end_date,
        "minmagnitude": 2.5
    }

    response = requests.get(API_URL, params= params, timeout = 30)
    response.raise_for_status()

    data = response.json()
    earthquakes = data["features"]
    return earthquakes