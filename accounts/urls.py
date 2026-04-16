from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup_choice, name='signup_choice'),
    path('signup/homeowner/', views.homeowner_signup, name='homeowner_signup'),
    path('signup/maid/', views.maid_signup, name='maid_signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('maid/dashboard/', views.maid_dashboard, name='maid_dashboard'),
    path('maid/profile/edit/', views.maid_profile_edit, name='maid_profile_edit'),
    path('homeowner/dashboard/', views.homeowner_dashboard, name='homeowner_dashboard'),
]
