#!/usr/bin/env python3
"""
search.py - Search combined.pdf for pages containing ALL specified words.

Usage:
    python search.py word1,word2,word3
    python search.py income,inequality,environment

First run: builds a text cache (~seconds). Every subsequent search is instant.
Output: results.pdf containing only the matching pages.
"""

import sys
import os
import pickle
import time
import fitz  # PyMuPDF


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PDF_PATH    = os.path.join(SCRIPT_DIR, "combined.pdf")
OUTPUT_PATH = os.path.join(SCRIPT_DIR, "results.pdf")
CACHE_PATH  = os.path.join(SCRIPT_DIR, ".text_cache.pkl")


def build_cache(pdf_path: str, cache_path: str) -> list[str]:
    """Extract text from every page using PyMuPDF and save to a cache file."""
    print("Building text cache (first-time only, this takes ~30-60s)...")
    doc = fitz.open(pdf_path)
    total = len(doc)
    texts: list[str] = []
    t0 = time.time()
    for i, page in enumerate(doc):
        texts.append(page.get_text().lower())
        if (i + 1) % 500 == 0 or (i + 1) == total:
            elapsed = time.time() - t0
            rate = (i + 1) / elapsed
            remaining = (total - i - 1) / rate
            print(f"  {i+1}/{total} pages  ({rate:.0f} pages/s, ~{remaining:.0f}s left)", flush=True)
    doc.close()
    with open(cache_path, "wb") as f:
        pickle.dump(texts, f, protocol=pickle.HIGHEST_PROTOCOL)
    print(f"Cache saved to {cache_path}")
    return texts


def load_cache(cache_path: str) -> list[str]:
    print("Loading text cache...", flush=True)
    with open(cache_path, "rb") as f:
        return pickle.load(f)


def search(texts: list[str], words: list[str]) -> list[int]:
    """Return 1-based page numbers where ALL words appear."""
    return [
        i + 1
        for i, text in enumerate(texts)
        if all(w in text for w in words)
    ]


def extract_pages(pdf_path: str, page_numbers: list[int], output_path: str) -> None:
    """Write a new PDF with only the matching pages."""
    src = fitz.open(pdf_path)
    dst = fitz.open()
    for pn in page_numbers:
        dst.insert_pdf(src, from_page=pn - 1, to_page=pn - 1)
    dst.save(output_path)
    src.close()
    dst.close()


def main():
    if len(sys.argv) < 2:
        print("Usage: python search.py word1,word2,word3")
        print("Example: python search.py income,inequality,environment")
        sys.exit(1)

    words = [w.strip().lower() for w in sys.argv[1].split(",") if w.strip()]
    if not words:
        print("Error: no words provided.")
        sys.exit(1)

    if not os.path.exists(PDF_PATH):
        print(f"Error: {PDF_PATH} not found.")
        sys.exit(1)

    # Build or load cache
    if os.path.exists(CACHE_PATH):
        texts = load_cache(CACHE_PATH)
    else:
        texts = build_cache(PDF_PATH, CACHE_PATH)

    print(f"Searching {len(texts)} pages for: {', '.join(words)}", flush=True)
    t0 = time.time()
    matching = search(texts, words)
    print(f"Search completed in {time.time() - t0:.2f}s")

    if not matching:
        print("No pages found containing all of those words.")
        sys.exit(0)

    print(f"Found {len(matching)} matching page(s): {matching}")
    print("Extracting pages to results.pdf...")
    extract_pages(PDF_PATH, matching, OUTPUT_PATH)
    print(f"Done -> {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
