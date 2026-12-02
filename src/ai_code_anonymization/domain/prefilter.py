"""Title/abstract/keywords pre-filter: keep records that contain a term of every concept.

Mirrors a database field restriction such as Scopus TITLE-ABS-KEY, so that every source is
held to the same rule whatever its own search does (Semantic Scholar cannot truncate inside
a phrase, arXiv stems words). Matching rules follow the search strings: a term is a phrase,
`*` at the end truncates the last word, matching is case-insensitive and punctuation
(hyphens included) counts as a space.
"""

import re
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from enum import Enum

_NON_ALNUM = re.compile(r"[^0-9a-z]+")


class Decision(Enum):
    KEEP = "keep"
    NO_ABSTRACT = "no_abstract"  # cannot be judged automatically: manual check
    EXCLUDE = "exclude"


@dataclass(frozen=True)
class Record:
    title: str
    abstract: str
    keywords: str


@dataclass(frozen=True)
class Concept:
    pattern: re.Pattern[str]

    def matches(self, normalized_text: str) -> bool:
        return self.pattern.search(normalized_text) is not None


def normalize(text: str) -> str:
    return _NON_ALNUM.sub(" ", text.lower()).strip()


def _term_regex(term: str) -> str:
    # normalize() drops the trailing "*"; a truncated phrase just has no end boundary.
    phrase = re.escape(normalize(term))
    return rf"\b{phrase}" + ("" if term.endswith("*") else r"\b")


def compile_concept(terms: Iterable[str]) -> Concept:
    parts = [_term_regex(term) for term in terms]
    if not parts:
        raise ValueError("a concept needs at least one term")
    return Concept(re.compile("|".join(parts)))


def decide(record: Record, concepts: Sequence[Concept]) -> Decision:
    if not concepts:
        raise ValueError("decide needs at least one concept")
    text = normalize(f"{record.title} {record.abstract} {record.keywords}")
    if all(concept.matches(text) for concept in concepts):
        return Decision.KEEP
    if not record.abstract.strip():
        return Decision.NO_ABSTRACT
    return Decision.EXCLUDE
