
## Opis projektu

Aplikacja analityczna w Streamlit.
Służy do analizy danych pogodowych za pomocą zmiennych dla konkretnych miast w Polsce.
Dane sa pozyskane z API Open-Meteo (bez klucza) i dzięki niemu można analizować temperaturę, opady, wiatr oraz
podstawowe wzorce sezonowości.

## Źródło danych

- Open-Meteo Weather API – link:  https://open-meteo.com
- Dane godzinowe: temperatura, opady, prędkość wiatru, zachmurzenie
- Zakres danych pogody: ostatnie 30 dni + bieżąca prognoza

## Funkcjonalności dashboard pogodowego 

- Wybór miasta: Warszawa, Kraków, Gdańsk, Wrocław, Poznań
- Filtr do wyboru zakresu dat
- Możliwośc wybrania zmiennych do analizowania/wyswietlania
- KPI: średnia temperatura, suma opadów, średnia prędkość wiatru
- Wykresy:
  - liniowy (temperatura w czasie)
  - słupkowy ( opady dzienne)
  - scatter (temp vs wiatr)
  - histogram(rozkład temperatur)
  - mapa miast
  - heatmapa (dzień tygodnia x godzina)

## Uruchomienie lokalne

1. Sklonuj repozytorium:
   ```bash
   git clone https://github.com/haisba/pogoda_big_data_praca_projektowa.git
   cd pogoda_big_data_praca_projektowa

2. zainstalowanie zaleznosci:
   ```bash
    pip install -r requirements.txt
   
3. uruchomienie:
   ```bash
   streamlit run app.py
albo jak nie bedzie widziało ścieżki do streamlit to wystarczy -> 
  ```bash
python -m streamlit run app.py



