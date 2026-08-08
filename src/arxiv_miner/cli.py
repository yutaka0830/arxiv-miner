import argparse
import sys
from arxiv_miner.api import fetch_arxiv_papers
from arxiv_miner.analyzer import (
    extract_top_keywords,
    filter_by_year,
    get_top_authors,
    get_top_cited_papers,
    papers_to_dataframe,
    save_keyword_chart,
)

def main() -> None:
    parser = argparse.ArgumentParser(description="arXiv Research Trend & Co-authorship Miner")
    parser.add_argument("-q", "--query", type=str, required=True, help="Search query")
    parser.add_argument("-n", "--num", type=int, default=50, help="Number of papers to fetch")
    parser.add_argument("-y", "--year", type=int, default=None, help="Filter papers published in or after this year")
    parser.add_argument("-o", "--output", type=str, default=None, help="Output CSV path")
    parser.add_argument("--plot", type=str, default=None, help="Save keyword distribution chart PDF path")

    args = parser.parse_args()

    print(f"Fetching {args.num} papers for query: '{args.query}' (including citation counts)...")
    try:
        papers = fetch_arxiv_papers(args.query, max_results=args.num)
    except Exception as e:
        print(f"Error fetching data from arXiv API: {e}", file=sys.stderr)
        sys.exit(1)

    df = papers_to_dataframe(papers)
    
    if args.year:
        df = filter_by_year(df, args.year)
        print(f"[+] Filtered: {len(df)} papers published in or after {args.year}.")

    keywords_df = extract_top_keywords(df, top_n=5)
    print("\n--- Top Keywords ---")
    print(keywords_df.to_string(index=False))

    authors_df = get_top_authors(df, top_n=5)
    print("\n--- Top Authors ---")
    print(authors_df.to_string(index=False))

    cited_df = get_top_cited_papers(df, top_n=5)
    print("\n--- Top Cited Papers (Impact) ---")
    print(cited_df.to_string(index=False))

    if args.output:
        df.to_csv(args.output, index=False)
        print(f"\n[+] Saved dataset to {args.output}")

    if args.plot:
        save_keyword_chart(keywords_df, args.plot)
        print(f"[+] Saved keyword plot to {args.plot}")

if __name__ == "__main__":
    main()
