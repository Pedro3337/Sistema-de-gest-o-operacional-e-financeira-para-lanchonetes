from django.db import models


class UserRole(models.TextChoices):
    admin = 'ADMIN', 'admin'
    attandent = 'ATTENDANT', 'attendant'
    waiter = 'WAITER', 'waiter'