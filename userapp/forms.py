from django import forms

from userapp.models import User

class UserregistrationFrom(forms.ModelForm):

    class Meta:

        model = User

        fields = ['username','first_name','last_name','password','email']           