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
    def clean_phone_number(self):
        phone = self.cleaned_data.get("phone_number")
        if phone:
            # Must start with +256
            if not phone.startswith("+256"):
                raise forms.ValidationError("Phone number must start with +256.")
            # Must be +256 + 9 digits (total length = 13)
            if len(phone) != 13:
                raise forms.ValidationError(
                    "Phone number must be +256 followed by 9 digits."
                )
            # Must be unique
        if Guest.objects.filter(phone_number=phone).exists():
                raise forms.ValidationError("This phone number is already registered.")
        return phone
        

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ["guest", "room", "check_in", "check_out"]
        error_messages = {

        }