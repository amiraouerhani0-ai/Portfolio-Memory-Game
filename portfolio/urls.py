from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('about/', views.about, name='about'),
    path('projets/', views.projets, name='projets'),
    path('memory-game/', views.memory_game, name='memory_game'),
    path('contact/', views.contact, name='contact'),
]