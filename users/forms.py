from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User
from teachers.models import TeacherProfile

class StudentRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    phone_number = forms.CharField(max_length=15, required=False)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email', 'phone_number')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.is_student = True
        if commit:
            user.save()
        return user

class TeacherRegistrationForm(UserCreationForm):
    first_name = forms.CharField(max_length=100, label="First Name")
    last_name = forms.CharField(max_length=100)
    email = forms.EmailField(required=True)
    phone_number = forms.CharField(max_length=15, required=False)
    
    # Teacher Profile fields
    bio = forms.CharField(widget=forms.Textarea, required=True)
    hourly_rate = forms.DecimalField(max_digits=10, decimal_places=2, required=True)
    languages = forms.CharField(max_length=255, required=True, help_text="e.g. English, Japanese")
    experience_years = forms.IntegerField(min_value=0, required=True)
    certificates = forms.FileField(required=False)
    can_teach_speaking = forms.BooleanField(required=False, initial=True)
    can_teach_writing = forms.BooleanField(required=False, initial=True)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'phone_number')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.is_teacher = True
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.email = self.cleaned_data['email']
        
        if commit:
            user.save()
            TeacherProfile.objects.create(
                user=user,
                bio=self.cleaned_data['bio'],
                hourly_rate=self.cleaned_data['hourly_rate'],
                languages=self.cleaned_data['languages'],
                experience_years=self.cleaned_data['experience_years'],
                certificates=self.cleaned_data.get('certificates'),
                can_teach_speaking=self.cleaned_data.get('can_teach_speaking'),
                can_teach_writing=self.cleaned_data.get('can_teach_writing')
            )
        return user
