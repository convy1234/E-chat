from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm, LoginForm  # Updated import
from django.contrib.auth import authenticate

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)  # Updated form name
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = SignUpForm()  # Updated form name
    return render(request, 'chatseal/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = LoginForm()
    return render(request, 'chatseal/login.html', {'form': form})

def facebook_login_redirect(request):
    return redirect('/accounts/facebook/login/')

def google_login_redirect(request):
    return redirect('/accounts/google/login/')

@login_required
def dashboard_view(request):
    return render(request, 'chatseal/dashboard.html')

def logout_view(request):
    logout(request)
    return redirect('login')



@login_required
def facebook_view(request):
    return render(request, 'chatseal/facebook.html')

@login_required
def instagram_view(request):
    return render(request, 'chatseal/instagram.html')

@login_required
def twitter_view(request):
    return render(request, 'chatseal/twitter.html')

def logout_view(request):
    logout(request)
    return redirect('login')

