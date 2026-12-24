from django.db import models


class UserRole(models.TextChoices):
    admin = 'ADMIN', 'admin'
    attandent = 'ATTANDENT', 'attandent'
    waiter = 'WAITER', 'waiter'