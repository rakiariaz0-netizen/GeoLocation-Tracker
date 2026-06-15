import folium
import os


def create_map(latitude, longitude, city, country):
    
    os.makedirs("output", exist_ok=True)

    location_map = folium.Map(
        location=[latitude, longitude],
        zoom_start=12
    )

    folium.Marker(
        [latitude, longitude],
        popup=f"{city}, {country}",
        tooltip="Current Location",
        icon=folium.Icon(color="red", icon="info-sign")
    ).add_to(location_map)

    folium.Circle(
        radius=500,
        location=[latitude, longitude],
        color="blue",
        fill=True
    ).add_to(location_map)

    map_path = "output/location_map.html"

    location_map.save(map_path)

    return map_path