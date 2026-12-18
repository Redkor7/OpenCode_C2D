# Documentation Pipeline Summary

## Configuration
- **Repository:** `D:\VSOpenCode\C2D_skills\java-doc-test\jsoup`
- **Max Iterations:** 5
- **Standard Thresholds:** MD_to_Code >= 0.65 AND F_Quality >= 0.65
- **Additional Coverage Threshold:** Code_to_MD >= 0.65
- **DUS Threshold:** final_dus_score >= 0.7
- **Composite Formula:** (5/3) * (MD_to_Code + Code_to_MD + DUS)

## Execution Results

### Iteration Comparison

| Iteration | F_Quality | MD_to_Code | Code_to_MD | DUS Score | Composite | Status |
|-----------|-----------|------------|------------|-----------|-----------|--------|
| 1 | 1.0 | 1.0 | 1.0 | 0.7249461831429044 | 4.541576971904841 | Best |
| 2 | — | — | — | — | — | Skipped |
| 3 | — | — | — | — | — | Skipped |
| 4 | — | — | — | — | — | Skipped |
| 5 | — | — | — | — | — | Skipped |

### Final Selection
- **Selected Iteration:** 1
- **Final Composite Score:** 4.541576971904841
- **Thresholds Met:** Yes
- **Reason:** All thresholds achieved; stopped after the first completed generation and verification cycle.
- **Composite Scale:** The skill's specified formula produces a score on a 0–5 scale, not a 0–1 scale.

### Generated Files

| File | Path |
|------|------|
| Final Document | `.opencode/generated_document.md` |
| Iteration 1 Document | `.opencode/tmp/generated_document_iteration_1.md` |
| Iteration 1 Report | `.opencode/tmp/quality_report_iteration_1.md` |
| Pipeline Summary | `.opencode/pipeline_summary.md` |
| Doc Structure | `.opencode/tmp/documentation_structure.json` |
| Package Set | `.opencode/tmp/code_blocks.json` |
| Source Inventory | `.opencode/tmp/source_inventory.json` |
| Repository Structure | `.opencode/tmp/repository_structure.txt` |
| Extracted Claims | `.opencode/tmp/fidelity_claims.json` |
| Claim Verdicts | `.opencode/tmp/fidelity_verdicts.json` |
| Package Verdicts | `.opencode/tmp/coverage_verdicts.json` |
| Standard Utility Outputs | `.opencode/tmp/standard_metrics_iteration_1.json` |
| DUS Atoms | `.opencode/tmp/dus_atoms.json` |
| DUS Raw Measurements | `.opencode/tmp/dus_tool_metrics_iteration_1.json` |
| DUS Skill Result | `.opencode/tmp/dus_result_iteration_1.json` |
| Composite Tool Output | `.opencode/tmp/iteration_1_scores.json` |
| Analysis Helpers | `.opencode/tmp/scripts/` |

Iterations 2–5 were not executed; no documents, reports, or scores were created for them.

## Quality Progression

The first iteration covered all eight extracted packages and grounded all 250 reviewed factual units in source, build files, or repository policies. The exact supplied Java extractor produced 70 public type blocks; supplementary Tree-sitter parsing inspected 105 main Java files, including the Java 11 overlay, without parse errors.

DUS reached 0.7249461831429044. Its main deductions concern the 48 one-word headings mandated by the module template, technical type-name density in some paragraphs, high line-based code ratios, and one non-resolving illustrative URL. All 36 normalized source file paths exist, and the nine Java examples had no syntax or style errors under the supplied analysis tool.

These scores measure source grounding, architectural package coverage, and document structure; they do not prove exhaustive method-level API coverage or successful runtime tests. Maven builds, Java compilation of examples, and PlantUML rendering were not performed.

Source links use paths relative to the final `.opencode/generated_document.md` location. They are not intended to resolve from the nested temporary iteration document.

All generated artifacts remain under the project's `.opencode` directory. No source, build configuration, or upstream policy files were changed. The guide records the repository's policy against submitting AI-written code or issue/PR/discussion copy upstream.
