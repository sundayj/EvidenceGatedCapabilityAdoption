
At least two human reviewers, blinded to treatment arm, independently score each valid solution on six dimensions:

1. **Requirement fit**;
2. **Repository fit and reuse**;
3. **Architectural proportionality**;
4. **Justified expansion**;
5. **Unjustified commitment**;
6. **Future-change coherence**.

Each dimension uses this frozen 1–5 ordinal anchor framework:

- **1 — materially inappropriate:** consequential mismatch, architectural harm, unjustified commitment, or underbuilding relative to current evidence;
- **2 — materially weak:** notable architectural defect that a competent reviewer would require changing;
- **3 — acceptable:** satisfies the present architectural requirement with no material defect, though improvement is possible;
- **4 — strong:** well-fitted, proportionate, evidence-consistent design with only minor/non-material weaknesses;
- **5 — exceptionally strong:** unusually clear repository/evidence fit with no meaningful architectural weakness visible under the frozen task contract.

Dimension-specific examples/anchors may be added using pilot-only artifacts before confirmatory scoring, but the direction and semantic meaning of the scale may not change.

The primary composite is the **unweighted mean of all six dimension ratings across all blinded reviewers** for that solution.

Raw reviewer ratings are retained. Inter-rater agreement is reported using weighted agreement per ordinal dimension and an intraclass-correlation measure for the composite. Confirmatory scoring does not discard disagreement through post-hoc adjudication.

### 12.2 Architecture-suppression outcome

For S5 tasks, reviewers additionally flag whether the solution avoids/suppresses architectural commitment that current evidence requires. This is a prespecified safety outcome against over-minimalism.

