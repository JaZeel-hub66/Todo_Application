from django.db import models

# Create your models here.
from userapp.models import User
# Create your models here.

class Usermodel(models.Model):
    
    category_choices=[
        ('Low','Low'),
        ('High','High')
    ]
    
    
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    task_name=models.CharField(max_length=50)
    priority=models.CharField(max_length=50,choices=category_choices)
    duedate=models.DateField( )
    
    created_date=models.DateTimeField(auto_now_add=True)
    is_completed=models.BooleanField(default=False)