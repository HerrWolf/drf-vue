from django.urls import path

from .views import CategoriesArgsView, CategoriesView

urlpatterns = [
    path("contact/", CategoriesView.as_view()),
    path("contact/<int:id>/", CategoriesArgsView.as_view()),
]
