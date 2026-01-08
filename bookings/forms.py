from django import forms
from .models import Booking
from .models import Review

class BookingForm(forms.ModelForm):
    scheduled_time = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        help_text="Format: YYYY-MM-DD HH:MM"
    )

    class Meta:
        model = Booking
        fields = ('test_type', 'scheduled_time')

class ReviewForm(forms.ModelForm):
    RATING_CHOICES = [(i, str(i)) for i in range(1, 6)]
    rating = forms.ChoiceField(choices=RATING_CHOICES, widget=forms.RadioSelect)
    comment = forms.CharField(widget=forms.Textarea(attrs={'rows': 4, 'placeholder': 'Write your feedback here...'}))

    class Meta:
        model = Review
        fields = ('rating', 'comment')
