import time
import functools

def retry(times=3, delay=2):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"ცდა {attempt}/{times} ჩავარდა: {e}")
                    if attempt < times:
                        time.sleep(delay)
                    else:
                        print("ყველა ცდა ამოიწურა.")
                        raise
        return wrapper
    return decorator


def cache(minutes=10):
    cached_data = {}

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            key = str(args) + str(kwargs)
            now = time.time()

            if key in cached_data:
                result, timestamp = cached_data[key]
                if now - timestamp < minutes * 60:
                    print(f"მონაცემები {key}-ზე განახლდა")
                    return result

            result = func(*args, **kwargs)
            cached_data[key] = (result, now)
            return result

        return wrapper

    return decorator


def validate_city_name(func):
    @functools.wraps(func)
    def wrapper(city_name, *args, **kwargs):
        if not city_name or not city_name.strip():
            raise ValueError("ქალაქის სახელი არ შეიძლება იყოს ცარიელი.")
        if len(city_name.strip()) < 2:
            raise ValueError("ქალაქის სახელი მინიმუმ 2 სიმბოლოსგან უნდა შედგებოდეს.")
        if not city_name.replace(" ", "").isalpha():
            raise ValueError(f"'{city_name}' არასწორი სახელია. გამოიყენეთ მხოლოდ ასოები.")
        return func(city_name, *args, **kwargs)
    return wrapper