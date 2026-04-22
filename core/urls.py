
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('home/', views.home),
    path('produtos/', views.produtos),
    path('pedidos/', views.pedidos),
    path('login/', views.login_view),
    path('register/', views.register),
]
