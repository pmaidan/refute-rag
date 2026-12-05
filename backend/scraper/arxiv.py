from pathlib import Path
from urllib.parse import urlparse
from urllib.request import urlretrieve

import arxiv

def download_arxiv(
    query: str,
    output_dir: str | Path,
    limit: int = 5,
) -> list[Path]:
    root = Path(output_dir)
    root.mkdir(parents=True, exist_ok=True)

    pdf_paths: list[Path] = []
    client = arxiv.Client()
    search = arxiv.Search(query=query, max_results=limit)

    for result in client.results(search):
        paper_id = urlparse(result.entry_id).path.rstrip("/").rsplit("/", 1)[-1]
        pdf_path = root / f"{paper_id}.pdf"
        urlretrieve(result.pdf_url, pdf_path)
        pdf_paths.append(pdf_path)

    return pdf_paths

# TODO: Text extraction from PDF files. Can be done using PyMuPDF
