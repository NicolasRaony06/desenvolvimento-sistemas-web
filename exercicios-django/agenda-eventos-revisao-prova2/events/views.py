from django.shortcuts import render
from django.utils import timezone
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView
from .models import Event
from .forms import EventForm

# Create your views here.
class EventRegisterView(CreateView):
    model = Event
    form_class = EventForm
    template_name = 'event/register.html'
    success_url=reverse_lazy('event:index')

class EventListView(ListView):
    model = Event
    template_name = 'event/index.html'
    context_object_name = 'events'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['events'] = Event.objects.filter(date__gte=timezone.localdate()).order_by('date')

        return context
