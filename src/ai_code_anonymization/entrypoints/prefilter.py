"""CLI: pre-filter a sysrev-search CSV export on title, abstract and keywords.

Usage: uv run python -m ai_code_anonymization.entrypoints.prefilter \
    RECORDS_CSV CONCEPTS_JSON KEPT_CSV EXCLUDED_CSV

KEPT_CSV gets `keep` and `no_abstract` records (the latter need a manual check),
EXCLUDED_CSV gets `exclude` records. Output files must not exist.
"""

import argparse
import sys
from collections import Counter
from collections.abc import Sequence
from pathlib import Path

from ai_code_anonymization.adapters.records_csv import load_concepts, read_rows, write_rows
from ai_code_anonymization.domain.prefilter import Decision, Record, compile_concept, decide


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Pre-filter a sysrev-search CSV export on title, abstract and keywords."
    )
    for name in ("records", "concepts", "kept", "excluded"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args(argv)

    concepts = [compile_concept(terms) for _, terms in load_concepts(args.concepts)]
    header, rows = read_rows(args.records)
    kept: list[dict[str, str]] = []
    excluded: list[dict[str, str]] = []
    counts: Counter[Decision] = Counter()
    for row in rows:
        record = Record(row.get("title", ""), row.get("abstract", ""), row.get("keywords", ""))
        decision = decide(record, concepts)
        counts[decision] += 1
        (excluded if decision is Decision.EXCLUDE else kept).append(
            {**row, "prefilter": decision.value}
        )

    out_header = [*header, "prefilter"]
    write_rows(args.kept, out_header, kept)
    write_rows(args.excluded, out_header, excluded)
    print(f"records: {len(rows)}")
    for decision in Decision:
        print(f"{decision.value}: {counts[decision]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
