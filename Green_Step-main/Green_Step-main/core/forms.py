import re
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from .models import Profile

class ExtendedRegisterForm(UserCreationForm):
    department = forms.ChoiceField(
        choices=Profile.DEPARTMENTS,
        widget=forms.Select(attrs={
            'class': 'w-full border-2 border-slate-200 p-4 rounded-xl font-bold focus:border-green-500 outline-none'
        })
    )

    class Meta(UserCreationForm.Meta):
        fields = UserCreationForm.Meta.fields + ('email',)

    def clean_username(self):
        
        username = self.cleaned_data.get('username')

        if username:
           
            if len(username) < 3:
                raise ValidationError("Username must be at least 3 characters long.")

           
            if not re.match(r'^[a-zA-Z0-9_]+$', username):
                raise ValidationError("Username can only contain letters, numbers, and underscores.")

            
            reserved_names = ['admin', 'root', 'manager', 'support', 'system', 'superuser']
            if username.lower() in reserved_names:
                raise ValidationError("This username is reserved by the system.")

        
        return username