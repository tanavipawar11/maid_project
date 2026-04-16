from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from accounts.models import MaidProfile, User
from .models import Booking
from .forms import BookingForm, ReviewForm

def search_maids(request):
    maids = MaidProfile.objects.filter(available=True).select_related('user')
    city = request.GET.get('city', '')
    service = request.GET.get('service', '')
    if city:
        maids = maids.filter(user__city__icontains=city)
    if service:
        maids = maids.filter(services=service)
    return render(request, 'bookings/search.html', {
        'maids': maids, 'city': city, 'service': service,
        'service_choices': MaidProfile.SERVICE_CHOICES,
    })

def maid_detail(request, pk):
    maid = get_object_or_404(MaidProfile, pk=pk)
    reviews = maid.user.maid_bookings.filter(review__isnull=False).select_related('review')
    return render(request, 'bookings/maid_detail.html', {'maid': maid, 'reviews': reviews})

@login_required
def create_booking(request, maid_pk):
    if request.user.role != 'homeowner':
        messages.error(request, 'Only homeowners can book.')
        return redirect('home')
    maid_profile = get_object_or_404(MaidProfile, pk=maid_pk)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.homeowner = request.user
            booking.maid = maid_profile.user
            booking.save()
            messages.success(request, f'Booking created! Total: ₹{booking.total_price}')
            return redirect('homeowner_dashboard')
    else:
        form = BookingForm()
    return render(request, 'bookings/create_booking.html', {'form': form, 'maid': maid_profile})

@login_required
def update_booking_status(request, pk, status):
    booking = get_object_or_404(Booking, pk=pk)
    if request.user == booking.maid and status in ['confirmed', 'in_progress', 'completed', 'cancelled']:
        booking.status = status
        booking.save()
        messages.success(request, f'Booking #{pk} updated to {status}.')
    elif request.user == booking.homeowner and status == 'cancelled':
        booking.status = 'cancelled'
        booking.save()
        messages.success(request, 'Booking cancelled.')
    return redirect(request.META.get('HTTP_REFERER', 'home'))

@login_required
def add_review(request, booking_pk):
    booking = get_object_or_404(Booking, pk=booking_pk, homeowner=request.user, status='completed')
    if hasattr(booking, 'review'):
        messages.info(request, 'You already reviewed this booking.')
        return redirect('homeowner_dashboard')
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.booking = booking
            review.save()
            messages.success(request, 'Review submitted!')
            return redirect('homeowner_dashboard')
    else:
        form = ReviewForm()
    return render(request, 'bookings/add_review.html', {'form': form, 'booking': booking})

@login_required
def my_bookings(request):
    if request.user.role == 'maid':
        bookings = request.user.maid_bookings.all().order_by('-created_at')
    else:
        bookings = request.user.homeowner_bookings.all().order_by('-created_at')

    return render(request, 'bookings/my_bookings.html', {
        'bookings': bookings
    })