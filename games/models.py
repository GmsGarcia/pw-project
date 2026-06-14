from django.utils import timezone
from django.db import models
import secrets

def generate_api_key():
    # Gera uma chave segura e aleat¢ria
    return secrets.token_urlsafe(32)

class APIKey(models.Model):
    name = models.CharField(max_length=100, help_text="Nome de quem vai usar a chave")
    key = models.CharField(max_length=255, unique=True, default=generate_api_key)
    is_active = models.BooleanField(default=True)
    expiration_date = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {'Ativa' if self.is_active else 'Inativa'}"

    def is_valid(self):
        # Verifica se a chave est  ativa e se ainda nÆo expirou
        return self.is_active and self.expiration_date > timezone.now()

# core entities
class Developer(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Publisher(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Engine(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

# content entities
class Category(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Platform(models.Model):
    code = models.CharField(max_length=10)
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Region(models.Model):
    code = models.CharField(max_length=10)
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

# metadate entities
class AgeRating(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


# main entity
class Game(models.Model):
    name = models.CharField(max_length=50)
    release_date = models.DateField()

    # 1:n
    developer = models.ForeignKey(
        Developer,
        on_delete=models.CASCADE,
        related_name="games"
    )

    publisher = models.ForeignKey(
        Publisher,
        on_delete=models.CASCADE,
        related_name="games"
    )

    engine = models.ForeignKey(
        Engine,
        null=True,
        on_delete=models.SET_NULL,
        related_name="games"
    )

    age_rating = models.ForeignKey(
        AgeRating,
        null=True,
        on_delete=models.SET_NULL,
        related_name="games"
    )

    # n:n
    categories = models.ManyToManyField(
        Category,
        related_name="games"
    )

    platforms = models.ManyToManyField(
        Platform,
        related_name="games"
    )

    regions = models.ManyToManyField(
        Region,
        related_name="games"
    )
    def __str__(self):
        return self.name


