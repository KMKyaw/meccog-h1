# Method

MecCog Step 1 submission.

- **Team:** 6916904
- **Hypothesis:** H1, Lower endosome pH ("In some types of non-Alzheimer's, non-aged human brain cells, for example astrocytes, APOE4 causes reduced endosome pH compared with APOE3.")
- **Submission date:** 2026-12-09

This is a deliberately small submission (5 papers, 17 findings, one hypothesis). It is meant to be valid and honest, not exhaustive.

## 1. Who did the work

Several agents and one person (`collab`).

- **Screening agent** (Claude Opus 5.5, spawned by the orchestrator): ran the extra Europe PMC queries, screened titles and abstracts, and returned a ranked candidate list as a text report.
- **Orchestrating agent** (Claude Opus 5.5, in Claude Code): read the challenge pages and templates, wrote the Europe PMC queries and ran them, screened the result titles, wrote the build script and the extraction prompt, set up the validator, and assembled the spreadsheet.
- **Extraction sub-agents** (Claude Sonnet 5.5, spawned by the orchestrating agent): each was given one to three papers plus `prompts/extraction_prompt.md`, read the full text and returned candidate finding rows as JSON. They passed work back to the orchestrator as text reports; they wrote no files except scratch copies of page text.
- **Verification sub-agents** (Claude Sonnet 5.5): re-read the raw full text of the five papers in a browser and checked every quote word for word, and filled in missing figure panels and statistics.
- **Person:** the team leader, who directed the work and KaungMK (team leader, the only member) chose the hypothesis and the repository, and reviewed some of the output as described in section 5.

Sub-agents that first ran on Opus 5.5 were stopped by a model safeguard (a biology-content flag) before returning results; the extraction was re-run on Sonnet 5.5. None of the stopped agents' output is in the submission.

## 2. Model and version

- Orchestrating agent: `claude-opus-5-5` (Claude Code / Claude desktop app, run locally).
- Extraction and verification sub-agents: `claude-sonnet-5-5` (same app, run locally).
- The session switched model mid-way: the orchestrator ran on Opus 5.5 until the extraction step and on Sonnet 5.5 afterwards. The screening of search results (section 3) was done on Opus 5.5.

## 3. How papers were found

One source: the Europe PMC REST API (`/webservices/rest/search`), which covers PubMed/MEDLINE, PMC and bioRxiv/medRxiv preprints. The exact queries, hit counts and the reasons for exclusion are in `search/search_log.md`. In short:

- A full-text query for APOE4 AND endosomal/lysosomal terms AND pH terms returned 2,163 hits and was abandoned as too broad.
- The working query restricted to title/abstract (APOE4 synonyms AND endosome/lysosome/vesicle terms AND pH, acidification, NHE6 or V-ATPase) returned 24 hits. Titles were screened by the agent; five were kept (the H1 starting paper, Xian 2018, Pohlkamp 2021, Krogsaeter 2025, and the Revanna 2026 preprint).
- A separate screening agent (Opus 5.5) screened a wider query (244 hits, requiring a phrase such as "endosomal pH" or "lysosomal pH") and five more Europe PMC queries, including the citations of the H1 starting paper (see the log). It found six further papers that appear to measure endo/lysosomal pH by APOE isoform (Bell 2025, Machlovi 2022, Larramona-Arcas 2020, Nechushtai 2026, Nyberg 2025, Somogyi 2023) and one preprint abstract (Park 2026). **None of these were extracted into this submission**, so it is incomplete by design; the screening agent's notes on them were not checked against the papers.
- PubMed, Google Scholar and Semantic Scholar were not searched directly, and reference lists were not searched.

## 4. How full text was obtained

Order of routes: Europe PMC full-text XML for open-access PMC papers; where that returned errors (HTTP 500/503/timeouts), the PMC article page opened in the Claude desktop app's built-in browser and read as text. A summarising web-fetch tool was used by some extraction agents, so every quote was re-checked against raw text by the verification agents.

- Full text reached: Prasad & Rao 2018 (main text, legends), Krogsaeter 2025, Xian 2018, Pohlkamp 2021. For Prasad & Rao 2018, the SI Appendix was not reached; rows that rest on SI panels say so, with provenance `full_text_unavailable` for the p value and sample size.
- Not reached: the Revanna 2026 bioRxiv preprint (Cloudflare block, not open access in Europe PMC). Its single row is abstract-only, with provenance `full_text_unavailable`. 1 of 5 papers (20%) was therefore abstract-only.
- Publisher sites (pnas.org) and the bioRxiv full-text pages blocked automated access; no attempt was made to bypass bot checks.

## 5. What a human checked

The team leader says they spot-checked some rows against the papers but did not record which rows or how many, so **no row-by-row human check is claimed**. Treat the output as agent-extracted and only partly human-reviewed.

Automated checks, all done by agents: the 7 quotes from Krogsaeter 2025, Revanna 2026, Xian 2018 and Pohlkamp 2021 were each compared with the raw text by a second agent and found verbatim (the Xian quote was then cut to a verbatim prefix of 7 words). The 10 Prasad & Rao 2018 quotes were copied from the raw PMC text by one agent and were not independently re-checked. The spreadsheet passes the validator.

## 6. Anything else

- **The evidence is mixed and the hypothesis is only partly supported.** Prasad & Rao 2018 reports more acidic endosomes in ApoE4 astrocytes, but in mouse knock-in astrocytes, not human brain cells. The two other papers that measured lysosomal pH (Krogsaeter 2025 in Neuro-2a cells; Revanna 2026, abstract only) report *less* acidic lysosomes with APOE4. Those rows are marked "CONTRADICTS". The Xian and Pohlkamp rows are weak (relevance 0.2 to 0.3) because no pH was measured in an APOE-isoform comparison; they are kept because they bear on the NHE6 mechanism and run in the opposite direction to H1.
- **Scope calls:** lysosomal pH rows are included, scored as class 5 or weak, because the paper reports them in the same figure as the endosomal result. A human-brain-transcriptome row (Prasad & Rao Fig 4B) is aged Alzheimer's tissue, outside H1's non-AD, non-aged wording, and says so.
- **Effect size column:** pH differences are not percentages or fold changes, so pH differences are written as `qualitative` with the numbers in the description.
- **Revanna 2026** has no PubMed record, so its source type is `Other` and its PubMed ID is N/A.
- **Validator:** the validator script could not be downloaded directly in this environment. It was read from the resources page and re-typed locally with identical logic (only some output text was changed), then checked against the organisers' example workbook, which it accepts. The submission should be re-checked with the Validate button on the submission page.
- **Known weaknesses:** one source for searching; one hypothesis; 5 papers, with six more candidate papers identified but not extracted; reliance on LLM agents for extraction, with spot verification of quotes but not of every figure value.

## Code and prompts

- `prompts/extraction_prompt.md`: the prompt sent to the extraction sub-agents.
- `scripts/build_submission.py`: fills the official template from `data/h1_findings.json` and checks the rules the validator checks.
- `data/h1_findings.json`: the findings the spreadsheet is built from.
- `search/search_log.md`: queries, hit counts and exclusions.
- `template/submission_template.xlsx`: the official template, unchanged.
- The spreadsheet is uploaded on the challenge submission page, not stored here; rebuild it with `scripts/build_submission.py template/submission_template.xlsx data/h1_findings.json out.xlsx <this commit's SHA>`.
