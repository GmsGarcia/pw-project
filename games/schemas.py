from ninja import Schema
from datetime import date

class AgeRatingDetail(Schema):
    id: int
    name: str

class CategoryDetail(Schema):
    id: int
    name: str

class PlatformDetail(Schema):
    id: int
    code: str
    name: str

class RegionDetail(Schema):
    id: int
    code: str
    name: str

# ---

class DeveloperIn(Schema):
    name: str

class DeveloperOut(Schema):
    id: int
    name: str

class PublisherIn(Schema):
    name: str

class PublisherOut(Schema):
    id: int
    name: str

class EngineIn(Schema):
    name: str

class EngineOut(Schema):
    id: int
    name: str

class GameIn(Schema):
    name: str
    release_date: date
    developer_id: int
    publisher_id: int
    engine_id: int | None = None
    age_rating_id: int | None = None
    categories_ids: list[int] = []
    platforms_ids: list[int] = []
    regions_ids: list[int] = []

class GameOut(Schema):
    id: int
    name: str
    release_date: date
    developer: DeveloperOut
    publisher: PublisherOut
    engine: EngineOut | None
    age_rating: AgeRatingDetail | None
    categories: list[CategoryDetail] = []
    platforms: list[PlatformDetail] = []
    regions: list[RegionDetail] = []

    @staticmethod
    def resolve_categories(obj) -> list:
        return list(obj.categories.all())

    @staticmethod
    def resolve_platforms(obj) -> list:
        return list(obj.platforms.all())

    @staticmethod
    def resolve_regions(obj) -> list:
        return list(obj.regions.all())

class ErrorSchema(Schema):
    detail: str
