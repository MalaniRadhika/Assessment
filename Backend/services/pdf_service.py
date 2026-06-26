import os 
import uuid
import fitz
UPLOAD_DIR ="uploads"
def save_pdf(file):
    os.makedirs(UPLOAD_DIR,
                exist_ok=True)
    filename =f"{uuid.uuid4()}.pdf"
    path = os.path.join(
        UPLOAD_DIR , filename
    )
    with open(path,"wb") as f :
        f.write(file.file.read())
    return path 


def extract_pdf_pages(path):
    pdf = fitz.open(path)
    pages=[]
    for page_no in range(len(pdf)):
        page = pdf[page_no]
        text = page.get_text()

        pages.append({
            "page":page_no + 1,
            "text" : text
        })
    return pages