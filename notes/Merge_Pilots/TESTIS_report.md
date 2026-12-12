# TESTIS merge pilot: report

## Word counts
| Source part | Words |
|---|---|
| Urology book: CA_Testis_Practical_Notes.md (whole file) | 17,081 |
| PS supplement Ch 31: Ca Testis (lines 7547–7946) | 5,037 |
| PS stray lines (Ch 16 staging names; Ch 17 Skakkebaek/Narayan/Richie; Ch 22 Testicular Biopsy 4915–4919; RCC-chapter Motzer line 6697; Ch 34 Number Game testis 8256–8261) | 153 |
| USI Vol 1, lines 1935–2134 (Ch 13–14) | 2,413 |
| **Total source** | **24,684** |
| **Merged chapter (TESTIS.md)** | **17,102** |
| **Reduction** | **30.7%** (7,582 words) |

PDF: TESTIS.pdf (50 small pages, 29 sections, renders cleanly; tables and the two USI figures with captions checked on page images).

## Audit result
- **Method:** I went back through each source section by section (book §1–35, PS Ch 31 subsections and the stray lines, USI Ch 13–14 subsections), and ran two scripted checks: (1) every number or number range in each source must appear in the merged file; (2) every capitalised term (eponyms, drugs, trials) must appear. Omissions found this way and fixed: Case 4 CT testis size (7.9 × 7 × 5.8 cm), "70–75% cured" (Case 2 variant of the 70–80% figure), "West Bengal", "non-Hodgkin/B-cell" spelled out, "erections usually remain normal" after chemotherapy, Richie (testis-sparing surgery), clamp count "one or two distal", coaxial/FNAC special-situation line, the PS 19-year-old residual-mass case.
- **Final scripted check:** 0 missing numbers in the book, PS chapter, PS strays or USI (apart from the USI book page ranges in its chapter headings, which are cited once in the chapter header). Capitalised terms missing are only headings or filler words (e.g. "Compiled", "Lessons", "Arrange").
- **Corrections:** all 50 `(Correct: …)` notes in the sources are carried; 42 remain because 8 were duplicates of the same correction (e.g. "3 BEP/4 EP is not for stage I seminoma" was stated in §15 and again in Case 2; the PS EGGCT orchidectomy correction appeared twice). All 4 USI `[⚠ Book: …]` notes kept next to their facts (one used twice, at the atrophic-testis threshold).
- **Facts deliberately not carried over:**
  - The book's table of contents and compile note; PS "Read after" line; USI "Already covered" lines. These are navigation, not facts.
  - The rapid-fire Q&A table and exam-technique list were turned into statements; every answer already sits in its section. Only the non-duplicated tips are in §28.
  - The PS UDT-chapter lines on cancer risk (TDS; relative risk 4–6× / 2–3× / 1.5–2×; 10% of GCT patients have a cryptorchidism history; persistent UDT → seminoma, post-orchidopexy → NSGCT; microlithiasis 2%) are left in the UDT chapter so the two chapters do not duplicate them. The overlapping risk figures are already in §6.
  - Nothing else was dropped. One addition was inferred and is marked: the USI Ch 13 case is labelled "raised AFP → non-seminomatous component, inferred".

## 10+ spot-checked hard facts and where they sit
1. Carboplatin AUC 7 = 7 × (GFR + 25), measured GFR; GFR 75 → 700 mg: §15 stage I seminoma table.
2. Lifetime bleomycin maximum 400 units; stop if DLCO falls ≥ 25%; reduce etoposide 25% after febrile neutropenia: §17 "Before and during chemotherapy".
3. Scrotal violation: local recurrence 0.3% → 2.9–3.0%, no survival difference: §13.
4. Partial orchidectomy: ice slush 10 min (15–19 °C), 2–3 mm rim, ≥ 2 bed biopsies in Bouin's, 90% keep normal testosterone: §14.
5. PC-RPLND histology: necrosis 40–50%, teratoma 35–40%, viable 10–15%, with the PS/number-game book figures and the correction: §18.
6. IGCCCG 2021 seminoma LDH > 2.5 × ULN: 3-year PFS 80%, OS 92% (vs 92%/97%): §12.
7. Classen dog-leg field borders, and 30 Gy (IIA) / 36 Gy (IIB) cone-down: §15 stage IIA/IIB.
8. Logothetis criteria for growing teratoma syndrome: §18.
9. Manual detorsion: right testis anticlockwise, left clockwise ("open book"), with the correction: §25.
10. GCNIS RT 18–20 Gy in 2 Gy fractions; 25% endocrine impairment; AUA 2013 Grade C statements: §13.
11. Case 4 final HPE: DLBCL, non-GCB (Hans algorithm): §27 case variants.
12. Modified (Narayan) template boundaries; 20% extra-template disease; unilateral nerve-sparing → 70% antegrade ejaculation: §20.

## Where the savings came from
- **Internal repetition in the book, by far the largest source.** The seven worked cases (§23–29, 4,429 words) restated the topic sections almost line by line: markers, no biopsy, orchidectomy steps, stage I options, fertility, TRT, microlithiasis. They were cut to one model case sheet plus a list of case variants that keeps only case-specific data (all values, imaging sizes, HPE, decisions, lessons), ≈1,700 words. "Cases at a glance" (495), rapid-fire viva (594) and exam technique (380) were almost entirely duplicates, ≈200 words remain. The two torsion/epididymo-orchitis comparison tables were combined into one 4-column table.
- **Cross-book overlap of single facts:** e.g. marker half-lives, normal values, Chevassu, orchidectomy steps (book + PS + USI), PC-RPLND timing, residual-mass histology, sperm-banking figures, IGCCCG survival. Each fact now appears once with the extra detail from the other sources.
- **Spoken filler and lead-ins** from the transcript-style book ("the examiner may ask…", "so you will say…").

## What limited the savings
- PS and USI (7,600 words) were already terse, trimmed notes. Merging them saved little, ≈10%: almost every line is a distinct number, dose, trial, eponym or correction, and the "no fact lost" rule keeps it.
- Case-specific values (marker levels, node sizes, HPE percentages) count as facts, so the case section cannot shrink further without losing data.
- Each correction note keeps both the wrong figure and the right one, which roughly doubles those lines.
- Keeping the text readable (full sentences, not telegraphic) costs perhaps 5–8% compared with clipped shorthand.

## Judgement for the whole book
This case reached **≈31%**, just short of the 34% target, and it is a favourable case: a long transcript-based book chapter with heavy case and viva repetition (68% of the source words). Chapters with the same structure should reach 28–35%. Chapters whose share comes mostly from PS/USI, or whose book chapter has few worked cases, will reach only 10–20%. Across the whole volume, the method as specified ("no fact lost", readable prose) is likely to give **≈25–30%, not 34%**. Reaching 34% would need one of these:
- moving case-specific numbers into very compact case tables;
- dropping the wrong-figure half of the correction notes (stating only the correct value);
- accepting some telegraphic style in the PS/USI-derived bullets.
