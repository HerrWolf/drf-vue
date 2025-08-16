import os
from http import HTTPStatus

from django.http import Http404, HttpResponse
from django.http.response import JsonResponse
from dotenv import load_dotenv
from rest_framework.views import APIView

from .models import ContactMessage
from .serializers import ContactMessageSerializer

load_dotenv()


# Create your views here.
class CategoriesView(APIView):
    def get(self, request):
        messages = ContactMessage.objects.order_by("-created_at").all()
        messages_serializer = ContactMessageSerializer(messages, many=True)

        data = {
            "msg": "success",
            "count": messages.count(),
            "data": messages_serializer.data,
        }
        return JsonResponse(data, status=HTTPStatus.OK)

    def post(self, request):
        serializer = ContactMessageSerializer(data=request.data)
        if serializer.is_valid():
            message = serializer.save()

            # Enviar correo

            # Solucion 1 usando utils.sendEmail
            # html = f"""
            # <html>
            #     <body>
            #         <p>Nuevo mensaje de contacto recibido:</p>
            #         <p><strong>Nombre:</strong> {message.name}</p>
            #         <p><strong>Email:</strong> {message.email}</p>
            #         <p><strong>Mensaje:</strong> {message.message}</p>
            #     </body>
            # </html>
            # """

            # from utilities import utilities as utils

            # try:
            #     email_sent = utils.sendEmail(
            #         html=html,
            #         subject="Nuevo mensaje de contacto",
            #         to=os.getenv("ADMIN_EMAIL", "admin@tudominio.com"),
            #     )

            #     if not email_sent:
            #         print("Warning: No se pudo enviar el correo de notificación")

            # except Exception as e:
            #     print(f"Error enviando correo: {str(e)}")
            # Fin Solucion 1 usando utils.sendEmail

            # Solution 2 usando EmailMessage
            from django.core.mail import EmailMultiAlternatives
            from django.template.loader import render_to_string

            html_content = render_to_string(
                "emails/contact_notification.html", {"message": message}
            )

            text_content = f"""
            Nuevo mensaje de contacto recibido:

            Nombre: {message.name}
            Email: {message.email}
            Mensaje: {message.message}
            """

            try:
                email = EmailMultiAlternatives(
                    "Asunto del Correo con HTML",
                    text_content,
                    "correo_remitente@gmail.com",
                    ["destinatario@example.com"],
                )

                email.attach_alternative(html_content, "text/html")
                email.send()

            except Exception as e:
                print(f"Error enviando correo: {str(e)}")
            # Fin Solution 2 usando EmailMessage

            return JsonResponse(
                {"msg": "success", "data": ContactMessageSerializer(message).data},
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
            message = ContactMessage.objects.get(id=id)
            message_serializer = ContactMessageSerializer(message)

            data = {"msg": "success", "data": message_serializer.data}

            return JsonResponse(data, status=HTTPStatus.OK)
        except ContactMessage.DoesNotExist:
            raise Http404()  # noqa: B904

    def put(self, request, id):
        try:
            message = ContactMessage.objects.get(id=id)
            message_serializer = ContactMessageSerializer(message, data=request.data)
            if message_serializer.is_valid():
                message_serializer.save()
                return JsonResponse(
                    {"msg": "success", "data": message_serializer.data},
                    status=HTTPStatus.OK,
                )
            else:
                return JsonResponse(
                    {"msg": "error", "errors": message_serializer.errors},
                    status=HTTPStatus.BAD_REQUEST,
                )
        except ContactMessage.DoesNotExist:
            raise Http404()  # noqa: B904

    def delete(self, request, id):
        try:
            message = ContactMessage.objects.get(id=id)
            message.delete()
            # return JsonResponse({"msg": "success", "data": None}, status=HTTPStatus.OK)
            return HttpResponse(status=HTTPStatus.NO_CONTENT)  # Sin JSON
        except ContactMessage.DoesNotExist:
            raise Http404()  # noqa: B904
