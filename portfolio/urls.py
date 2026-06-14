from django.urls import path
from . import views
from . import tascas_views 

urlpatterns = [
    path('', views.index_view, name='index'),
    path('projects/', views.projetos_view, name='projects'),
    path('projects/<str:code>/', views.projeto_detail_view, name='project_detail'),
    path('exteral-api/', views.external_api_view, name='external_api'),


    path("tascas/",                  tascas_views.tascas_list,  name="tascas_list"),
    path("tascas/<int:tasca_id>/",   tascas_views.tasca_detail, name="tasca_detail"),
    path("tascas/<int:tasca_id>/edit/",   tascas_views.tasca_edit,   name="tasca_edit"),
    path("tascas/<int:tasca_id>/delete/", tascas_views.tasca_delete, name="tasca_delete"),
]
