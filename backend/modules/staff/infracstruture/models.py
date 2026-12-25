from turtle import position
from uuid import uuid4

from django.db import models

class Staff(models.Model):
    id = models.UUIDField(primary_key=True, editable=False, default=uuid4)
    user = models.ForeignKey(
        'users.User',
        on_delete=models.CASCADE
    )
    phone = models.CharField(max_length=15)
    position = models.CharField(max_length=30)
    admission_date = models.DateField()
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "staff"

    def __str__(self):
            return self.user.name