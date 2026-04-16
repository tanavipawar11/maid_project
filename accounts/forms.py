from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, MaidProfile

class HomeownerSignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'phone', 'city', 'password1', 'password2']
    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'homeowner'
        if commit: user.save()
        return user

class MaidSignupForm(UserCreationForm):
    services = forms.ChoiceField(choices=MaidProfile.SERVICE_CHOICES)
    experience_years = forms.IntegerField(min_value=0)
    hourly_rate = forms.DecimalField(min_value=0)
    bio = forms.CharField(widget=forms.Textarea, required=False)

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'phone', 'city', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'maid'
        if commit:
            user.save()
            MaidProfile.objects.create(
                user=user,
                services=self.cleaned_data['services'],
                experience_years=self.cleaned_data['experience_years'],
                hourly_rate=self.cleaned_data['hourly_rate'],
                bio=self.cleaned_data.get('bio', ''),
            )
        return user

class MaidProfileForm(forms.ModelForm):
    class Meta:
        model = MaidProfile
        fields = ['services', 'experience_years', 'hourly_rate', 'bio', 'available']

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'phone', 'city', 'profile_pic']
