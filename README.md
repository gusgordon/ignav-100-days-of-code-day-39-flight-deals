# Flight Deal Finder · Days 39 and 40

The [Amadeus Self-Service portal closed](https://ignav.com/library/amadeus-self-service-shutdown). If you’re working on the [Flight Deal Finder from 100 Days of Code](https://ignav.com/library/100-days-of-code-flight-deals), here’s how to use Ignav for the flight search and keep your spreadsheet and notification code.

The example looks for a week in Paris. It checks 31 possible departure dates from London in one request and prints a deal if the cheapest round trip is under £120.

## Check your work offline

Install `requests` and run `python -m unittest -v`. The tests use sample fares, so you can run them without an API key. The [Day 39 exercise](https://docs.page/gusgordon/ignav-100-days-of-code-day-39-flight-deals) covers a missing price and a leap day. If your code runs but you don’t see any alerts, [try these three budgets](https://docs.page/gusgordon/ignav-100-days-of-code-day-39-flight-deals/alerts).

## Run it

1. In this folder, run `python -m pip install requests` in your Python 3 environment.
2. [Get an Ignav key](https://ignav.com/signup). Set `IGNAV_API_KEY` in your terminal or IDE environment. Keep it out of source files, screenshots and commits.
3. Run `python flight_search.py` to see the cheapest dates and estimated fare. The first possible departure is a week from today. The script skips dates without prices. If all 31 are missing, it prints `No fares found`.
4. Run `python main.py` to check the price against your budget. This runs a new search. If the fare is £120 or more, you won’t see any output.

To use your own sheet, replace `sheet_data` in `main.py`. Give each destination one row with an `iataCode` and a positive `lowestPrice` in GBP.

Each check makes one [calendar request](https://ignav.com/docs/cheapest-dates) per destination, even if 100 people want the same alert. [See pricing](https://ignav.com/pricing).

When you find a deal, [look up the flights for those dates](https://ignav.com/docs/round-trip) and pass the result to your notifier. [Save the last alert](https://ignav.com/library/price-tracking-alerts) so you don’t send the same deal every day.
