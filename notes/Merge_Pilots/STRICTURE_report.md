# STRICTURE merge pilot – report

## Word counts (wc -w)
| Source part | Words |
|---|---|
| Book: Stricture_PFUDD_Practical_Notes.md (whole) | 17,639 |
| PS Ch 7 PFUDD (lines 1488–1663) | 2,244 |
| PS Ch 28 Stricture Urethra (lines 5754–6067) | 3,949 |
| PS stray sections (post-TURP stricture and BNC 706–712; post-TURP vs hypocontractile table 3663–3668; Otis, Sachse/VIU, DVIU 3572–3633; flexible cystoscope and filiforms 3908–3919; staging names 3958–3959; urethral lymphatics 2381; number game 8287–8288, 8292) | 1,271 |
| USI | none (two-source merge) |
| **Total source** | **25,103** |
| **Merged chapter (STRICTURE.md)** | **16,446** |
| **Reduction** | **34.5%** |

PDF: /tmp/claude-0/s/080835290156/scratchpad/merge/STRICTURE.pdf (24 pages compact, 0 unresolved refs). Pages 3 and 17 checked as images: headings, tables and Correct notes render cleanly.

## Audit result
I went back through the book (sections 1–29), PS Ch 7, PS Ch 28 and each stray block, section by section, and checked them against the merged chapter. I also ran an automated number check: every number in the sources appears in the merge, except the PS "read after" page references (136, 155, 591, 660). That check found two case details I had missed (100–120 pus cells; 97.3 °F), and I restored them. A manual pass found nine more small items, now restored: BMG harvest "check haemostasis"; dehydration as a notebook cause of an empty bladder; the bulbar-muscle homework; female PV examination details; post-TURP meatal stenosis and the residual-adenoma differential; immediate vs delayed realignment as a theory topic; urethroscopy when films are inconclusive.

**Facts deliberately not carried over:**
- The book's "[case sheet]" provenance tags were dropped, as the brief allows. Where the notebook disagrees with the class, the text still names it as "notebook".
- These were dropped as pure duplicates: the "Cases at a glance" table, the rapid-fire viva table (every answer is already stated in the body) and the repeated emergency discussion in Case 1. They contain no unique fact.
- A few case-narrative words that carry no teaching point were dropped: "occasional urge to void" (Case 1), "slight hesitancy/interrupted stream" (Case 2, already implied by the plateau and prolonged voiding), "sleep disturbed by nocturia". Read strictly, these are the only content removed.
- All [Correct: …] notes are kept (≈30), as is the book's PFUI spatulation note ("both conventions … either is acceptable").

## 10 spot-checked hard facts and where they sit
1. Koraitim gapometry index > 0.35 → abdominoperineal approach (Correct note) – §7 MRI and CT.
2. Penile Doppler PSV < 25 arterial, 25–35 equivocal, > 35 normal, RI < 0.75 venous – §21 Work-up.
3. PPU length table (2.5–3 / 1–2 / 2 / 1–2 cm; 8/41/28/23%) – §22 step 7.
4. Pansadoro VIU success < 1 cm 70%, 1–2 cm 35%, > 2 cm 10% – §11 Results.
5. Kjærgaard 1988 weekly 14 Fr self-calibration for 1 year – §11 After VIU.
6. ROBUST I/II/III, Optilume FDA approval – §11 Newer options.
7. Realignment/immediate/delayed stricture–ED–incontinence table (50–60/30; 50/50/20; 100/20/< 3) – §20.
8. Webster and Ramon 1983 (Correct: 1991) – §22 History table.
9. EAU calibre grades 0–5 (≥ 16, 11–15, 4–10, 1–3 Fr) – §8 Classifications.
10. Urografin 76% 370 mg I/mL, osmolality Correct ≈2100/1500 mOsm/kg – §6 RGU technique.

## Where the savings came from
- **Internal repetition in the book (largest share, ≈5,500 words):** the class sections, notebook "[case sheet]" restatements, nine case write-ups, cases-at-a-glance, rapid-fire viva and exam technique repeated the same points 2–4 times. For example, the SPC site appears 4 times, primary realignment 4 times, catheter duration 4 times, oral-cavity examination 5 times, and RGU before catheterisation 4 times.
- **Book–PS overlap (≈1,200 words):** VIU results, contraindications, cut direction and DVIU steps appear in three places in PS (Ch 28, the instruments chapter, the number game) as well as in the book. The nerve-position table appears twice in PS, Pansadoro twice, and the realignment numbers twice.
- **Notebook vs class duplicate lists** were merged into single lists or tables: history, negatives, examination order, imaging lists, urethral lengths.
- **Prose tightening and filler removal** ("the teacher's practical advice", "know all…", "asked in class") – modest, ≈1,500 words.
- **Case write-ups:** compressed from ideal case-sheet blocks plus discussion into one dense vignette each, keeping every value. One model template replaces nine full case sheets.

## What limited the savings
- **Case data:** the nine cases carry many unique numbers (labs, uroflow values, IPSS items) and debates. Keeping them costs ≈2,700 words.
- **PS conflicts:** PS adds many alternative values (lengths, catheter sizes, gapometry versions, success rates, calibration sizes) and ≈20 Correct notes. Each has to stay next to its fact with both versions shown, so these are additive rather than mergeable.
- **PS-unique material:** PS Ch 28 is mostly unique (meatoplasty, flaps, staged repairs, dilatation technique, Otis), so it cannot be cut.

## Judgement on reaching ≈34% across the whole book
This case reached 34.5% only because the book chapter is unusually repetitive. It has nine cases plus a glance table, a rapid-fire table and an exam-technique section restating the body, and its PS chapters overlap the instruments and number-game chapters.
- **Chapters with the same structure** (long class notes with several cases and viva tables) should reach 30–35% with this method.
- **Chapters where PS or USI is a larger share, or that are already lean**, will probably reach only 20–25%. PS and USI were already trimmed against the book, so their savings come only from prose tightening and the odd overlapping fact.
- **Whole volume:** expect ≈28–32% overall. To reach 34% reliably would need either accepting the loss of case-narrative detail (the vignette numbers) or moving case variants into compact tables, which would save another 3–5% on case-heavy chapters.
