# How Much Useful Information Can a Finder Recover?

Seed Disc Research Series 03 · Initial research report · 8 December 2026

**Design recommendation.** Report capacity as an area budget, conditional readable text slots and complete lesson sets under a declared reader setup. Do not give the next design a single page-count target. The baseline model allocates enough nominal area for one complete three-tier calendar fixture, with its entry duplicated, in each of three scenarios. Fine marks greatly change the estimated caption count but do not create a second calendar set in this allocation. **That is an area-budget result, not proof the modules fit a chosen layout or can be read.**

**Decision in scope.** How to measure useful capacity before choosing a form factor or final material. The 200 mm, two-face circle is a neutral comparison envelope, not a prototype or an adopted architecture. The [companion capacity workbook](CKS_03_Capacity_Model.xlsx) is editable and all scenario inputs are provisional. No measured recovery rate or qualified usable density is available.

**Evidence labels.** **[D]** documented precedent or method, **[V]** project or vendor-reported figure, **[E]** engineering estimate, **[P]** proposed test or design. Keep those labels as the numbers move between reports.

## 1. Four separate ceilings

| Ceiling | What must succeed | Common false positive |
|---|---|---|
| **Marking** | The intended lines, gaps, boundary and glyph pitch exist on the finished specimen. | Quoting a laser spot diameter as if it were an open, repeatable gap. |
| **Imaging** | The resolved pattern has usable contrast and coverage under the stated light, working distance, resolution and damage. | Enlarging a low-resolution image or imaging only unusually clear regions. |
| **Transcription** | A human or a declared reader can distinguish the symbols, words or diagram features without an answer key. | Correct OCR on a selected clean crop, or visible pages assumed to be readable. |
| **Interpretation and use** | A finder can reconstruct a procedure or relationship, reject a plausible wrong reading, and transfer the idea to a new case. | Counting readable letters as if they constitute an interpretable lesson. |

The output of one stage is a necessary input to the next, not a substitute for it. In the absence of a working key, usable capacity can be zero even when a laboratory camera resolves the entire artifact. Store separate results for first unaided access, declared simple optics, and specialist instruments. Define an instrument by more than magnification. Numerical aperture, illumination, field of view, focus and the imaging chain matter. The nominal diffraction estimate is a useful lower bound on distinguishable detail in a suitable optical system, not a prediction of visual reading of reflective marks. [D, C01–C03]

**No hidden dependency.** A tool needed to read its own instructions is not a complete entry system. If the core points to a lens, decoder or archive, the preceding physical layer must at least make that dependency discoverable, with an independently readable fallback. This is a proposal to test, not a claim that a universal graphical key is possible.

## 2. An explicit space ledger

The model starts with two circular faces of nominal diameter 200 mm. Subtract a 3 mm keep-out around each face, leaving radius 97 mm. This gives **62,832 mm² gross** and **59,118 mm² inside the rim**. The companion workbook also allows a rectangle. An equal gross area comparator is approximately 177.25 × 177.25 mm per face before the same edge allowance. Equal gross area is not equal usable layout.

The ledger removes four categories in order. The denominators are intentionally distinct.

| Item | Baseline input | What it pays for |
|---|---:|---|
| Geometric edge reserve | 3 mm inward from the perimeter | Handling or manufacturing keep-out. Cutouts, fixtures or seams should be added explicitly if present. |
| Fixed reserve | 10% of area inside the rim | Orientation, identification, common access keys, fiducials and shared navigation. No copy multiplication is taken here. |
| Unavailable patch allowance | 15% / 8% / 3% in coarse / finer / specialist scenarios | A sensitivity placeholder for unavailable blocks, not a probability of survival. |
| Layout utilization | 65% / 75% / 85% of the remaining area | Irregular fields, panel boundaries and unusable gaps in a conceptual layout. Replace with a dimensioned drawing once available. |

The model then allocates usable area **28% entry, 42% foundation, 30% extended**. This is a research hypothesis about access levels, not an instruction to engrave rings. In the caption view, the text receives **20%, 40% and 50%** of those respective areas. The rest is reserved for diagrams, examples, other teaching marks or blank space. In the lesson view those same allocations are evaluated against complete fixed envelopes, which already include their internal text/diagram mix. **Do not add text cells and lessons as if both can consume the same area.**

The base design pays for **two copies of the entry content** and one of each deeper component in this comparison. Two copies on a single face are not the same as one on each face. The workbook accounts for area but cannot verify copy separation, confirm a layout or certify resilience. A reviewer must test actual placement and simulated loss.

### Equations and assumptions

For each scenario and zone:

- `usable = faces × face area inside rim × (1 − fixed reserve) × (1 − unavailable patch allowance) × layout utilization`
- `zone area = usable × zone share`
- `effective x-height = max(readout/reader floor, 7 × max(min useful stroke, min useful open gap))`
- `cell area = (0.85 × x-height) × (1.80 × x-height)`
- `unique caption cells = floor(zone area × text share / (cell area × required copies))`
- `candidate sets for module = min across all three zones of floor(zone area / (zone envelope area × required copies))`

