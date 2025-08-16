from http import HTTPStatus

from django.http import JsonResponse
from rest_framework.parsers import FormParser, MultiPartParser
from rest_framework.views import APIView

from .models import Recipe
from .serializers import RecipeSerializer


class RecipesView(APIView):
    parser_classes = [MultiPartParser, FormParser]

    def get(self, request):
        # Optimización: usar select_related para evitar N+1 queries
        recipes = Recipe.objects.select_related("category").order_by("-id").all()
        serializer = RecipeSerializer(recipes, many=True, context={"request": request})

        data = {
            "msg": "success",
            "count": recipes.count(),
            "data": serializer.data,
        }
        return JsonResponse(data, status=HTTPStatus.OK)

    def post(self, request):
        serializer = RecipeSerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            recipe = serializer.save()
            # Recargar con la categoría para la respuesta
            recipe = Recipe.objects.select_related("category").get(id=recipe.id)
            return JsonResponse(
                {
                    "msg": "success",
                    "data": RecipeSerializer(recipe, context={"request": request}).data,
                },
                status=HTTPStatus.CREATED,
            )
        else:
            return JsonResponse(
                {"msg": "error", "errors": serializer.errors},
                status=HTTPStatus.BAD_REQUEST,
            )


class RecipeArgsView(APIView):
    parser_classes = [MultiPartParser, FormParser]

    def get(self, request, id):
        try:
            # Optimización para obtener una sola receta
            recipe = Recipe.objects.select_related("category").get(id=id)
            serializer = RecipeSerializer(recipe, context={"request": request})
            return JsonResponse(
                {"msg": "success", "data": serializer.data}, status=HTTPStatus.OK
            )
        except Recipe.DoesNotExist:
            return JsonResponse(
                {"msg": "error", "message": "Recipe not found"},
                status=HTTPStatus.NOT_FOUND,
            )

    def put(self, request, id):
        try:
            recipe = Recipe.objects.select_related("category").get(id=id)
            serializer = RecipeSerializer(
                recipe, data=request.data, context={"request": request}
            )
            if serializer.is_valid():
                updated_recipe = serializer.save()
                # Recargar con la categoría para la respuesta
                updated_recipe = Recipe.objects.select_related("category").get(
                    id=updated_recipe.id
                )
                return JsonResponse(
                    {
                        "msg": "success",
                        "data": RecipeSerializer(
                            updated_recipe, context={"request": request}
                        ).data,
                    },
                    status=HTTPStatus.OK,
                )
            else:
                return JsonResponse(
                    {"msg": "error", "errors": serializer.errors},
                    status=HTTPStatus.BAD_REQUEST,
                )
        except Recipe.DoesNotExist:
            return JsonResponse(
                {"msg": "error", "message": "Recipe not found"},
                status=HTTPStatus.NOT_FOUND,
            )

    def delete(self, request, id):
        try:
            recipe = Recipe.objects.get(id=id)
            recipe.delete()
            return JsonResponse(
                {"msg": "success", "message": "Recipe deleted successfully"},
                status=HTTPStatus.NO_CONTENT,
            )
        except Recipe.DoesNotExist:
            return JsonResponse(
                {"msg": "error", "message": "Recipe not found"},
                status=HTTPStatus.NOT_FOUND,
            )
