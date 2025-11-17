# certificates/utils.py
import io, os
import qrcode
from PIL import Image
from django.conf import settings
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from django.core.files.base import ContentFile

def generate_qr_for_certificate(cert):
    # QR code contains only the verification URL - when scanned, opens the webpage
    qr_data = cert.verification_url()

    qr = qrcode.QRCode(box_size=10, border=2)
    qr.add_data(qr_data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)
    filename = f"qr_{cert.uuid}.png"
    cert.qr_image.save(filename, ContentFile(buffer.read()), save=False)
    return cert.qr_image.path

def generate_certificate_pdf(cert):
    out_buffer = io.BytesIO()
    c = canvas.Canvas(out_buffer, pagesize=A4)
    width, height = A4

    margin = 20 * mm
    c.setLineWidth(1)
    c.roundRect(margin, margin, width - 2*margin, height - 2*margin, 10*mm, stroke=1, fill=0)

    c.setFont("Helvetica-Bold", 24)
    c.drawCentredString(width/2, height - 50*mm, "INTERNSHIP COMPLETION CERTIFICATE")

    static_dir = os.path.join(settings.BASE_DIR, "certificates", "static", "certificates", "images")
    logo_path = os.path.join(static_dir, "nxtsync_logo.png")
    iso_path = os.path.join(static_dir, "iso_badge.png")
    try:
        c.drawImage(logo_path, margin + 10*mm, height - 40*mm, width=40*mm, height=20*mm, preserveAspectRatio=True, mask='auto')
    except Exception:
        pass

    # Approved by AICTE and ISO
    c.setFont("Helvetica-Oblique", 12)
    c.drawCentredString(width/2, height - 60*mm, cert.aicte_approval_line)
    try:
        c.drawImage(iso_path, width - margin - 50*mm, height - 62*mm, width=40*mm, height=20*mm, preserveAspectRatio=True, mask='auto')
    except Exception:
        pass

    c.setFont("Helvetica-Bold", 20)
    name_text = cert.recipient_name or "__________________"
    c.drawCentredString(width/2, height - 85*mm, name_text)

    c.setFont("Helvetica", 12)
    desc = f"has successfully completed the internship in {cert.domain} conducted by {cert.company_name}."
    c.drawCentredString(width/2, height - 95*mm, desc)

    duration_text = f"Internship Duration: From: {cert.from_date.strftime('%d/%m/%Y')}  To: {cert.to_date.strftime('%d/%m/%Y')}"
    c.setFont("Helvetica", 11)
    c.drawCentredString(width/2, height - 110*mm, duration_text)
    issue_text = f"Issue Date: {cert.issue_date.strftime('%d/%m/%Y')}"
    c.drawCentredString(width/2, height - 117*mm, issue_text)

    if cert.qr_image:
        try:
            qr_path = cert.qr_image.path
            c.drawImage(qr_path, margin + 5*mm, margin + 30*mm, width=40*mm, height=40*mm, preserveAspectRatio=True, mask='auto')
        except Exception:
            pass

    sig_ceo = os.path.join(static_dir, "sig_ceo.png")
    sig_coo = os.path.join(static_dir, "sig_coo.png")
    try:
        c.drawImage(sig_ceo, width - margin - 60*mm, margin + 60*mm, width=50*mm, height=20*mm, preserveAspectRatio=True, mask='auto')
        c.setFont("Helvetica-Bold", 10)
        c.drawString(width - margin - 60*mm, margin + 55*mm, "CEO – Ranga Sai Kumar")
    except Exception:
        c.setFont("Helvetica-Bold", 10)
        c.drawString(width - margin - 60*mm, margin + 70*mm, "CEO – Ranga Sai Kumar")

    try:
        c.drawImage(sig_coo, width - margin - 60*mm, margin + 25*mm, width=50*mm, height=20*mm, preserveAspectRatio=True, mask='auto')
        c.setFont("Helvetica-Bold", 10)
        c.drawString(width - margin - 60*mm, margin + 20*mm, "COO – Anil")
    except Exception:
        c.setFont("Helvetica-Bold", 10)
        c.drawString(width - margin - 60*mm, margin + 35*mm, "COO – Anil")

    footer = f"{cert.company_name} – Transforming Talent Into Opportunity | LinkedIn: {cert.linkedin} | Email: {cert.contact_email} | Phone: {cert.contact_phone}"
    c.setFont("Helvetica", 8)
    c.drawCentredString(width/2, margin + 10*mm, footer)

    c.showPage()
    c.save()

    out_buffer.seek(0)
    filename = f"certificate_{cert.uuid}.pdf"
    cert.pdf_file.save(filename, ContentFile(out_buffer.read()), save=False)
    return cert.pdf_file.path
