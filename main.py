from math import isfinite

from flight_search import cheapest_return


def print_deals(sheet_data):
    targets = {}
    for row in sheet_data:
        code = (row["iataCode"] or "").strip().upper()
        if len(code) != 3 or not code.isalpha() or code in targets:
            raise ValueError("Use one row per destination with an IATA code")
        target = float(row["lowestPrice"])
        if not isfinite(target) or target <= 0:
            raise ValueError("Use a positive, finite target in GBP")
        targets[code] = target

    for code, target in targets.items():
        deal = cheapest_return("LON", code)
        if deal is None:
            continue
        price = deal["price"]
        if price["currency"] != "GBP":
            raise ValueError("Check the sheet currency and search market")
        if price["amount"] < target:
            print(
                f"LON to {code}, {deal['departure_date']} to {deal['return_date']}: "
                f"estimated {price['currency']} {price['amount']:.2f} return"
            )


if __name__ == "__main__":
    sheet_data = [{"iataCode": "PAR", "lowestPrice": 120}]
    print_deals(sheet_data)
