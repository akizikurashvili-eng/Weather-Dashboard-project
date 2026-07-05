

class City:
    def __init__(self, name, latitude, longitude):
        self.name = name
        self.latitude = latitude     #განედი
        self.longitude = longitude   #გრძედი

    def __str__(self):
        return f'ქალაქი:{self.name}, განედი:{self.latitude}, გრძედი:{self.longitude}'

    def to_dict(self):
        return {"name": self.name,
                "latitude": self.latitude,
                "longitude": self.longitude}
    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["latitude"], data["longitude"])


class Weather:
    def __init__(self, city_name, temperature, wind, weather_code, timestamp):
        self.city_name = city_name
        self.temperature = temperature
        self.wind = wind
        self.weather_code = weather_code
        self.timestamp = timestamp
    def __str__(self):
        return f'ქალაქი:{self.city_name}, ტემპ:{self.temperature}C, ქარის სიჩქარე:{self.wind}კმ/სთ'

    def to_dict(self):
        return {"city_name": self.city_name,
                "temperature": self.temperature,
                "wind": self.wind,
                "weather_code": self.weather_code,
                "timestamp": self.timestamp
                }

    @classmethod
    def from_dict(cls, data):
        return cls (data["city_name"],
                    data["temperature"],
                    data["wind"],
                    data["weather_code"],
                    data["timestamp"]
        )




