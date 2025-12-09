from django.db import models

# 1. Автор
class Author(models.Model):
    full_name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    photo = models.ImageField(upload_to="authors/", blank=True, null=True)

    def __str__(self):
        return self.full_name


# 2. Категория (жанр, тип и т.д.)
class Category(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


# 3. Книга
class Book(models.Model):
    title = models.CharField(max_length=150)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="books")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.TextField()

    def __str__(self):
        return self.title

