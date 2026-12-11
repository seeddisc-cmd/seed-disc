# Seed Disc Multi-Model Fact-Check and Cross-Review

**Proposed procedure · v0.2 · 11 December 2026**

Use this procedure for Seed Disc research papers, public summaries, consequential design claims, and proposed engraving text. Two AI reviewers each review the **same complete draft** in isolation. Their reports are combined only after both are finished. A separate check then examines the exact version proposed for release.

## The workflow

1. **Research and freeze the review draft.** The first AI prepares a versioned draft, a source list, and the files needed to check it. Mark claims that could change a conclusion, design decision, or reader action. Include the exact wording or location and, where relevant, calculations, figures, and original measurements. The claim list is a starting point, not a limit on what reviewers may flag.
2. **Run two full reviews in parallel.** Give Reviewer A and Reviewer B the same draft, source list, supporting files, and prompt, preferably using different model families and providers in fresh sessions. Neither sees the other’s findings, the drafting conversation, or the author’s private verdicts before submitting. Both verify sources and calculations, look for counterevidence, challenge the reasoning, and suggest improvements. The independence is in how the reviews are run. It does not mean the models’ errors are independent or that the draft has received human review.
3. **Distill, decide, and revise.** Return both reports to the drafting AI or designated editor. Merge duplicate findings, preserve unique objections, and record material disagreements. Open the underlying evidence before deciding. Two models citing the same paper are still relying on one source. Keep or change a claim based on that evidence, never on a vote. Use **supported**, **narrow**, **contested**, **unverified**, or **remove** for the claim and record the reason and exact replacement wording. A material dispute may remain if plainly attributed and bounded. An unverified claim cannot carry a conclusion.
4. **Cross-check the release candidate.** Use a fresh session, ideally with a model that did not make the revisions. Give it the revised version and evidence first, then use the change log to check coverage. Reopen evidence for every conclusion-critical claim and every materially changed factual claim, including changed numbers, citations, and caveats. Compare the public summary, headlines, and figures against the paper. For an engraving, check the actual final artwork or export as well as the source text. If a material issue is found, revise and recheck the affected claims and dependent summaries on the new version.
5. **Record what actually happened.** A human owner decides whether to release, checks core claims against their sources, and records scope and open questions. If no second person is available, use **AI cross-checked; no independent human review** only after the model workflow actually ran. Add **key claims source-checked by the author** only if true. A discussion draft can be shared with limits stated. Hold practical guidance with serious consequences or consequential content intended for permanent engraving until it receives the appropriate qualified human review and any needed test. Log material corrections against the affected revision and update the public copies.

When the evidence is visual, review the original figure, scan, image, or drawing rather than relying on a model’s description or extracted text alone. If a checker cannot access it or cannot read it at the required scale, log that limit.

## Copyable claim log

| Claim ID / revision | Exact claim and location | Evidence and locator | Reviewer A / Reviewer B | Decision and revised wording | Final check / open item |
| --- | --- | --- | --- | --- | --- |
| C-01 / v0.2 | … | DOI or URL, page, figure, table, data version, or measurement record | Findings and proposals, including disagreement | Disposition, reason, and exact wording | Checker or model, date, cleared or unresolved |

**Release record** — Exact revision, human owner, models and roles, checks completed, unresolved items, status of external review or testing, and correction route.

## Copy-and-paste prompts

**Send this same prompt separately to Reviewer A and Reviewer B.**

> Review the complete attached draft as if you were the only checker. Identify any claim that could change a conclusion, design decision, or reader action, including claims the author did not flag. Open the underlying sources. Check whether they support the exact wording. Verify important numbers, units, calculations, and figures from the supplied inputs or original evidence. Look for later replies, corrections, contradictory findings, other explanations, and limits on what the evidence shows. Flag misleading implications, omissions, and improvements. For each material issue, return the exact wording and location, the issue, the evidence URL and precise locator, a disposition, and a suggested rewrite. State what you could not access or verify. Do not treat model agreement as evidence or approve release.

**Use this prompt to reconcile the reports.**

> Combine both reports into one claim log. Retain distinct objections and disagreements. Check the primary evidence before resolving them. Record what you accepted, declined, or left open and why. Revise the draft and any affected summary. Return a new version, the revised claim log, and a list of the material changes for final cross-check.

**Use this prompt on the revised version in a fresh session.**

> Audit this exact release candidate. First read the revised document and supporting evidence on their own. Then compare them to the change log and check that substantive issues were resolved, disclosed, or removed. Recheck conclusion-critical and materially revised claims, calculations, cited passages, and relevant figures. Flag any new error introduced by editing. Confirm that public summaries and labels match the evidence and actual review status. Return cleared items, specific changes still needed, and unresolved limits. Do not approve release.

## Worked example

If the draft says “AI increased arXiv submissions by 36.2%,” one reviewer might find the timing-bias critique while the other finds the original authors’ response. Preserve both. The revised wording should distinguish the reported association from a causal increase and note that the response still found positive associations in alternative analyses. The final checker must catch any return to “AI increased submissions” in the headline or public summary. [Study, Fig. 1 and limitations](https://arxiv.org/pdf/2601.13187) · [Published critique](https://www.pnas.org/doi/pdf/10.1073/pnas.2618638123) · [Response preprint](https://www.alphaxiv.org/abs/2607.28968)

This example illustrates the workflow. It is not a record that the two-model or final release checks have already been performed.

## Related Seed Disc documents

- [Working paper and proposed publication standard](AI_Assisted_Research_Integrity.md)
- [One-page research integrity summary](Seed_Disc_Research_Integrity_Summary.md)
- Public reports for future claim-level review include [knowledge selection](../CKS_01_What_Knowledge_Earns_Space.md), [materials and marking](../CKS_02_Materials_and_Marking_Methods.md), and [recoverable information capacity](../CKS_03_Recoverable_Information_Capacity.md).
