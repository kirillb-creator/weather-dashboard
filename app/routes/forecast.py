from fastapi import APIRouter
from app.services.weather_service import get_forecast

router = APIRouter()

@router.get("/forecast")
def forecast(city: str):
    return get_forecast(city)