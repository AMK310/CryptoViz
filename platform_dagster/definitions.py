import dagster as dg
import datetime as dt
from assets import assets_history, assets_price, assets_load 
from resources import MvrvScore, UniqueAddress, FearAndGreed 

all_assets = dg.load_assets_from_modules([assets_history,assets_load,assets_price])

defs = dg.Definitions(
    all_assets,
    resources={
        "mvrv_score": MvrvScore(
            startDay=(dt.datetime.now()-dt.timedelta(days=365)).strftime("%Y-%m-%d"),
            endDay=dt.datetime.now().strftime("%Y-%m-%d")
            ),
        "unique_address" : UniqueAddress(
            startDay=(dt.datetime.now() - dt.timedelta(days=365)).strftime("%Y-%m-%d"),
            timespan="1year"
        ),
        "fear_and_greed": FearAndGreed(
            numberDay=365
        )
    },
)