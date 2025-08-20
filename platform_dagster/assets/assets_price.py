from calendar import c
import requests
import pandas as pd
import dagster as dg
from datetime import datetime, timedelta
from resources import PriceHistory
#  CONFIG
URL_PRICE_HISTORY = "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart"
CSV_FILENAME = "bitcoin_historical_metrics.csv"

@dg.asset(group_name="price_history")
def json_price_history(context: dg.AssetExecutionContext,price_history: PriceHistory) -> dict[str,list]:
    """Récupère l'historique des prix et market caps sur 'days' jours."""
    json_price_history=price_history.get_price_history()
    return json_price_history

@dg.asset(deps=["json_price_history"],group_name="price_history")
def dataframe_price_history(context: dg.AssetExecutionContext, json_price_history : dict[str,list]) -> pd.DataFrame:
    prices = json_price_history['prices']
    caps = json_price_history['market_caps']
    history = []
    for (t_p, price), (_, cap) in zip(prices, caps):
        history.append({
            'date': datetime.fromtimestamp(t_p/1000).strftime("%Y-%m-%d"), # due to milliseconds
            'price_usd': round(price, 2),
            'market_cap': round(cap, 2)
        })
    df=pd.DataFrame(history)
    return df

@dg.asset(deps=["dataframe_price_history"],group_name="price_history")
def dataframe_unique_price_history(context: dg.AssetExecutionContext, dataframe_price_history : pd.DataFrame) -> pd.DataFrame:
    df=dataframe_price_history.drop_duplicates(subset="date", keep="first")
    return df