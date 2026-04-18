import os
import pikepdf

def combine_pdfs_in_folder(folder_path, output_filename="combined.pdf"):
    pdf_files = sorted(
        f for f in os.listdir(folder_path)
        if f.lower().endswith('.pdf') and f != output_filename
    )
    total = len(pdf_files)
    merged = 0

    with pikepdf.Pdf.new() as output:
        for i, pdf_file in enumerate(pdf_files, 1):
            path = os.path.join(folder_path, pdf_file)
            try:
                with pikepdf.Pdf.open(path, suppress_warnings=True) as src:
                    output.pages.extend(src.pages)
                merged += 1
                print(f"[{i}/{total}] {pdf_file}")
            except Exception as e:
                print(f"[{i}/{total}] SKIPPED {pdf_file}: {e}")

        output_path = os.path.join(folder_path, output_filename)
        output.save(output_path)

    print(f"\nDone — combined {merged}/{total} PDFs into {output_filename}")

if __name__ == "__main__":
    folder = os.path.dirname(os.path.abspath(__file__))
    combine_pdfs_in_folder(folder)