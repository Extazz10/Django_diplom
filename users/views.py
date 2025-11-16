from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, views as auth_views
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import RegistrationForm, LoginForm

def registration_page(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Регистрация прошла успешно :)')
        else:
            messages.error(request, 'Исправьте ошибки в форме :(')
    else:
        form = RegistrationForm()
    return render(request, 'users/registration.html', {'form': form})


class LoginView(auth_views.LoginView):
    template_name = 'users/login.html'
    authentication_form = LoginForm

def logout_view(request):
    logout(request)
    messages.info(request, 'Вы вышли из системы!')
    return redirect('core:index')


@login_required
def profile_view(request):
    return render(request, 'users/profile.html')



