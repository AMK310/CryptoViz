import logging
import requests
import csv
from datetime import datetime
from typing import List, Dict

#  CONFIG
URL_PRICE_HISTORY = "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart"
URL_FEAR_GREED_HISTORY = "https://api.alternative.me/fng/"
DAYS_HISTORY = 365
CSV_FILENAME = "bitcoin_historical_metrics.csv"


def fetch_price_history(days: int = DAYS_HISTORY) -> List[Dict]:
    """Récupère l'historique des prix et market caps sur 'days' jours."""
    params = {'vs_currency': 'usd', 'days': days, 'interval': 'daily'}
    response = requests.get(URL_PRICE_HISTORY, params=params)
    response.raise_for_status()
    data = response.json()
    prices = data['prices']
    caps = data['market_caps']
    history = []
    for (t_p, price), (_, cap) in zip(prices, caps):
        date = datetime.fromtimestamp(t_p / 1000).date().strftime('%Y-%m-%d')
        history.append({
            'timestamp': date,
            'price_usd': round(price, 2),
            'market_cap': round(cap, 2)
        })
    return history


def fetch_fear_and_greed(days: int = DAYS_HISTORY) -> Dict[str, Dict]:
    """Récupère l'historique du Fear & Greed Index sur 'days' jours."""
    response = requests.get(URL_FEAR_GREED_HISTORY, params={'limit': days})
    response.raise_for_status()
    items = response.json()['data']
    fg_index = {}
    for item in items:
        date = datetime.fromtimestamp(int(item['timestamp'])).date().strftime('%Y-%m-%d')
        fg_index[date] = {
            'fear_greed_index': int(item['value']),
            'fear_greed_classification': item['value_classification']
        }
    return fg_index


def merge_data(prices: List[Dict], fg: Dict[str, Dict]) -> List[Dict]:
    """Fusionne les données de prix et de Fear & Greed en une seule liste."""
    merged = []
    for record in prices:
        ts = record['timestamp']
        merged.append({
            'timestamp': ts,
            'price_usd': record['price_usd'],
            'market_cap': record['market_cap'],
            'fear_greed_index': fg.get(ts, {}).get('fear_greed_index'),
            'fear_greed_classification': fg.get(ts, {}).get('fear_greed_classification')
        })
    return merged


def save_to_csv(data: List[Dict], filename: str = CSV_FILENAME) -> None:
    """Sauvegarde la liste de dictionnaires au format CSV."""
    fieldnames = [
        'timestamp', 'price_usd', 'market_cap',
        'fear_greed_index', 'fear_greed_classification'
    ]
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


def main():
    print("--- Démarrage du pipeline Bitcoin vers CSV ---")

    # Extraction
    prices = fetch_price_history()
    fg = fetch_fear_and_greed()

    # Fusion
    merged = merge_data(prices, fg)

    # Chargement
    save_to_csv(merged)
    print(f"Pipeline terminé : {len(merged)} enregistrements sauvegardés dans '{CSV_FILENAME}'.")


if __name__ == '__main__':
    main()
