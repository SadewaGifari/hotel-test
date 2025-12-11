from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('api/booking', views.api_reservation, name='api_booking'),
]