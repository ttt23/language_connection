from django.db import models
from django.conf import settings

class TeacherProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='teacher_profile')
    bio = models.TextField()
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2)
    languages = models.CharField(max_length=255, help_text="Comma separated languages e.g. English, Japanese")
    experience_years = models.PositiveIntegerField(default=0)
    certificates = models.FileField(upload_to='certificates/', null=True, blank=True)
    
    # Skills check
    can_teach_speaking = models.BooleanField(default=True)
    can_teach_writing = models.BooleanField(default=True)

    def __str__(self):
        return f"Teacher: {self.user.username}"
