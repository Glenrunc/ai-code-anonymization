# Protocol — Anonymization of customer data when using AI coding assistants: a scoping review

Status: **draft** (not registered). Reporting guideline: PRISMA-ScR; search reporting: PRISMA-S.

## 1. Rationale

AI coding assistants (GitHub Copilot, Claude Code, Cursor, Codex, etc.) send source code,
configuration, logs, test fixtures and prompts to remote models. In client projects this
context often contains customer data: personal data (PII), health or financial data,
confidential business data and credentials. How practitioners and researchers anonymize,
pseudonymize or otherwise protect this data before, during or after the interaction with the
assistant is not mapped.

## 2. Objective and question

Map the techniques, tools, evaluations and gaps in the anonymization of customer data when
software is developed with AI coding assistants.

Review question: *What anonymization and data-protection approaches have been proposed or
evaluated for customer data exposed to AI coding assistants, how have they been evaluated,
and what gaps remain?*

Sub-questions:

1. Which kinds of customer data are exposed (code, data files, logs, prompts, secrets)?
2. Which approaches are used (anonymization, pseudonymization, redaction, masking, code
   obfuscation, PII/secret detection, local or self-hosted models, contractual controls)?
3. At which point of the workflow do they act (before the prompt, in a proxy, in the
   assistant, after generation)?
4. How are they evaluated (leakage, re-identification, utility of generated code, cost)?
5. Which legal frameworks are referenced (GDPR, AI Act, HIPAA, sector rules)?

## 3. Framework (PICOC)

PICOC is used (Kitchenham, software-engineering reviews). Only Population and Intervention
build the search string (P AND I); Comparison, Outcome and Context are eligibility criteria.

| Element | Definition |
|---|---|
| Population | AI coding assistants and LLM-based coding agents, and the developers/organizations using them |
| Intervention | Anonymization and data-protection approaches applied to data exposed to the assistant |
| Comparison | None required; when present: no anonymization, local/self-hosted models, zero-retention enterprise offers |
| Outcome | Data or privacy leakage, memorization, secret exposure, utility of generated code, compliance |
| Context | Software development on client/customer data: PII, health, financial, confidential data, credentials |

Known deviation: JBI and PRISMA-ScR recommend PCC for scoping reviews. PICOC was kept because
the field is software engineering; the mapping to PCC is P = Population, C = Intervention,
C = Context.

## 4. Eligibility criteria

Include:

- Studies on AI coding assistants or LLMs used for software-engineering tasks, **and**
- that propose, apply, evaluate or discuss the protection of customer/personal/confidential
  data exposed to them.
- Any study design: empirical, technical, tool papers, surveys of practitioners, position
  papers, reviews.
- Published 2021 or later (GitHub Copilot technical preview: June 2021). English or French.

Exclude:

- LLMs used **as the tool** to de-identify documents (e.g. clinical notes) with no coding
  assistant involved.
- Privacy of the model's training data only (e.g. differential privacy in pre-training on
  public code) with no link to data supplied by users of coding assistants.

Decision on training-data privacy (settled 2026-12-02, was "to discuss"): customer data
reaches a coding assistant through two channels, the context sent at inference (prompts,
files, logs) and the data used to fine-tune or adapt the model (an organization's private
repositories, tickets, databases). Studies on the second channel are therefore **included**
when the training or fine-tuning data is organizational, proprietary or personal (e.g.
fine-tuning a code model on private repositories, memorization and extraction of secrets or
PII from code models, machine unlearning of sensitive code). Studies on the privacy of
pre-training on public data only are **excluded**: no customer data is involved. Rationale:
the review question is about customer data exposed to the assistant, whatever the channel;
excluding all training-time work would miss memorization studies that measure exactly the
leakage risk of customer code.
- Code security in general (vulnerabilities in generated code) without a data-exposure angle.
- No full text available.

## 5. Information sources

Open sources only (decision 2026-12-02):

