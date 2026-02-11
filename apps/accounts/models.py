from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    phone = models.CharField(max_length=15, unique=True, blank=True)
    bio = models.TextField(blank=True, max_length=1500)
    telegram_id = models.CharField(blank=True, unique=True)
    chat_id = models.CharField(blank=True, unique=True)
    tg_username = models.CharField(blank=True, unique=True)
    image = models.ImageField(upload_to='account-image/%Y/%m/%d/')
    
    @property
    def full_name(self) -> str:
        if self.first_name and self.last_name:
            return f'{self.first_name} {self.last_name}'
        elif self.first_name:
            return f'{self.first_name}'
        elif self.last_name:
            return f'{self.last_name}'
        else:    
            return ''
        
    @property
    def has_telegram(self) -> bool:
        return self.telegram_id