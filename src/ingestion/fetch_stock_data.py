import requests
import logging
import math

def fetch_stock_data(ticker):
    logging.info(f"Start downloading data for {ticker}")
    url = "https://www.alphavantage.co/query"

    params = {
        "function": "GLOBAL_QUOTE",
        "symbol": ticker,
        "apikey": "demo"
    }


    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        logging.info(f"API response status code: {response.status_code}")
    except requests.exceptions.RequestException as error:
        logging.error(f"Request failed: {error}")
        return None
    try:
        data = response.json()
        if not isinstance(data, dict):
            logging.error("Data is not dictionary")
            return None
    except requests.exceptions.JSONDecodeError as error:
        logging.error(f"Invalid JSON: {error}")
        return None

    quote = data.get("Global Quote")
    if not quote or not isinstance(quote, dict):
        logging.warning(f"No stock data for {ticker} && Quote is not dictionary")
        return None

    required_fields = [
    "01. symbol",
    "02. open",
    "03. high",
    "04. low",
    "05. price",
    "06. volume",
    "07. latest trading day",
    "08. previous close"
    ]

    if not all(field in quote for field in  required_fields):
        logging.error("Missing field in quote")
        return None
    try:
        price = float(quote["05. price"])
        open_price = float(quote["02. open"])
        high = float(quote["03. high"])
        low =float(quote["04. low"])
        previous_close = float(quote["08. previous close"])
        volume = int(quote["06. volume"])
    except (ValueError,TypeError,OverflowError) as error:
        logging.error(f"Invalid data type: {error}")
        return None
    prices = [open_price, high, low, price, previous_close]

    if not all(math.isfinite(p) and p > 0 for p in prices):
        logging.error("Invalid price value detected")
        return None
    if volume < 0:
        logging.error("Negative volume value detected")
        return None

    clean_data = {

    "Symbol": quote["01. symbol"],
    "Date": quote["07. latest trading day"],
    "Open": open_price,
    "High": high,
    "Low": low,
    "Price": price,
    "Volume": volume,
    "Previous Close": previous_close,

    }
    logging.info(f"Successfully downloaded data for {ticker}")
    return clean_data
if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s | %(message)s"

    )
    print(fetch_stock_data("IBM"))