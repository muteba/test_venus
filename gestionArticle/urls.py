from django.contrib import admin
from django.urls import path
from .import views

app_name = "gestionArticle"
urlpatterns = [
    path('', views.liste_article, name='liste_article'), 
    path('<int:pk>/', views.detail_article, name= 'detail'), 
    path('ajouter/', views.ajouter_article, name = 'ajouter_article'),
    path('modifier/<int:pk>/', views.modifier_article, name= 'modifier'),
    path('supprimer/<int:pk>/', views.supprimer_article, name='supprimer'),
]