from django.urls import path
from . import views

urlpatterns = [
    path('', views.index_view, name='index'),
    path('projects/', views.projetos_view, name='projects'),
    path('projects/<str:code>/', views.projeto_detail_view, name='project_detail'),
    path('socials/', views.socials_view, name='socials'),
    path('misc/', views.misc_view, name='misc'),
]
