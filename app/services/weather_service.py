import requests
import os
from app.db.database import SessionLocal
from app.models.history import SearchHistory


API_KEY = os.environ.get("API_KEY")


def save_search(city: str):
    db = SessionLocal()

    record = SearchHistory(city=city)
    db.add(record)
    db.commit()

    db.close()

def get_weather(city: str):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)
    data = response.json()

    save_search(city)

    return {
        "city": city,
        "temperature": data["main"]["temp"],
        "description": data["weather"][0]["description"]
    }

def get_forecast(city: str):
    url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()

    result = []

    for item in data["list"]:
        result.append({
            "datetime": item["dt_txt"],
            "temperature": item["main"]["temp"]
        })

    return {
        "city": city,
        "forecast": result
    }