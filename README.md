# combine-pdfs

Two CLI tools for working with large PDF collections:

- **`combine.py`** — merge all PDFs in a folder into a single `combined.pdf`
- **`search.py`** — search `combined.pdf` for pages containing all specified keywords, and export them to `results.pdf`

---

## Setup

```bash
python3 -m venv env
source env/bin/activate
pip install -r requirements.txt
```

---

## Usage

### 1. Combine PDFs

Place all your PDF files in the same directory as `combine.py`, then run:

```bash
python combine.py
```

This merges every `.pdf` in the folder (alphabetically) into `combined.pdf`.

---

### 2. Search for keywords

```bash
python search.py word1,word2,word3
```

- Words are **comma-separated, no spaces**
- Search is **case-insensitive**
- Only pages containing **all** specified words are returned
- Matching pages are saved to `results.pdf`

**Example:**

```bash
python search.py income,inequality,environment
```

```
Building text cache (first-time only, this takes ~30-60s)...
  500/4766 pages  (231 pages/s, ~18s left)
  ...
Cache saved to .text_cache.pkl
Searching 4766 pages for: income, inequality, environment
Search completed in 0.02s
Found 2 matching page(s): [4489, 4673]
Done -> results.pdf
```

**The first run** extracts and caches all page text (~30s for a 4,700-page PDF).  
**Every subsequent search** loads the cache and completes in under a second.

To rebuild the cache (e.g. after updating `combined.pdf`):

```bash
rm .text_cache.pkl
python search.py your,words
```

---

## Notes

- `combined.pdf` and `results.pdf` are excluded from version control (see `.gitignore`)
- The text cache `.text_cache.pkl` is also excluded — it is regenerated automatically on first run
