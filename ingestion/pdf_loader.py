import pymupdf

def extract_text_from_pdf(file):
    """
    extract terom every page of an uploaded PDF.
    """

    extracted_pages = []

    pdf_document = pymupdf.open(stream=file.read(), filetype="pdf")

    for page_number, page in enumerate(pdf_document, start=1):
        text = page.get_text("text")
        if text.strip():
            extracted_pages.append(
                {
                    "text": text.strip(),
                    "metadata":{
                        "source":file.name,
                        "page_number": page_number
                    } 
                }
            )
    pdf_document.close()
    return extracted_pages