# PROSTATE merge report

## Word counts

| Source part | Words |
|---|---|
| Book: CA_Prostate_Practical_Notes.md (whole file) | 33,723 |
| PS Ch 30 "Carcinoma Prostate" (Pratik_Shah_Supplement.md lines 6924–7546) | 11,091 |
| PS strays (mpMRI 5312–5370; Number Game 8249–8254; lines 3123, 3130, 3132, 3222, 3979) | 564 |
| USI Vol 1 lines 1–634 (Ch 2–5) | 8,499 |
| **Total source** | **53,877** |
| **Merged PROSTATE.md** | **32,898** |
| **Reduction** | **38.9%** |

The PS "Staging/Names" chapter (Ch 16) has no prostate-specific content. The First in Urology entries (Ouchi: first ultrasound of the prostate; Barry: IPSS) were taken from line 3979.

The chapter has 28 sections in the brief's order: case flow, history, examination, investigations (sections 4–9), staging (10–11), management by stage (12–25), special scenarios (26), the model case sheet with 25 class, notebook and USI case variants (27), and viva points (28). All 6 USI figures are kept with unchanged paths and italic captions.

## Fact audit

- **Method.**
  1. A script listed every numeric token of two or more digits in each source (book, PS Ch 30, PS mpMRI strays, USI) and flagged source lines with numbers missing from the merged file.
  2. A second pass did the same for capitalised and named terms (trials, eponyms, acronyms, drug names).
  3. Flagged items were checked by hand against their source sections.
- **Fixed during the audit.** These were exact figures that had been rounded or dropped:
  - USI trial tables:
    - TROPIC: OS events 318/378 vs 346/377 (OR 2.11), follow-up 25.5 months
    - CARD: CIs, p-values and 9.2-month follow-up
    - AFFIRM: 14.4-month follow-up
    - PREVAIL: CIs and "≈80% lower progression risk"
    - VISION: 99.2% CI and OS CI
    - TheraP: differences and p-values
    - PROfound: CIs, cohort B CI, ORR odds ratio and the full adverse-event figures
    - COU-AA-302: p = 0.0033
    - SPARTAN, PROSPER and ARAMIS: p-values
    - LATITUDE: CIs
  - ProtecT event counts.
  - Zometa 039 and denosumab p-values.
  - PSMA vs bone-scan AUC CIs.
  - PCTCG "98% of randomised, 1.8% NS".
  - Cochrane MRI CIs.
  - PLATON and METACURE NCT numbers.
  - BK 3000/5000 hardware.
  - TAX 327 study period (2000–2002).
  - PS items: Bochner's regimen; CFS 80% at 5 years after adjuvant RT; the PS claim "NEJM April 2013, 20% more deaths with IAD" (with its correction); c-MET = HGF receptor.
- **Final result.** No source number is missing except book page ranges (pp. 733–820, 806–820) and USI table labels ("Table 4.3/4.4"). The notebook's ₹8,000 sits inside "₹8–10,000/month".
- **All ⚠ book notes and (Correct: …) notes are kept next to their facts:** AS ≥3/≤3, GG2 for 4+3, HR 1.262, Table 4.6, Table 5.1 COU-AA-301, Zometa 44 vs 33%, GETUG GU toxicity, TheraP 8.5 GBq.
- **Facts deliberately not carried over:** none. Dropped material was limited to:
  - book page references and "Read after" lines
  - "[case sheet]" origin tags (values that differ are kept as "notebook: …" or "(Correct: …)")
  - transcript filler

## Spot check: 10 hard facts

| Fact | Where it is now |
|---|---|
| PCPT: 18,882 men, finasteride, ≈25% (24.8%) risk reduction | §4 Epidemiology/chemoprevention (line 140) |
| ERSPC RR 0.80, NNS 570/NNT 18; 9-year NNS 1410 | §4 Screening trials table (line 161) |
| Ablin 1970 discovered PSA; Papsidero/Stamey | §5 PSA biology (line 184) |
| PSA-TZ density 0.35 (Djavan), PS 1.26 corrected | §5 PSA indices table (line 218) |
| Cryotherapy to −40 °C (PS "−400" corrected) | §12 Ablation (line 673) |
| Medical vs surgical castration HR 1.262 with ⚠ note | §20 ADT (line 1013) |
| SWOG 9346: OS 5.8 vs 5.1 y, HR 1.10, inconclusive | §20 Intermittent ADT (line 1070) |
| Palliative RT 8 Gy single fraction (PS "8000 cGy" corrected) | §23 Acute presentations, bone pain (line 1274) |
| BHOPAL mechanisms of castration resistance | §25 CRPC (line 1323) |
| TROPIC OS 15.1 vs 12.7 mo, HR 0.72, events 318/378 vs 346/377 | §25 Key trials table (line 1372) |

## Where the savings came from

1. **Three sources taught the same material three times.** Single unified tables replaced the triplicated versions of:
   - PSA indices, screening, and the ERSPC/PLCO comparison
   - PI-RADS, biopsy, Gleason/ISUP, TNM and risk groups
   - ADT drugs, mHSPC intensification trials, the nmCRPC trials, the CRPC trials, and ADT side effects

   This gave the largest share of the saving.
2. **Transcript filler in the book:**
   - repeated lead-ins ("sir asked…", "the examiner will then ask…")
   - restated questions and Q&A scaffolding
   - the same examiner tip in several cases
3. **The book's case-by-case narrative** was collapsed into short case variants in §27 once the teaching points had a home in their sections.
4. **The book's rapid-fire, exam-technique and cases-at-a-glance sections** turned out to repeat material already placed. §28 is therefore one line.

**What limited the savings:**
- The density of hard data: trial tables with CIs and p-values, doses, costs, classification tables.
- The large number of (Correct: …) and ⚠ annotations that must stay beside their facts.
- The USI chapters are already compact and add many unique figures.

## Is ≈34% reachable across the whole book?

Yes, for cases like this one, where the book, PS and USI overlap heavily. This case reached ≈39% with every number kept. Expect less (≈20–30%) in short, single-source or table-heavy chapters with little overlap, such as instruments, nuclear medicine and short PS chapters. A book-wide figure of ≈30–35% is realistic. 34% is achievable if the large overlapping cases (prostate, bladder, BPH, testis, kidney) carry the average.

## Process note

Parts 01–05 were first written to the shared merge/parts/ folder and were deleted by another process partway through (most likely another agent's clean-up). They were restored from this session's own write history into a private folder (merge/prostate_work/) and the full file was rebuilt. The first number audit ran on the incomplete file and was discarded; the audit above was run on the complete file.

## PDF

- Built with `USI_COMPACT=1 USI_OUT=…/merge/PROSTATE python3 tools/build_usi.py`: 47 pages, 29 sections, 0 unresolved page numbers.
- Page 9 (Fig 2.1 biomarker algorithm with caption) and page 40 (CRPC key-trials table with ⚠ highlights) were viewed and render correctly.
- Fig 2.1's image already has its own printed caption, so the caption shows twice: once in the image and once as the kept italic caption.
