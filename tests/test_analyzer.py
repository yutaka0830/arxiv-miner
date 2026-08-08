import pytest
from arxiv_miner.api import parse_atom_feed
from arxiv_miner.analyzer import (
    extract_top_keywords,
    get_top_authors,
    papers_to_dataframe,
)

MOCK_XML = """<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <entry>
    <id>http://arxiv.org/abs/2601.00001</id>
    <title>Quantum Neural Networks for Optimization</title>
    <summary>We propose a quantum neural network model for combinatorial optimization.</summary>
    <published>2026-01-15T00:00:00Z</published>
    <author><name>Alice Smith</name></author>
    <author><name>Bob Jones</name></author>
  </entry>
  <entry>
    <id>http://arxiv.org/abs/2601.00002</id>
    <title>Optimization in Quantum Machine Learning</title>
    <summary>Machine learning applications on noisy quantum processors using neural networks.</summary>
    <published>2026-02-10T00:00:00Z</published>
    <author><name>Alice Smith</name></author>
  </entry>
</feed>
"""

def test_parse_atom_feed() -> None:
    papers = parse_atom_feed(MOCK_XML)
    assert len(papers) == 2
    assert papers[0]["title"] == "Quantum Neural Networks for Optimization"

def test_analyzer_functions() -> None:
    papers = parse_atom_feed(MOCK_XML)
    df = papers_to_dataframe(papers)
    assert len(df) == 2

    keywords = extract_top_keywords(df, top_n=3)
    assert not keywords.empty

    authors = get_top_authors(df, top_n=2)
    assert authors.iloc[0]["author"] == "Alice Smith"
