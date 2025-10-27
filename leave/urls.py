from django.urls import path
from . import views

urlpatterns = [
    path('', views.leave_list, name='leave_list'),
]
