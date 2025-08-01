from django.contrib.auth.models import User
from django.core.validators import MinLengthValidator, MaxLengthValidator
from django.db import models

from user_profile import validators


# Create your models here.
class Profile(models.Model):
    nickname = models.CharField(
        validators=[
            MinLengthValidator(2),
            MaxLengthValidator(20),
        ],
        error_messages={
            'min_length': "Nickname must be at least 2 chars long!"
        },
        verbose_name='Nickname',
    )
    first_name = models.CharField(
        max_length=30,
        validators=[
            validators.NameValidator(),
        ],
        verbose_name='First Name',
    )
    last_name = models.CharField(
        max_length=30,
        validators=[
            validators.NameValidator(),
        ],
        verbose_name='Last Name',
    )
    chef = models.BooleanField(
        default=False,
        verbose_name='Chef',
    )
    bio = models.TextField(
        blank=True,
        null=True,
        verbose_name='Bio',
    )
