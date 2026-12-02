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
| OpenAlex, Semantic Scholar, arXiv | open | sysrev-search `search_sources` |
| Grey literature: vendor documentation and data-handling policies (Anthropic, GitHub, OpenAI, Google, AWS, Cursor, Tabnine), OWASP Top 10 for LLM Applications, ENISA, CNIL, PII and secret-detection tools | open | targeted consultation, logged in `search/grey_literature.md` |
| Citation chasing (backward and forward) | open (OpenAlex) | sysrev-search `chase_citations` on included studies |
| IEEE Xplore, ACM Digital Library | institutional | **conditional**: searched only if validation (§6) shows missing studies published by IEEE or ACM |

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
review of the topic), checked with sysrev-search `check_known_studies`. Each missed study is
diagnosed: a missing term (proposed to the user, since it changes the strategy), a source not
searched (IEEE Xplore or ACM DL then searched), or a record outside the eligibility limits.

## 7. Selection

Automated pre-filter (reported in PRISMA as "records excluded by automation tools"):
sources do not all apply the search strings the same way (Semantic Scholar cannot
truncate inside a phrase; arXiv stems words; a record merged across sources carries the
text of each), so open-source records are kept only when title, abstract or keywords
contain at least one term of each search concept, with the same truncation rules as the
search strings (`search/concepts.json`, code in
`src/ai_code_anonymization/domain/prefilter.py`). Records without an abstract that fail the
test are not excluded but screened by hand.

Records are deduplicated with sysrev-search, then screened on title and abstract, then on
full text, by the automated method below.

### 7.1 Automated decision method

All decisions of the review (sources, validation studies, screening, full-text eligibility,
data charting) are taken by a large language model and logged; the human author defines the
question and the protocol, audits a sample and is consulted only for a change of the
research question, a result that contradicts this protocol, or an irreversible or public
action.

- **Model**: Claude Opus 5.5 (`claude-opus-5-5`), through Claude Code. The model id is
  recorded with every decision; a change of model is logged and applies only to later
  decisions.
- **Two independent passes** ("two reviewers"): each record is screened twice with two
  different instructions written from the eligibility criteria (§4): pass A reads the
  criteria as inclusion tests, pass B as exclusion tests and is asked for the excluding
  criterion. Pass B never sees the decisions of pass A. Each decision is include / exclude /
  unsure, with a one-sentence reason citing the criterion. Unsure counts as include at the
  title/abstract stage (the full text decides).
- **Agreement**: Cohen's kappa between passes A and B (include vs. exclude, unsure merged
  with include), reported for each stage with the raw counts.
- **Resolution**: every disagreement goes to a third pass that sees both decisions and
  their reasons and gives an argued final decision.
- **Records**: decisions are written to `screening/decisions_*.csv` (record id, stage, pass,
  model, instruction version, decision, reason, criterion). The instructions themselves are
  versioned in the repository; methodological decisions are logged in `search/strategy.md`.
  Screening files are not published (they contain licensed metadata).
- **Control of the pre-filter**: 100 records drawn at random among those excluded by the
  automated pre-filter are screened with the same method; any include triggers a review of
  the pre-filter.
- **Human audit**: at the end of title/abstract screening, 50 records drawn at random
  (includes and excludes mixed) are screened by the author blind to the model's decisions.
  Agreement between the author and the final model decisions (Cohen's kappa) is reported. A
  kappa below 0.6, or any include missed by the model, leads to a revision of the
  instructions and a new screening of the affected records.
- The same method applies to full-text screening (with the reason for each exclusion) and to
  the records found by citation chasing.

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
  stems words; OpenAlex matches its own automatic keywords. The pre-filter applies one rule
  to all sources, at the cost of excluding records whose matching text is only in fields we
  do not see.
- **Automated decisions.** Screening and charting by a language model can be systematically
  wrong in ways two passes of the same model do not reveal (shared blind spots): kappa
  between passes measures consistency, not validity. Mitigation: different instructions per
  pass, argued resolution, a blind human audit of 50 records with reported agreement. The
  results depend on the model version; decisions are logged with the model id.
- **Single human author.** The audit is done by one person; no second human reviewer.
- **Validation set.** The validation studies were chosen by the model from a prior review's
  references and from its own knowledge of the field, so they may share the model's view of
  the topic. Once a validation set has been used to derive new search terms, it no longer
  measures recall independently; a second, untouched set is needed for that.
- **Grey literature** is consulted in a targeted, not exhaustive, way and reflects vendor
  documentation at the date of consultation, which changes often.
- **Scope limits.** 2021 onwards, English and French only; a fast-moving field where
  preprints dominate and may change after publication.
