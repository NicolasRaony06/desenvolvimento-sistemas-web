from django.urls import path
from django.http import HttpResponse
from .views import EventCreateView, EventListView, EventDetailView, EventUpdateView, EventDeleteView

app_name = 'event'

urlpatterns = [
    path('', EventListView.as_view(), name="index"),
    path('new/', EventCreateView.as_view(), name="create"),
    path('detail/<int:pk>/', EventDetailView.as_view(), name="detail"),
    path('edit/<int:pk>/', EventUpdateView.as_view(), name='update'),
    path('delete/<int:pk>/', EventDeleteView.as_view(), name='delete'),
]
