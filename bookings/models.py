from django.db import models
from accounts.models import User

class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'), ('confirmed', 'Confirmed'),
        ('in_progress', 'In Progress'), ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    homeowner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='homeowner_bookings')
    maid = models.ForeignKey(User, on_delete=models.CASCADE, related_name='maid_bookings')
    service = models.CharField(max_length=50)
    date = models.DateField()
    start_time = models.TimeField()
    duration_hours = models.PositiveIntegerField(default=2)
    address = models.TextField()
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='pending')
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if self.maid.role == 'maid' and hasattr(self.maid, 'maid_profile'):
            self.total_price = self.duration_hours * self.maid.maid_profile.hourly_rate
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Booking #{self.pk} - {self.homeowner} → {self.maid} ({self.status})"

class Review(models.Model):
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE, related_name='review')
    rating = models.PositiveIntegerField(choices=[(i, i) for i in range(1, 6)])
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        profile = self.booking.maid.maid_profile
        reviews = Review.objects.filter(booking__maid=self.booking.maid)
        profile.rating = sum(r.rating for r in reviews) / reviews.count()
        profile.total_reviews = reviews.count()
        profile.save()
