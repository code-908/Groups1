from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class CustomUser(AbstractUser):
    role_choices = (
        ('student', 'Student'),
        ('teacher', 'Teacher'),
        ('director', 'Director'),
        ('kitapxanashi', 'Kitapxanashi')
    )

    role = models.CharField(max_length=200,choices=role_choices,default='director')