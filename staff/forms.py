from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Staff
class StaffForm(UserCreationForm):
    """
    User Registration Form that inherits from Django's User Creation Form
    """
    class Meta:
        mode= Staff
        fields = ["username","email","first_name","last_name","role","password1","password2"]

   
        error_messages = {
            "username": {
                "required": "Please Enter the username",
                "unique": "The username already exists",
            },
            "password1": {"required": "Please enter the password"},
            "password2": {"required": "Please enter the password"},
        }
        
class StaffAuthenticationForm(AuthenticationForm):
    error_messages ={
        "invalid_login":"Please check your credentials"}
    