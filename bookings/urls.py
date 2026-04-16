from django.urls import path
from . import views

urlpatterns = [
    path('search/', views.search_maids, name='search_maids'),
    path('maid/<int:pk>/', views.maid_detail, name='maid_detail'),
    path('book/<int:maid_pk>/', views.create_booking, name='create_booking'),
    path('status/<int:pk>/<str:status>/', views.update_booking_status, name='update_booking_status'),
    path('review/<int:booking_pk>/', views.add_review, name='add_review'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
]
