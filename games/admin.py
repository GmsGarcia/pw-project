from django.contrib import admin
from .models import (
    Game, Category, Developer, Publisher,
    Platform, Engine, AgeRating, Region, APIKey
)

@admin.register(APIKey)
class APIKeyAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "key", "is_active", "expiration_date", "created_at")
    list_filter = ("is_active", "expiration_date", "created_at")
    search_fields = ("name", "key")
    readonly_fields = ("key", "created_at")

# =========================
# INLINES (for better UX)
# =========================

class GameInline(admin.TabularInline):
    model = Game
    extra = 0
    fields = ("name", "release_date")
    show_change_link = True


# =========================
# DEVELOPERS
# =========================

@admin.register(Developer)
class DeveloperAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)
    inlines = [GameInline]


# =========================
# PUBLISHERS
# =========================

@admin.register(Publisher)
class PublisherAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


# =========================
# CATEGORY
# =========================

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


# =========================
# PLATFORM
# =========================

@admin.register(Platform)
class PlatformAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


# =========================
# ENGINE
# =========================

@admin.register(Engine)
class EngineAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


# =========================
# AGE RATING
# =========================

@admin.register(AgeRating)
class AgeRatingAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


# =========================
# REGION
# =========================

@admin.register(Region)
class RegionAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


# =========================
# GAME (MAIN DASHBOARD)
# =========================

@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "release_date",
        "developer",
        "publisher",
        "engine",
        "age_rating",
    )

    list_filter = (
        "release_date",
        "developer",
        "publisher",
        "engine",
        "age_rating",
        "categories",
        "platforms",
        "regions",
    )

    search_fields = ("name",)

    autocomplete_fields = (
        "developer",
        "publisher",
        "engine",
        "age_rating",
    )

    filter_horizontal = (
        "categories",
        "platforms",
        "regions",
    )
