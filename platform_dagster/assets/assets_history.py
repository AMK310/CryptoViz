from typing import Any
import dagster as dg
from datetime import datetime
import pandas as pd

from resources import MvrvScore, UniqueAddress, FearAndGreed

URL_FEAR_GREED_HISTORY = "https://api.alternative.me/fng/"
DAYS_HISTORY = 365
CSV_FILENAME = "bitcoin_historical_metrics.csv"
URL_PRICE_HISTORY = "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart"

# mvrv asset
@dg.asset(group_name="mvrv_score")
def json_mvrv(context: dg.AssetExecutionContext, mvrv_score: MvrvScore) -> list[dict[str,str]]:
    mvrv_score_value = mvrv_score.get_mvrv()
    return mvrv_score_value

@dg.asset(deps=["json_mvrv"],group_name="mvrv_score")
def dataframe_mvrv(context: dg.AssetExecutionContext,json_mvrv: list[dict[str,str]] ) -> pd.DataFrame:
    df= pd.DataFrame(json_mvrv)
    df=df.rename(columns={"d":"date","mvrvZscore":"mvrv_z_score"})
    return df

#unique address asset
@dg.asset(group_name="active_addresses")
def json_unique_address(context: dg.AssetExecutionContext,unique_address: UniqueAddress) -> dict[str,Any]:
    unique_address_value = unique_address.get_unique_address()
    return unique_address_value

@dg.asset(deps=["json_unique_address"],group_name="active_addresses")
def dataframe_unique_address(context: dg.AssetExecutionContext,json_unique_address: dict[str,Any]) -> pd.DataFrame:
    for value in json_unique_address["values"] :
        value['x']=datetime.fromtimestamp(value["x"]).strftime("%Y-%m-%d")
    df=pd.DataFrame(json_unique_address["values"])
    df=df.rename(columns={"x":"date","y":"active_addresses"})
    return df

#Fear and greed asset
@dg.asset(group_name="fear_and_greed")
def json_fear_and_greed(context: dg.AssetExecutionContext,fear_and_greed : FearAndGreed) ->list[dict[str,str]]:
    """Récupère l'historique du Fear & Greed Index sur 'days' jours."""
    fear_and_greed_value = fear_and_greed.get_fear_and_greed_metrics()
    return fear_and_greed_value

@dg.asset(deps=["json_fear_and_greed"],group_name="fear_and_greed")
def dataframe_fear_and_greed(context: dg.AssetExecutionContext,json_fear_and_greed: list[dict[str,str]]) -> pd.DataFrame:
    """Sauvegarde la liste de dictionnaires au format CSV."""
    for item in json_fear_and_greed:
        item["timestamp"] = datetime.fromtimestamp(int(item['timestamp'])).date().strftime('%Y-%m-%d')
    fieldnames = [
            'timestamp','value_classification', 'value'
        ]
    df=pd.DataFrame(json_fear_and_greed,columns=fieldnames)
    df=df.rename(columns={"timestamp":"date","value_classification":"fear_greed_classification","value":"fear_greed_index"})
    return df