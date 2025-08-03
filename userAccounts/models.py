from django.db import models

# Create your models here.
class Account(models.Model):
    username=models.CharField(max_length=100)
    first_name=models.CharField(max_length=100)
    last_name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    phone_number=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    user_image=models.ImageField(upload_to='profiles/')
    is_superuser=models.BooleanField(default=False)
