from django.urls import path

from .views import *

urlpatterns = [
    path("example/", Class_Example.as_view(), name="example"),
    path("example/<int:id>/", Class_Example_Params.as_view(), name="example_params"),
    path("example-upload/", Class_Example_Upload.as_view(), name="example_upload"),
]
