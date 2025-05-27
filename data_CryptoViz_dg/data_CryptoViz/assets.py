from ast import List
from typing import Any
import requests
from dagster import AssetIn,AssetKey
import dagster as dg
from datetime import datetime
import pandas as pd
import json

# Use ConfigurableResource to define the resource
class MvrvScore(dg.ConfigurableResource):
    startday : str
    endday : str

    @property
    def query_string(self) -> str:
        return f"https://bitcoin-data.com/v1/mvrv-zscore?startday={self.startday}&endday={self.endday}"

    def get_mvrv(self) -> list[dict[str,str]]:
        response = requests.get(self.query_string, timeout=5)
        data = json.loads(response.content)
        return data

class UniqueAddress(dg.ConfigurableResource):
    @property
    def query_string(self) -> str:
        return "https://api.blockchain.info/charts/n-unique-addresses?format=json"
    
    def get_unique_address(self)-> dict[str,Any] :
        response = requests.get(self.query_string, timeout=5)
        data = json.loads(response.content)
        return data

@dg.asset(group_name="mvrv_score")
def json_mvrv(context: dg.AssetExecutionContext, mvrv_score: MvrvScore) -> list[dict[str,str]]:
    mvrv_score_year = mvrv_score.get_mvrv()
    return mvrv_score_year

@dg.asset(deps=["json_mvrv"],group_name="mvrv_score")
def mvrv_dataframe(context: dg.AssetExecutionContext,json_mvrv: list[dict[str,str]] ) -> pd.DataFrame:
    df= pd.DataFrame(json_mvrv)
    return df

@dg.asset(group_name="unique_address")
def json_unique_address(context: dg.AssetExecutionContext,unique_address: UniqueAddress) -> dict[str,Any]:
    unique_address_year = unique_address.get_unique_address()
    return unique_address_year

@dg.asset(deps=["json_unique_address"],group_name="unique_address")
def unique_address_dataframe(context: dg.AssetExecutionContext,json_unique_address: dict[str,Any]) -> pd.DataFrame:
    for value in json_unique_address["values"] :
        value['x']=datetime.fromtimestamp(value["x"])
    df=pd.DataFrame(json_unique_address["values"])
    return df