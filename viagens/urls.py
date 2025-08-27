from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name ='home'),
    path('viagem/<int:id>/', views.viagem_detalhe, name='viagem_detalhe'),
    path('pesquisa/', views.pesquisar_viagens, name='pesquisar_viagens'),
]