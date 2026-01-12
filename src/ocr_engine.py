import ocrmypdf
import os

def apply_ocr(input_pdf, output_pdf):
    if os.path.exists(output_pdf):
        return output_pdf

    ocrmypdf.ocr(
        input_pdf,
        output_pdf,
        force_ocr=True,   # ✅ choose ONE mode
        deskew=True,
        optimize=0        # ✅ disables pngquant
    )

    return output_pdf
