from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid
from django.core.management.utils import get_random_secret_key


# Create your models here.
class User(AbstractUser):
    username = models.CharField(max_length=600, null=True, blank=True)
    secret_key = models.CharField(max_length=255, default=get_random_secret_key)
    user_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    email = models.EmailField(unique=True, db_index=True)
    phone = models.IntegerField(blank=True, null=True)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        swappable = 'AUTH_USER_MODEL'

    @property
    def name(self):
        if not self.last_name:
            return self.first_name.capitalize()

        return f'{self.first_name.capitalize()} {self.last_name.capitalize()}'
