from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Certificate
from .utils import generate_qr_for_certificate, generate_certificate_pdf

@receiver(post_save, sender=Certificate)
def create_assets(sender, instance, created, **kwargs):
    changed = False
    if not instance.qr_image:
        generate_qr_for_certificate(instance)
        changed = True
    if not instance.pdf_file:
        generate_certificate_pdf(instance)
        changed = True
    if changed:
        instance.save()
