from django.urls import path

from .views import CategoriesArgsView, CategoriesView

urlpatterns = [
    path("categories/", CategoriesView.as_view(), name="categories"),
    path("categories/<int:id>/", CategoriesArgsView.as_view(), name="category"),
]
