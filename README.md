# Flight Deal Finder · Days 39 and 40

An independent Python starter for [100 Days of Code](https://ignav.com/library/100-days-of-code-flight-deals). Keep your spreadsheet and notifier. The [Amadeus Self-Service portal closed](https://ignav.com/library/amadeus-self-service-shutdown), so these scripts use Ignav for fare estimates.

## Check your work offline

Install `requests`, then run `python -m unittest -v` from this folder. The [practice guide](https://docs.page/gusgordon/ignav-100-days-of-code-day-39-flight-deals) walks through a leap-day trip and a missing price. If your script prints nothing, [preview the alert at three target fares](https://docs.page/gusgordon/ignav-100-days-of-code-day-39-flight-deals/alerts) before connecting a notifier. The tests substitute sample responses and use no API key or credits.

## Run it

1. In this folder, run `python -m pip install requests` in your Python 3 environment.
2. [Get an Ignav key](https://ignav.com/signup). Set `IGNAV_API_KEY` in your terminal or IDE environment. Keep it out of source files, screenshots and commits.
3. Run `python flight_search.py` for the cheapest week in Paris from London. It checks 31 departure dates starting a week from today. Days without a price are skipped. An empty calendar prints `No fares found`. HTTP errors stop the script.
4. Run `python main.py` for a fresh search. It prints a message only if the estimated return fare is below £120. Change the target in `sheet_data` or replace the sample row with your own rows. Use one row per destination with an `iataCode` and a positive numeric `lowestPrice` in GBP.

Each live run makes one [calendar request](https://ignav.com/docs/cheapest-dates) per row. Check [usage costs](https://ignav.com/pricing) before adding routes. Search once per route, then pass the printed message to your notifier for all subscribers. The scripts send no notifications themselves. For a recurring check, [avoid repeat alerts](https://ignav.com/library/price-tracking-alerts) while a fare stays below target.

For specific flights, [search the exact dates](https://ignav.com/docs/round-trip) with the same market. Prices can change.
