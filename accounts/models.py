from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    USER_TYPE_CHOICES = (
        ('customer', 'Покупатель'),
        ('admin', 'Администратор'),
    )
    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default='customer')
    phone = models.CharField(max_length=15, blank=True, verbose_name='Телефон')
    address = models.TextField(blank=True, verbose_name='Адрес')
    date_of_birth = models.DateField(null=True, blank=True, verbose_name='Дата рождения')
    
    def __str__(self):
        return f"{self.username} ({self.get_user_type_display()})"