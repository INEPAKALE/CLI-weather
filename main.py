import requests
import argparse



parser = argparse.ArgumentParser(description="weather forecast script")
parser.add_argument("-q", "--quiet", action='store_true', help="Suppress all output, show only errors.")
parser.add_argument("-v", "--verbose", action='store_true', help="Increase output verbosity, showing detailed information.")
args = parser.parse_args()


url = "https://wttr.in"
custom_params = {}

if not args.verbose:
    custom_params["format"] = "%c %t"


try:
    weather_resp = requests.get(url, params=custom_params)
    weather_resp.raise_for_status()
    print(weather_resp.text)

except requests.exceptions.RequestException as error:
    import sys
    print(f"Error requesting weather data: {error}")
    sys.exit(1)





  



