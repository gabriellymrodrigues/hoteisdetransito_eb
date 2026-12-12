from geopy.geocoders import Nominatim
import pandas as pd
import time

def geocode_addresses(df):

    geolocator = Nominatim(
        user_agent="google-sheets-map"
    )

    lat = []
    lon = []

    for address in df["Endereco"]:

        try:

            location = geolocator.geocode(address)

            lat.append(location.latitude)
            lon.append(location.longitude)

        except:

            lat.append(None)
            lon.append(None)

        time.sleep(1)

    df["Latitude"] = lat
    df["Longitude"] = lon

    return df
