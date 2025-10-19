from fastapi import FastAPI, Query
from typing import List, Optional
import uvicorn
from pydantic import BaseModel
import random
from datetime import datetime

app = FastAPI()


class User(BaseModel):
    id: int
    name: str
    email: str
    city: str


def generate_fake_user(user_id: int) -> User:
    cities = [
        "New York",
        "Los Angeles",
        "Chicago",
        "Houston",
        "Phoenix",
        "Philadelphia",
        "San Antonio",
        "San Diego",
        "Dallas",
        "San Jose",
        "Austin",
        "Jacksonville",
        "Fort Worth",
        "Columbus",
        "Charlotte",
        "San Francisco",
        "Indianapolis",
        "Seattle",
        "Denver",
        "Washington",
    ]
    return User(
        id=user_id,
        name=f"User {user_id}",
        email=f"user{user_id}@example.com",
        city=random.choice(cities),
    )


@app.get("/users/{user_id}")
async def get_user(user_id: int):
    return generate_fake_user(user_id)


@app.get("/users/")
async def get_users(ids: str = Query(..., description="Comma separated user IDs")):
    user_ids = [int(id) for id in ids.split(",")]
    return [generate_fake_user(user_id) for user_id in user_ids]


class WeatherData(BaseModel):
    city: str
    temperature: float
    humidity: int
    description: str
    timestamp: str


def generate_fake_weather(city: str) -> WeatherData:
    weather_descriptions = ["Sunny", "Cloudy", "Partly Cloudy", "Rainy", "Clear"]
    return WeatherData(
        city=city,
        temperature=round(random.uniform(15.0, 30.0), 1),
        humidity=random.randint(30, 90),
        description=random.choice(weather_descriptions),
        timestamp=datetime.now().isoformat()
    )


@app.get("/weather/{city}")
async def get_weather(city: str):
    return generate_fake_weather(city)


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
