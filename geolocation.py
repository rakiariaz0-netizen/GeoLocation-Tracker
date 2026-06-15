import requests


def get_location_data():
    try:
        response = requests.get(
            "https://ipinfo.io/json",
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        location = {
            "ip": data.get("ip"),
            "city": data.get("city"),
            "region": data.get("region"),
            "country": data.get("country"),
            "postal": data.get("postal"),
            "timezone": data.get("timezone"),
            "org": data.get("org"),
            "coordinates": data.get("loc")
        }

        return location

    except requests.exceptions.RequestException as e:
        print("Error fetching location:", e)
        return None