| Source | Access | Tool |
|---|---|---|
| OpenAlex, Semantic Scholar, arXiv | open | litpilot `search_sources` (named sysrev-search until 2026-12-03) |
| Grey literature: vendor documentation and data-handling policies (Anthropic, GitHub, OpenAI, Google, AWS, Cursor, Tabnine), OWASP Top 10 for LLM Applications, ENISA, CNIL, PII and secret-detection tools | open | targeted consultation, logged in `search/grey_literature.md` |
| Citation chasing (backward and forward) | open (OpenAlex) | litpilot `chase_citations` on included studies |
| IEEE Xplore, ACM Digital Library | institutional | **conditional**: searched only if validation (§6) shows missing studies published by IEEE or ACM |

Citation chasing rounds (amendment 2026-12-09, decided after the title/abstract screening of
round 1 and before its full-text results): chasing is iterative, following Wohlin's
snowballing guidelines for software engineering (2014). Round 1 starts from the studies
included on full text after the database search. Each later round starts only from the
studies newly included on full text by the previous round (backward and forward), and is
screened with the same method (§7). Chasing stops when a round adds no new study included
on full text, and after 3 rounds at most; a round that adds fewer than 5 new studies on full
text is the last one. The number of rounds and what each one added are reported (PRISMA
flow, §10).

Not searched: Scopus and Web of Science (paid, no access in this project); PubMed, Europe
PMC and ClinicalTrials.gov (off-topic).

Justification: OpenAlex indexes most of Crossref, including IEEE, ACM, Springer and
Elsevier venues, and arXiv holds most computer-science preprints of this fast-moving field
(2021 onwards). Semantic Scholar adds coverage of computer-science venues and abstracts.
Paid databases mainly add controlled vocabulary and curated indexing, which matter less for a
young field without established index terms. The adequacy of this choice is tested, not
assumed: the search is validated against independently chosen studies (§6), and IEEE Xplore
or ACM DL are added if studies from those publishers are missed.

## 6. Search

See `search/strategy.md`. Validated against `search/known_studies.txt`: 10 to 15 relevant
studies chosen independently of our search results (studies included in a prior systematic
review of the topic), checked with litpilot `check_known_studies`. Each missed study is
diagnosed: a missing term (proposed to the user, since it changes the strategy), a source not
searched (IEEE Xplore or ACM DL then searched), or a record outside the eligibility limits.

## 7. Selection

Records are deduplicated with litpilot, then **all** deduplicated records (1,503 in
review `60f7433c51ab`) are screened on title and abstract, then on full text, by the
automated method below, run by litpilot (`run_screening_pass`).

The keyword pre-filter (`search/concepts.json`, `src/ai_code_anonymization/domain/prefilter.py`)
is no longer used for selection. It is kept only as a cross-check: its keep/exclude split is
compared with the screening decisions in the log of `search/strategy.md`.

### 7.1 Automated decision method

All decisions of the review (sources, validation studies, screening, full-text eligibility,
data charting) are taken by large language models and logged; the human author defines the
question and the protocol, audits a sample and is consulted only for a change of the
research question, a result that contradicts this protocol, or an irreversible or public
action.

- **Two independent passes**: both use Claude Sonnet 5.5 (`claude-sonnet-5-5`); the second
  reads the records in reverse order. Each pass decides include / exclude for every record.
  Reason (decision 2026-12-03): to reduce usage, since Opus used about 2.4 times more per
  record than Sonnet in the abandoned v5 runs (USD 2.20 for 280 records vs USD 2.39 for 720,
  API-equivalent). The independence this costs is stated in §10.
- **Resolver**: Claude Opus 5.5 (`claude-opus-5-5`) judges the disagreements only; it sees
  both decisions and their reasons and gives a final, argued decision. Records on which the
  two passes agree take that decision.
- **One versioned instruction** for all passes: `screening-v1`, the system prompt of
  litpilot (`SYSTEM_PROMPT` in `litpilot/domain/screening_prompt.py`). It asks the
  model to judge each record only against the criteria and the information shown, without
  outside knowledge of the work; on title and abstract, to include when the record may meet
  the criteria or when the information is not enough to decide, and to exclude only when a
  criterion clearly fails; and to give each decision a reason written as
  "Category: detail", reusing the same categories.
- **Criteria**: §4 of this protocol (the "Include" and "Exclude" sections and the decision on
  training-data privacy), copied verbatim; every pass of a stage receives exactly the same
  text.
