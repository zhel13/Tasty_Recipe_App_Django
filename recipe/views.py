from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView

from recipe.forms import RecipeForm, CreateRecipeForm, UpdateRecipeForm
from recipe.models import Recipe
from recipe.utils import get_recipies
from home.views import ContextMixin
from user_profile.utils import get_user_profile


# Create your views here.
class CatalogueView(ContextMixin, ListView):
    queryset = get_recipies()
    template_name = 'catalogue.html'
    context_object_name = 'recipes'

class CreateRecipe(ContextMixin, CreateView):
    form_class = RecipeForm
    success_url = reverse_lazy('catalogue')
    template_name = 'recipe_templates/create-recipe.html'

    def form_valid(self, form):
        form.instance.author = get_user_profile() #form.instance.(add the foreign key to make relation)
        return super().form_valid(form)

def recipe_details(request, id):
    recipe = get_object_or_404(Recipe, pk=id)
    recipe_list = recipe.ingredients.split(', ')
    profile = get_user_profile()

    context = {
        'profile': profile,
        'recipe': recipe,
        'recipe_list': recipe_list,
    }

    return render(request, template_name='recipe_templates/details-recipe.html', context=context)

class RecipeEditView(ContextMixin, UpdateView):
    queryset = get_recipies()
    template_name = 'recipe_templates/edit-recipe.html'
    form_class = UpdateRecipeForm
    success_url = reverse_lazy('catalogue')
    pk_url_kwarg = 'id'


class RecipeDeleteView(ContextMixin, DeleteView):
    model = Recipe
    template_name = 'recipe_templates/delete-recipe.html'
    success_url = reverse_lazy('catalogue')
    pk_url_kwarg = 'id'

    def get_initial(self):
        return self.object.__dict__



