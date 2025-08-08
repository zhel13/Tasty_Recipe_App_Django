from django.urls import path, include

from recipe import views

urlpatterns = [
    path('catalogue/', views.CatalogueView.as_view(), name='catalogue'),
    path('create/', views.CreateRecipe.as_view(), name='create-recipe'),
    path('<int:id>/', include([
        path('details/', views.recipe_details, name='recipe-details'),
        path('edit/', views.RecipeEditView.as_view(), name='recipe-edit'),
        path('delete/', views.RecipeDeleteView.as_view(), name='recipe-delete'),
    ]))

]