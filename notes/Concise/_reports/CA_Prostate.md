# CA_Prostate – concise edition report

- Source: /home/user/Campbell-/notes/CA_Prostate_Practical_Notes.md — 33,723 words (31 sections, 1,976 lines)
- Concise: /home/user/Campbell-/notes/Concise/CA_Prostate_Practical_Notes.md — 19,711 words (28 sections)
- Reduction: 41.6%

## Where the reduction came from
- 25 class cases plus 3 notebook cases each repeated the full template negative history, past history and general examination blocks verbatim. These now appear once (section 2 template, section 26 model case sheet); the case variants table keeps only each case's own findings, values and decisions.
- "All the cases at a glance" (section 29), the rapid-fire viva table (section 30) and exam technique (section 31) repeated topic content. Each fact was merged into its topic section, with any extra detail kept (e.g. "Ac-225: more xerostomia", "3–4 weeks to castration" from the ward class, "transvesical vs retropubic"). Only points not stated elsewhere remain under Viva points.
- The nuclear medicine section (25) was merged into staging investigations (section 10). The ward-class castration debate went into ADT (section 19). Repeated statements of salvage RT timing, BCR definitions, the channel-TURP sequence, "biopsy before PSMA", PSAD 0.15 and so on now each appear once.
- Removed: the [case sheet] tags, the provenance paragraph, the numbered contents, cross-reference lines, spoken lead-ins and the Q&A format.

## Audit
- Number tokens (`\d+(?:\.\d+)?`): 0 missing from the concise file.
- Line-level number co-occurrence check: 6 flags. All were section-number cross-references or viva-table rows whose values sit split across separate topic lines. Nothing was lost.
- Capitalised terms and acronyms. The first pass had 182 case-sensitive misses, almost all sentence-initial words that are present in lower case. The case-insensitive pass had 38. The real ones were restored:
  - full forms: Actinium-225, I-125, Pd-103, Ir-192, Technetium-99m, UFR, perineural / lymphovascular / neurovascular, transition / peripheral zone, prostate-specific membrane antigen
  - Nobel Prize, the notebook margin note "HGT", DRE grade I/II/III, CVS/RS/CNS NAD
  - Remaining term misses are capitalisation-only, or navigation and provenance words: Compiled, Practicals, Rapid-fire, Durations, Presenting, RP-specimen.
- Bold-phrase check: every bolded source phrase was tested against the concise text, about 712 phrases. Restored:
  - full forms: IPP (intravesical prostatic protrusion), ASAP (atypical small acinar proliferation), sodium fluoride PET, comprehensive geriatric assessment
  - "aldosterone precursors accumulate", finasteride, hydroureteronephrosis (case 3)
- Manual re-read of every source section, 1–31 including every case block, for non-numeric points (steps, signs, tips, differentials). Added back:
  - the imaging-table examiner expectation (section 25 intro)
  - case-specific HOPI and examination details: case 7 urine output; case 10 haematuria characteristics and UTI episodes; case 19 abdominal findings; case 21 post-TURP questions and DRE details
- Every (Correct: …) note was kept next to its fact; duplicate copies of the same correction were merged (BCR 0.25, PSAD 0.8, PSA half-life, ARASENS/ARAMIS and others).

## Deliberately left out
- Provenance and navigation only: the "Compiled from…" paragraph, the numbered contents list, the [case sheet] tags, "see section N" lines, "[duration not stated]" placeholders, and the case-block intro notes.
- One illustrative IPSS example (17/35). The concise file keeps the 18/35 worked example, which carries the same teaching point.
