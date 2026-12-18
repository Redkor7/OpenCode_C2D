# Documentation Pipeline Summary

## Configuration
- **Repository:** `D:\VSOpenCode\C2D_skills\java-doc-test\picocli`
- **Max Iterations:** 5
- **Standard Thresholds:** MD_to_Code >= 0.65 AND F_Quality >= 0.65
- **Additional Coverage Threshold:** Code_to_MD >= 0.65
- **DUS Threshold:** final_dus_score >= 0.7
- **Composite Formula:** (5/3) * (MD_to_Code + Code_to_MD + DUS)

## Execution Results

### Iteration Comparison

| Iteration | F_Quality | MD_to_Code | Code_to_MD | DUS Score | Composite | Status |
|-----------|-----------|------------|------------|-----------|-----------|--------|
| 1 | 0.9946076936656449 | 0.9916 | 1.0 | 0.7990984940984941 | 4.6511641568308235 | Best |
| 2 | — | — | — | — | — | Skipped |
| 3 | — | — | — | — | — | Skipped |
| 4 | — | — | — | — | — | Skipped |
| 5 | — | — | — | — | — | Skipped |

### Final Selection
- **Selected Iteration:** 1
- **Final Composite Score:** 4.6511641568308235
- **Thresholds Met:** Yes
- **Reason:** All thresholds achieved; the required early-exit rule stopped further generation.
- **Score provenance:** Standard scores came from a fresh `md-verifier` invocation using the supplied utility functions; DUS came from its internal `evaluate-dus` invocation; composite came from `metrics.calculate_composite_score`.
- **Composite scale:** The prescribed composite formula ranges from 0 to 5; it is not a normalized percentage.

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
| Generator Analysis | `.opencode/tmp/analysis_results.md` |
| Tree-sitter Source Insights | `.opencode/tmp/source_insights.json` |
| Extracted Documentation Items | `.opencode/tmp/document_extraction.json` |
| Sequential Claims | `.opencode/tmp/claims.json` |
| Source Reference Audit | `.opencode/tmp/reference_checks.json` |
| Fidelity Verdicts | `.opencode/tmp/fidelity_verdicts_iteration_1.json` |
| Coverage Verdicts | `.opencode/tmp/coverage_verdicts_iteration_1.json` |
| Standard Scores | `.opencode/tmp/standard_scores_iteration_1.json` |
| DUS Utility Output | `.opencode/tmp/dus_tool_metrics_iteration_1.json` |
| DUS Per-item Evaluation | `.opencode/tmp/dus_result_iteration_1.json` |
| Composite and Score Record | `.opencode/tmp/iteration_1_scores.json` |

Only executed iterations have document/report artifacts; iterations 2–5 were not created.

## Quality Progression

One generation and verification cycle completed. The first draft cleared the fidelity, coverage, harmonic-quality, and DUS thresholds, so no improvement iteration was required by the configured pipeline.

The guide covers setup, the parser/model/execution lifecycle, completion, native-image and manual-page tooling, Groovy, JLine, Spring, examples, compatibility suites, and diagnostics. It includes source links, API tables, Java adaptations, PowerShell commands, and PlantUML diagrams.

### Known Limits

- Two Groovy annotation references extend past their files' final line; both are explicitly rejected in the fidelity audit.
- The mandatory coverage utility scopes itself to root `src/main/java`, so the 1.0 coverage score measures one package and two top-level classes, not exhaustive multi-module coverage.
- DUS reported network unavailable and returned a raw URL fallback value of 0.8; this is not a successful live URL check.
- All 39 unique source-file paths validated, but filepath validation does not establish exact line-anchor correctness.
- Java snippet checks found no syntax/style errors; examples were not compiled, Gradle tests were not run, and diagrams were not rendered.
- The final document preserves the evaluated iteration without post-verification edits.

### Execution Notes

Repository structure extraction ran with `max_depth=5`. Its initial console print encountered Windows cp1252 encoding after successfully saving the JSON; subsequent reading confirmed the artifact was intact.

All helper scripts and generated artifacts are contained under the target repository's `.opencode` directory. No source or build configuration file was changed.
