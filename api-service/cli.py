import requests
import argparse

BASE_URL = "http://127.0.0.1:8000"

parser = argparse.ArgumentParser()
parser.add_argument("command")
parser.add_argument("--short")
parser.add_argument("--url")

args = parser.parse_args()

#  shorten command
if args.command == "shorten":
    res = requests.post(
        f"{BASE_URL}/shorten",
        params={
            "short_id": args.short,
            "original_url": args.url
        }
    )
    print(res.json())

# fetch command
elif args.command == "fetch":
    res = requests.get(f"{BASE_URL}/{args.short}")
    
    # If redirect happens → show final URL
    print("Status:", res.status_code)
    print("Final URL:", res.url)