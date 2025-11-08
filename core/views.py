from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .forms import UserProfileForm
from .models import UserProfile, DailyPlan
from .utils import generate_training_program, generate_nutrition_plan
from datetime import date
from django.contrib.auth.decorators import login_required



def home_view(request):
    return render(request, 'core/home.html')

from django.contrib.auth import login

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) 
            return redirect('profile')  
    else:
        form = UserCreationForm()
    return render(request, 'core/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('profile')
    else:
        form = AuthenticationForm()
    return render(request, 'core/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def profile_view(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
    except UserProfile.DoesNotExist:
        profile = None

    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=profile)
        if form.is_valid():
            new_profile = form.save(commit=False)
            new_profile.user = request.user
            new_profile.save()
            return redirect('daily_plan')
    else:
        form = UserProfileForm(instance=profile)

    return render(request, 'core/profile.html', {'form': form})

def daily_plan_view(request):
    profile = UserProfile.objects.get(user=request.user)
    today = date.today()

    plan, created = DailyPlan.objects.get_or_create(user=request.user, date=today)

    if created:
        plan.training = generate_training_program(profile)
        plan.nutrition = generate_nutrition_plan(profile)
        plan.save()

    return render(request, 'core/daily_plan.html', {'plan': plan})