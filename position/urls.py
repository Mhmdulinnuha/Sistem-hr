from django.urls import path
from . import views

urlpatterns = [
    path('', views.position_list, name='position_list'),
]
