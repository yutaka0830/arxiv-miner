# arxiv-miner

[![CI Test Suite](https://github.com/yutaka0830/arxiv-miner/actions/workflows/test.yml/badge.svg)](https://github.com/yutaka0830/arxiv-miner/actions)
![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Python Version](https://img.shields.io/badge/python-3.10%2B-blue)

`arxiv-miner` is a fast Python CLI tool to retrieve, extract, and analyze research trends, top authors, and citation impacts directly from the **arXiv API** and **Semantic Scholar API**.

## Purpose
Searching research trends manually across dozens of academic abstracts is time-consuming. `arxiv-miner` automates data retrieval, calculates term frequencies using NumPy & Pandas, and fetches citation counts to highlight influential papers instantly.

## Quick Start (Usage)

### Installation
Clone the repository and sync dependencies with `uv`:
```bash
git clone [https://github.com/yutaka0830/arxiv-miner.git](https://github.com/yutaka0830/arxiv-miner.git)
cd arxiv-miner
uv sync

cat << 'EOF' > README.md
# arxiv-miner

[![CI Test Suite](https://github.com/yutaka0830/arxiv-miner/actions/workflows/test.yml/badge.svg)](https://github.com/yutaka0830/arxiv-miner/actions)
![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Python Version](https://img.shields.io/badge/python-3.10%2B-blue)

`arxiv-miner` is a fast Python CLI tool to retrieve, extract, and analyze research trends, top authors, and citation impacts directly from the **arXiv API** and **Semantic Scholar API**.

## Purpose
Searching research trends manually across dozens of academic abstracts is time-consuming. `arxiv-miner` automates data retrieval, calculates term frequencies using NumPy & Pandas, and fetches citation counts to highlight influential papers instantly.

## Quick Start (Usage)

### Installation
Clone the repository and sync dependencies with `uv`:
```bash
git clone [https://github.com/yutaka0830/arxiv-miner.git](https://github.com/yutaka0830/arxiv-miner.git)
cd arxiv-miner
uv sync
uv run arxiv-miner --query "quantum computing" --num 10
uv run arxiv-miner --query "quantum computing" --num 30 --year 2024 --output result.csv --plot keywords.pdf
cat << 'EOF' > src/arxiv_miner/analyzer.py
import os
import re
from collections import Counter
from typing import Any

import matplotlib
matplotlib.use("Agg")  # Codespaces/CI 環境での DISPLAY エラー防止
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

STOPWORDS = {
    "the", "a", "an", "and", "or", "in", "on", "at", "to", "for", "of", "with",
    "by", "from", "is", "are", "was", "were", "this", "that", "these", "those",
    "we", "our", "you", "it", "its", "be", "been", "using", "based", "proposed",
    "paper", "method", "model", "results", "show", "via", "new", "can"
}

def papers_to_dataframe(papers: list[dict[str, Any]]) -> pd.DataFrame:
    if not papers:
        return pd.DataFrame(columns=["id", "title", "summary", "published", "authors", "author_count", "citation_count"])
    df = pd.DataFrame(papers)
    df["published"] = pd.to_datetime(df["published"])
    return df

def filter_by_year(df: pd.DataFrame, start_year: int) -> pd.DataFrame:
    if df.empty or "published" not in df.columns:
        return df
    return df[df["published"].dt.year >= start_year].reset_index(drop=True)

def extract_top_keywords(df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    if df.empty:
        return pd.DataFrame(columns=["keyword", "count", "frequency"])

    text_corpus = " ".join(df["title"].fillna("") + " " + df["summary"].fillna("")).lower()
    words = re.findall(r"\b[a-zA-Z]{3,}\b", text_corpus)
    filtered_words = [w for w in words if w not in STOPWORDS]

    counts = Counter(filtered_words)
    top_items = counts.most_common(top_n)

    res_df = pd.DataFrame(top_items, columns=["keyword", "count"])
    counts_array = res_df["count"].to_numpy()
    total_count = np.sum(counts_array) if len(counts_array) > 0 else 1
    res_df["frequency"] = np.round(counts_array / total_count, 4)
    return res_df

def get_top_authors(df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    if df.empty:
        return pd.DataFrame(columns=["author", "paper_count"])

    all_authors = [author for author_list in df["authors"] for author in author_list]
    counts = Counter(all_authors).most_common(top_n)
    return pd.DataFrame(counts, columns=["author", "paper_count"])

def get_top_cited_papers(df: pd.DataFrame, top_n: int = 5) -> pd.DataFrame:
    if df.empty or "citation_count" not in df.columns:
        return pd.DataFrame(columns=["title", "published", "citation_count"])
    
    sorted_df = df.sort_values(by="citation_count", ascending=False)
    return sorted_df[["title", "published", "citation_count"]].head(top_n)

def save_keyword_chart(keywords_df: pd.DataFrame, output_path: str = "keywords.pdf") -> None:
    """キーワード分布をPDF/PNG保存する安全なグラフ生成関数"""
    if keywords_df.empty or "keyword" not in keywords_df.columns or "count" not in keywords_df.columns:
        return

    dir_name = os.path.dirname(output_path)
    if dir_name:
        os.makedirs(dir_name, exist_ok=True)

    keywords = keywords_df["keyword"].astype(str).tolist()[::-1]
    counts = keywords_df["count"].tolist()[::-1]

    plt.figure(figsize=(7, 4))
    plt.barh(keywords, counts, color="#2b5c8f")
    plt.xlabel("Frequency Count")
    plt.title("Top Keywords Analysis")
    plt.tight_layout()

    ext = os.path.splitext(output_path)[1].lower().lstrip(".")
    fmt = ext if ext in ["pdf", "png", "svg"] else "pdf"

    plt.savefig(output_path, format=fmt)
    plt.close()
