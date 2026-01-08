from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import StudentRegistrationForm, TeacherRegistrationForm
from bookings.models import Booking

def register(request):
    return render(request, 'users/register_choice.html')

def register_student(request):
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = StudentRegistrationForm()
    return render(request, 'users/register.html', {'form': form, 'user_type': 'Student'})

def register_teacher(request):
    if request.method == 'POST':
        form = TeacherRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = TeacherRegistrationForm()
    return render(request, 'users/register.html', {'form': form, 'user_type': 'Teacher'})

@login_required
def dashboard(request):
    user = request.user
    context = {}
    
    if user.is_student:
        bookings = Booking.objects.filter(student=user).select_related('teacher').order_by('-scheduled_time')
        context['bookings'] = bookings
        context['user_type'] = 'Student'
    elif user.is_teacher:
        # Assuming TeacherProfile exists if is_teacher is True
        if hasattr(user, 'teacher_profile'):
            bookings = Booking.objects.filter(teacher=user.teacher_profile).select_related('student').order_by('-scheduled_time')
            context['bookings'] = bookings
        context['user_type'] = 'Teacher'
        
    return render(request, 'users/dashboard.html', context)
