# certificates/views.py
from django.shortcuts import render, get_object_or_404, redirect
from .models import Certificate
from .utils import generate_qr_for_certificate, generate_certificate_pdf
from django.http import FileResponse, Http404

def certificate_list_view(request):
    certificates = Certificate.objects.all().order_by('-created_at')
    return render(request, "certificates/list.html", {"certificates": certificates})

def create_certificate_view(request):
    if request.method == "POST":
        name = request.POST.get("name")
        domain = request.POST.get("domain", "Full Stack Web Development")
        from_date = request.POST.get("from_date")
        to_date = request.POST.get("to_date")
        issue_date = request.POST.get("issue_date")
        cert = Certificate.objects.create(
            recipient_name=name,
            domain=domain,
            from_date=from_date,
            to_date=to_date,
            issue_date=issue_date
        )
        generate_qr_for_certificate(cert)
        generate_certificate_pdf(cert)
        cert.save()
        return redirect("certificates:verify", uuid=cert.uuid)
    return render(request, "certificates/create_form.html")

def verify_certificate_view(request, uuid):
    cert = get_object_or_404(Certificate, uuid=uuid)
    context = {"cert": cert}
    return render(request, "certificates/verify.html", context)

def download_certificate_pdf(request, uuid):
    cert = get_object_or_404(Certificate, uuid=uuid)
    if not cert.pdf_file:
        raise Http404("PDF not available")
    return FileResponse(open(cert.pdf_file.path, "rb"), as_attachment=True, filename=f"certificate_{cert.uuid}.pdf")
