from django import forms

from todo_app.models import Usermodel

class Taskaddform(forms.ModelForm):

    class Meta:

        model = Usermodel

        fields = ['task_name','priority','duedate']



        

