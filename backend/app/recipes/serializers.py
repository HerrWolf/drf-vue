from categories.serializers import CategorySerializer
from rest_framework import serializers

from .models import Recipe


class RecipeSerializer(serializers.ModelSerializer):
    # Reemplazar el campo category con la información completa
    category = CategorySerializer(read_only=True)

    class Meta:
        model = Recipe
        fields = (
            "id",
            "category",
            "name",
            "slug",
            "time",
            "image",
            "description",
            "created_at",
            "updated_at",
        )
        read_only_fields = (
            "id",
            "slug",
            "created_at",
            "updated_at",
            "category",
        )

    def to_representation(self, instance):
        """Personaliza la representación de salida"""
        data = super().to_representation(instance)

        # Formatear imagen como URL completa
        if instance.image:
            request = self.context.get("request")
            if request:
                data["image"] = request.build_absolute_uri(instance.image.url)
            else:
                data["image"] = instance.image.url
        else:
            data["image"] = None

        # Formatear fechas
        if instance.created_at:
            data["created_at"] = instance.created_at.strftime("%d-%m-%Y %H:%M:%S")

        if instance.updated_at:
            data["updated_at"] = instance.updated_at.strftime("%d-%m-%Y %H:%M:%S")

        return data

    def create(self, validated_data):
        """Maneja la creación con category_id desde el request"""
        request = self.context.get("request")
        if request:
            category_id = request.data.get("category")
            if category_id:
                from categories.models import Category

                try:
                    validated_data["category"] = Category.objects.get(id=category_id)
                except Category.DoesNotExist:
                    raise serializers.ValidationError(  # noqa: B904
                        {"category": "Category not found"}
                    )

        return super().create(validated_data)

    def update(self, instance, validated_data):
        """Maneja la actualización con category_id desde el request"""
        request = self.context.get("request")
        if request:
            category_id = request.data.get("category")
            if category_id:
                from categories.models import Category

                try:
                    validated_data["category"] = Category.objects.get(id=category_id)
                except Category.DoesNotExist:
                    raise serializers.ValidationError(  # noqa: B904
                        {"category": "Category not found"}
                    )

        return super().update(instance, validated_data)