All lengths are in mm in the equations. The factor 7 and the cell width and row-pitch coefficients are editable planning assumptions for an example caption style, not universal reading parameters. A production glyph with a greater stroke/gap requirement must override them. The optical floor is the **specimen-side x-height assumed to be readable under a declared tool condition**, not a conversion from nominal magnification. Diagrams, graphic collisions and language density cannot be reduced to a single font metric. In particular, damage to a shared instruction can disable every dependent field even when it consumes very little area.

## 3. Reference scenarios and what they say

| Model input or output | Coarse development | Finer development | Specialist exploration |
|---|---:|---:|---:|
| Assumed minimum useful stroke and gap, each | 100 µm | 35 µm | 10 µm |
| Post-rim, reserves and layout utilization area, both faces | 29,397 mm² | 36,713 mm² | 43,869 mm² |
| Effective x-height, entry / foundation / extended | 2.00 / 0.75 / 0.70 mm | 2.00 / 0.50 / 0.245 mm | 2.00 / 0.30 / 0.080 mm |
| Unique caption cells, entry / foundation / extended | 134 / 5,738 / 5,881 | 167 / 16,124 / 59,962 | 200 / 53,521 / 672,010 |
| Total caption cells across all three tiers | 11,753 | 76,253 | 725,731 |
| Complete calendar fixture sets, area only | 1 | 1 | 1 |
| Complete geometry fixture sets, area only | 1 | 1 | 1 |
| Complete lever fixture sets, area only | 1 | 1 | 2 |

**[E]** The table describes three hypothetical combinations, not validated process tiers. The coarse case is a development planning control. The finer case requires clean readback at the assumed feature scale. The specialist case may require a process or substrate different from steel and suitable microscope readout. All scenarios use the same unaided entry x-height. If actual imaging or interpretation fails, retire that capacity claim. Counts for each fixture are alternatives that consume the same allocated area and are **not additive**. The workbook exposes scenario labels, all inputs and every step of the calculation.

If pages are needed for familiar scale, dividing captions by a declared **2,000 cells per text-only reference page** gives approximately 6, 38 and 363 text-only equivalents. That is not pages of illustrated instruction or pages readable by one unaided finder. Spaces, glyph width, multiple scripts, blank key areas and line-wrap inefficiencies can reduce meaningful text. The earlier reports’ published scenario ranges are not reconciled by averaging them. Some count microimages or characters at highly specialized readout and some reserve more space for teaching. Below are the controls needed to compare them.

### A fixed fixture across materials and layouts

| Module | Entry envelope | Foundation envelope | Extended envelope | Task |
|---|---:|---:|---:|---|
| Calendar construction | 80 × 50 mm | 52 × 36 mm | 32 × 24 mm | Infer the sign of drift and check a correction. |
| Shadow-ratio geometry | 70 × 44 mm | 46 × 32 mm | 28 × 20 mm | Predict an inaccessible height and reject an unmatched observation. |
| Lever balance | 66 × 42 mm | 48 × 32 mm | 30 × 20 mm | Predict an unseen balance and distinguish the pivot from the beam end. |

These envelopes are reserved rectangles from the knowledge report, not measurements of completed artwork. Keep them fixed when comparing research scenarios until the same complete fixture has been laid out and tested at a smaller scale. Do not extrapolate a smaller teaching diagram from smaller caption glyphs.

In the finer scenario, the calendar is limited by entry space. The nominal area of the zones is approximately **10,280 / 15,419 / 11,014 mm²**. At 4,000 mm² per entry envelope and two copies, it yields one set even though comparable lower-tier envelopes allow eight and fourteen. Two complete copies of the entry for **each of two unique calendar-sized lessons** would require at least 16,000 mm² of entry allocation. At finer-case gross usable area that is about 43.6% of the usable surface before shape fitting. The entry design, not the finest mark, drives that choice.

**Review request — information design, optics, layout engineering and technical education.** Lay out one complete fixture at 1:1 scale, then identify a compulsory element we under-budgeted. Report rectangle sizes, achieved packing factor and which conditions made the result legible.

## 4. Compare actual alternatives against the same task

| Layout | Possible advantage | Failure hypothesis | Fair comparison |
|---|---|---|---|
| Concentric or radial sequence | Can indicate gradation and use the circle elegantly. | A reader may import a different rotation direction or confuse order. Curved bands can waste space for rectangular diagrams. | Same inside-rim area, modules, readout and failure scenarios. Score order and transfer separately. |
| Flat panels on a circle or rectangle | Easier to lay out orthogonal teaching diagrams and duplicate them visibly. | Panel boundaries or a central key can make the starting and reading order unintuitive. | Same entry area and same material. Compare number and location of starts and distinguish orientation from decoding. |
| Independent modular panels or multiple carriers | Repetition and partial survival can help when one piece is absent. | Pieces can separate, version relationships can get lost, and important context can move to a missing card. | Remove a panel, face or common key without warning. Score first and delayed recovery. Account for repeated introductions. |
| Plain illustrated primer with archive references | Limits the on-object brief and makes an inexpensive distribution option testable. | External access may be gone or may require the very conventions the primer tries to teach. | Include a no-resolver condition and a separate accessible archive condition. Compare stand-alone useful actions at equal cost, size or both. |

