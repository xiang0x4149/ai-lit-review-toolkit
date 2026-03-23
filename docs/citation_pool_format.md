# Citation Pool Format

This document specifies the expected format for citation pool files used throughout the workflow.

## Format: CSL-JSON

Citation pools use [CSL-JSON](https://citeproc-js.readthedocs.io/en/latest/csl-json/markup.html) format, which is the native export format of Zotero and many other reference managers.

A citation pool is a JSON array of citation objects:

```json
[
  {
    "id": "unique-identifier",
    "type": "article-journal",
    "DOI": "10.1234/example.2024.001",
    "title": "Effects of urbanization on local biodiversity patterns",
    "author": [
      {"family": "Smith", "given": "Jane"},
      {"family": "Zhang", "given": "Wei"}
    ],
    "issued": {"date-parts": [[2024, 3]]},
    "container-title": "Freshwater Biology",
    "volume": "69",
    "issue": "3",
    "page": "415-430"
  }
]
```

## Required Fields

| Field | Type | Description |
|-------|------|-------------|
| `DOI` | string | Digital Object Identifier. Primary key for matching and deduplication. If no DOI exists, use another stable unique identifier. |
| `title` | string | Full title of the work |
| `author` | array | Array of `{"family": "...", "given": "..."}` objects |
| `issued` | object | Publication date as `{"date-parts": [[year, month]]}` or `{"date-parts": [[year]]}` |
| `type` | string | CSL type: `article-journal`, `book`, `chapter`, `thesis`, etc. |

## Optional Fields

| Field | Type | Description |
|-------|------|-------------|
| `container-title` | string | Journal or book title |
| `volume`, `issue`, `page` | string | Standard bibliographic fields |
| `abstract` | string | Paper abstract (useful for planning model) |
| `value_note_file` | string | **Toolkit extension.** Relative path to a structured reading notes file for this paper. See below. |

## The `value_note_file` Extension

If you have structured reading notes for a paper (extracted key findings, relevance assessment, usage suggestions), you can link them via the `value_note_file` field:

```json
{
  "DOI": "10.1234/example.2024.001",
  "title": "...",
  "value_note_file": "value_notes/doi_10.1234_example.2024.001.json"
}
```

The writing model can then read these notes for deeper understanding of the paper's content, beyond what's available from the title and abstract alone.

### Suggested Value Notes Structure

```json
{
  "schema": "paper_value_notes",
  "version": "0.3",
  "paper": {
    "doi": "10.1234/example.2024.001",
    "title": "...",
    "year": 2024
  },
  "decision": {
    "worth_citing": true,
    "rationale": "Provides direct evidence for Section 3 arguments"
  },
  "value_notes": [
    {
      "note_id": "N01",
      "statement": "Key finding or insight from this paper",
      "how_to_use": "Use to support the argument that ...",
      "evidence_support_confidence": 0.9
    }
  ]
}
```

This schema is a suggestion, not a requirement. Any structured format that helps the writing model understand what a paper contributes to the review will work.

## How to Export from Zotero

1. In Zotero, select the references you want to include in the citation pool
2. Right-click → "Export Items..."
3. Format: **CSL JSON**
4. Save as `citation_pool.json`

If you have multiple reference groups (e.g., core papers vs. supplementary), export them as separate files.

## Chinese-Language References

Chinese references follow the same CSL-JSON structure. Author names use the Chinese convention:

```json
{
  "DOI": "10.xxxx/example",
  "title": "某省主要城市绿地植被群落结构特征",
  "author": [
    {"family": "曾", "given": "芳发"},
    {"family": "李", "given": "明"}
  ],
  "issued": {"date-parts": [[2025]]},
  "type": "article-journal",
  "container-title": "生态学报"
}
```

## DOI-Based Operations

The toolkit uses DOI as the primary identifier for:
- **Deduplication**: When merging multiple citation pools, entries with the same DOI (case-insensitive) are merged
- **Subset extraction**: The `scripts/extract_citations.py` utility extracts citations by DOI list
- **Pointer resolution**: `value_note_file` links are resolved relative to the citation pool file's directory
