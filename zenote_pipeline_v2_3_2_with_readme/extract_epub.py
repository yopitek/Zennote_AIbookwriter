#!/usr/bin/env python3
import ebooklib
from ebooklib import epub
from bs4 import BeautifulSoup
import sys

def extract_text_from_epub(epub_path):
    """Extract text content from an EPUB file."""
    book = epub.read_epub(epub_path)
    chapters = []

    for item in book.get_items():
        if item.get_type() == ebooklib.ITEM_DOCUMENT:
            soup = BeautifulSoup(item.get_content(), 'html.parser')
            text = soup.get_text()
            # Clean up whitespace
            text = '\n'.join(line.strip() for line in text.splitlines() if line.strip())
            if text:
                chapters.append(text)

    return '\n\n'.join(chapters)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python extract_epub.py <epub_file>")
        sys.exit(1)

    epub_path = sys.argv[1]
    text = extract_text_from_epub(epub_path)
    print(text)
