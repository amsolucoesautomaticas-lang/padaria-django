from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('produtos/', views.produtos, name='produtos'),
    path('encomendar/', views.encomendar, name='encomendar'),
]