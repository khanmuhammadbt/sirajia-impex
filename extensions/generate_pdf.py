from io import BytesIO
import os

from flask import current_app
from xhtml2pdf import pisa


def _resolve_static_resource(uri, *_):
    static_prefix = '/static/'
    if uri.startswith(static_prefix):
        return os.path.join(current_app.static_folder, uri[len(static_prefix):])
    return uri


def generate_pdf(rendered):
    pdf_file = BytesIO()
    result = pisa.CreatePDF(
        rendered,
        dest=pdf_file,
        encoding='utf-8',
        link_callback=_resolve_static_resource,
    )
    if result.err:
        raise RuntimeError(f'PDF generation failed with {result.err} error(s)')
    pdf_file.seek(0)
    return pdf_file