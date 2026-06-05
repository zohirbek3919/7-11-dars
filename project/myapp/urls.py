from django.urls import path
from . import views

urlpatterns = [
    path('', views.kino_list, name='kino_list'),
    path('kino/<int:pk>/', views.kino_detail, name='kino_detail'),
]
