from django.urls import path
from . import views

urlpatterns = [
    path('connect/<int:teacher_pk>/', views.create_booking, name='create_booking'),
    path('meeting/<int:booking_id>/', views.meeting_room, name='meeting_room'),
    path('review/<int:booking_id>/', views.booking_review, name='booking_review'),
]
