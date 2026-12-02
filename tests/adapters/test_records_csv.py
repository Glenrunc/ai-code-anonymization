import json
from pathlib import Path

import pytest

from ai_code_anonymization.adapters.records_csv import load_concepts, read_rows, write_rows


def test_read_rows_returns_header_and_rows(tmp_path: Path) -> None:
    path = tmp_path / "records.csv"
    path.write_text("id,title,abstract\nSRS1,A title,An abstract\n", encoding="utf-8")

    header, rows = read_rows(path)

    assert header == ["id", "title", "abstract"]
    assert rows == [{"id": "SRS1", "title": "A title", "abstract": "An abstract"}]


def test_write_rows_round_trips_with_extra_column(tmp_path: Path) -> None:
    path = tmp_path / "out.csv"

    write_rows(path, ["id", "prefilter"], [{"id": "SRS1", "prefilter": "keep"}])

    assert path.read_bytes() == b"id,prefilter\nSRS1,keep\n"


def test_write_rows_refuses_to_overwrite(tmp_path: Path) -> None:
    path = tmp_path / "out.csv"
    path.write_text("existing", encoding="utf-8")

    with pytest.raises(FileExistsError):
        write_rows(path, ["id"], [])
    assert path.read_text(encoding="utf-8") == "existing"


def test_load_concepts_reads_named_term_lists_in_order(tmp_path: Path) -> None:
    path = tmp_path / "concepts.json"
    path.write_text(
        json.dumps({"population": ["coding agent*"], "intervention": ["anonymiz*", "PII"]}),
        encoding="utf-8",
    )

    assert load_concepts(path) == [
        ("population", ["coding agent*"]),
        ("intervention", ["anonymiz*", "PII"]),
    ]


def test_read_rows_keeps_line_breaks_inside_quoted_fields(tmp_path: Path) -> None:
    path = tmp_path / "records.csv"
    path.write_bytes(b'id,abstract\r\nSRS1,"line one\r\nline two"\r\n')

    _, rows = read_rows(path)

    assert rows == [{"id": "SRS1", "abstract": "line one\r\nline two"}]
