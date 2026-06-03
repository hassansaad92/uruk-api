import os
import random
from datetime import datetime
from zoneinfo import ZoneInfo

from dotenv import load_dotenv
from fastapi import APIRouter, Depends, HTTPException, Security, status
from fastapi.security import APIKeyHeader

from constants import NAMES

load_dotenv()

API_KEY = os.getenv("API_KEY")
api_key_header = APIKeyHeader(name="X-API-Key")

def verify_api_key(key: str = Security(api_key_header)):
    if key != API_KEY:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid API key")

router = APIRouter(dependencies=[Depends(verify_api_key)])


@router.get("/greet")
def greet():
    pacific_time = datetime.now(ZoneInfo("America/Los_Angeles"))
    return {
        "random_greeting": f"Greetings, {random.choice(NAMES)}",
        "current_time": pacific_time.strftime("%Y-%m-%d %H:%M:%S %Z"),
    }
