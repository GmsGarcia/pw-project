from ninja import NinjaAPI
from ninja.pagination import paginate, PageNumberPagination
from ninja.security import APIKeyHeader
from .models import Game, Developer, Publisher, Engine, Platform, AgeRating, Category, Region, APIKey
from .schemas import GameIn, GameOut, DeveloperIn, DeveloperOut, PublisherIn, PublisherOut, EngineIn, EngineOut, PlatformDetail, AgeRatingDetail, CategoryDetail, RegionDetail, ErrorSchema
from typing import List
from django.shortcuts import get_object_or_404
from datetime import date

api = NinjaAPI(
    title="API RESTful de Videojogos",
    description="""API para consultar e gerir uma base de dados
    de videojogos, desenvolvedoras e distribuidoras com
    operaÃ§Ãµes completas sobre os dados""",
    version="1.0.0"
)

class AuthAPIKey(APIKeyHeader):
    # O nome do cabe‡alho HTTP onde a chave ser  enviada
    param_name = "X-API-Key"

    def authenticate(self, request, key):
        try:
            # Procura a chave na base de dados
            api_key = APIKey.objects.get(key=key)
            # Usa o m‚todo que cri mos no modelo para validar estado e data
            if api_key.is_valid():
                return api_key.name
        except APIKey.DoesNotExist:
            pass
        return None  # Se retornar None, o Ninja devolve erro 401 Unauthorized

#
# games
#
@api.get(
    "games/",
    response={200: List[GameOut]},
    tags=["Games"],
    description="List all games. Sort by name or release_date (prefix with - for descending). Filter by name, developer, platform, category, region.",
)
@paginate(PageNumberPagination, page_size=10)
def list_all_games(
    request,
    sort: str = None,
    name: str = None,
    developer: str = None,
    publisher: str = None,
    engine: str = None,
    age_rating: str = None,
    platform: str = None,
    category: str = None,
    region: str = None,
    release_date_from: date = None,
    release_date_to: date = None,
    **kwargs,
):
    games = Game.objects.all() \
        .select_related("developer", "publisher", "engine", "age_rating") \
        .prefetch_related("categories", "platforms", "regions")

    # --- filters ---
    if name:
        games = games.filter(name__icontains=name)
    if developer:
        games = games.filter(developer__name__icontains=developer)
    if publisher:
        games = games.filter(publisher__name__icontains=publisher)
    if engine:
        games = games.filter(engine__name__icontains=engine)
    if age_rating:
        games = games.filter(age_rating__name__icontains=age_rating)
    if platform:
        games = games.filter(platforms__name__icontains=platform)
    if category:
        games = games.filter(categories__name__icontains=category)
    if region:
        games = games.filter(regions__name__icontains=region)
    if release_date_from:
        games = games.filter(release_date__gte=release_date_from)
    if release_date_to:
        games = games.filter(release_date__lte=release_date_to)

    # --- sort ---
    VALID_SORT_FIELDS = {"name", "release_date", "-name", "-release_date"}
    if sort in VALID_SORT_FIELDS:
        games = games.order_by(sort)  # fix: reassign

    return games.distinct()

@api.get(
    "games/{game_id}/",
    response={200:GameOut, 404:ErrorSchema},
    tags=["Games"],
    description="Return specified game",
)
def get_game_by_id(request, game_id: int):
    return 200, get_object_or_404(Game, id=game_id)

@api.post(
    "games/",
    response={201:GameOut, 400:ErrorSchema},
    tags=["Games"],
    description="Post game",
    auth=ApiKeyAuth()
)
def post_game(request, data: GameIn):
    game = Game.objects.create(
        name=data.name,
        release_date=data.release_date,
        developer_id=data.developer_id,
        publisher_id=data.publisher_id,
        engine_id=data.engine_id,
        age_rating_id=data.age_rating_id,
    )

    game.categories.set(data.categories_ids)
    game.platforms.set(data.platforms_ids)
    game.regions.set(data.regions_ids)

    return 201, game

