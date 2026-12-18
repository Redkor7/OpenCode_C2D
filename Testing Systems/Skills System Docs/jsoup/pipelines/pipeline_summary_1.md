# Documentation Pipeline Summary

## Configuration
- **Repository:** `D:\VSOpenCode\C2D_skills\java-doc-test\jsoup`
- **Max Iterations:** 5
- **Standard Thresholds:** MD_to_Code >= 0.65 AND F_Quality >= 0.65
- **Additional Early-Exit Requirement:** Code_to_MD >= 0.65
- **DUS Threshold:** final_dus_score >= 0.7
- **Composite Formula:** (5/3) * (MD_to_Code + Code_to_MD + DUS)
- **Document Language:** English, as required by code-summarizer.
- **Generation Method:** `md-doc-gen` → `code-summarizer` → saved document → `md-verifier` → `evaluate-dus` → supplied composite utility → final selection.

## Execution Results

### Iteration Comparison

| Iteration | F_Quality | MD_to_Code | Code_to_MD | DUS Score | Composite | Status |
|-----------|-----------|------------|------------|-----------|-----------|--------|
| 1 | 0.9921381860053443 | 0.98777 | 1.0 | 0.7445832037555349 | 4.553922006259225 | Best |
| 2 | — | — | — | — | — | Skipped |
| 3 | — | — | — | — | — | Skipped |
| 4 | — | — | — | — | — | Skipped |
| 5 | — | — | — | — | — | Skipped |

### Final Selection
- **Selected Iteration:** 1
- **Final Composite Score:** 4.553922006259225
- **Thresholds Met:** Yes
- **Reason:** All thresholds achieved; early exit after the first complete generation and verification.
- **Final Document:** `.opencode/generated_document.md`, copied without modification from the selected iteration.
- **Composite Interpretation:** The supplied utility returns a score on a 0–5 scale, not a 0–1 quality fraction.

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
| Tree-sitter Declaration Inventory | `.opencode/tmp/source_inventory.json` |
| Extracted Claims | `.opencode/tmp/claims.json` |
| Fidelity Verdicts | `.opencode/tmp/fidelity_verdicts.json` |
| Review Decisions | `.opencode/tmp/review_decisions.json` |
| Reference Range Audit | `.opencode/tmp/reference_issues.json` |
| DUS Extracted Inputs | `.opencode/tmp/document_extraction.json` |
| DUS Raw Tool Metrics | `.opencode/tmp/dus_tool_metrics.json` |
| DUS Per-item Result | `.opencode/tmp/dus_result_iteration_1.json` |
| Standard Metric Outputs | `.opencode/tmp/standard_metrics.json` |
| Iteration Score Record | `.opencode/tmp/iteration_1_scores.json` |
| Source Inspection Helper | `.opencode/tmp/scripts/inspect_sources.py` |
| Markdown Extraction Helper | `.opencode/tmp/scripts/extract_document.py` |

Iterations 2–5 were not executed; no documents, reports, or scores are claimed for those iterations. All helper scripts and generated files are contained within the repository's `.opencode` directory.

## Quality Progression

Only one iteration was necessary under the configured stopping rule. Fresh verification covered 327 factual blocks: 323 accepted and four conservatively rejected for source-coordinate, visibility, and generalization defects; deterministic extraction found all eight production packages covered, with 70 public top-level entities acknowledged.

The document includes 11 chapters, eight short Java examples, and PlantUML architecture/data-flow diagrams. Topics include the Java 8 baseline and Java 11 overlay, HTTP/session lifecycles, DOM mutation, progressive parsing, selectors, query-mode migration, cleaning policies, XPath/W3C integration, internal utility boundaries, examples packaging, tests, compatibility checks, and security reporting.

## Remaining Limitations

- Three source links have end coordinates beyond the local target files: HttpStatusException, ListLinks, and Wikipedia. Their exact issues and valid ranges are retained in the quality report; the verified document was not edited in place.
- An example helper's package-private visibility and a broad example argument-validation statement need qualification in future generation.
- GitHub links use moving `HEAD`, not an immutable commit; local source ranges were audited, but network availability could not be established.
- The unified DUS utility returned `network_available_status=false` and raw URL score 0.8. This score is retained exactly and is not evidence of successful HTTP checks.
- DUS filepath score was 0.8703703703703703; directory references can be rejected by the utility's file-oriented check.
- The generator's mandatory one-word module headings lower the title metric; prose-only paragraphs also lack local code illustrations, though practical Java examples are present.
- Coverage is package-level; this guide is not exhaustive Javadoc for every public overload or nested type.
- Maven builds, Java example compilation/execution, and PlantUML rendering were not performed.

## Workspace Preservation

The pre-existing deletions of `README.md`, `CHANGES.md`, and `src/main/javadoc/overview.html` were left untouched. No production source, test, workflow, dependency, or build configuration was modified.

The required structure utility completed and saved its result; an initial console print encountered the Windows legacy encoding's inability to display tree characters. UTF-8 was used for subsequent analysis output. This did not invalidate the saved structure or require a generator retry.

Pipeline complete. Final document: `D:\VSOpenCode\C2D_skills\java-doc-test\jsoup\.opencode\generated_document.md`.
