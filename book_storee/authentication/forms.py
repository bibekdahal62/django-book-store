from django import forms
from django.contrib.auth.models import User


class RegisterForm(forms.Form):
    firstname = forms.CharField(max_length=30, required=True, label='First Name')
    lastname = forms.CharField(max_length=30, required=True, label='Last Name')
    useremail = forms.EmailField(required=True, label='Email')
    password1 = forms.CharField(widget=forms.PasswordInput, required=True, label='Password')
    password2 = forms.CharField(widget=forms.PasswordInput, required=True, label='Confirm Password')

    def clean(self):
        cleaned_data = super().clean()
        useremail = cleaned_data.get("useremail")
        password1 = cleaned_data.get("password1")
        password2 = cleaned_data.get("password2")

        if useremail and User.objects.filter(email=useremail).exists():
            raise forms.ValidationError("Email is already in use.")

        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Passwords do not match.")

        return cleaned_data
    

class EmailLoginForm(forms.Form):
    useremail = forms.EmailField(required=True, label='Email')
    password = forms.CharField(widget=forms.PasswordInput, required=True, label='Password')