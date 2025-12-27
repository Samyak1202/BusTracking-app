from django.urls import path
from .views import live_status

urlpatterns = [
    path('live/<int:bus_id>/', live_status, name='live_status'),
]
