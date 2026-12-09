# Extraction prompt (sent to each extraction sub-agent)

The orchestrating agent sent this prompt, with `{PAPERS}` replaced by one to three papers
(PMID, PMCID, DOI), to sub-agents running the same model. The sub-agents read full text over
the web and returned rows as JSON. They wrote no files.

---

You are extracting experimental findings for a curation challenge (MecCog Step 1).

HYPOTHESIS H1 (verbatim): "In some types of non-Alzheimer's, non-aged human brain cells, for example
astrocytes, APOE4 causes reduced endosome pH compared with APOE3."
Variable A = APOE genotype/isoform (APOE4 vs APOE3). Variable B = endosomal (luminal) pH.
Lower pH = more acidic = SUPPORTS H1. Higher pH / impaired acidification under APOE4 = CONTRADICTS H1.
No difference = evidence against; record it. Model systems are in scope; record the system precisely.

PAPERS: {PAPERS}

HOW TO READ: fetch full text from Europe PMC
`https://www.ebi.ac.uk/europepmc/webservices/rest/{PMCID}/fullTextXML`; if there is no PMCID or it
fails, try the publisher page via the DOI (https://doi.org/{DOI}), then bioRxiv for preprints. Read the
Results and EVERY figure legend. Record which route worked. If only the abstract is reachable, say so and
use provenance `full_text_unavailable` for statistics you could not check.

WHAT IS A FINDING: one experiment (one figure panel or one table/text result) that bears on H1:
- direct: endosomal/lysosomal/endolysosomal pH measured (ratiometric dextran, LysoSensor, pHluorin,
  pHrodo, etc.) in APOE4 vs APOE3 (or APOE4 vs APOE2/KO, or recombinant ApoE4 vs ApoE3) — class 1;
- surrogate output: an acidity proxy (LysoTracker intensity, cathepsin activity, transferrin/receptor
  processing) or a pH regulator (NHE6 expression, V-ATPase) measured by genotype — class 3;
- surrogate input: A perturbed through something else (e.g. an NHE6 knockdown or HDAC inhibitor used
  to mimic or reverse the APOE4 state) with pH measured — class 2 or 4.
Include contradicting and null results. Do not include findings that do not touch pH or its direct
regulators (e.g. amyloid uptake alone) unless the paper uses them as the readout of the pH change, and
then say so. Typically 1-6 findings per paper. Do not pad.

FOR EACH FINDING RETURN a JSON object with these keys:
- `paper`: PMID
- `description`: one plain-English sentence: what was done and observed (direction explicit).
- `quote`: an EXACT, verbatim excerpt from the paper's text or legend supporting the finding, AT MOST
  15 WORDS, copied character-for-character (you may cut a sentence short but never change words).
  "N/A" if none.
- `summary`: structured notation, e.g. `(APOE3 -> APOE4) -> (lower endosomal pH)`.
- `relevance`: 0-1, how much this finding bears on H1 as worded.
- `system`: species, cell type, source (e.g. primary astrocytes from human APOE3/APOE4 targeted-
  replacement mice, age), treatment, assay. Add "Caveat:" for departures from H1's system.
- `location`: panel-level, e.g. "Fig 2C"; for text-only results quote the location ("Results, para X").
- `effect_size` + `effect_size_prov`: as printed (e.g. "0.3" pH units is NOT an allowed format —
  allowed formats are a percentage "40%", fold change "2.5x", standardized "d=3.7", "qualitative",
  or "N/A"). For a pH difference you may write the pH values in `description` and use "qualitative"
  with provenance `printed_in_text` if printed, or `visual_only` if only shown in a graph. Only write
  a "~" estimate with `estimated_from_figure` if you actually measured it off the figure. Never invent.
- `p_value` + `p_value_prov`: exact number or inequality as printed; for starred panels the inequality
  the legend assigns to the stars with `visual_only`; never estimated from a figure.
- `sample_size` + `sample_size_prov`: as printed (whole number or range), else N/A with
  `not_found_in_source`.
- `directness_class`: 1-5 (see above; 5 = other, explain in description).
- `directness_strength`: one of "1 very strong", "2 strong", "3 moderate", "4 weak", "5 very weak".
- `notes`: anything a checker should know (e.g. which comparison the p value belongs to).
Provenance codes: printed_in_text, visual_only, estimated_from_figure, supplement_only,
not_found_in_source, full_text_unavailable, ambiguous_panel. If a provenance code means "no value"
(not_found_in_source, full_text_unavailable, ambiguous_panel) the value must be "N/A".

ALSO RETURN per paper: PMID, DOI, PMCID, source type ("PubMed published" or "PubMed preprint"),
access route used, and a one-line note if the paper turned out NOT to bear on H1 (then no findings).
Accuracy over volume: every value must be checkable at the cited location.
