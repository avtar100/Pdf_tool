#%%
"""
PDF Utility CLI Tool
Author: Avtar Mohan Raj
Description: Merge, split, extract text, and extract keyword-based pages from PDF files.
"""

from PyPDF2 import PdfReader, PdfWriter
import pdfplumber
from typing import List
import argparse
import sys


def extract_text(pdf_path: str, page: int = None) -> str:
    """Return text from whole PDF or a single page (0-indexed)."""
    with pdfplumber.open(pdf_path) as pdf:
        if page is None:
            return "\n".join([p.extract_text() or "" for p in pdf.pages])
        else:
            return pdf.pages[page].extract_text() or ""


def merge_pdfs(paths: List[str], out_path: str = "merged.pdf") -> str:
    writer = PdfWriter()
    for p in paths:
        reader = PdfReader(p)
        for pg in reader.pages:
            writer.add_page(pg)
    with open(out_path, "wb") as f:
        writer.write(f)
    return out_path


def split_pdf(path: str, out_pattern: str = "page_{:03d}.pdf") -> List[str]:
    reader = PdfReader(path)
    created = []
    for i, page in enumerate(reader.pages):
        writer = PdfWriter()
        writer.add_page(page)
        name = out_pattern.format(i + 1)
        with open(name, "wb") as f:
            writer.write(f)
        created.append(name)
    return created


def extract_pages_with_keyword(path: str, keyword: str, out_path: str = "extracted.pdf") -> str:
    reader = PdfReader(path)
    writer = PdfWriter()

    for page in reader.pages:
        try:
            text = page.extract_text() or ""
        except Exception:
            text = ""

        if keyword.lower() in text.lower():
            writer.add_page(page)

    if len(writer.pages) == 0:
        return ""

    with open(out_path, "wb") as f:
        writer.write(f)

    return out_path


def main():
    parser = argparse.ArgumentParser(
        description="PDF Utility Tool - Merge, Split, Extract Text, Extract by Keyword"
    )

    subparsers = parser.add_subparsers(dest="command")

    # Extract text
    extract_parser = subparsers.add_parser("extract", help="Extract full text from PDF")
    extract_parser.add_argument("pdf_path", help="Path to PDF file")

    # Merge PDFs
    merge_parser = subparsers.add_parser("merge", help="Merge multiple PDFs")
    merge_parser.add_argument("pdfs", nargs="+", help="List of PDF files to merge")
    merge_parser.add_argument("--out", default="merged.pdf", help="Output file name")

    # Split PDF
    split_parser = subparsers.add_parser("split", help="Split PDF into individual pages")
    split_parser.add_argument("pdf_path", help="Path to PDF file")

    # Extract by keyword
    keyword_parser = subparsers.add_parser("keyword", help="Extract pages containing keyword")
    keyword_parser.add_argument("pdf_path", help="Path to PDF file")
    keyword_parser.add_argument("keyword", help="Keyword to search for")
    keyword_parser.add_argument("--out", default="extracted.pdf", help="Output file name")

    args = parser.parse_args()

    try:
        if args.command == "extract":
            text = extract_text(args.pdf_path)
            print(text[:1000])

        elif args.command == "merge":
            output = merge_pdfs(args.pdfs, args.out)
            print(f"[+] Merged files into {output}")

        elif args.command == "split":
            files = split_pdf(args.pdf_path)
            print(f"[+] Created {len(files)} files")

        elif args.command == "keyword":
            output = extract_pages_with_keyword(args.pdf_path, args.keyword, args.out)
            if output:
                print(f"[+] Saved pages to {output}")
            else:
                print("[!] No pages found with that keyword")

        else:
            parser.print_help()

    except Exception as e:
        print(f"[!] Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
#%%
