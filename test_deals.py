"""Offline practice for the Flight Deal Finder. Run python -m unittest -v."""

from contextlib import redirect_stdout
from datetime import date, timedelta
from io import StringIO
from unittest import TestCase
from unittest.mock import patch

import requests

from flight_search import cheapest_return
from main import print_deals


def calendar(*amounts, currency="GBP"):
    dates = []
    for offset, amount in enumerate(amounts):
        departure = date(2028, 2, 28) + timedelta(days=offset)
        price = None
        if amount is not None:
            price = {"amount": amount, "currency": currency, "status": "unverified"}
        dates.append(
            {
                "departure_date": departure.isoformat(),
                "return_date": (departure + timedelta(days=7)).isoformat(),
                "status": "priced" if price else "no_price",
                "price": price,
            }
        )
    return {"origin": "LON", "destination": "PAR", "dates": dates}


@patch.dict("os.environ", IGNAV_API_KEY="offline")
@patch("flight_search.requests.post")
class FlightDeals(TestCase):
    def test_cheapest_week(self, post):
        post.return_value.json.return_value = calendar(None, 119.50, 145)
        with patch("flight_search.date") as clock:
            clock.today.return_value = date(2028, 2, 21)
            deal = cheapest_return("LON", "PAR")
        self.assertEqual(deal["departure_date"], "2028-02-29")
        self.assertEqual(deal["return_date"], "2028-03-07")
        post.assert_called_once()
        query = post.call_args.kwargs["json"]
        self.assertEqual(query["stay_days"], 7)
        self.assertEqual(query["market"], "GB")
        self.assertEqual(
            query["departure_date_range"], {"start": "2028-02-28", "end": "2028-03-29"}
        )

    def test_no_fares(self, post):
        post.return_value.json.return_value = calendar(None, None)
        self.assertIsNone(cheapest_return("LON", "PAR"))

    def test_failed_search(self, post):
        post.return_value.raise_for_status.side_effect = requests.HTTPError("401")
        with self.assertRaises(requests.HTTPError):
            cheapest_return("LON", "PAR")

    def test_price_threshold(self, post):
        post.return_value.json.return_value = calendar(None, 119.50, 145)
        alert = "LON to PAR, 2028-02-29 to 2028-03-07: estimated GBP 119.50 return\n"
        for target, expected in [(119, ""), (119.50, ""), (120, alert)]:
            with self.subTest(target=target), redirect_stdout(StringIO()) as output:
                print_deals([{"iataCode": "PAR", "lowestPrice": target}])
                self.assertEqual(output.getvalue(), expected)

    def test_wrong_currency(self, post):
        post.return_value.json.return_value = calendar(99, currency="EUR")
        with self.assertRaisesRegex(ValueError, "currency"):
            print_deals([{"iataCode": "PAR", "lowestPrice": 120}])

    def test_duplicate_routes_stop_before_search(self, post):
        rows = [{"iataCode": code, "lowestPrice": 120} for code in ("PAR", " par ")]
        with self.assertRaises(ValueError):
            print_deals(rows)
        post.assert_not_called()
