from django import forms
from .models import ContactUs


#Contact Forms       
class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactUs
        fields = ['firstName', 'lastName','country','email', 'mobileNumber']