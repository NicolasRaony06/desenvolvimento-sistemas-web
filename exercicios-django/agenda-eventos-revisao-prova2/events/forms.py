from django import forms
from django.core.exceptions import ValidationError
from .models import Event

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'date', 'capacity', 'is_online', 'link', 'banner']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d')
        }

    def clean(self):
        is_online = self.cleaned_data.get('is_online')
        link = self.cleaned_data.get('link')

        if is_online and not link:
           self.add_error('link', "É obrigatório informar um link quando o evento for online.")

    def clean_title(self):
        title = self.cleaned_data.get('title')
        return title.strip()

    