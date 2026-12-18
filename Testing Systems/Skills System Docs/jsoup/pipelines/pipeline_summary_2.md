# Documentation Pipeline Summary

## Configuration

- **Repository:** `D:\VSOpenCode\C2D_skills\java-doc-test\jsoup`
- **Max Iterations:** 5
- **Standard Thresholds:** MD_to_Code >= 0.65 AND F_Quality >= 0.65
- **Additional Early-Exit Requirement:** Code_to_MD >= 0.65
- **DUS Threshold:** final_dus_score >= 0.7
- **Composite Formula:** (5/3) * (MD_to_Code + Code_to_MD + DUS)
- **Composite Calculator:** Supplied `metrics.calculate_composite_score` utility; composite scale is 0–5, not 0–1.

## Execution Results

### Iteration Comparison

| Iteration | F_Quality | MD_to_Code | Code_to_MD | DUS Score | Composite | Status |
|-----------|-----------|------------|------------|-----------|-----------|--------|
| 1 | 1.0 | 1.0 | 1.0 | 0.8210543233686917 | 4.701757205614486 | Best |
| 2 | — | — | — | — | — | Skipped |
| 3 | — | — | — | — | — | Skipped |
| 4 | — | — | — | — | — | Skipped |
| 5 | — | — | — | — | — | Skipped |

### Final Selection

- **Selected Iteration:** 1
- **Final Composite Score:** 4.701757205614486
- **Thresholds Met:** Yes
- **Reason:** All thresholds achieved; later iterations were not needed.
- **Final Document:** `.opencode/generated_document.md`
- **Selection Method:** Copied the selected generator output without altering its contents.

### Generated Files

| File | Path |
|------|------|
| Final Document | `.opencode/generated_document.md` |
| Iteration 1 Document | `.opencode/tmp/generated_document_iteration_1.md` |
| Iteration 1 Report | `.opencode/tmp/quality_report_iteration_1.md` |
| Pipeline Summary | `.opencode/pipeline_summary.md` |
| Doc Structure | `.opencode/tmp/documentation_structure.json` |
| Package Set | `.opencode/tmp/code_blocks.json` |
| Repository Structure | `.opencode/tmp/repository_structure.txt` |
| Production Declaration Inventory | `.opencode/tmp/source_inventory.json` |
| Sequential Claims | `.opencode/tmp/claims_iteration_1.json` |
| Fidelity Verdicts | `.opencode/tmp/fidelity_verdicts_iteration_1.json` |
| Package Coverage Verdicts | `.opencode/tmp/coverage_verdicts_iteration_1.json` |
| DUS Extracted Inputs | `.opencode/tmp/dus_inputs_iteration_1.json` |
| DUS Raw Tool Output | `.opencode/tmp/dus_tool_metrics_iteration_1.json` |
| DUS Editorial Judgments | `.opencode/tmp/dus_editorial_judgments_iteration_1.json` |
| DUS Per-Item Results | `.opencode/tmp/dus_result_iteration_1.json` |
| Verifier Scores | `.opencode/tmp/verifier_scores_iteration_1.json` |
| Composite Tool Result | `.opencode/tmp/composite_score_iteration_1.json` |
| Source Extraction Helper | `.opencode/tmp/scripts/extract_source.py` |
| Markdown Extraction Helper | `.opencode/tmp/scripts/extract_markdown.py` |

Iterations 2–5 were skipped, so no documents or reports were created for them.

## Quality Progression

The first generated document met all thresholds. The fresh verifier reviewed 268 claims and the supplied Tree-sitter extractor's 70 public top-level types across eight packages; each package has explicit purpose, architecture, component coverage, and practical guidance.

The document covers setup, facade APIs, parsing and streaming, DOM mutation and forms, selectors and traversal, sanitization, HTTP and W3C integration, internal utility boundaries, runnable examples, compatibility checks, and troubleshooting. Source paths and cited line ranges were checked locally, and all 59 table-of-contents anchors resolve.

The DUS evaluation identified one-word template headings and dense class catalogues as editorial weaknesses. Those weaknesses did not prevent the document from passing the 0.7 usefulness threshold; they remain recommendations in the report rather than unverified claims of improvement.

## Scope and Limitations

- Fidelity and completeness scores measure the stated claim and package-level criteria, not exhaustive documentation of every overload.
- The guide includes a separate source declaration inventory for detailed navigation.
- Source links are written for the final document's `.opencode/` location; archived iteration copies require repository-root normalization for source navigation.
- Java snippets passed parser-based syntax analysis; one streaming-example indentation warning was reported.
- Maven was not available on PATH, so no Java build, test suite, or example execution is claimed.
- All project outputs and helper files are confined to `.opencode/`; no project source or build configuration was modified.
- A Windows console encoding error interrupted an initial structure-print and claim-print command after the corresponding files had been saved; UTF-8 output was enabled for claim extraction, which then completed successfully.

Pipeline complete. Final document: `D:\VSOpenCode\C2D_skills\java-doc-test\jsoup\.opencode\generated_document.md`.
