from django.urls import path
from . import views

urlpatterns = [
    path('', views.splash, name='splash'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    
    path('home/', views.home, name='home'),
    path('buses/', views.bus_list, name='bus_list'),
    path('bus/<int:bus_id>/', views.bus_details, name='bus_details'),
]
