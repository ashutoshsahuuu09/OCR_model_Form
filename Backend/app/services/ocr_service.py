import os
import fitz
import pytesseract
import pdfplumber

from PIL import Image
from docx import Document

# ==========================================
# TESSERACT PATH
# ==========================================

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

# ==========================================
# EXTRACT TEXT
# ==========================================

def extract_text(file_path):

    ext = os.path.splitext(
        file_path
    )[1].lower()

    # ==========================================
    # IMAGE FILES
    # ==========================================

    if ext in [

        ".png",
        ".jpg",
        ".jpeg"

    ]:

        image = Image.open(
            file_path
        )

        text = pytesseract.image_to_string(
            image
        )

        return text

    # ==========================================
    # PDF FILES
    # ==========================================

    elif ext == ".pdf":

        text = ""

        with pdfplumber.open(
            file_path
        ) as pdf:

            for page in pdf.pages:

                extracted = page.extract_text()

                if extracted:

                    text += extracted + "\n"

        # OCR fallback

        if not text.strip():

            doc = fitz.open(
                file_path
            )

            for page in doc:

                pix = page.get_pixmap()

                img_path = (
                    "temp_page.png"
                )

                pix.save(img_path)

                image = Image.open(
                    img_path
                )

                text += pytesseract.image_to_string(
                    image
                )

        return text

    # ==========================================
    # DOCX FILES
    # ==========================================

    elif ext == ".docx":

        doc = Document(
            file_path
        )

        text = "\n".join(

            para.text

            for para in doc.paragraphs

        )

        return text

    # ==========================================
    # TXT FILES
    # ==========================================

    elif ext == ".txt":

        with open(

            file_path,

            "r",

            encoding="utf-8"

        ) as file:

            return file.read()

    # ==========================================
    # UNSUPPORTED
    # ==========================================

    else:

        return "Unsupported file format"