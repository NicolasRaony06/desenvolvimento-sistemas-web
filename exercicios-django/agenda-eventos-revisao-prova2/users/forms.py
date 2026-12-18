from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from django import forms
from django.conf import settings

User = get_user_model()

class CustomUserCreationForm(UserCreationForm):
    # email = forms.EmailField(label="Email")

    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('email',)

    def clean_email(self):
        email = self.cleaned_data.get('email').lower()
        if User.objects.filter(email__iexact=email).exists():
            return self.add_error('email', 'Este email não está disponível para cadastro.')
        return email
    


