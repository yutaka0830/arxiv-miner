import re
from collections import Counter
from typing import Any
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
        return pd.DataFrame(columns=["id", "title", "summary", "published", "authors", "author_count"])
    df = pd.DataFrame(papers)
    df["published"] = pd.to_datetime(df["published"])
    return df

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
