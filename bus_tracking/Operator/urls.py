from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.operator_signup, name='operator_signup'),
    path('login/', views.operator_login, name='operator_login'),
    path('logout/', views.operator_logout, name='operator_logout'),

    path('dashboard/', views.dashboard, name='dashboard'),
    path('add-bus/', views.add_bus, name='add_bus'),
    path('update-status/<int:bus_id>/', views.update_status, name='update_status'),
    path('delete-bus/<int:bus_id>/', views.delete_bus, name='delete_bus'),
]

