# Documentation Pipeline Summary

## Configuration
- **Repository:** `D:/VSOpenCode/C2D_skills/java-doc-test/spring-petclinic-microservices`
- **Max Iterations:** 5
- **Standard Thresholds:** MD_to_Code >= 0.65 AND F_Quality >= 0.65
- **Additional Early-Exit Requirement:** Code_to_MD >= 0.65
- **DUS Threshold:** final_dus_score >= 0.7
- **Composite Formula:** (5/3) * (MD_to_Code + Code_to_MD + DUS)
- **Generation Language:** English, as required by `code-summarizer`.
- **Execution:** Agent-managed sequential `code-summarizer` → saved document → `md-verifier` → internal `evaluate-dus` → composite utility → selection.

## Execution Results

### Iteration Comparison

| Iteration | F_Quality | MD_to_Code | Code_to_MD | DUS Score | Composite | Status |
|-----------|-----------|------------|------------|-----------|-----------|--------|
| 1 | 1.0 | 1.0 | 1.0 | 0.6710544217687076 | 4.451757369614513 | Not Best |
| 2 | 1.0 | 1.0 | 1.0 | 0.8029251700680271 | 4.6715419501133795 | Best |
| 3 | — | — | — | — | — | Skipped |
| 4 | — | — | — | — | — | Skipped |
| 5 | — | — | — | — | — | Skipped |

### Final Selection
- **Selected Iteration:** 2
- **Final Composite Score:** 4.6715419501133795
- **Thresholds Met:** Yes
- **Reason:** All thresholds achieved; remaining iterations skipped after early exit.
- **Final Document:** `.opencode/generated_document.md`
- **Composite Calculation:** Both iterations invoke the supplied `metrics.calculate_composite_score` function from the skill's `metrics.py`; scores are not normalized to 0–1 because that function's range is 0–5.

### Generated Files

| File | Path |
|------|------|
| Final Document | `.opencode/generated_document.md` |
| Iteration 1 Document | `.opencode/tmp/generated_document_iteration_1.md` |
| Iteration 1 Report | `.opencode/tmp/quality_report_iteration_1.md` |
| Iteration 2 Document | `.opencode/tmp/generated_document_iteration_2.md` |
| Iteration 2 Report | `.opencode/tmp/quality_report_iteration_2.md` |
| Pipeline Summary | `.opencode/pipeline_summary.md` |
| Doc Structure | `.opencode/tmp/documentation_structure.json` |
| Package Set | `.opencode/tmp/code_blocks.json` |
| Repository Structure | `.opencode/tmp/repository_structure.txt` |
| Java Declaration Insights | `.opencode/tmp/java_insights.json` |
| Iteration 1 Claim Verdicts | `.opencode/tmp/fidelity_verdicts_iteration_1.json` |
| Iteration 2 Claim Verdicts | `.opencode/tmp/fidelity_verdicts_iteration_2.json` |
| Iteration 1 Package Verdicts | `.opencode/tmp/coverage_verdicts_iteration_1.json` |
| Iteration 2 Package Verdicts | `.opencode/tmp/coverage_verdicts_iteration_2.json` |
| Iteration 1 DUS Input | `.opencode/tmp/dus_inputs_iteration_1.json` |
| Iteration 2 DUS Input | `.opencode/tmp/dus_inputs_iteration_2.json` |
| Iteration 1 DUS Raw Metrics | `.opencode/tmp/dus_tool_metrics_iteration_1.json` |
| Iteration 2 DUS Raw Metrics | `.opencode/tmp/dus_tool_metrics_iteration_2.json` |
| Iteration 1 DUS Item Scores | `.opencode/tmp/dus_result_iteration_1.json` |
| Iteration 2 DUS Item Scores | `.opencode/tmp/dus_result_iteration_2.json` |
| Iteration 1 Scores | `.opencode/tmp/scores_iteration_1.json` |
| Iteration 2 Scores | `.opencode/tmp/scores_iteration_2.json` |
| Research Helpers | `.opencode/tmp/scripts/extract_java.py`, `.opencode/tmp/scripts/extract_markdown.py` |

Iteration 3–5 documents and reports were not created because early-exit conditions were met. Helper scripts only extract source/Markdown elements; no script orchestrates the pipeline or generates documentation content.

## Quality Progression

Both generations cover the eight Java application modules, embedded Vue UI, HTTP contracts, data boundaries, setup, operational risks and testing. Grounding and package coverage remained 1.0 after fresh evaluations. These results reflect the specified claim and package rubrics, not exhaustive method coverage or proof of runtime correctness.

DUS increased from 0.6710544217687076 to 0.8029251700680271. Iteration 2 defines a single reusable gateway base URL, keeps API routes relative, adds relevant upstream configuration/milestone/chaos references and documents the explicit CSS profile command. The raw reachable-URL ratio rose from 0.1 to 0.75; raw source filepath validity remained 1.0. The mean paragraph score rose from 0.9302721088435375 to 0.939625850340136.

The mandatory single-word module headings remain a known mismatch with the DUS title-length rubric. They were not exempted or renamed to inflate the score. The final title mean is 0.325, while both source-grounded Java snippets score 1.0 under the per-snippet rules.

## Validation Scope and Caveats

- Final documentation has 13 numbered chapters, per-module PlantUML diagrams, a linked table of contents and source line anchors.
- Final iteration source checks found no invalid ranges among 106 linked occurrences and no missing table-of-contents anchors.
- The package extractor produced 17 synthetic package-directory groups and 31 public class/interface blocks. It omits records and package-private controllers, which were reviewed separately; its synthetic multi-module prefixes were resolved to actual Java namespace context during coverage assessment.
- DUS's single failed URL in iteration 2 is the local gateway example base without running services. The Internet was available and the three upstream reference URLs were reachable during the check.
- Main documentation links are relative to `.opencode/generated_document.md`. Intermediate documents retain that final-location base intentionally.
- Maven compilation/tests, application startup, Docker image builds and AI calls were not performed. No provider credentials were requested, read or created.
- Existing deletions of `README.md`, `CONTRIBUTING.md` and four images under `docs` were preserved.
- All generated repository artifacts are confined to `.opencode`; application sources and deployment files were not modified.
- Initial repository extraction succeeded in saving the file but its console print hit Windows character encoding; subsequent calls used UTF-8 and succeeded. This did not invalidate generation or scoring.
