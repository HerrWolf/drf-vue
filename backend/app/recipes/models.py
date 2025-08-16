from autoslug import AutoSlugField
from categories.models import Category
from django.db import models


class Recipe(models.Model):
    category = models.ForeignKey(
        Category, on_delete=models.DO_NOTHING, related_name="recipes"
    )
    name = models.CharField(max_length=100, null=False, blank=False)
    slug = AutoSlugField(populate_from="name", always_update=True)
    time = models.CharField(max_length=100, null=False, blank=False)
    image = models.ImageField(upload_to="images/recipes/", null=False, blank=False)
    description = models.TextField(null=False, blank=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Recipe"
        verbose_name_plural = "Recipes"

    def __str__(self):
        return self.name
