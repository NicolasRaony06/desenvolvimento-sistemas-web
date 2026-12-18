from django.db import transaction
from django.shortcuts import render, redirect
from django.utils import timezone
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .models import Event
from .forms import EventForm, TicketFormSet

# Create your views here.

class TicketFormSetMixin:
    def get_formset(self):
        if self.request.method == 'POST':
            return TicketFormSet(self.request.POST, instance=self.object)
        return TicketFormSet(instance=self.object)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["formset"] = self.get_formset()

        return context

    def form_valid(self, form):
        formset = self.get_formset()
        if not formset.is_valid():
            return self.form_invalid(form)

        with transaction.atomic():
            self.object = form.save()
            formset.instance = self.object
            formset.save()
        return redirect(self.get_success_url())

class AuthorRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        obj = self.get_object()
        return self.request.user == obj.author
    
class EventCreateView(LoginRequiredMixin, TicketFormSetMixin, CreateView):
    model = Event
    form_class = EventForm
    template_name = 'event/create.html'
    # success_url=reverse_lazy('event:index')

    def get_success_url(self):
        return reverse('event:detail', kwargs={'pk': self.object.id})

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)
    
class EventListView(ListView):
    model = Event
    template_name = 'event/index.html'
    context_object_name = 'events'

    def get_queryset(self):
        return Event.objects.filter(date__gte=timezone.localdate()).order_by('date')

class EventDetailView(DetailView):
    model = Event
    template_name = 'event/detail.html'

class EventUpdateView(LoginRequiredMixin, AuthorRequiredMixin, TicketFormSetMixin, UpdateView):
    model = Event
    form_class = EventForm
    template_name = 'event/update.html'
    success_url = reverse_lazy('event:index')

class EventDeleteView(LoginRequiredMixin, AuthorRequiredMixin, DeleteView):
    model = Event
    template_name = 'event/delete.html'
    success_url = reverse_lazy('event:index')