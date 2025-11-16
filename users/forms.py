from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import CustomUser

class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'first_name', 'last_name', 'password1', 'password2', 'profile_image')

class LoginForm(AuthenticationForm):
    username = forms.CharField(label="Имя пользователя",
        widget=forms.TextInput(attrs={'placeholder': 'Введите логин', 'class': 'form-control'}))
    password = forms.CharField(label="Пароль",
        widget=forms.PasswordInput(attrs={'placeholder': 'Введите пароль', 'class': 'form-control'}))

