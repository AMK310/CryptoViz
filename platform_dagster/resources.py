import dagster as dg
import requests
import json
from typing import Any

class MvrvScore(dg.ConfigurableResource):
    startDay : str
    endDay : str

    @property
    def query_string(self) -> str:
        return f"https://bitcoin-data.com/v1/mvrv-zscore?startday={self.startDay}&endday={self.endDay}"

    def get_mvrv(self) -> list[dict[str,str]]:
        response = requests.get(self.query_string, timeout=5)
        response.raise_for_status()
        data = json.loads(response.content)
        return data

class UniqueAddress(dg.ConfigurableResource):
    startDay : str
    timespan : str

    @property
    def query_string(self) -> str:
        query="https://api.blockchain.info/charts/n-unique-addresses?format=json"
        if self.startDay!="":
            query+=f"&start={self.startDay}"
        if self.timespan!="":
            query+=f"&timespan={self.timespan}"
        return query
    
    def get_unique_address(self)-> dict[str,Any]:
        response = requests.get(self.query_string, timeout=5)
        response.raise_for_status()
        data = json.loads(response.content)
        return data

class FearAndGreed(dg.ConfigurableResource):
    numberDay : int

    @property
    def query_string(self) -> str:
        return f"https://api.alternative.me/fng/?limit={self.numberDay}"
    
    def get_fear_and_greed_metrics(self)-> list[dict[str,str]]:
        response = requests.get(self.query_string, timeout=5)
        response.raise_for_status()
        data = json.loads(response.content)['data']
        return data
    
class PriceHistory(dg.ConfigurableResource):
    vs_currency : str
    numberDay : int
    interval : str

    @property
    def query_string(self) -> str:
        return "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart"

    def get_price_history(self)-> dict[str,list]:
        params = {'vs_currency': self.vs_currency, 'days': self.numberDay, 'interval': self.interval}
        response = requests.get(self.query_string, params=params)
        response.raise_for_status()
        data = response.json()
        return data
