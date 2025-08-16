from http import HTTPStatus

from django.http import Http404, HttpResponse
from django.http.response import JsonResponse
from rest_framework.views import APIView

from .models import Category
from .serializers import CategorySerializer


class CategoriesView(APIView):
    def get(self, request):
        categories = Category.objects.order_by("-id").all()
        categories_serializer = CategorySerializer(categories, many=True)

        data = {
            "msg": "success",
            "count": categories.count(),
            "data": categories_serializer.data,
        }

        return JsonResponse(data, status=HTTPStatus.OK)

    def post(self, request):
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            category = serializer.save()
            return JsonResponse(
                {"msg": "success", "data": CategorySerializer(category).data},
                status=HTTPStatus.CREATED,
            )
        else:
            return JsonResponse(
                {"msg": "error", "errors": serializer.errors},
                status=HTTPStatus.BAD_REQUEST,
            )


class CategoriesArgsView(APIView):
    def get(self, request, id):
        try:
            category = Category.objects.get(id=id)
            category_serializer = CategorySerializer(category)

            data = {"msg": "success", "data": category_serializer.data}

            return JsonResponse(data, status=HTTPStatus.OK)
        except Category.DoesNotExist:
            raise Http404()  # noqa: B904

    def put(self, request, id):
        try:
            category = Category.objects.get(id=id)
            category_serializer = CategorySerializer(category, data=request.data)
            if category_serializer.is_valid():
                category_serializer.save()
                return JsonResponse(
                    {"msg": "success", "data": category_serializer.data},
                    status=HTTPStatus.OK,
                )
            else:
                return JsonResponse(
                    {"msg": "error", "errors": category_serializer.errors},
                    status=HTTPStatus.BAD_REQUEST,
                )
        except Category.DoesNotExist:
            raise Http404()  # noqa: B904

    def delete(self, request, id):
        try:
            category = Category.objects.get(id=id)
            category.delete()
            # return JsonResponse({"msg": "success", "data": None}, status=HTTPStatus.OK)
            return HttpResponse(status=HTTPStatus.NO_CONTENT)  # Sin JSON
        except Category.DoesNotExist:
            raise Http404()  # noqa: B904
