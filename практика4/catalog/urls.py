from django.urls import path
from . import views
urlpatterns = [path("", views.home, name="home"), path("books/<int:book_id>/", views.book_detail, name="book_detail"), path("dogs/", views.dog_breeds, name="dog_breeds"), path("pokemon-team/", views.pokemon_team, name="pokemon_team"), path("pokemon-team/add/", views.add_pokemon, name="add_pokemon"), path("pokemon-team/delete/<str:name>/", views.delete_pokemon, name="delete_pokemon"), path("pokemon-team/search/", views.search_pokemon, name="search_pokemon"), path("pokemon-team/battle/", views.pokemon_battle, name="pokemon_battle")]
