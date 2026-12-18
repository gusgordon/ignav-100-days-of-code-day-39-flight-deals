import os
from datetime import date, timedelta

import requests


def cheapest_return(origin, destination):
    start = date.today() + timedelta(days=7)
    response = requests.post(
        "https://ignav.com/api/fares/cheapest-dates",
        headers={"X-Api-Key": os.environ["IGNAV_API_KEY"]},
        json={
            "origin": origin,
            "destination": destination,
            "departure_date_range": {
                "start": start.isoformat(),
                "end": (start + timedelta(days=30)).isoformat(),
            },
            "stay_days": 7,
            "market": "GB",
        },
        timeout=60,
    )
    response.raise_for_status()
    days = response.json()["dates"]
    priced = (day for day in days if day["price"] is not None)
    return min(priced, key=lambda day: day["price"]["amount"], default=None)


if __name__ == "__main__":
    print(cheapest_return("LON", "PAR") or "No fares found")
