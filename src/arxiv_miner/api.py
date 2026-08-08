import xml.etree.ElementTree as ET
from typing import Any
import requests

ARXIV_API_URL = "https://export.arxiv.org/api/query"
SEMANTIC_SCHOLAR_BATCH_URL = "https://api.semanticscholar.org/graph/v1/paper/batch?fields=citationCount"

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
    
    papers = parse_atom_feed(response.text)
    
    # 論文のID一覧からSemantic Scholarの被引用数を一括取得
    arxiv_ids = [p["id"] for p in papers if p["id"]]
    citation_map = fetch_citation_counts_batch(arxiv_ids)
    
    for paper in papers:
        paper["citation_count"] = citation_map.get(paper["id"], 0)
        
    return papers

def fetch_citation_counts_batch(arxiv_ids: list[str]) -> dict[str, int]:
    """Semantic Scholar APIを使って複数論文の被引用数を1回のリクエストで一括取得する"""
    if not arxiv_ids:
        return {}

    paper_ids: list[str] = []
    for raw_id in arxiv_ids:
        # URLから純粋なarXiv ID (例: 2401.12345) を抽出
        clean_id = raw_id.split("/")[-1].split("v")[0]
        paper_ids.append(f"ARXIV:{clean_id}")

    try:
        response = requests.post(
            SEMANTIC_SCHOLAR_BATCH_URL,
            json={"ids": paper_ids},
            timeout=10
        )
        if response.status_code == 200:
            data = response.json()
            result: dict[str, int] = {}
            for original_id, paper_data in zip(arxiv_ids, data):
                count = paper_data.get("citationCount", 0) if paper_data else 0
                result[original_id] = count if count is not None else 0
            return result
    except Exception:
        pass

    return {id_str: 0 for id_str in arxiv_ids}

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
            "citation_count": 0,
        })

    return papers
