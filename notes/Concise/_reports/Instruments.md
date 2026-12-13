# Instruments – concise edition report

- Source: `Instruments_Practical_Notes.md`, 28,618 words.
- Concise: `Concise/Instruments_Practical_Notes.md`, 20,596 words.
- Reduction: 28.0%.

## Structure
- Organised by instrument/category (no case structure). Each instrument is described once, with its parts, sizes, uses, assembly, sterilisation, complications and viva points.
- The "how to answer" section (source section 1) and the instrument-table part of "Exam technique" (source section 36) are merged into section 1, the model answer template.
- The "All the instruments at a glance" table (source section 34) and the "Rapid-fire viva questions" table (source section 35) were removed after every fact in them not stated elsewhere was moved to its instrument's section. Examples: accessory sizes for 19/22/25 Fr sheaths; Nitze 1877/1879; Hopkins and Storz 1967; the Bakelite eyepiece insulating the eye; Foley colours 16 orange, 18 red, 22 violet; Frederic Foley; autoclave 121 °C/15 psi/15–20 min or 134 °C/3–4 min; OPA HLD 5 min; VIU success ≈70% for strictures < 1 cm; pacemaker set to asynchronous mode with bipolar preferred; 3% saline (≤ 8–10 mmol/L per 24 h); the Ellik air-embolism point; Collings knife for PUV ablation; 24 Fr = 8 mm; 200/272 µm fibres; diamond vs bevelled needle tip; 2 Fr steps for ureteric dilators; railroading vs tram-tracking correction; flexible grasper 3–6 Fr; FANS 10–12 Fr.
- Forgotten-stent case, haemorrhagic cystitis, clot retention, Foley balloon in the urethra and post-TURP epididymitis stay inside their instrument sections.
- The non-instrument clinical viva tips from source section 36 are in section 33.
- All 17 **(Correct: …)** notes are kept (17 in the source, 17 in the concise file).

## Audit
- Script: `/tmp/claude-0/s/080835290156/scratchpad/concise_work/Instruments/audit2.py`. It checks number tokens and capitalised terms/acronyms; words are matched without regard to case.
- Numbers: one miss, "36" (a source section number, navigation only). Tokens like 018, 1980, 54 and 85 in the first case-sensitive pass came from how the regex split 0.018, 1980s and 0.54. All are present.
- Words: 32 misses after the case-insensitive check, none a lost fact:
  - Headings or navigation: Compiled, Practicals, Rapid-fire, Instrument-care, Characteristics, Comparing, Terminology, Tips, Key, Main, Note.
  - Q&A words: Yes, Advantage.
  - Ordinary words that were reworded: Being, Instead, Introduce, Matches, Suited, Writing, Crinkled, Precaution, Beak-shaped, Mini-size, Residual-stone, Continuous-wave, Terumo-type, Rail-roading.
  - Abbreviations written out in full: ALA (as 5-aminolaevulinic acid), BNI (bladder-neck incision), PU (polyurethane), AVFs (AV fistula).
- Manual re-read: every source section (1–36) was compared against the concise file for non-numeric points (steps, signs, tips, differentials). Two fixes were made:
  - A stray word ("glycine") I had added to the VIU fluid tip was removed so it matches the source.
  - The "365 µm is the usual semi-rigid URS fibre" point from the rapid-fire table was added.
- Deliberately left out: only the provenance paragraph, the numbered contents list, the [case sheet] tags, the duplicate at-a-glance and rapid-fire tables (contents moved, see above), and spoken lead-ins.
