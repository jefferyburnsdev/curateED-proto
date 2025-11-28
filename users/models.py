from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    user_type = models.CharField(
        max_length=50,
        choices=[
            ('professor', 'Professor'),
            ('principal', 'Principal'),
            ('admin', 'Admin'),
        ],
        default='professor'
    )

