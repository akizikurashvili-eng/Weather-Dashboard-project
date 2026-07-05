import json
from models import Weather, City

def save_weather(weather_list):
    data = [w.to_dict() for w in weather_list]
    with open('data/history.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def load_weather():
   try:
        with open('data/history.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
        return [Weather.from_dict(d) for d in data]
   except FileNotFoundError:
       return []
   except json.decoder.JSONDecodeError:
       print ('JSON ფაილი დაიზიანებულია')
       return []


def save_city(city_list):
    data = [c.to_dict() for c in city_list]
    with open('data/city.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)



def load_city():
    try:
        with open('data/city.json', 'r', encoding='utf-8') as f:
            data = json.load(f)

        return [City.from_dict(d) for d in data]
    except FileNotFoundError:
        return []
    except json.decoder.JSONDecodeError:
        print('JSON ფაილი დაიზიანებულია')
        return []


