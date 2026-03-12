from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class UserRegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'full_name', 'bio', 'avatar']


class UserUpdateProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'full_name', 'bio', 'avatar']
        exclude = ['is_superuser', 'data_joined', 'password1', 'password2']

