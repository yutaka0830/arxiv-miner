import xml.etree.ElementTree as ET
from typing import Any
import requests

ARXIV_API_URL = "https://export.arxiv.org/api/query"

def fetch_arxiv_papers(query: str, max_results: int = 50) -> list[dict[str, Any]]:
    params: dict[str, str | int] = {
        "search_query": f"all:{query}",
        "start": 0,
        "max_results": max_results,
        "sortBy": "submittedDate",
        "sortOrder": "descending",
    }
    response = requests.get(ARXIV_API_URL, params=params, timeout=15)
    response.raise_for_status()
    return parse_atom_feed(response.text)

def parse_atom_feed(xml_content: str) -> list[dict[str, Any]]:
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    root = ET.fromstring(xml_content)
    papers: list[dict[str, Any]] = []

    for entry in root.findall("atom:entry", ns):
        title_elem = entry.find("atom:title", ns)
        summary_elem = entry.find("atom:summary", ns)
        published_elem = entry.find("atom:published", ns)
        id_elem = entry.find("atom:id", ns)

        authors: list[str] = []
        for author in entry.findall("atom:author", ns):
            name_elem = author.find("atom:name", ns)
            if name_elem is not None and name_elem.text:
                authors.append(name_elem.text)

        title_text = title_elem.text if title_elem is not None and title_elem.text is not None else ""
        summary_text = summary_elem.text if summary_elem is not None and summary_elem.text is not None else ""
        published_text = published_elem.text if published_elem is not None and published_elem.text is not None else ""
        id_text = id_elem.text if id_elem is not None and id_elem.text is not None else ""

        papers.append({
            "id": id_text,
            "title": title_text.strip().replace("\n", " "),
            "summary": summary_text.strip().replace("\n", " "),
            "published": published_text[:10],
            "authors": authors,
            "author_count": len(authors),
        })

    return papers
