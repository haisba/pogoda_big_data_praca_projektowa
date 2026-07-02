import streamlit as st
from data_loader import fetch_weather
from layout import sidebar_filters, kpi_section, CITIES
import plots

st.set_page_config(page_title="Meteo Polska", layout="wide")

# --- sidebar ---
city, date_range, variables = sidebar_filters()

lat, lon = CITIES[city]
df = fetch_weather(lat, lon)

df = df[(df["date"] >= date_range[0]) & (df["date"] <= date_range[1])]

# --- naglowek ---
st.title(f"Meteo Polska – Dashboard pogodowy ({city})")

# --- KPI ---
kpi_section(df)

# ---wykres liniowy ---
if variables:
    st.subheader("Wykres liniowy")
    st.plotly_chart(plots.line_plot(df, variables[0]), use_container_width=True)
    st.caption(
        "Wykres przedstawia jak analizowana zmienna zmieniała się w czasie. "
        "Widoczne są krótkotrwałe wahania godzinowe jak i większe trendy dobowe. "
        "Legenda: Stabilna linia = spokojne warunki, gwałtowne skoki = mogą wskazywać na przejście frontu."
    )

# --- dwa wykresy w kol ---
col1, col2 = st.columns(2)

# wykres slupkowy – opady dzienne
with col1:
    if "precipitation" in variables:
        st.subheader("Suma opadów dziennych")
        st.plotly_chart(plots.bar_precipitation(df), use_container_width=True)
        st.caption(
            "Słupki pokazują łączną ilość opadów w poszczególnych dniach. "
            "Legenda: Wyższe wartości =  dni deszczowe lub burzowe,  brak słupka = dzień suchy. "
            "Wzorzec opadów pozwala ocenić czy analizowany okres był mokry/suchy."
        )

# SCATTER zależność dwóch zmiennych
with col2:
    if len(variables) >= 2:
        st.subheader("Zależność między zmiennymi")
        st.plotly_chart(plots.scatter_plot(df, variables[0], variables[1]), use_container_width=True)
        st.caption(
            "Wykres punktowy pokazuje relację między wybranymi zmiennymi. "
            "Legenda: Kolor = wyroznia dni deszczowe (czy opady częściej występują przy określonych wartościach) "
            "temperatury lub wiatru. Jeśli punkty układają się w trend, oznacza to zależność między zmiennymi."
        )

# --- zakldadki do wyboru ---
tab_hist, tab_map, tab_heat = st.tabs(["Histogram", "Mapa", "Heatmapa"])

# histogram
with tab_hist:
    if variables:
        st.subheader("Histogram")
        st.plotly_chart(plots.histogram(df, variables[0]), use_container_width=True)
        st.caption(
            "Histogram przedstawia jak często występują różne wartości wybranej zmiennej. "
            "Legenda: Szczyt rozkładu = najczęściej spotykane warunki pogodowe. "
            "Szeroki rozkład = duża zmienność,  wąski = stabilna pogoda."
        )

#mapa
with tab_map:
    st.subheader("Mapa miast")
    cities_df = [{"city": name, "lat": c[0], "lon": c[1]} for name, c in CITIES.items()]
    st.plotly_chart(plots.map_plot(cities_df), use_container_width=True)
    st.caption(
        "Mapa prezentuje położenie analizowanych miast. "
        "Dzięki temu można porównać dane pogodowe w kontekście geograficznym  "
        "np. różnice między północą a południem Polski."
    )

# heatmapa
with tab_heat:
    st.subheader("Heatmapa temperatur")
    st.plotly_chart(plots.heatmap(df), use_container_width=True)
    st.caption(
        "Heatmapa pokazuje średnią temperaturę w zależności od dnia tygodnia i godziny. "
        "Legenda: Ciemniejsze pola =  niższe temperatury, jaśniejsze = wyższe. "
        "Wzór ujawnia typowe cykle dobowe oraz różnice między dniami tygodnia."
    )

#"stopka"

st.caption("Dashboard pogodowy. Analiza temperatury, opadów i wiatru dla wybranych miast. WK")
