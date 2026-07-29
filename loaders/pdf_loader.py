import fitz
import os


def load_pdf(pdf_path):
    """
    Reads a PDF file and returns all extracted text.
    """

    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    text = ""

    try:
        document = fitz.open(pdf_path)

        for page in document:
            text += page.get_text()


        return text

    except Exception as e:
        raise Exception(f"Error reading PDF: {e}")
    finally:
        if document:
            document.close()