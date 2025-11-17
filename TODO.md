# Certificate Generation Update Plan

## Information Gathered
- Current implementation uses ReportLab for PDF generation, which manually draws elements and may not perfectly match the HTML/CSS template.
- The HTML template (`certificate_html.html`) and CSS (`certificate.css`) define the exact layout, including logos, signatures, QR code, and formatting.
- User requires the generated certificate to match the provided format exactly.
- WeasyPrint can render HTML/CSS directly to PDF, ensuring pixel-perfect matching.

## Plan
- Switch PDF generation from ReportLab to WeasyPrint for exact HTML/CSS rendering.
- Update `requirements.txt` to include WeasyPrint.
- Modify `utils.py` to use WeasyPrint for PDF generation.
- Ensure all static images (logos, signatures) are handled properly.
- Test the PDF generation to confirm formatting matches.

## Dependent Files to Edit
- `requirements.txt`: Add WeasyPrint dependency.
- `certificates/utils.py`: Replace ReportLab PDF generation with WeasyPrint.

## Followup Steps
- Install updated dependencies.
- Run migrations if needed (none expected).
- Test certificate creation and PDF download.
- Verify PDF matches HTML template exactly.

## Completed Steps
- [x] Updated requirements.txt to include WeasyPrint
- [x] Modified utils.py to use WeasyPrint for PDF generation
- [x] Installed dependencies (WeasyPrint failed due to missing system libraries)
- [x] Reverted to ReportLab due to WeasyPrint installation issues on Windows
- [x] Server is running successfully
- [x] Regenerated certificates for existing records