@api.put(
    "games/{game_id}/",
    response={200:GameOut, 400:ErrorSchema, 404:ErrorSchema},
    tags=["Games"],
    description="Put game",
    auth=ApiKeyAuth()
)
def put_game_by_id(request, game_id: int, data: GameIn):
    game = get_object_or_404(Game, id=game_id)

    # ---- FK fields ----
    game.name = data.name
    game.release_date = data.release_date
    game.developer_id = data.developer_id
    game.publisher_id = data.publisher_id
    game.engine_id = data.engine_id
    game.age_rating_id = data.age_rating_id

    game.save()

    # ---- M2M fields ----
    game.categories.set(data.categories_ids)
    game.platforms.set(data.platforms_ids)
    game.regions.set(data.regions_ids)

    return 200, game

@api.delete(
    "games/{game_id}/",
    response={204:None, 404:ErrorSchema},
    tags=["Games"],
    description="Delete game",
    auth=ApiKeyAuth()
)
def delete_game_by_id(request, game_id: int):
    game = get_object_or_404(Game, id=game_id)
    game.delete()

    return 204, None

#
# developer
#
@api.get(
    "developers/",
    response={200: List[DeveloperOut]},
    tags=["Developers"],
    description="List all developers. Sort by name (prefix with - for descending). Filter by name.",
)
@paginate(PageNumberPagination, page_size=10)
def list_all_developers(
    request,
    sort: str = None,
    name: str = None,
):
    devs = Developer.objects.all()

    # --- filters ---
    if name:
        devs = devs.filter(name__icontains=name)

    # --- sort ---
    VALID_SORT_FIELDS = {"name", "-name"}
    if sort in VALID_SORT_FIELDS:
        devs = devs.order_by(sort)

    return devs.distinct()

@api.get(
    "developers/{developer_id}/",
    response={200:DeveloperOut, 404:ErrorSchema},
    tags=["Developers"],
    description="Return specified developer",
)
def get_developer_by_id(request, developer_id: int):
    return 200, get_object_or_404(Developer, id=developer_id)

@api.post(
    "developers/",
    response={201:DeveloperOut, 400:ErrorSchema},
    tags=["Developers"],
    description="Post developer",
    auth=ApiKeyAuth()
)
def post_developer(request, data: DeveloperIn):
    dev = Developer.objects.create(
        name=data.name,
    )

    return 201, dev

@api.put(
    "developers/{developer_id}/",
    response={200:DeveloperOut, 400:ErrorSchema, 404:ErrorSchema},
    tags=["Developers"],
    description="Put developer",
    auth=ApiKeyAuth()
)
def put_developer_by_id(request, developer_id: int, data: DeveloperIn):
    dev = get_object_or_404(Developer, id=developer_id)

    dev.name = data.name
    dev.save()

    return 200, dev

@api.delete(
    "developers/{developer_id}/",
    response={204:None, 404:ErrorSchema},
    tags=["Developers"],
    description="Delete developer",
    auth=ApiKeyAuth()
)
def delete_developer_by_id(request, developer_id: int):
    dev = get_object_or_404(Developer, id=developer_id)
    dev.delete()

    return 204, None

#
# publisher
#
@api.get(
    "publishers/",
    response={200: List[PublisherOut]},
    tags=["Publishers"],
    description="List all publishers. Sort by name (prefix with - for descending). Filter by name.",
)
@paginate(PageNumberPagination, page_size=10)
def list_all_publishers(
    request,
    sort: str = None,
    name: str = None,
):
    pubs = Publisher.objects.all()

    # --- filters ---
    if name:
        pubs = pubs.filter(name__icontains=name)

    # --- sort ---
    VALID_SORT_FIELDS = {"name", "-name"}
    if sort in VALID_SORT_FIELDS:
        pubs = pubs.order_by(sort)

    return pubs.distinct()

@api.get(
    "publishers/{publisher_id}/",
    response={200:PublisherOut, 404:ErrorSchema},
    tags=["Publishers"],
    description="Return specified publisher",
)
def get_publisher_by_id(request, publisher_id: int):
    return 200, get_object_or_404(Publisher, id=publisher_id)

