from django.db import models

class Book(models.Model):
    """Хранит сведения о книге для страницы каталога."""
    title = models.CharField("Название", max_length=200)
    author = models.CharField("Автор", max_length=150)
    description = models.TextField("Описание", blank=True)
    year = models.PositiveIntegerField("Год издания", null=True, blank=True)
    class Meta:
        verbose_name = "книга"
        verbose_name_plural = "Книги"
    def __str__(self):
        return self.title
