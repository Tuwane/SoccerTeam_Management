import requests
from fastapi import (
    APIRouter,
    HTTPException,
    status
)

router = APIRouter(
    prefix="/weather",
    tags=["Weather"]
)


def decode_weather_code(val:int ) ->str:
    if val ==0:
        return "Clear Sky",
    elif val in (1,2,3):
        return "Partly cloud",
    elif val in (45, 48):
        return "Foggy",
    elif val in (51,53,55,61,63,65,80,81,82):
        return "Rainy",
    elif val in (95,96,99):
        return "Thuderstorm",
    return "Cloudy"

@router.get("/")
def get_live_weather(
    city:str="Vereeniging",
    lat: float=-26.6731, 
    lon:float=27.9261):
    try:
        url= (
            #f"https://open-meteo.com"
            f"https://api.open-meteo.com/v1/forecast"
            f"?latitude={lat}&longitude={lon}"
            f"&current=temperature_2m,weather_code"
        )
        response = requests.get(url,timeout=11)
        response.raise_for_status()
        current= response.json()["current"]
        
        val = current["weather_code"]
        return{
            "city":city,
            "temperature":round(current["temperature_2m"]),
            "condition":decode_weather_code(val),
            "weather_value":val,
        }
        
    except Exception as er:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=f"Error Featch weather:[er]"
        )