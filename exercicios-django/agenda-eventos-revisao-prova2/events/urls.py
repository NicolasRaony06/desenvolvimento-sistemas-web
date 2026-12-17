from django.urls import path
from django.http import HttpResponse
from .views import EventRegisterView, EventListView

app_name = 'event'

urlpatterns = [
    path('', EventListView.as_view(), name="index"),
    path('register/', EventRegisterView.as_view(), name="register"),
]
