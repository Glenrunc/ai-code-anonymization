import pytest

from ai_code_anonymization.domain.prefilter import (
    Concept,
    Decision,
    Record,
    compile_concept,
    decide,
    normalize,
)

# Built inside each test (not at import time) so mutation testing exercises compile_concept.
POPULATION_TERMS = ["coding agent*", "GitHub Copilot", "code LLM", "AI-assisted programming"]
INTERVENTION_TERMS = ["anonymiz*", "de-identification", "PII detection"]


def concepts() -> tuple[Concept, Concept]:
    return compile_concept(POPULATION_TERMS), compile_concept(INTERVENTION_TERMS)


def record(title: str = "", abstract: str = "", keywords: str = "") -> Record:
    return Record(title=title, abstract=abstract, keywords=keywords)


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("AI-Assisted  Programming!", "ai assisted programming"),
        ("De-Identification; PII", "de identification pii"),
        ("  ", ""),
    ],
)
def test_normalize_lowercases_and_replaces_punctuation_with_single_spaces(
    raw: str, expected: str
) -> None:
    assert normalize(raw) == expected


@pytest.mark.parametrize(
    ("text", "matches"),
    [
        ("we study coding agents in industry", True),  # truncation: agent*
        ("a coding agent", True),
        ("github copilot usage", True),
        ("a code llm for repair", True),
        ("code llms are large", False),  # no truncation: exact word only
        ("ai assisted programming", True),  # hyphen in term vs space in text
        ("decoding agents", False),  # phrase must start at a word boundary
        ("copilot", False),  # bare word of a phrase is not enough
        ("the code llm", True),  # phrase at the end of the text
        ("code llm2", False),  # no truncation: end boundary also excludes digits
    ],
)
def test_compiled_concept_matches_phrases_with_truncation_and_word_boundaries(
    text: str, matches: bool
) -> None:
    assert compile_concept(POPULATION_TERMS).matches(text) is matches


def test_compile_concept_rejects_empty_term_list() -> None:
    with pytest.raises(ValueError, match=r"^a concept needs at least one term$"):
        compile_concept([])


def test_record_with_both_concepts_in_title_is_kept() -> None:
    r = record(title="Anonymizing prompts sent by coding agents", abstract="We evaluate.")
    assert decide(r, concepts()) is Decision.KEEP


def test_concepts_may_be_split_across_title_abstract_and_keywords() -> None:
    r = record(title="GitHub Copilot in banks", abstract="Results.", keywords="PII detection")
    assert decide(r, concepts()) is Decision.KEEP


def test_record_missing_one_concept_is_excluded() -> None:
    r = record(title="Coding agents for refactoring", abstract="We measure speed.")
    assert decide(r, concepts()) is Decision.EXCLUDE


def test_record_without_abstract_and_missing_a_concept_goes_to_manual_check() -> None:
    r = record(title="Coding agents in practice", abstract="   ")
    assert decide(r, concepts()) is Decision.NO_ABSTRACT


def test_record_without_abstract_but_with_both_concepts_is_kept() -> None:
    r = record(title="De-identification for coding agents", abstract="")
    assert decide(r, concepts()) is Decision.KEEP


def test_decide_requires_at_least_one_concept() -> None:
    with pytest.raises(ValueError, match=r"^decide needs at least one concept$"):
        decide(record(title="x", abstract="y"), ())
