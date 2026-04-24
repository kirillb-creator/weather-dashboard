from fastapi import FastAPI
from app.routes import weather, forecast, history

app = FastAPI()

app.include_router(weather.router)
app.include_router(forecast.router)
app.include_router(history.router)