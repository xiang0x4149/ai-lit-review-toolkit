#!/usr/bin/env python3
"""
Extract a citation subset from a citation pool by DOI list.

Usage:
    python extract_citations.py --pool citation_pool.json --ids "10.1016/j.envres.2022.001234,10.1088/envhealth.2023.005678" --output citations_T1.json
    python extract_citations.py --pool citation_pool.json --id-file doi_list.txt --output citations_T1.json

The DOI matching is case-insensitive.
"""

import argparse
import json
import sys


def load_pool(path: str) -> list[dict]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def load_id_list(ids_str: str | None, id_file: str | None) -> list[str]:
    dois = []
    if ids_str:
        dois.extend(d.strip() for d in ids_str.split(",") if d.strip())
    if id_file:
        with open(id_file, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):
                    dois.append(line)
    return [d.lower() for d in dois]


def extract(pool: list[dict], target_dois: list[str]) -> tuple[list[dict], list[str]]:
    doi_to_entry = {}
    for entry in pool:
        doi = entry.get("DOI", "").lower()
        if doi:
            doi_to_entry[doi] = entry

    matched = []
    missing = []
    for doi in target_dois:
        if doi in doi_to_entry:
            matched.append(doi_to_entry[doi])
        else:
            missing.append(doi)
    return matched, missing


def main():
    parser = argparse.ArgumentParser(
        description="Extract citation subset from a CSL-JSON pool by DOI list."
    )
    parser.add_argument("--pool", required=True, help="Path to the citation pool JSON file")
    parser.add_argument("--ids", default=None, help="Comma-separated DOI list")
    parser.add_argument("--id-file", default=None, help="Path to a file with one DOI per line")
    parser.add_argument("--output", required=True, help="Output path for the subset JSON")
    args = parser.parse_args()

    if not args.ids and not args.id_file:
        print("Error: provide --ids or --id-file (or both).", file=sys.stderr)
        sys.exit(1)

    pool = load_pool(args.pool)
    target_dois = load_id_list(args.ids, args.id_file)

    if not target_dois:
        print("Error: no DOIs provided.", file=sys.stderr)
        sys.exit(1)

    matched, missing = extract(pool, target_dois)

    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(matched, f, ensure_ascii=False, indent=2)

    print(f"Extracted {len(matched)}/{len(target_dois)} citations to {args.output}")
    if missing:
        print(f"Missing DOIs ({len(missing)}):")
        for doi in missing:
            print(f"  - {doi}")


if __name__ == "__main__":
    main()