**Sensitivity.** In the caption model a 2× increase in x-height cuts cell density to one quarter **only if** pitch coefficients and mark/read conditions are otherwise fixed. If a zone is already limited by its readout floor, smaller marks do not buy a gain there. An increase in entry share reduces some other allocation. Changing a damage fraction is a sensitivity exercise, not an exposure forecast. The workbook lets reviewers perturb the finer-case feature size and entry share separately and see whether the limiting result changes.

**Failure modes area math does not handle.** A scratch can selectively remove a common symbol definition. Surviving patches can leave broken figures rather than smaller intact pages. A reversed or mirrored reading can look internally coherent. A damaged face, loss of the only key, missing optics, and missing related context should each be treated as a separate intervention. Preserve multiple, independently located ways to make the most important observation. Where digital material is considered, retain a human-readable format explanation and a means to verify a reconstructed payload. Fixity detects change, not meaning. [C04–C07]

## 5. Test plan and evidence milestones

1. **Paper transfer before density.** Compare two equal-area layouts plus a simpler teaching panel. Use the same novel case and require the reader to predict or reproduce a result. A separate entry-cue comparison can test where readers begin, but it does not establish transfer.
2. **Measured pitch and readback.** Use the stainless coupon protocol to measure open gaps, x-height, contrast and transcription under declared optics. Record exposure separately. If the fine process cannot improve applied use, keep the coarser design. Transfer empirical limits into the workbook as a new named scenario, leaving assumptions visible.
3. **Damage and delayed handoff.** Give reader A a partially damaged fixture. Preserve their notes without revealing whether those notes are correct. Give reader B the notes and an incomplete or alternate surviving copy. Ask for a new verified observation. Compare against a no-notes cohort or same-size alternative if resources permit.
4. **Publish conditional outcomes.** For every result record version, curve or layout dimensions, reader access, sample counts, prior familiarity, time box, errors, help and unresolved interpretations. Report interpretive help separately from standard task instructions and declared viewing conditions. These development studies inform layout, readout, and recovery decisions. Whole-artifact validation is a later objective under the [research progression](decisions/2026-12-10_Research_Methodology_Evolution.md). For a meaningful release, report recoverable lessons for each access condition and minima after the stated damage scenarios rather than one maximal page number.

**Review request — experimental archaeology, archival science and skeptical reviewers.** Propose a cheaper control that could recover the same meaning after loss of a key or one face. Name the smallest result that would justify ending the current dense-archive design path.

## Source and precedent register

| ID | Source | What it supports and where evidence stops |
|---|---|---|
| C01 | [Nikon MicroscopyU, Resolution](https://www.microscopyu.com/microscopy-basics/resolution) | Resolution depends on the optical system. The textbook calculation is not a human semantics result. |
| C02 | [Nikon MicroscopyU, Useful Magnification Range](https://www.microscopyu.com/microscopy-basics/useful-magnification-range) | Useful enlargement depends on resolving power and instrument setup. |
| C03 | [NIST SRM 1010a certificate](https://tsapps.nist.gov/srmext/certificates/1010a.pdf) | Characterized lines and spaces as an example of calibrated measurement. |
| C04 | [Library of Congress, Sustainability of Digital Formats](https://www.loc.gov/preservation/digital/formats/) | Transparency, documentation, adoption and dependencies matter in format preservation. No claim that a standard is independently decipherable. |
| C05 | [Oxford Common File Layout 1.1](https://ocfl.io/1.1/spec/) | Structured, application-independent inventory and fixity ideas as a digital precedent. |
| C06 | [Piql, format description](https://piql.com/help/format-description/) | Human-readable readout information alongside a machine-oriented format, as described by the operator. |
| C07 | [GitHub Arctic Code Vault, The Tech Tree](https://github.com/github/archive-program/blob/master/TheTechTree.md) | Project rationale for an accompanying guide and usable technical context. Not independent-decipherment evidence. |
| C08 | [Long Now, Care and Feeding of Your Rosetta Disk](https://media.longnow.org/files/2/Disk_Care_Feeding.pdf) | Demonstrates why visible pages and individually readable pages are separate stages. Nickel precedent only. |
| C09 | [STELE specification v2](https://github.com/bochen2029-pixel/stele/blob/main/STELE-SPEC-v2.md) | Implements a worked digital decoding sequence under specified access assumptions. No blind reader result asserted. |
| C10 | [ISO graphical-symbol comprehensibility project page](https://www.iso.org/standard/92166.html) | Methodological precedent for distinguishing communicative success from symbol design intent. The page is for a draft revision, not a claim of ISO-conforming CKS tests. |

**Research provenance.** The four independent reports informed this study and remain separate. Scenario numbers use this report’s model alone. All inputs in the workbook are hypotheses or geometric identities until replaced with measured evidence. No pre-existing prototype file or repository was modified.

Companion studies: [What Knowledge Earns Space?](CKS_01_What_Knowledge_Earns_Space.md) and [Materials and Marking Methods](CKS_02_Materials_and_Marking_Methods.md).
