from django.shortcuts import render
from django.utils import timezone
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from .models import Event
from .forms import EventForm

# Create your views here.
class EventCreateView(CreateView):
    model = Event
    form_class = EventForm
    template_name = 'event/create.html'
    # success_url=reverse_lazy('event:index')

    def get_success_url(self):
        return reverse('event:detail', kwargs={'pk': self.object.id})

class EventListView(ListView):
    model = Event
    template_name = 'event/index.html'
    context_object_name = 'events'

    def get_queryset(self):
        return Event.objects.filter(date__gte=timezone.localdate()).order_by('date')

class EventDetailView(DetailView):
    model = Event
    template_name = 'event/detail.html'

class EventUpdateView(UpdateView):
    model = Event
    form_class = EventForm
    template_name = 'event/update.html'
    success_url = reverse_lazy('event:index')

class EventDeleteView(DeleteView):
    model = Event
    template_name = 'event/delete.html'
    success_url = reverse_lazy('event:index')