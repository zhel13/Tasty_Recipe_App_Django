from recipe.models import Recipe


def get_recipies():
    return Recipe.objects.all()