import aiohttp
import asyncio
from models import City, Weather
from decorators import validate_city_name, cache, retry


@validate_city_name
@retry(times=3, delay=2)
@cache(minutes=10)
async def get_coordinates(city_name: str) -> City:
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1&language=en"

    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            data = await response.json()

            if not data.get("results"):
                raise ValueError(f"ქალაქი '{city_name}' ვერ მოიძებნა.")

            result = data["results"][0]
            return City(
                name=result["name"],
                latitude=result["latitude"],
                longitude=result["longitude"]
            )


@retry(times=3, delay=2)
@cache(minutes=10)
async def get_weather(city_name: str) -> Weather:
    city = await get_coordinates(city_name)

    url = (f"https://api.open-meteo.com/v1/forecast?"
           f"latitude={city.latitude}&longitude={city.longitude}"
           f"&current=temperature_2m,wind_speed_10m,weather_code")

    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            data = await response.json()

            current = data["current"]
            return Weather(
                city_name=city.name,
                temperature=current["temperature_2m"],
                wind=current["wind_speed_10m"],
                weather_code=current["weather_code"],
                timestamp=current["time"]
            )


async def get_weather_multiple(city_names: list) -> list:
    tasks = [get_weather(city_name) for city_name in city_names]
    results = await asyncio.gather(*tasks, return_exceptions=True)

    weather_list = []
    for city_name, result in zip(city_names, results):
        if isinstance(result, Exception):
            print(f"'{city_name}' - ამინდის მიღება ვერ მოხერხდა: {result}")
        else:
            weather_list.append(result)

    return weather_list