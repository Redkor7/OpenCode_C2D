# Documentation Pipeline Summary

## Configuration

- **Repository:** `D:\VSOpenCode\C2D_skills\java-doc-test\jsoup`
- **Max Iterations:** 5
- **Standard Thresholds:** MD_to_Code >= 0.65 AND F_Quality >= 0.65
- **Additional Exit Requirement:** Code_to_MD >= 0.65
- **DUS Threshold:** final_dus_score >= 0.7
- **Composite Formula:** (5/3) * (MD_to_Code + Code_to_MD + DUS)
- **Source Version:** `1.24.2-SNAPSHOT`

## Execution Results

### Iteration Comparison

| Iteration | F_Quality | MD_to_Code | Code_to_MD | DUS Score | Composite | Status |
|-----------|-----------|------------|------------|-----------|-----------|--------|
| 1 | 1.0 | 1.0 | 1.0 | 0.8068546541669742 | 4.678091090278291 | Best |
| 2 | — | — | — | — | — | Skipped |
| 3 | — | — | — | — | — | Skipped |
| 4 | — | — | — | — | — | Skipped |
| 5 | — | — | — | — | — | Skipped |

### Final Selection

- **Selected Iteration:** 1
- **Final Composite Score:** 4.678091090278291
- **Thresholds Met:** Yes
- **Reason:** All thresholds achieved
- **Composite Calculator:** Actual invocation of `metrics.calculate_composite_score` from the supplied skill utility.
- **Completion:** Pipeline complete. Final document: `D:\VSOpenCode\C2D_skills\java-doc-test\jsoup\.opencode\generated_document.md`.

### Generated Files

All paths below are relative to the jsoup repository root. Iterations 2–5 were not executed and have no document or report files.

| File | Path |
|------|------|
| Final Document | `.opencode/generated_document.md` |
| Iteration 1 Document | `.opencode/tmp/generated_document_iteration_1.md` |
| Iteration 1 Report | `.opencode/tmp/quality_report_iteration_1.md` |
| Pipeline Summary | `.opencode/pipeline_summary.md` |
| Doc Structure | `.opencode/tmp/documentation_structure.json` |
| Package Set | `.opencode/tmp/code_blocks.json` |
| Repository Structure | `.opencode/tmp/repository_structure.txt` |
| Source Declaration Inventory | `.opencode/tmp/source_api.json` |
| Extracted Claims | `.opencode/tmp/claims_iteration_1.json` |
| Fidelity Verdicts | `.opencode/tmp/fidelity_verdicts_iteration_1.json` |
| Coverage Verdicts | `.opencode/tmp/coverage_verdicts_iteration_1.json` |
| DUS Input | `.opencode/tmp/dus_input_iteration_1.json` |
| DUS Raw Metrics | `.opencode/tmp/dus_metrics_iteration_1.json` |
| DUS Item Scores | `.opencode/tmp/dus_result_iteration_1.json` |
| Verifier Scores | `.opencode/tmp/verifier_scores_iteration_1.json` |
| Composite Result | `.opencode/tmp/composite_score_iteration_1.json` |
| API Extraction Helper | `.opencode/tmp/scripts/extract_api.py` |
| Document Extraction Helper | `.opencode/tmp/scripts/extract_document.py` |

## Quality Progression

The initial generated document met all thresholds, so the pipeline stopped after one completed generate → save → verify → score → decide cycle. No scores were reused from a previous run and no additional iteration documents were cloned.

The verifier evaluated 238 factual claims and found evidence for each. Deterministic Tree-sitter extraction returned eight production packages and 70 public top-level types; all parent packages have architecture and core-component coverage.

DUS scored usefulness at `0.8068546541669742`. Its main penalties were the required single-word module headings, identifier-heavy prose, and directory references that fail the utility's file-only path checks.

## Interpretation and Limitations

- Perfect fidelity and package coverage scores do not mean every overload has prose documentation or that all behavior was tested.
- The package extractor scans `src/main/java` and does not include Java 11 overlay sources in its scored package set; overlay behavior was separately inspected and documented.
- The supplied extractor's significant-method branch does not descend into class bodies; the 70-entity scored inventory is not exhaustive method coverage.
- DUS retained the raw filepath score `0.8736842105263158`: all 12 rejected path references are existing directories rather than files.
- The source and artifact links target the final publication location; use `.opencode/generated_document.md` for browsing rather than its archived `tmp/` copy.
- Java snippets passed the supplied syntax/style metric, but Maven builds, tests, example execution, and PlantUML rendering were not performed.
- The upstream contribution guide prohibits AI-written contribution material; this is a local generated guide, not an upstream submission.
- New documentation artifacts and helper scripts were confined to the repository's `.opencode/` directory.
