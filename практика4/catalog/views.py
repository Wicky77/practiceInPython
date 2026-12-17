from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from requests.exceptions import RequestException
from .api import get_dog_breeds, get_dog_image, get_pokemon, pokemon_details
from .models import Book

def home(request):
    """Отображает список книг."""
    return render(request, "catalog/home.html", {"books": Book.objects.all().order_by("title")})

def book_detail(request, book_id):
    """Находит книгу и отображает шаблон book_detail.html."""
    book = get_object_or_404(Book, pk=book_id)
    return render(request, "catalog/book_detail.html", {"book": book})

def dog_breeds(request):
    """Показывает породы и фотографии собак, выбранных через форму."""
    breeds, photos, error = {}, [], ""
    try:
        breeds = get_dog_breeds()
        if request.method == "POST":
            names = [x.strip().lower() for x in request.POST.get("breeds", "").split(",") if x.strip()]
            for name in names:
                if name not in breeds:
                    messages.error(request, f"Порода «{name}» не найдена.")
                    continue
                try:
                    photos.append({"breed": name, "url": get_dog_image(name)})
                except RequestException:
                    messages.error(request, f"Не удалось получить фото: {name}.")
    except RequestException:
        error = "Dog API временно недоступен. Попробуйте позже."
    return render(request, "catalog/dogs.html", {"breeds": sorted(breeds), "photos": photos, "error": error})

def pokemon_team(request):
    """Отображает команду покемонов, сохранённую в сессии."""
    team, details, error = request.session.get("pokemon_team", []), [], ""
    for name in team:
        try:
            details.append(pokemon_details(get_pokemon(name)))
        except RequestException:
            error = "Не удалось загрузить данные из PokéAPI."
            break
    return render(request, "catalog/pokemon_team.html", {"team": details, "error": error})

def add_pokemon(request):
    """Добавляет покемона, если его ещё нет в команде."""
    if request.method != "POST": return redirect("pokemon_team")
    name = request.POST.get("name", "").strip().lower()
    team = request.session.get("pokemon_team", [])
    if not name:
        messages.error(request, "Введите имя покемона.")
    elif name in team:
        messages.info(request, "Этот покемон уже есть в команде.")
    else:
        try:
            get_pokemon(name)
            team.append(name)
            request.session["pokemon_team"] = team
            messages.success(request, f"Покемон {name} добавлен.")
        except RequestException:
            messages.error(request, "Покемон не найден или API недоступен.")
    return redirect("pokemon_team")

def delete_pokemon(request, name):
    """Удаляет покемона из команды."""
    if request.method == "POST":
        team = request.session.get("pokemon_team", [])
        if name.lower() in team:
            team.remove(name.lower())
            request.session["pokemon_team"] = team
            messages.success(request, f"Покемон {name} удалён.")
    return redirect("pokemon_team")

def search_pokemon(request):
    """Ищет покемона по имени и показывает его характеристики."""
    name, pokemon, error = request.GET.get("name", "").strip().lower(), None, ""
    if name:
        try: pokemon = pokemon_details(get_pokemon(name))
        except RequestException: error = "Покемон не найден или API недоступен."
    return render(request, "catalog/pokemon_search.html", {"name": name, "pokemon": pokemon, "error": error})

def pokemon_battle(request):
    """Проводит условный бой по сумме базовых характеристик покемонов."""
    first = second = None
    winner = error = ""
    if request.method == "POST":
        try:
            first = pokemon_details(get_pokemon(request.POST.get("first", "")))
            second = pokemon_details(get_pokemon(request.POST.get("second", "")))
            power1 = sum(x["value"] for x in first["stats"])
            power2 = sum(x["value"] for x in second["stats"])
            winner = first["name"] if power1 > power2 else second["name"] if power2 > power1 else "Ничья"
        except (RequestException, KeyError, ValueError):
            error = "Проверьте имена покемонов и доступность PokéAPI."
    return render(request, "catalog/pokemon_battle.html", {"first": first, "second": second, "winner": winner, "error": error})
