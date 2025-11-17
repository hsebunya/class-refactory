from django import forms
from .models import Room, RoomCategory

# Create the forms directly according to the models field. 
class RoomForm(forms.ModelForm):
    class Meta:
        """"
        Within the error_nessages, we override the default messages
        like required,unique

         """
        model= Room 
        fields = ["number","category","is_available"]
        error_messages = {
            "number": {'required':'Please, number should be provided'},
            "category":{'category': 'Please, category should be provided'}}
        
    def clean_number(self):
        number_field = self.cleaned_data['number']
        if len(number_field)< 2:
            raise forms.ValidationError("Please Enter more than 2 characters")
        
        return number_field 
        
class RoomCategoryForm(forms.ModelForm):
    class Meta:
        model= RoomCategory
        fields= "__all__" #copies all the details from the model
        error_messages = {
            'name':{'required':"Please eneter the category name", "max_length": "The required length should be below 100 characters"},
            "price_per night": {
                "required": "Please enter the price per night",
                'max_length':"Please enter less than 8 digits"
            },
        }

        def clean_price_per_night(self):
            price_per_night = self.cleaned_data ['price_per_night']
            if price_per_night < 50000:
                raise forms.ValidationError("please the price should be above 50000UGX")
            
            return price_per_night 
            
    