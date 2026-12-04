from django.contrib.auth.models import AbstractUser
from django.db import models


# Create your models here.
class User(AbstractUser):

    class Role(models.TextChoices):
        ADMIN = "ADMIN", "System Administrator"
        HR = "HR", "Human Resource Personnel"
        EMPLOYEE = "EMPLOYEE", "Employee"
        MANAGEMENT = "MANAGEMENT", "Management"

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.EMPLOYEE,
    )

    def __str__(self):
        return f"{self.username} - {self.get_role_display()}"
    