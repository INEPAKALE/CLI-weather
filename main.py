import requests
import argparse

parser = argparse.ArgumentParser(description="weather forecast script")
parser.add_argument(
    "-q", "--quiet", action="store_true", help="Suppress all output, show only errors."
)
parser.add_argument(
    "-v",
    "--verbose",
    action="store_true",
    help="Increase output verbosity, showing detailed information.",
)
parser.add_argument(
    "-l", "--location", type=str, help="Specify the city for the weather forecast."
)
args = parser.parse_args()
def main():
    url = "https://wttr.in"
    custom_params = {}

    if not args.verbose:
        custom_params["format"] = "%c %t (%f)"
    if args.location:
        url = f"https://wttr.in/{args.location}"
    else:
        url = "https://wttr.in"

    try:
        weather_resp = requests.get(url, params=custom_params)
        weather_resp.raise_for_status()
        print(weather_resp.text)

    except requests.exceptions.RequestException as error:
        import sys

        print(f"Error requesting weather data: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()


