from django import forms
from django.db import models
from django.template.defaultfilters import title

from recipe.mixins import ReadOnlyMixin
from recipe.models import Recipe


class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        exclude = ('author',)

class CreateRecipeForm(RecipeForm):
    ...

class DetailRecipeForm(RecipeForm):
    ...

class UpdateRecipeForm(RecipeForm):
    ...

class DeleteRecipeForm(ReadOnlyMixin, RecipeForm):
    ...