@api.post(
    "publishers/",
    response={201:PublisherOut, 400:ErrorSchema},
    tags=["Publishers"],
    description="Post publisher",
    auth=ApiKeyAuth()
)
def post_publisher(request, data: PublisherIn):
    pub = Publisher.objects.create(
        name=data.name,
    )

    return 201, pub

@api.put(
    "publishers/{publisher_id}/",
    response={200:PublisherOut, 400:ErrorSchema, 404:ErrorSchema},
    tags=["Publishers"],
    description="Put publisher",
    auth=ApiKeyAuth()
)
def put_publisher_by_id(request, publisher_id: int, data: PublisherIn):
    pub = get_object_or_404(Publisher, id=publisher_id)

    pub.name = data.name
    pub.save()

    return 200, pub

@api.delete(
    "publishers/{publisher_id}/",
    response={204:None, 404:ErrorSchema},
    tags=["Publishers"],
    description="Delete publisher",
    auth=ApiKeyAuth()
)
def delete_publisher_by_id(request, publisher_id: int):
    pub = get_object_or_404(Publisher, id=publisher_id)
    pub.delete()

    return 204, None

#
# engine
#
@api.get(
    "engines/",
    response={200: List[EngineOut]},
    tags=["Engines"],
    description="List all engines. Sort by name (prefix with - for descending). Filter by name.",
)
@paginate(PageNumberPagination, page_size=10)
def list_all_engines(
    request,
    sort: str = None,
    name: str = None,
):
    engs = Engine.objects.all()

    # --- filters ---
    if name:
        engs = engs.filter(name__icontains=name)

    # --- sort ---
    VALID_SORT_FIELDS = {"name", "-name"}
    if sort in VALID_SORT_FIELDS:
        engs = engs.order_by(sort)

    return engs.distinct()

@api.get(
    "engines/{engine_id}/",
    response={200:EngineOut, 404:ErrorSchema},
    tags=["Engines"],
    description="Return specified engine",
)
def get_engines_by_id(request, engine_id: int):
    return 200, get_object_or_404(Engine, id=engine_id)

@api.post(
    "engines/",
    response={201:EngineOut, 400:ErrorSchema},
    tags=["Engines"],
    description="Post engine",
    auth=ApiKeyAuth()
)
def post_engine(request, data: EngineIn):
    eng = Engine.objects.create(
        name=data.name,
    )

    return 201, eng

@api.put(
    "engines/{engine_id}/",
    response={200:EngineOut, 400:ErrorSchema, 404:ErrorSchema},
    tags=["Engines"],
    description="Put engine",
    auth=ApiKeyAuth()
)
def put_engine_by_id(request, engine_id: int, data: EngineIn):
    eng = get_object_or_404(Engine, id=engine_id)

    eng.name = data.name
    eng.save()

    return 200, eng

@api.delete(
    "engines/{engine_id}/",
    response={204:None, 404:ErrorSchema},
    tags=["Engines"],
    description="Delete engine",
    auth=ApiKeyAuth()
)
def delete_engine_by_id(request, engine_id: int):
    eng = get_object_or_404(Engine, id=engine_id)
    eng.delete()

    return 204, None

#
# static
#
@api.get(
    "platforms/",
    response={200:List[PlatformDetail]},
    tags=["Platforms"],
    description="List all platforms",
)
def list_all_platforms(request):
    return 200, Platform.objects.all()

@api.get(
    "age-ratings/",
    response={200:List[AgeRatingDetail]},
    tags=["Age Ratings"],
    description="List all age ratings",
)
def list_all_age_ratings(request):
    return 200, AgeRating.objects.all()

@api.get(
    "categories/",
    response={200:List[CategoryDetail]},
    tags=["Categories"],
    description="List all categories",
)
def list_all_categories(request):
    return 200, Category.objects.all()

@api.get(
    "regions/",
    response={200:List[RegionDetail]},
    tags=["Regions"],
    description="List all regions",
)
def list_all_regions(request):
    return 200, Region.objects.all()
