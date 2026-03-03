import fitz  # PyMuPDF
import docx
import sys
import os

def parse_pdf(file_path):
    """Extract text from a PDF file."""
    text = ""
    try:
        doc = fitz.open(file_path)
        for page in doc:
            text += page.get_text()
        doc.close()
    except Exception as e:
        return f"Error parsing PDF: {str(e)}"
    return text

def parse_docx(file_path):
    """Extract text from a .docx file."""
    text = ""
    try:
        doc = docx.Document(file_path)
        for para in doc.paragraphs:
            text += para.text + "\n"
    except Exception as e:
        return f"Error parsing DOCX: {str(e)}"
    return text

def chunk_text(text, chunk_size=4000):
    """Split text into smaller chunks of approximately chunk_size characters."""
    chunks = []
    # Split by double newline to avoid cutting in the middle of a paragraph
    paragraphs = text.split('\n\n')
    current_chunk = ""
    
    for p in paragraphs:
        if len(current_chunk) + len(p) < chunk_size:
            current_chunk += p + "\n\n"
        else:
            if current_chunk:
                chunks.append(current_chunk.strip())
            current_chunk = p + "\n\n"
    
    if current_chunk:
        chunks.append(current_chunk.strip())
    return chunks

def main():
    if len(sys.argv) < 2:
        print("Usage: python parse_document.py <file_path>")
        return

    file_path = sys.argv[1]
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' not found.")
        return

    ext = os.path.splitext(file_path)[1].lower()
    if ext == ".pdf":
        content = parse_pdf(file_path)
    elif ext == ".docx":
        content = parse_docx(file_path)
    else:
        print(f"Error: Unsupported file extension '{ext}'.")
        return

    # Print first 500 characters to verify
    print("--- DOCUMENT START ---")
    print(content[:1000] + "...")
    print("--- DOCUMENT END ---")

if __name__ == "__main__":
    main()
