from django import forms
from .models import Guest, Booking


class GuestForm(forms.ModelForm):
    class Meta:
        model = Guest
        fields = ["first_name", "last_name", "phone_number", "email"]
        error_messages = {
            "first_name":{'required':'please this field cannot be left empty', 'max_length':'please enter less than 20 characters'},
            "last_name":{'required':'please this field cannot be left empty', 'max_length':'please enter less than 20 characters'},
            "phone_number":{'required': 'please enter your phone number'},
            "email":{'required': 'please enter your email'},
        }
    def clean_first_name(self):
        first_name=self.cleaned_data["first_name"]
        if len(first_name)<2:
            raise forms.ValidationError("please enter more than two characters")
        return first_name 

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ["guest", "room", "check_in", "check_out"]
        error_messages = {

        }