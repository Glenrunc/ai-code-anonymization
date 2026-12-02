import json
from pathlib import Path

import pytest

from ai_code_anonymization.entrypoints.prefilter import main

CSV = (
    "id,title,abstract,keywords\n"
    "SRS1,Anonymizing data for coding agents,We test.,\n"
    "SRS2,Coding agents for refactoring,We measure speed.,\n"
    "SRS3,Coding agents in practice,,\n"
)


def test_main_splits_records_into_kept_and_excluded_files(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    records = tmp_path / "records.csv"
    records.write_text(CSV, encoding="utf-8")
    concepts = tmp_path / "concepts.json"
    concepts.write_text(
        json.dumps({"population": ["coding agent*"], "intervention": ["anonymiz*"]}),
        encoding="utf-8",
    )
    kept, excluded = tmp_path / "kept.csv", tmp_path / "excluded.csv"

    code = main([str(records), str(concepts), str(kept), str(excluded)])

    assert code == 0
    assert kept.read_text(encoding="utf-8").splitlines() == [
        "id,title,abstract,keywords,prefilter",
        "SRS1,Anonymizing data for coding agents,We test.,,keep",
        "SRS3,Coding agents in practice,,,no_abstract",
    ]
    assert excluded.read_text(encoding="utf-8").splitlines() == [
        "id,title,abstract,keywords,prefilter",
        "SRS2,Coding agents for refactoring,We measure speed.,,exclude",
    ]
    assert capsys.readouterr().out.splitlines() == [
        "records: 3",
        "keep: 1",
        "no_abstract: 1",
        "exclude: 1",
    ]


def write_inputs(tmp_path: Path, csv_text: str) -> list[str]:
    records = tmp_path / "records.csv"
    records.write_text(csv_text, encoding="utf-8")
    concepts = tmp_path / "concepts.json"
    concepts.write_text(
        json.dumps({"population": ["coding agent*"], "intervention": ["anonymiz*"]}),
        encoding="utf-8",
    )
    return [str(records), str(concepts), str(tmp_path / "kept.csv"), str(tmp_path / "ex.csv")]


def test_main_uses_keywords_and_counts_every_record(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    args = write_inputs(
        tmp_path,
        "id,title,abstract,keywords\n"
        "SRS1,Coding agents,An abstract.,anonymization\n"
        "SRS2,Coding agents again,Another abstract.,anonymized logs\n",
    )

    main(args)

    assert capsys.readouterr().out.splitlines()[:2] == ["records: 2", "keep: 2"]


def test_main_accepts_exports_without_abstract_or_keywords_columns(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    args = write_inputs(tmp_path, "id,title\nSRS1,Coding agents in practice\n")

    main(args)

    assert capsys.readouterr().out.splitlines() == [
        "records: 1",
        "keep: 0",
        "no_abstract: 1",
        "exclude: 0",
    ]
