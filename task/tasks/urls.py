from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list_view, name='task_list_view'),
    path('tasks/new/', views.task_form_view, name='task_form_view'),
    path('tasks/<int:pk>/edit/', views.task_form_view, name='task_edit_view'),
    path('tasks/<int:pk>/delete/', views.task_delete_view, name='task_delete_view'),
    path('api/tasks/', views.task_list, name='task_list'),
    path('api/tasks/<int:pk>/', views.task_detail, name='task_detail'),
]