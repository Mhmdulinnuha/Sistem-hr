from django.urls import path
from . import views

urlpatterns = [
    path('', views.employeeleave_list, name='employeeleave_list'),
]
