# Search log — H1 (lower endosome pH)

All searches run on 2026-12-09 against the Europe PMC REST API
(`https://www.ebi.ac.uk/europepmc/webservices/rest/search`, `resultType=lite`),
which indexes MEDLINE/PubMed, PMC and preprint servers (bioRxiv, medRxiv, Research Square).
Queries were issued by the agent through the Claude desktop app's built-in browser.
"Kept" = titles/abstracts screened as possibly bearing on H1 and sent for full-text reading.

| # | Query | Hits | Kept | Notes |
|---|-------|------|------|-------|
| Q0 | `(APOE4 OR apoE4 OR "apolipoprotein E4" OR "APOE e4" OR "APOE ε4") AND (endosom* OR endolysosom* OR lysosom*) AND (pH OR acidif* OR alkalin*)` (all fields incl. full text) | 2163 | 0 | Too broad: matches any OA paper mentioning these words anywhere. Abandoned in favour of title/abstract restriction. |
| Q1 | `TITLE_ABS:(APOE4 OR apoE4 OR "apolipoprotein E4" OR "apoE 4" OR "APOE e4" OR "APOE ε4" OR "E4 isoform") AND TITLE_ABS:(endosom* OR endolysosom* OR lysosom* OR vesic*) AND TITLE_ABS:(pH OR acidif* OR alkalin* OR NHE6 OR "V-ATPase")` | 24 | 5 | Core query; all 24 titles screened by the agent (Opus 5.5) from the title and journal fields, without reading abstracts. Kept the H1 starting paper (Prasad & Rao 2018, PMID 29946028), Xian 2018, Pohlkamp 2021, Krogsaeter 2025 and the Revanna 2026 preprint. Dropped as not primary data on endo/lysosomal pH by genotype: reviews, patents, two ApoE biophysics papers at low pH (no cells), a dermal-fibroblast biomarker pilot, a 2006 lysosomal-stability paper, an NHE6 structure paper, duplicate bioRxiv versions of kept papers, and two HDAC/endolysosomal-pH papers that are not about APOE. |
| Q2 | `(APOE4 OR apoE4 OR "apolipoprotein E4" OR "ApoE ε4" OR "APOE e4") AND ("endosomal pH" OR "lysosomal pH" OR "endolysosomal pH" OR "endo-lysosomal pH" OR "vesicular pH" OR "luminal pH") AND (SRC:MED OR SRC:PPR)` (all fields, sorted by citations) | 244 | 0 | Titles screened by a separate screening agent (Opus 5.5). It also ran five further Europe PMC queries: NHE6/V-ATPase terms (19 hits), LysoTracker/acidification terms (34), pHrodo/dextran full-text terms (210), pH/alkalinization terms in title or abstract (44), and the 166 citations of Prasad & Rao 2018. Its full query list and hit counts are in its report, summarised here. It reported six further primary papers that, by its reading, measure endo/lysosomal pH by APOE isoform, **none of which were extracted into the submission**: Bell 2025 (PMID 40845853), Machlovi 2022 (35031484), Larramona-Arcas 2020 (32517777), Nechushtai 2026 (42274838), Nyberg 2025 (40675218) and Somogyi 2023 (36825945), plus the Park 2026 preprint abstract (PPR1237392). These are unverified: the screening agent's notes were not checked against the papers. |

## Candidates seen but not included

| Source | Reason |
|--------|--------|
| Prasad & Rao 2018 JBC (PMID 29567836) | HDAC regulation of endolysosomal pH in other cell types; no APOE isoform comparison. |
| Ji et al. 2006 JBC (PMID 16298992) | ApoE4 and lysosomal membrane stability; no pH measurement. |
| Garai 2011; Weers 2003 | In-vitro biophysics of purified ApoE isoforms; no cells. |
| Lee et al. 2025 Biomedicines (PMID 41595571) | Dermal-fibroblast biomarker pilot; not screened in full text. |
| Reviews and patents | Not primary findings. |

## Searches not run

No PubMed web search, Google Scholar, or Semantic Scholar queries were run. Citation-chain search was limited to the citing papers of Prasad & Rao 2018 (Europe PMC `citations` endpoint, 166 records); reference lists of the included papers were not searched. About two dozen further candidates were flagged by the screening agent as possible but unverified and were not read.
