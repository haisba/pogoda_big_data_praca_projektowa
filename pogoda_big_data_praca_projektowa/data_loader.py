import pandas as pd
import requests
from datetime import datetime
import streamlit as st

@st.cache_data
def fetch_weather(lat, lon):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "temperature_2m,precipitation,wind_speed_10m,cloudcover",
        "timezone": "Europe/Warsaw",
        "past_days": 30
    }

    resp = requests.get(url, params=params)
    resp.raise_for_status()
    data = resp.json()

    #fragment z czyszczeniem danych

    #DataFrame z części JSON-a zawierającej dane godzinowe
    df = pd.DataFrame(data["hourly"])

    # Konwersja kolumny 'time' ze stringa na obiekt datetime
    # Dzięki temu możemy łatwo wyciągać datę, godzinę i inne komponenty czasu
    df["time"] = pd.to_datetime(df["time"])

    # Wyciągamy samą datę (bez godziny) – przydatne do filtrowania i agregacji dziennej
    df["date"] = df["time"].dt.date

    # Wyciągamy godzinę – potrzebne do wykresów godzinowych i heatmapy
    df["hour"] = df["time"].dt.hour

    # Wyciągamy nazwę dnia tygodnia – używane w heatmapie (dzień tygodnia × godzina)
    df["weekday"] = df["time"].dt.day_name()

    # Tworzymy kolumnę pochodną: czy padało w danej godzinie
    # To flaga logiczna (True/False), wykorzystywana w scatterze
    df["rainy_day"] = df["precipitation"] > 0

    return df
