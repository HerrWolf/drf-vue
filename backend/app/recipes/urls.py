from django.urls import path

from .views import RecipeArgsView, RecipesView

urlpatterns = [
    path("recipes/", RecipesView.as_view(), name="recipes"),
    path("recipes/<int:id>/", RecipeArgsView.as_view(), name="recipe_args"),
]
