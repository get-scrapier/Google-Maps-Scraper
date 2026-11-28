"""Google Maps Scraper: quickstart.

    export SCRAPIER_API_KEY=sk_live_...
    python examples/quickstart.py
"""
from scrapier_google_maps import GoogleMaps

client = GoogleMaps()  # reads SCRAPIER_API_KEY

for place in client.iter_maps("coffee shops",
                              location="Austin,Texas",
                              max_items=60):
    print(place["name"], place["avg_rating"],
          place["phone"], place["lat"], place["long"])
