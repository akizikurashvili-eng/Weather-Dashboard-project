import asyncio
from api import get_weather, get_weather_multiple, get_coordinates
from storage import save_weather, load_weather, save_city, load_city
from display import display_weather, display_multiple_weather, display_history, display_cities


def print_menu():
    print("\n" + "="*40)
    print("       🌤️  Weather Dashboard")
    print("="*40)
    print("  1. ქალაქის ამინდის ნახვა")
    print("  2. რამდენიმე ქალაქის ამინდი")
    print("  3. ამინდის ისტორია")
    print("  4. ქალაქების სია")
    print("  5. ქალაქის დამატება")
    print("  6. ქალაქის წაშლა")
    print("  7. შენახული ქალაქების ამინდი")
    print("  0. გასვლა")
    print("="*40)


async def main():
    history = load_weather()
    cities = load_city()

    while True:
        print_menu()
        choice = input("აირჩიეთ: ").strip()

        if choice == "1":
            city_name = input("შეიყვანეთ ქალაქის სახელი: ").strip()
            try:
                weather = await get_weather(city_name)
                display_weather(weather)
                history.append(weather)
                save_weather(history)
            except Exception as e:
                print(f"\n❌ შეცდომა: {e}\n")

        elif choice == "2":
            city_names = input("შეიყვანეთ ქალაქები (მძიმით): ").strip()
            city_list = [c.strip() for c in city_names.split(",")]
            try:
                weather_list = await get_weather_multiple(city_list)
                display_multiple_weather(weather_list)
                history.extend(weather_list)
                save_weather(history)
            except Exception as e:
                print(f"\n❌ შეცდომა: {e}\n")

        elif choice == "3":
            display_history(history)

        elif choice == "4":
            display_cities(cities)

        elif choice == "5":
            city_name = input("დასამატებელი ქალაქის სახელი: ").strip()
            try:
                city = await get_coordinates(city_name)
                cities.append(city)
                save_city(cities)
                print(f"\n✅ '{city.name}' დაემატა სიაში.\n")
            except Exception as e:
                print(f"\n❌ შეცდომა: {e}\n")

        elif choice == "6":
            display_cities(cities)
            if cities:
                try:
                    index = int(input("წასაშლელი ქალაქის ნომერი: ")) - 1
                    if 0 <= index < len(cities):
                        removed = cities.pop(index)
                        save_city(cities)
                        print(f"\n✅ '{removed.name}' წაიშალა სიიდან.\n")
                    else:
                        print("\n❌ არასწორი ნომერი.\n")
                except ValueError:
                    print("\n❌ გთხოვთ შეიყვანოთ რიცხვი.\n")
        elif choice == "7":
            if not cities:
                print("\n📭 ქალაქების სია ცარიელია. ჯერ დაამატეთ ქალაქები.\n")
            else:
                city_names = [city.name for city in cities]
                try:
                    weather_list = await get_weather_multiple(city_names)
                    display_multiple_weather(weather_list)
                    history.extend(weather_list)
                    save_weather(history)
                except Exception as e:
                    print(f"\n❌ შეცდომა: {e}\n")

        elif choice == "0":
            print("\n👋 ნახვამდის!\n")
            break

        else:
            print("\n❌ არასწორი არჩევანი, სცადეთ თავიდან.\n")


        if not cities:
            print("\n📭 ქალაქების სია ცარიელია. ჯერ დაამატეთ ქალაქები.\n")
        else:
            city_names = [city.name for city in cities]
            try:
                weather_list = await get_weather_multiple(city_names)
                display_multiple_weather(weather_list)
                history.extend(weather_list)
                save_weather(history)
            except Exception as e:
                print(f"\n❌ შეცდომა: {e}\n")


if __name__ == "__main__":
    asyncio.run(main())