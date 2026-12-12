import folium
from folium.plugins import MarkerCluster

def generate_map(df):

    mapa = folium.Map(
        location=[-22.90, -43.20],
        zoom_start=10
    )

    cluster = MarkerCluster().add_to(mapa)

    for _, row in df.iterrows():

        if row["Latitude"] is None:
            continue

        popup = f"""
        <b>{row['Nome']}</b><br>
        {row['Endereco']}<br>
        {row['Telefone']}
        """

        folium.Marker(
            location=[
                row["Latitude"],
                row["Longitude"]
            ],
            popup=popup
        ).add_to(cluster)

    return mapa
