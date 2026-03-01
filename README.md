# PDF Tools — Python PDF Utility Script

A powerful and flexible PDF processing tool written in Python using **PyPDF2** and **pdfplumber**.  
This script provides essential PDF operations including text extraction, splitting PDFs by page, merging multiple PDF files, and extracting only the pages that contain a specific keyword.

Perfect for automation work, document processing tasks, freelancing projects, and portfolio demonstrations.

---

## ✨ Features

### ✔ Extract Text
Extract text from:
- The entire PDF  
- A specific page number (0-indexed)
- python pdf_tool.py extract sample.pdf 

### ✔ Merge Multiple PDFs
Combine any number of PDF files into a single document.
python pdf_tool.py merge file1.pdf file2.pdf --out merged.pdf

### ✔ Split a PDF
Split a PDF into individual pages:
python pdf_tool.py split sample.pdf

pip install -r requirements.txt
