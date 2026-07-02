import plotly.express as px

def line_plot(df, variable):
    return px.line(
        df,
        x="time",
        y=variable,
        title=f"{variable} w czasie"
    )

def bar_precipitation(df):
    daily = df.groupby("date")["precipitation"].sum().reset_index()
    return px.bar(
        daily,
        x="date",
        y="precipitation",
        title="Suma opadów dziennych"
    )

def scatter_plot(df, var1, var2):
    return px.scatter(
        df,
        x=var1,
        y=var2,
        color="rainy_day",
        title=f"{var1} vs {var2}"
    )

def histogram(df, variable):
    return px.histogram(
        df,
        x=variable,
        nbins=30,
        title=f"Histogram – {variable}"
    )

def map_plot(cities_df):
    fig = px.scatter_mapbox(
        cities_df,
        lat="lat",
        lon="lon",
        hover_name="city",
        zoom=5,
        title="Wybrane miasta w Polsce"
    )
    fig.update_layout(mapbox_style="open-street-map")
    return fig

def heatmap(df):
    heat_df = df.groupby(["weekday", "hour"])["temperature_2m"].mean().reset_index()
    return px.density_heatmap(
        heat_df,
        x="hour",
        y="weekday",
        z="temperature_2m",
        title="Średnia temperatura – dzień tygodnia vs godzina"
    )
