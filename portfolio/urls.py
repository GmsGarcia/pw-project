from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.index_view, name='index'),
    path('projects/', views.projetos_view, name='projects'),
    path('projects/<str:code>/', views.projeto_detail_view, name='project_detail'),

    path('about/', views.about_view, name='about'),
    path('making-of/', views.making_of_view, name='making_of'),

    path('skills/', views.skills_view, name='skills'),
    path('techs/', views.techs_view, name='techs'),
    path('courses/', views.courses_view, name='courses'),
    path('ucs/', views.ucs_view, name='ucs'),

    path('tascas/', views.tasca_list, name='tasca_list'),
    path('tascas/<int:tasca_id>/', views.tasca_detail, name='tasca_detail'),

    path('articles/', include('articles.urls')),
    path("accounts/", include("accounts.urls")),
]
