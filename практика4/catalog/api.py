import requests
POKEMON_API = "https://pokeapi.co/api/v2"
DOG_API = "https://dog.ceo/api"

def get_json(url):
    """Выполняет GET-запрос и возвращает JSON."""
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()

def get_pokemon(name):
    """Получает данные покемона по имени."""
    return get_json(f"{POKEMON_API}/pokemon/{name.strip().lower()}/")

def pokemon_details(data):
    """Подготавливает характеристики покемона для HTML-шаблона."""
    return {"name": data["name"].capitalize(), "types": [x["type"]["name"] for x in data["types"]], "weight": data["weight"], "height": data["height"], "abilities": [x["ability"]["name"] for x in data["abilities"]], "stats": [{"name": x["stat"]["name"], "value": x["base_stat"]} for x in data["stats"]]}

def get_dog_breeds():
    """Возвращает список пород собак."""
    return get_json(f"{DOG_API}/breeds/list/all").get("message", {})

def get_dog_image(breed):
    """Возвращает URL случайной фотографии породы."""
    return get_json(f"{DOG_API}/breed/{breed.lower()}/images/random")["message"]
