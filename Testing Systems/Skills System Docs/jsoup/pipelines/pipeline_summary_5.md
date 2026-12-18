# Documentation Pipeline Summary

## Configuration

- **Repository:** `D:\VSOpenCode\C2D_skills\java-doc-test\jsoup`
- **Max Iterations:** 5
- **Standard Thresholds:** MD_to_Code >= 0.65 AND Code_to_MD >= 0.65 AND F_Quality >= 0.65
- **DUS Threshold:** final_dus_score >= 0.7
- **Composite Formula:** (5/3) * (MD_to_Code + Code_to_MD + DUS)
- **Generator:** `code-summarizer`
- **Verifier:** `md-verifier`, including `evaluate-dus`

## Execution Results

### Iteration Comparison

| Iteration | F_Quality | MD_to_Code | Code_to_MD | DUS Score | Composite | Status |
|-----------|-----------|------------|------------|-----------|-----------|--------|
| 1 | 1.0 | 1.0 | 1.0 | 0.7839699243917096 | 4.6399498739861835 | Best |
| 2 | — | — | — | — | — | Skipped |
| 3 | — | — | — | — | — | Skipped |
| 4 | — | — | — | — | — | Skipped |
| 5 | — | — | — | — | — | Skipped |

### Final Selection

- **Selected Iteration:** 1
- **Final Composite Score:** 4.6399498739861835
- **Thresholds Met:** Yes
- **Reason:** All thresholds achieved; early exit after the first verified generation.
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
| Source Declaration Inventory | `.opencode/tmp/source_inventory.json` |
| Repository Structure | `.opencode/tmp/repository_structure.txt` |
| Atomic Claims | `.opencode/tmp/claims_iteration_1.json` |
| Fidelity Verdicts | `.opencode/tmp/fidelity_verdicts_iteration_1.json` |
| Coverage Verdicts | `.opencode/tmp/coverage_verdicts_iteration_1.json` |
| Source Reference Checks | `.opencode/tmp/source_references_iteration_1.json` |
| Standard Utility Results | `.opencode/tmp/standard_scores_iteration_1.json` |
| DUS Extracted Inputs | `.opencode/tmp/dus_inputs_iteration_1.json` |
| DUS Unified Tool Results | `.opencode/tmp/dus_tool_metrics_iteration_1.json` |
| DUS Editorial Judgments | `.opencode/tmp/dus_item_judgments_iteration_1.json` |
| DUS Per-Item Result | `.opencode/tmp/dus_result_iteration_1.json` |
| Composite Utility Result | `.opencode/tmp/composite_score_iteration_1.json` |
| Source Extraction Helper | `.opencode/tmp/scripts/extract_sources.py` |
| Atomic Extraction Helper | `.opencode/tmp/scripts/extract_document.py` |
| DUS Rubric Assessment Helper | `.opencode/tmp/scripts/dus_assessment.js` |

Iterations 2–5 were not executed and have no document or report files.

## Quality Progression

Only one generation was required. The verifier reviewed 260 atomic items and all eight deterministically extracted production packages, covering 70 architectural entities.

The standard utilities returned MD-to-Code fidelity **1.0**, package-level coverage **1.0**, and F_Quality **1.0**. These are architectural rubric results, not claims of complete overload-by-overload API coverage or successful runtime tests.

The fresh DUS invocation returned **0.7839699243917096**. It measured 61 titles, 68 paragraphs, and seven Java examples; one-word template headings and catalog-heavy prose reduced usefulness scores despite accurate source references.

The unified DUS tool returned URL accuracy **1.0** and filepath accuracy **0.8586956521739131**. The latter includes directory references that its file-only checker penalizes; separate checks found no missing linked source file or out-of-range citation.

All seven Java examples passed syntax checks. The tool reported one indentation warning in the streaming example; examples were not compiled or executed, Maven tests were not run, and PlantUML diagrams were not rendered.

The configured composite utility's result is on a **0–5 scale**, not a 0–1 scale. Its exact supplied implementation, `metrics.calculate_composite_score`, was invoked through Python because no registered MCP function of that name was available; the formula was not substituted.

## Execution Notes

- The required structure extractor ran with `max_depth=5` and saved its output. Printing its Unicode tree initially failed under the Windows console encoding; the saved UTF-8 artifact was intact and was subsequently read successfully.
- Tree-sitter parsed both production source roots into a 105-file inventory.
- Architectural coverage used the verifier's exact extraction function, which scopes to `src/main/java` and returns top-level public types; Java 11 overlay behavior was examined separately.
- Standard scores came from the verifier utilities, DUS came from the invoked DUS skill's measured inputs and item assessments, and the composite came from the supplied composite utility.
- Generation, save, verification, scoring, and selection ran sequentially. There were no cloned refinement iterations.
- Documentation and analysis artifacts are confined to the target project's `.opencode` directory; production source files were not edited.
- Relative source links are designed for the final `.opencode/generated_document.md` location. Temporary iteration files preserve the selected content for audit.

Pipeline complete. Final document: `D:\VSOpenCode\C2D_skills\java-doc-test\jsoup\.opencode\generated_document.md`.
