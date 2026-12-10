from django.shortcuts import render
from django.views.generic import CreateView
from .models import Event
from .forms import EventForm

# Create your views here.
class EventRegisterView(CreateView):
    model = Event
    form_class = EventForm
    template_name = 'event/register.html'