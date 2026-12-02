"""Read and write record CSV files exported by sysrev-search, and the concept term file."""

import csv
import json
from collections.abc import Sequence
from pathlib import Path


def read_rows(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        return list(reader.fieldnames or []), rows


def write_rows(path: Path, header: Sequence[str], rows: Sequence[dict[str, str]]) -> None:
    with path.open("x", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=header, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def load_concepts(path: Path) -> list[tuple[str, list[str]]]:
    data: dict[str, list[str]] = json.loads(path.read_text(encoding="utf-8"))
    return list(data.items())
