import json
import webbrowser
import os

from geolocation import get_location_data
from map_generator import create_map


def save_location_details(data):

    os.makedirs("output", exist_ok=True)

    with open(
        "output/location_details.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(data, file, indent=4)


def main():

    print("\n==============================")
    print(" GEOLOCATION TRACKER")
    print("==============================\n")

    data = get_location_data()

    if not data:
        return

    latitude, longitude = map(
        float,
        data["coordinates"].split(",")
    )

    print(f"IP Address : {data['ip']}")
    print(f"City       : {data['city']}")
    print(f"Region     : {data['region']}")
    print(f"Country    : {data['country']}")
    print(f"Postal Code: {data['postal']}")
    print(f"Timezone   : {data['timezone']}")
    print(f"ISP        : {data['org']}")
    print(f"Latitude   : {latitude}")
    print(f"Longitude  : {longitude}")

    save_location_details(data)

    map_file = create_map(
        latitude,
        longitude,
        data["city"],
        data["country"]
    )

    print("\nLocation details saved.")
    print("Map generated successfully.")

    webbrowser.open(map_file)


if __name__ == "__main__":
    main()