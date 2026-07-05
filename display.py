from models import Weather, City

def display_weather(weather: Weather):
    weather_icons = {
        0: "☀️  მზიანი",
        1: "🌤️  ნაწილობრივ მზიანი",
        2: "⛅  ღრუბლიანი",
        3: "☁️  მოღრუბლული",
        45: "🌫️  ნისლი",
        61: "🌧️  წვიმა",
        71: "❄️  თოვლი",
        95: "⛈️  ჭექა-ქუხილი"
    }
    condition = weather_icons.get(weather.weather_code, "🌡️  უცნობი")

    print("\n" + "="*40)
    print(f"  🏙️  {weather.city_name}")
    print("="*40)
    print(f"  🌡️  ტემპერატურა : {weather.temperature}°C")
    print(f"  💨  ქარი        : {weather.wind} კმ/სთ")
    print(f"  {condition}")
    print(f"  🕐  დრო         : {weather.timestamp}")
    print("="*40 + "\n")


def display_multiple_weather(weather_list: list):
    print(f"\n🌍 {len(weather_list)} ქალაქის ამინდი:\n")
    for weather in weather_list:
        display_weather(weather)


def display_history(weather_list: list):
    if not weather_list:
        print("\n📭 ისტორია ცარიელია.\n")
        return
    print(f"\n📋 ამინდის ისტორია ({len(weather_list)} ჩანაწერი):\n")
    for i, weather in enumerate(weather_list, 1):
        print(f"  {i}. {weather.city_name} | {weather.temperature}°C | "
              f"{weather.wind} კმ/სთ | {weather.timestamp}")
    print()


def display_cities(city_list: list):
    if not city_list:
        print("\n📭 ქალაქების სია ცარიელია.\n")
        return
    print(f"\n🏙️  შენახული ქალაქები ({len(city_list)}):\n")
    for i, city in enumerate(city_list, 1):
        print(f"  {i}. {city.name}")
    print()