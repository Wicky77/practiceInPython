from unittest.mock import patch
from django.test import TestCase
from django.urls import reverse
from .models import Book

class BookPagesTests(TestCase):
    """Проверяет главную страницу и страницу книги."""
    def setUp(self):
        self.book = Book.objects.create(title="Маленький принц", author="Антуан де Сент-Экзюпери", description="Повесть-сказка", year=1943)
    def test_home_shows_book(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Маленький принц")
    def test_book_detail_shows_information(self):
        response = self.client.get(reverse("book_detail", args=[self.book.id]))
        self.assertContains(response, "Антуан де Сент-Экзюпери")
        self.assertContains(response, "1943")
    def test_missing_book_returns_404(self):
        self.assertEqual(self.client.get(reverse("book_detail", args=[999])).status_code, 404)

class TeamTests(TestCase):
    """Проверяет добавление и удаление покемонов в сессии."""
    @patch("catalog.views.get_pokemon")
    def test_add_pokemon(self, mocked_get):
        mocked_get.return_value = {"name": "pikachu"}
        self.client.post(reverse("add_pokemon"), {"name": "Pikachu"})
        self.assertEqual(self.client.session["pokemon_team"], ["pikachu"])
    def test_delete_pokemon(self):
        session = self.client.session
        session["pokemon_team"] = ["pikachu", "bulbasaur"]
        session.save()
        self.client.post(reverse("delete_pokemon", args=["pikachu"]))
        self.assertEqual(self.client.session["pokemon_team"], ["bulbasaur"])
