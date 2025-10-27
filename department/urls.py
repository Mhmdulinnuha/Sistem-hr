from django.urls import path
from .views import create_department, update_department, delete_department, department_list

urlpatterns = [
    path('', department_list, name="list"),
    path('create/', create_department, name="create"),
    path('update/<int:pk>/', update_department, name="update"),
    path('delete/<int:pk>/', delete_department, name="delete")
]
