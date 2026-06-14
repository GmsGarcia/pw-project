from django.urls import path
from . import views

urlpatterns = [
    path('', views.index_view, name='index'),
    path('projects/', views.projetos_view, name='projects'),
    path('projects/<str:code>/', views.projeto_detail_view, name='project_detail'),
    path('exteral-api/', views.external_api_view, name='external_api'),
]
