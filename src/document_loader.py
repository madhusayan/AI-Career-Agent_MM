
from docx import Document

from pathlib import Path

def read_docx(file):
    """
        Reads a Word document and returns its contents as text.
        """
    doc_text = ""
    document = Document(file)
    # print(document.paragraphs)
    for p in document.paragraphs:
        # print(p.text)
        docp = p.text
        doc_text += docp + "\n"
    return doc_text

