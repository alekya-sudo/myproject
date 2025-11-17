# certificates/management/commands/generate_certificate.py
from django.core.management.base import BaseCommand
from certificates.models import Certificate
from certificates.utils import generate_qr_for_certificate, generate_certificate_pdf

class Command(BaseCommand):
    help = "Generate QR + PDF for certificates. Usage: python manage.py generate_certificate <id|all>"

    def add_arguments(self, parser):
        parser.add_argument("target", type=str)

    def handle(self, *args, **options):
        target = options["target"]
        if target == "all":
            qs = Certificate.objects.all()
        else:
            qs = Certificate.objects.filter(id=target)
        for cert in qs:
            self.stdout.write(f"Processing: {cert.recipient_name} ({cert.id})")
            generate_qr_for_certificate(cert)
            generate_certificate_pdf(cert)
            cert.save()
            self.stdout.write(self.style.SUCCESS(f"Generated for {cert.recipient_name}"))
