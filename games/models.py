from django.db import models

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


