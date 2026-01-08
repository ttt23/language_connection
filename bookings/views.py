from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Booking, Review
from .forms import BookingForm, ReviewForm
from teachers.models import TeacherProfile

@login_required
def create_booking(request, teacher_pk):
    teacher = get_object_or_404(TeacherProfile, pk=teacher_pk)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.student = request.user
            booking.teacher = teacher
            
            # Generate meeting link (pseudo-random or ID based)
            # using save() first to get an ID might be needed if we want ID in URL, 
            # but simpler to rely on UUID or just save then update.
            # Let's simple format: https://meet.jit.si/LanguageConnect_{student_id}_{teacher_id}_{random_string}
            # Or simpler: we save it, then update it. Or just use a deterministic hash.
            
            booking.save() # Save first to get ID
            
            # Update with a proper unique room name
            room_name = f"LanguageConnect_Session_{booking.id}_{booking.student.id}_{booking.teacher.user.id}"
            booking.meeting_link = f"https://meet.jit.si/{room_name}"
            booking.save()
            
            return redirect('dashboard')
    else:
        form = BookingForm()
    
    return render(request, 'bookings/create_booking.html', {'form': form, 'teacher': teacher})

@login_required
def meeting_room(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id)
    
    # Security check: User must be part of the booking
    if request.user != booking.student and request.user != booking.teacher.user:
        return redirect('dashboard') # Or show 403
    
    # Trigger status update if Student joins
    if request.user == booking.student and booking.status != 'COMPLETED':
        booking.status = 'COMPLETED'
        booking.save()
    
    return redirect(booking.meeting_link)

@login_required
def booking_review(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id)
    
    # Security: Only student or teacher of this booking
    if request.user != booking.student and request.user != booking.teacher.user:
        return redirect('dashboard')
        
    try:
        review = booking.review
    except Review.DoesNotExist:
        review = None
        
    if request.method == 'POST':
        # Only student can submit
        if request.user == booking.student and not review:
            form = ReviewForm(request.POST)
            if form.is_valid():
                review = form.save(commit=False)
                review.booking = booking
                review.save()
                return redirect('dashboard')
    else:
        # If review exists, we just want to show it (read-only handled in template)
        # If no review, show empty form
        form = ReviewForm()
        
    return render(request, 'bookings/review_form.html', {
        'booking': booking, 
        'form': form, 
        'review': review
    })
