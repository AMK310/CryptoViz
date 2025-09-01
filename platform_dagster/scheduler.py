from pdb import run
import dagster as dg
from datetime import datetime,timedelta
from typing import Union

def daily_schedule():
    run_date=datetime.now().strftime("%Y-%m-%d")
    day_before = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
    return dg.RunRequest(
        run_key=run_date,
        run_config={
            "resources": {
                "mvrv_score": {
                    "config": {
                        "startDay": str(day_before),
                        "endDay":str(datetime.now().strftime("%Y-%m-%d"))
                    }
                },
                "unique_address" :{
                    "config":{
                        "startDay":str(day_before),
                        "timespan":f"1days"

                    }
                },
                "fear_and_greed": {
                    "config":{  
                        "numberDay":(datetime.now() - day_before).days
                    }
                },
                "price_history": {
                    "config":{  
                        "vs_currency":"usd",
                        "numberDay":(datetime.now() - day_before).days,
                        "interval":"daily"
                    }
                },
            }
        }
    )
@dg.schedule(cron_schedule="0 1 * * * ", target="*")
def daily_scheduler(
    context: dg.ScheduleEvaluationContext,
) :
    return daily_schedule()