- **Independence**: each batch of records (20 per batch on title and abstract, one record per
  call on full text) is judged in a fresh, isolated `claude -p` session, without tools,
  settings, memory or session persistence. A pass never sees another pass's decisions (the
  resolver excepted) nor the conversation that launched it.
- **Agreement**: Cohen's kappa between the first and second passes, reported for each stage
  with the raw counts.
- **Full text**: the open-access PDF of each record included on title and abstract is
  retrieved by litpilot (`retrieve_full_texts`, via OpenAlex and arXiv) and judged
  alone, with the same criteria. Each decision must quote, word for word, the passage of the
  article it rests on; litpilot checks that the quote is in the extracted text and
  refuses the decision otherwise. Records whose PDF cannot be retrieved are counted as "not
  retrieved" (PRISMA) and are not judged.
- **Records**: decisions, models, instruction version and a fingerprint of the criteria are
  stored in the litpilot review and reported in its PRISMA report. Exports of the
  decisions go to `screening/` (not published: licensed metadata). Methodological decisions
  are logged in `search/strategy.md`.
- **Human audit**: at the end of title/abstract screening, 50 records drawn at random by
  litpilot (`screening_audit`; includes and excludes mixed) are screened by the author
  blind to the models' decisions. Agreement between the author and the final decisions
  (Cohen's kappa) is reported. A kappa below 0.6, or any include missed by the models, stops
  the review and leads to a revision of the instructions and a new screening of the affected
  records.
- The same method applies to full-text screening and to the records found by citation
  chasing (same title/abstract stage; the passes only handle the new records).

## 8. Data charting

Charting form to design in `extraction/` after a pilot on 5 included studies.

## 9. Synthesis

Descriptive mapping: tables and charts by data type, approach, workflow stage, evaluation and
legal framework; narrative summary of gaps. No quality appraisal (optional in scoping reviews).

## 10. Limitations

- **No paid databases.** Scopus and Web of Science are not searched; IEEE Xplore and ACM DL
  only if validation shows a gap. Studies indexed only there, or with poor metadata in
  OpenAlex, may be missed. Mitigation: validation against independent studies, citation
  chasing.
- **Uneven source behaviour.** Semantic Scholar cannot truncate inside a phrase and arXiv
  stems words; OpenAlex matches its own automatic keywords. Every deduplicated record is screened, so
  this noise costs screening effort but does not exclude records by keyword.
- **Automated decisions.** Screening and charting by language models can be systematically
  wrong in ways two passes do not reveal (shared blind spots): kappa between passes measures
  consistency, not validity. Both passes use the same model (Sonnet) and the same instruction
  (`screening-v1`), differing only in record order and session: they are not truly
  independent judges, so the kappa between them is probably optimistic. Mitigation: isolated
  sessions, an argued resolution by another model (Opus), and a blind human audit of 50
  records with reported agreement, which remains mandatory. Results depend on the model
  versions, which are recorded.
- **Title/abstract false negatives (declared, not corrected).** Two blind human audits of
  50 records each (round 1 kappa 0.50, which the author judged careless; round 2 kappa 0.757)
  found that the author included 6 of the 75 sampled records the models had excluded: 8.0%
  (95% Wilson CI 3.7%-16.4%), i.e. about 100 (48-211) of the 1,291 excluded records. The
  author decided (2026-12-03) to proceed without re-screening and to report this rate. The
  reference is one person's judgement: several of these 6 records (a multi-agent routing
  method, an API security tool, a synthetic health-data pipeline) look outside §4, so the rate
  measures disagreement with the author more than proven misses. Citation chasing from the
  included studies partly mitigates it. One round-2 disagreement may come from an abstract
  shown truncated to the author.
- **Single human author.** The audit is done by one person; no second human reviewer.
- **Validation set.** The validation studies were chosen by the model from a prior review's
  references and from its own knowledge of the field, so they may share the model's view of
  the topic. Once a validation set has been used to derive new search terms, it no longer
  measures recall independently; a second, untouched set is needed for that.
- **Grey literature** is consulted in a targeted, not exhaustive, way and reflects vendor
  documentation at the date of consultation, which changes often.
- **Scope limits.** 2021 onwards, English and French only; a fast-moving field where
  preprints dominate and may change after publication.
