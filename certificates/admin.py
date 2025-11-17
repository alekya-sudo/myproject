from django.contrib import admin
from .models import Certificate

@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ("recipient_name","domain","issue_date","uuid")
    readonly_fields = ("qr_image","pdf_file","certificate_image","uuid")
