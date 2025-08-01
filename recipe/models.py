from recipe import choices

from django.core.validators import MinLengthValidator, MaxLengthValidator, MinValueValidator
from django.db import models

from user_profile.models import Profile


# Create your models here.
class Recipe(models.Model):
    title = models.CharField(
        validators=[
            MinLengthValidator(10),
            MaxLengthValidator(100),
        ],
        unique=True,
        error_messages={
            'unique': 'We already have a recipe with the same title!',
        },
        verbose_name='Title',
    )
    cuisine_type = models.CharField(
        max_length=7,
        choices=choices.RecipeChoices,
        verbose_name='Cuisine Type',
    )
    ingredients = models.TextField(
        help_text='Ingredients must be separated by a comma and space.',
        verbose_name='Ingredients',
    )
    instructions = models.TextField()
    cooking_time = models.PositiveIntegerField(
        validators=[
            MinValueValidator(1),
        ],
        help_text='Provide the cooking time in minutes.',
        verbose_name='Cooking Time',
    )
    image_url = models.URLField(
        blank=True,
        null=True,
        verbose_name='Image URL',
    )
    author = models.ForeignKey(
        Profile,
        on_delete=models.CASCADE,
    )