from django.db import models
from django.conf import settings
from teachers.models import TeacherProfile

class Booking(models.Model):
    TEST_TYPES = (
        ('SPEAKING', 'Speaking'),
        ('WRITING', 'Writing'),
    )
    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('CONFIRMED', 'Confirmed'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    )

    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='bookings_as_student')
    teacher = models.ForeignKey(TeacherProfile, on_delete=models.CASCADE, related_name='bookings_as_teacher')
    test_type = models.CharField(max_length=20, choices=TEST_TYPES)
    scheduled_time = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    meeting_link = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.test_type} - {self.student} with {self.teacher}"

class Review(models.Model):
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE, related_name='review')
    rating = models.PositiveIntegerField(choices=[(i, i) for i in range(1, 6)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review for {self.booking}"
