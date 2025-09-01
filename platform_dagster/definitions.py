import dagster as dg
import datetime as dt
from assets import assets_history, assets_price, assets_load # MODIFIÉ
from resources import MvrvScore, UniqueAddress, FearAndGreed,PriceHistory # MODIFIÉ
from jobs import all_assets_job
from scheduler import daily_scheduler

all_assets = dg.load_assets_from_modules([assets_history,assets_load,assets_price])

defs = dg.Definitions(
    all_assets,
    jobs=[all_assets_job],
    # Define configuration values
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
        ),
        "price_history": PriceHistory(
            vs_currency="usd",
            numberDay=365,
            interval="daily"
        )

    },
    schedules=[daily_scheduler]
)