import dagster as dg
import datetime as dt
from data_CryptoViz import assets  # noqa: TID252
from .assets import MvrvScore, UniqueAddress
all_assets = dg.load_assets_from_modules([assets])

defs = dg.Definitions(
    all_assets,
    # Define configuration values
    resources={
        "mvrv_score": MvrvScore(
            startday=dt.datetime.now().strftime("YYYY-MM-DD"),
            endday=(dt.datetime.now()-dt.timedelta(days=365)).strftime("YYYY-MM-DD")
        ),
        "unique_address" : UniqueAddress()
    },
)