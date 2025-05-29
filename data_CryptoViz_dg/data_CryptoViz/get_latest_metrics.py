import logging
import requests
from datetime import datetime

# CONFIG
URL_PRICE_MARKETCAP = "https://api.coingecko.com/api/v3/simple/price"
URL_FEAR_GREED = "https://api.alternative.me/fng/"


def fetch_latest_metrics() -> dict:
    """Récupère les dernières valeurs de prix, capitalisation et Fear & Greed."""
    # Prix et market cap via CoinGecko
    params_price = {
        'ids': 'bitcoin',
        'vs_currencies': 'usd',
        'include_market_cap': 'true'
    }
    resp_price = requests.get(URL_PRICE_MARKETCAP, params=params_price)
    resp_price.raise_for_status()
    data_price = resp_price.json().get('bitcoin', {})
    price_usd = data_price.get('usd')
    market_cap = data_price.get('usd_market_cap')

    # Fear & Greed Index via Alternative.me
    resp_fg = requests.get(URL_FEAR_GREED, params={'limit': 1})
    resp_fg.raise_for_status()
    fg_item = resp_fg.json()['data'][0]
    fear_greed_index = int(fg_item['value'])
    fear_greed_classification = fg_item['value_classification']

    # Horodatage
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    return {
        'timestamp': timestamp,
        'price_usd': price_usd,
        'market_cap': market_cap,
        'fear_greed_index': fear_greed_index,
        'fear_greed_classification': fear_greed_classification
    }


def main():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    logging.info("--- Fetching latest Bitcoin metrics ---")
    try:
        latest = fetch_latest_metrics()
        logging.info("Latest metrics fetched successfully:")
        for k, v in latest.items():
            print(f"{k}: {v}")
    except Exception as e:
        logging.error(f"Error fetching latest metrics: {e}")


if __name__ == '__main__':
    main()
