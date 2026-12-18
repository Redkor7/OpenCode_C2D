# Documentation Pipeline Summary

## Configuration
- **Repository:** D:\VSOpenCode\C2D_skills\java-doc-test\picocli
- **Max Iterations:** 5
- **Standard Thresholds:** MD_to_Code >= 0.65 AND F_Quality >= 0.65
- **DUS Threshold:** final_dus_score >= 0.7
- **Composite Formula:** (5/3) * (MD_to_Code + Code_to_MD + DUS)

## Execution Results

### Iteration Comparison

| Iteration | F_Quality | MD_to_Code | Code_to_MD | DUS Score | Composite | Status |
|-----------|-----------|------------|------------|-----------|-----------|--------|
| 1 | 0.999839985598704 | 0.99975 | 1.0 | 0.7559051163889874 | 4.592758527314979 | Best |
| 2 | — | — | — | — | — | Skipped |
| 3 | — | — | — | — | — | Skipped |
| 4 | — | — | — | — | — | Skipped |
| 5 | — | — | — | — | — | Skipped |

### Final Selection
- **Selected Iteration:** 1
- **Final Composite Score:** 4.592758527314979
- **Thresholds Met:** Yes
- **Reason:** All thresholds achieved

### Generated Files

| File | Path |
|------|------|
| Final Document | `.opencode/generated_document.md` |
| Iteration 1 Document | `.opencode/tmp/generated_document_iteration_1.md` |
| Iteration 1 Report | `.opencode/tmp/quality_report_iteration_1.md` |
| Iteration 1 DUS Result | `.opencode/tmp/dus_result_iteration_1.json` |
| Pipeline Summary | `.opencode/pipeline_summary.md` |
| Doc Structure | `.opencode/tmp/documentation_structure.json` |
| Package Set | `.opencode/tmp/code_blocks.json` |

Iterations 2–5 were not executed; their documents and reports were not generated.

## Quality Progression

The first iteration passed all three standard thresholds, including Code_to_MD >= 0.65, and the usefulness threshold. The pipeline therefore stopped without additional generation. Scores were returned by a fresh verifier, with DUS delegated by that verifier; the supplied metrics module calculated the composite.

The verifier cautions that measured coverage includes only the root picocli package; the coverage score is not a claim of complete optional-module coverage. Remaining recommendations include repairing source links and PlantUML formatting, completing the codegen example and truncated API contracts, improving headings and Java example formatting, and auditing optional modules separately. See the saved report for details.

All pipeline outputs were confined to this repository's `.opencode` directory. The pre-existing untracked `java-doc-test/jsoup/.opencode/` directory was preserved.
