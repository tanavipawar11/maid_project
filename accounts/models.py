from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = [('homeowner', 'Home Owner'), ('maid', 'Home Maid')]
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='homeowner')
    phone = models.CharField(max_length=15, blank=True)
    city = models.CharField(max_length=100, blank=True)
    profile_pic = models.ImageField(upload_to='profiles/', blank=True, null=True)

    def __str__(self):
        return f"{self.get_full_name()} ({self.role})"

class MaidProfile(models.Model):
    SERVICE_CHOICES = [
        ('cleaning', 'House Cleaning'), ('cooking', 'Cooking'),
        ('laundry', 'Laundry'), ('babysitting', 'Baby Sitting'),
        ('elderly', 'Elderly Care'), ('all', 'All Services'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='maid_profile')
    services = models.CharField(max_length=20, choices=SERVICE_CHOICES, default='cleaning')
    experience_years = models.PositiveIntegerField(default=0)
    hourly_rate = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    bio = models.TextField(blank=True)
    available = models.BooleanField(default=True)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0)
    total_reviews = models.PositiveIntegerField(default=0)
    verified = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.get_services_display()}"
