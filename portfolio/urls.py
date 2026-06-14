from django.urls import path
from . import views

urlpatterns = [
    path('', views.index_view, name='index'),
    path('projects/', views.projetos_view, name='projects'),
    path('projects/<str:code>/', views.projeto_detail_view, name='project_detail'),
    path('making-of/', views.making_of_view, name='making_of'),

    path('tascas/', views.tasca_list, name='tasca_list'),
    path('tascas/<int:tasca_id>/', views.tasca_detail, name='tasca_detail'),
]
