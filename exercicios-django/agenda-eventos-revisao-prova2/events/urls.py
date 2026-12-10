from django.urls import path
from django.http import HttpResponse
from .views import EventRegisterView

app_name = 'event'

urlpatterns = [
    path('register/', EventRegisterView.as_view(), name="register"),
]
