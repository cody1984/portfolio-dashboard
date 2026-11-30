"""Fetch ASX ETF closing prices and write prices.json for the Perpetual Portfolio dashboard.

Runs in GitHub Actions (see .github/workflows/update-prices.yml). No dependencies
beyond the Python standard library. Failed/missing tickers are skipped gracefully
(e.g. new listings not yet carried by the data provider).
"""
import json
import time
import urllib.request
import urllib.error

# Dashboard sleeve ticker -> Yahoo Finance symbol
SYMBOLS = {
    "DACE": "DACE.AX",
    "DAVA": "DAVA.AX",
    "DGCE": "DGCE.AX",
    "DGVA": "DGVA.AX",
    "DGSM": "DGSM.AX",
    "AVSV": "AVSV.AX",
    "DGPR": "DGPR.AX",   # dual-access listing of DFA0590AU
    "DSEM": "DSEM.AX",   # Dimensional Emerging Markets Sustainability (new Nov 2026)
}

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; portfolio-dashboard/1.0)"}
RETRIES = 3
TIMEOUT = 15


def fetch_price(yahoo_symbol):
    """Return the latest regular market price, or None if unavailable."""
    last_error = None
    for host in ("query1", "query2"):
        url = (
            f"https://{host}.finance.yahoo.com/v8/finance/chart/"
            f"{yahoo_symbol}?range=1d&interval=1d"
        )
        for attempt in range(RETRIES):
            try:
                req = urllib.request.Request(url, headers=HEADERS)
                with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                price = data["chart"]["result"][0]["meta"]["regularMarketPrice"]
                if isinstance(price, (int, float)) and price > 0:
                    return float(price)
                return None
            except (urllib.error.URLError, KeyError, IndexError, ValueError) as exc:
                last_error = exc
                time.sleep(2 * (attempt + 1))
    if last_error:
        print(f"  {yahoo_symbol}: failed ({last_error})")
    return None


def main():
    prices = {}
    for ticker, symbol in SYMBOLS.items():
        price = fetch_price(symbol)
        if price is not None:
            prices[ticker] = round(price, 4)
            print(f"  {ticker} ({symbol}): {price}")
        else:
            print(f"  {ticker} ({symbol}): skipped")

    output = {"updatedAt": int(time.time() * 1000), "prices": prices}
    with open("prices.json", "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)
        f.write("\n")
    print(f"Wrote prices.json with {len(prices)}/{len(SYMBOLS)} prices")


if __name__ == "__main__":
    main()
