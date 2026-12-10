from django.contrib.auth.models import AbstractUser
from django.db import models


class Member(AbstractUser):
    phone = models.CharField(max_length=30, blank=True)
    campus = models.ForeignKey("core.Campus", on_delete=models.SET_NULL,
                               null=True, blank=True, related_name="members")
    date_of_birth = models.DateField(null=True, blank=True)
    address = models.TextField(blank=True)

    def __str__(self):
        return self.get_full_name() or self.username