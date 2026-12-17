"""Практика № 1: получение информации о покемонах через PokéAPI."""
import requests
API = "https://pokeapi.co/api/v2"

def get_json(url):
    """Отправляет GET-запрос и возвращает JSON-ответ."""
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()

def show_first_twenty():
    """Выводит имена первых двадцати покемонов."""
    data = get_json(f"{API}/pokemon?limit=20")
    for number, item in enumerate(data["results"], start=1):
        print(f"{number}. {item['name']}")

def show_info(name):
    """Печатает имя, типы, вес, рост и способности покемона."""
    data = get_json(f"{API}/pokemon/{name.strip().lower()}/")
    types = [item["type"]["name"] for item in data["types"]]
    abilities = [item["ability"]["name"] for item in data["abilities"]]
    print(f"Имя: {data['name']}")
    print(f"Тип: {', '.join(types)}")
    print(f"Вес: {data['weight']}")
    print(f"Рост: {data['height']}")
    print(f"Способности: {', '.join(abilities)}")

def main():
    """Запускает консольную практику."""
    try:
        print("Первые 20 покемонов:")
        show_first_twenty()
        show_info(input("Имя покемона: "))
    except requests.RequestException:
        print("Не удалось получить данные. Проверьте интернет-соединение.")
    except KeyError:
        print("В ответе API отсутствуют нужные данные.")

if __name__ == "__main__":
    main()
