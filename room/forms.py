from django import forms
from .models import Room, RoomCategory

# Create the forms directly according to the models field. 
class RoomForm(forms.ModelForm):
    class Meta:
        model= Room 
        fields = ["number","category","is_available"]
        error_messages = {
            "number": {'required':'Please, number should be provided'},
            "category":{'category': 'Please, category should be provided'}}
        
class RoomCategoryForm(forms.ModelForm):
    class Meta:
        model= RoomCategory
        fields= "__all__" #copies all the details from the model
    