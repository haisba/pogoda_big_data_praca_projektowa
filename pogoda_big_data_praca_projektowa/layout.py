import streamlit as st
from datetime import datetime, timedelta

#parametry miast
CITIES = {
    "Warszawa": (52.2297, 21.0122),
    "Kraków": (50.0647, 19.9450),
    "Gdańsk": (54.3520, 18.6466),
    "Wrocław": (51.1079, 17.0385),
    "Poznań": (52.4064, 16.9252),
}
#filtry np daty, i na podstawie zmiennych
def sidebar_filters():
    st.sidebar.title("Filtry")

    city = st.sidebar.selectbox("Miasto", list(CITIES.keys()))

    start_default = datetime.today().date() - timedelta(days=7)
    end_default = datetime.today().date()

    date_range = st.sidebar.date_input("Zakres dat", (start_default, end_default))

    variables = st.sidebar.multiselect(
        "Zmienne do analizy",
        ["temperature_2m", "precipitation", "wind_speed_10m"],
        default=["temperature_2m"]
    )

    return city, date_range, variables

def kpi_section(df):
    k1, k2, k3 = st.columns(3)
    k1.metric("Średnia temp [°C]", f"{df['temperature_2m'].mean():.1f}")
    k2.metric("Suma opadów [mm]", f"{df['precipitation'].sum():.1f}")
    k3.metric("Średnia prędkość wiatru [m/s]", f"{df['wind_speed_10m'].mean():.1f}")
