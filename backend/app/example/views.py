# upload

# from rest_framework.response import Response
from http import HTTPStatus

from django.core.files.storage import FileSystemStorage
from django.http import JsonResponse
from rest_framework.views import APIView


class Class_Example(APIView):
    def get(self, request):
        if request.query_params:
            print(f"ID: {request.query_params.get('id')}")
            print(f"SLUG: {request.query_params.get('slug')}")
            # return HttpResponse(f"Metodo GET de Class_Example | ID: {request.query_params.get('id')} | SLUG: {request.query_params.get('slug')}")
            # return Response({"status": "success", "message": "Metodo GET de Class_Example", "id": request.query_params.get('id'), "slug": request.query_params.get('slug')})
            return JsonResponse(
                {
                    "status": "success",
                    "message": "Metodo GET de Class_Example",
                    "id": request.query_params.get("id"),
                    "slug": request.query_params.get("slug"),
                },
                status=HTTPStatus.OK,
            )

        # return HttpResponse("Metodo GET de Class_Example")

        # El metodo JsonResponse esta optimizado para devolver respuestas JSON de manera eficiente y el recomendado por la documentacion de DRF.
        return JsonResponse(
            {"status": "success", "message": "Metodo GET de Class_Example"},
            status=HTTPStatus.OK,
        )

    def post(self, request):
        email = request.data.get("email")
        password = request.data.get("password")

        if not email or not email.strip() or not password or not password.strip():
            return JsonResponse(
                {"status": "error", "message": "Email and password are required"},
                status=HTTPStatus.BAD_REQUEST,
            )

        return JsonResponse(
            {
                "status": "success",
                "message": f"Metodo POST de Class_Example | email: {email}, password: {password}",
            },
            status=HTTPStatus.CREATED,
        )


class Class_Example_Params(APIView):
    def get(self, request, id):
        return JsonResponse(
            {
                "status": "success",
                "message": "Metodo GET de Class_Example_Params",
                "id": id,
            },
            status=HTTPStatus.OK,
        )

    def put(self, request, id):
        return JsonResponse(
            {
                "status": "success",
                "message": "Metodo PUT de Class_Example_Params",
                "id": id,
            },
            status=HTTPStatus.OK,
        )

    def delete(self, request, id):
        return JsonResponse(
            {
                "status": "success",
                "message": "Metodo DELETE de Class_Example_Params",
                "id": id,
            },
            status=HTTPStatus.OK,
        )


class Class_Example_Upload(APIView):
    def post(self, request):
        file = request.FILES.get("file")

        if not file:
            return JsonResponse(
                {"status": "error", "message": "File is required"},
                status=HTTPStatus.BAD_REQUEST,
            )

        fs = FileSystemStorage()
        filename = fs.save(f"img_upload/{file.name}", file)
        file_url = fs.url(filename)

        print(f"File uploaded: {file_url}")

        data = {
            "status": "success",
            "message": "File uploaded successfully",
            "file_name": file.name,
            "file_url": file_url,
        }

        return JsonResponse(data, status=HTTPStatus.CREATED)
