from django.urls import path
from .views import salutation

urlpatterns = [
    path('', salutation),
]