from django.db import models
from django.db.models.functions import Now

# Create your models here.
from time import timezone
from uuid import uuid4

from django.db import models

from modules.users.domain.role import UserRole

class User(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid4)
    name = models.CharField(max_length=50)
    email = models.CharField(max_length=100)
    password = models.CharField(max_length=20)
    role = models.CharField(max_length=200, choices=UserRole)
    is_actived = models.BooleanField(default=True)
    date_created = models.DateTimeField(db_default=Now())

    class Meta:
        db_table = 'users'

    def __str__(self):
        return self.name


