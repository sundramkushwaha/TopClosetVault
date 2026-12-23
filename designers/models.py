
from django.db import models


class Designer(models.Model):

    name = models.CharField(max_length=150)

    bio = models.TextField(blank=True, null=True)

    email = models.EmailField(blank=True, null=True)

    phone = models.CharField(
        max_length=15,
        blank=True,
        null=True
    )

    profile_image = models.ImageField(
        upload_to='designers/',
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
