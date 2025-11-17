from django.db import models

# Create your models here.
# certificates/models.py
import uuid
from django.db import models
from django.utils import timezone

def certificate_media_path(instance, filename):
    return f"certificates/{instance.uuid}/{filename}"

class Certificate(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    recipient_name = models.CharField(max_length=255)
    domain = models.CharField(max_length=200, default="Full Stack Web Development")
    from_date = models.DateField()
    to_date = models.DateField()
    issue_date = models.DateField(default=timezone.now)
    company_name = models.CharField(default="Nxtsync", max_length=200)
    aicte_approval_line = models.CharField(default="This certificate is verified and approved by AICTE", max_length=255)
    iso_badge_text = models.CharField(default="ISO Certified", max_length=200)
    qr_image = models.ImageField(upload_to=certificate_media_path, blank=True, null=True)
    pdf_file = models.FileField(upload_to=certificate_media_path, blank=True, null=True)
    certificate_image = models.ImageField(upload_to=certificate_media_path, blank=True, null=True)
    contact_email = models.CharField(default="hrnxtsync@gmail.com", max_length=255)
    contact_phone = models.CharField(default="7676907590", max_length=50)
    linkedin = models.URLField(default="https://www.linkedin.com/company/nxtsync")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def verification_url(self):
        from django.conf import settings
        from django.urls import reverse
        base = getattr(settings, "SITE_DOMAIN", "http://localhost:8000")
        return f"{base}{reverse('certificates:verify', kwargs={'uuid': self.uuid})}"

    def __str__(self):
        return f"{self.recipient_name} - {self.uuid}"
