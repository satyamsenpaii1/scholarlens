from pathlib import Path
import pymupdf

# project root --> opens file above app/. no matter current location
DATA_DIR = Path(__file__).resolve().parent.parent/"data"

MIN_CHAR_PER_PAGE =  50

def extract_pages(pdf_path) -> list[dict]:
    """Read one pdf and return list of {source,page,txt}"""
    pages: list[dict] = []

    with pymupdf.open(pdf_path) as doc:
        for index , page in enumerate(doc):
            text = page.get_text().strip()
            page_number = index+1

            if len(text)<MIN_CHAR_PER_PAGE:
                print(
                    f"  [warning] {pdf_path.name} page {page_number}: "
                    f"only {len(text)} chars (scanned or image-only?)"
                )
                continue

            pages.append({
                "source": pdf_path.name,
                "page": page_number,
                "text": text,
            })

        return pages

def extract_all_pdfs(data_dir = DATA_DIR):
    ## extract all pages from each pdf
    all_pages : list[dict] = []
    pdf_files = sorted(data_dir.glob("*.pdf"))

    if not pdf_files:
        print(f"No PDFs found in {data_dir}")
        return all_pages

    for pdf_path in pdf_files:
        pages = extract_pages(pdf_path)
        total_char = sum(len(p["text"]) for p in pages)
        print(f"{pdf_path.name}: {len(pages)} usable pages")
        all_pages.extend(pages)

    return all_pages

if __name__ == "__main__":
    results = extract_all_pdfs()
    if results:
        sample = results[0]
        print("\n---Sample (first usable page)---")
        print(f"Source:{sample['source']} | page: {sample['page']}" )
        print(sample["text"][:500])