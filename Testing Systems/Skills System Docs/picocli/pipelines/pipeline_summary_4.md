# Documentation Pipeline Summary

## Configuration
- **Repository:** `D:\VSOpenCode\C2D_skills\java-doc-test\picocli`
- **Max Iterations:** 5
- **Standard Thresholds:** MD_to_Code >= 0.65 AND F_Quality >= 0.65
- **Additional Early-Exit Requirement:** Code_to_MD >= 0.65
- **DUS Threshold:** final_dus_score >= 0.7
- **Composite Formula:** (5/3) * (MD_to_Code + Code_to_MD + DUS)

## Execution Results

### Iteration Comparison

| Iteration | F_Quality | MD_to_Code | Code_to_MD | DUS Score | Composite | Status |
|-----------|-----------|------------|------------|-----------|-----------|--------|
| 1 | 1.0 | 1.0 | 1.0 | 0.8402691511387165 | 4.733781918564527 | Best |
| 2 | — | — | — | — | — | Skipped |
| 3 | — | — | — | — | — | Skipped |
| 4 | — | — | — | — | — | Skipped |
| 5 | — | — | — | — | — | Skipped |

### Final Selection
- **Selected Iteration:** 1
- **Final Composite Score:** 4.733781918564527
- **Thresholds Met:** Yes
- **Reason:** All thresholds achieved
- **Final Document:** `.opencode/generated_document.md`

### Generated Files

| File | Path |
|------|------|
| Final Document | `.opencode/generated_document.md` |
| Iteration 1 Document | `.opencode/tmp/generated_document_iteration_1.md` |
| Iteration 1 Report | `.opencode/tmp/quality_report_iteration_1.md` |
| Pipeline Summary | `.opencode/pipeline_summary.md` |
| Doc Structure | `.opencode/tmp/documentation_structure.json` |
| Package Set | `.opencode/tmp/code_blocks.json` |
| Repository Structure | `.opencode/tmp/repository_structure.json` |
| Multi-module Source Insights | `.opencode/tmp/source_insights.json` |
| Sequential Claim Extraction | `.opencode/tmp/claims_iteration_1.json` |
| Claim Evidence Judgments | `.opencode/tmp/claim_evidence_iteration_1.json` |
| Per-claim Fidelity Verdicts | `.opencode/tmp/fidelity_verdicts_iteration_1.json` |
| DUS Inputs | `.opencode/tmp/dus_inputs_iteration_1.json` |
| Raw DUS Metrics | `.opencode/tmp/dus_metrics_iteration_1.json` |
| DUS Skill Result | `.opencode/tmp/dus_result_iteration_1.json` |
| Verifier Scores | `.opencode/tmp/verifier_scores_iteration_1.json` |
| Composite Tool Result | `.opencode/tmp/composite_score_iteration_1.json` |
| Extraction Helper | `.opencode/tmp/scripts/extract_markdown.py` |

Iterations 2–5 were not executed; no documents or reports were generated for them.

## Quality Progression

The first generation met all acceptance thresholds, so the pipeline stopped after one completed generate–save–verify–score cycle. Standard scores came from the supplied verifier utility functions within `md-verifier`; DUS came from a fresh `evaluate-dus` execution using one unified metrics call; the composite came from the supplied `metrics.calculate_composite_score` function.

The verifier evaluated 224 substantive claims with source evidence. The DUS review checked 56 titles, 69 prose paragraphs, four Java examples, one URL, and 42 unique linked local paths; its syntax/style analyzer reported no example errors.

### Interpretation and Limitations

- The deterministic coverage extractor only traverses the root `src/main/java` when that directory exists. Its 1.0 coverage score represents one package and two top-level classes, not exhaustive multi-module or nested-method coverage.
- Optional modules were analyzed separately with Tree-sitter and source/build inspection.
- The guide includes an API selection reference with source links, not a replacement for every overload and builder attribute in the source.
- Mandatory one-word module headings lowered the DUS title score; technical names and reference-only paragraphs also reduced readability/usefulness scores.
- Local reference paths were normalized against the repository for checking. Links in the selected document resolve from `.opencode/generated_document.md`; archived iteration copies retain the final-location link base.
- No Gradle build, Java compilation, or integration tests were run. Snippet syntax checks do not prove dependency resolution or runtime behavior.
- No source files or build configuration were modified; generated artifacts stay under the project's `.opencode` directory.
- Initial repository-structure output hit Windows console encoding limitations; retrying with UTF-8 output succeeded before document generation.

Pipeline complete. Final document: `D:\VSOpenCode\C2D_skills\java-doc-test\picocli\.opencode\generated_document.md`
