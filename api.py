import random
from datetime import datetime
from zoneinfo import ZoneInfo

from fastapi import APIRouter

from constants import NAMES

router = APIRouter()

@router.get("/greet")
def root():
    pacific_time = datetime.now(ZoneInfo("America/Los_Angeles"))
    return {
        "random_greeting": f"Greetings, {random.choice(NAMES)}",
        "current_time": pacific_time.strftime("%Y-%m-%d %H:%M:%S %Z"),
    }
