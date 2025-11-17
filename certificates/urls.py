# certificates/urls.py
from django.urls import path
from . import views

app_name = "certificates"

urlpatterns = [
    path("", views.certificate_list_view, name="list"),
    path("create/", views.create_certificate_view, name="create"),
    path("verify/<uuid:uuid>/", views.verify_certificate_view, name="verify"),
    path("download/<uuid:uuid>/", views.download_certificate_pdf, name="download"),
]
