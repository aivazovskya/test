import argparse
import requests
from geopy.geocoders import Nominatim

def get_coordinates(address):
    """Converts an address into latitude and longitude."""
    try:
        geolocator = Nominatim(user_agent="route_analyzer")
        location = geolocator.geocode(address)
        if location:
            return location.latitude, location.longitude
    except Exception as e:
        print(f"Error during geocoding for '{address}': {e}")
    return None, None

def get_driving_distance(lat1, lon1, lat2, lon2):
    """Gets the driving distance between two coordinates using the OSRM API."""
    try:
        url = f"http://router.project-osrm.org/route/v1/driving/{lon1},{lat1};{lon2},{lat2}?overview=false"
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise an exception for bad status codes
        data = response.json()
        if data['code'] == 'Ok':
            distance_meters = data['routes'][0]['distance']
            return distance_meters / 1000  # Convert meters to kilometers
    except requests.exceptions.RequestException as e:
        print(f"Error fetching route from OSRM: {e}")
    except (KeyError, IndexError):
        print("Error parsing OSRM API response.")
    return None

def main():
    parser = argparse.ArgumentParser(description="Calculate the driving distance between two addresses.")
    parser.add_argument("origin", type=str, help="The starting address.")
    parser.add_argument("destination", type=str, help="The destination address.")
    args = parser.parse_args()

    print(f"Finding route from '{args.origin}' to '{args.destination}'...")

    lat1, lon1 = get_coordinates(args.origin)
    if not lat1:
        print("Could not find coordinates for the origin address.")
        return

    lat2, lon2 = get_coordinates(args.destination)
    if not lat2:
        print("Could not find coordinates for the destination address.")
        return

    print("Coordinates found. Calculating driving distance...")

    distance = get_driving_distance(lat1, lon1, lat2, lon2)

    if distance is not None:
        print(f"The driving distance is approximately {distance:.2f} km.")
    else:
        print("Failed to calculate the driving distance.")

if __name__ == "__main__":
    main()
