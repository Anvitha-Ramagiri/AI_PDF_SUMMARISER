import fitz

def extract_pdf(pdf_path):

    doc = fitz.open(pdf_path)

    text = ""

    pages = len(doc)

    for page in doc:

        text += page.get_text()

    doc.close()

    words = len(text.split())

    characters = len(text)

    reading_time = max(1, words // 200)

    return {

        "text": text,

        "pages": pages,

        "words": words,

        "characters": characters,

        "reading_time": reading_time

    }