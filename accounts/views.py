from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import HomeownerSignupForm, MaidSignupForm, MaidProfileForm, UserProfileForm
from .models import MaidProfile

def home_view(request):
    maids = MaidProfile.objects.filter(available=True).select_related('user')[:6]
    return render(request, 'home.html', {'maids': maids})

def signup_choice(request):
    return render(request, 'accounts/signup_choice.html')

def homeowner_signup(request):
    if request.method == 'POST':
        form = HomeownerSignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Welcome! Your homeowner account is ready.')
            return redirect('home')
    else:
        form = HomeownerSignupForm()
    return render(request, 'accounts/signup.html', {'form': form, 'role': 'Home Owner'})

def maid_signup(request):
    if request.method == 'POST':
        form = MaidSignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Welcome! Your maid profile is ready.')
            return redirect('maid_dashboard')
    else:
        form = MaidSignupForm()
    return render(request, 'accounts/signup.html', {'form': form, 'role': 'Home Maid'})

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            if user.role == 'maid':
                return redirect('maid_dashboard')
            return redirect('home')
        messages.error(request, 'Invalid username or password.')
    return render(request, 'accounts/login.html')

def logout_view(request):
    logout(request)
    return redirect('home')

@login_required
def maid_dashboard(request):
    if request.user.role != 'maid':
        return redirect('home')
    profile = request.user.maid_profile
    bookings = request.user.maid_bookings.all().order_by('-created_at')[:10]
    stats = {
        'total': bookings.count(),
        'pending': request.user.maid_bookings.filter(status='pending').count(),
        'completed': request.user.maid_bookings.filter(status='completed').count(),
        'earnings': sum(b.total_price for b in request.user.maid_bookings.filter(status='completed')),
    }
    return render(request, 'accounts/maid_dashboard.html', {'profile': profile, 'bookings': bookings, 'stats': stats})

@login_required
def maid_profile_edit(request):
    if request.user.role != 'maid':
        return redirect('home')
    profile = request.user.maid_profile
    if request.method == 'POST':
        pform = MaidProfileForm(request.POST, instance=profile)
        uform = UserProfileForm(request.POST, request.FILES, instance=request.user)
        if pform.is_valid() and uform.is_valid():
            pform.save()
            uform.save()
            messages.success(request, 'Profile updated!')
            return redirect('maid_dashboard')
    else:
        pform = MaidProfileForm(instance=profile)
        uform = UserProfileForm(instance=request.user)
    return render(request, 'accounts/maid_profile_edit.html', {'pform': pform, 'uform': uform})

@login_required
def homeowner_dashboard(request):
    if request.user.role != 'homeowner':
        return redirect('home')
    bookings = request.user.homeowner_bookings.all().order_by('-created_at')
    return render(request, 'accounts/homeowner_dashboard.html', {'bookings': bookings})
