# Documentation Pipeline Summary

## Configuration
- **Repository:** D:\VSOpenCode\C2D_skills\java-doc-test\jsoup
- **Max Iterations:** 5
- **Standard Thresholds:** MD_to_Code >= 0.65 AND F_Quality >= 0.65
- **Additional Exit Requirement:** Code_to_MD >= 0.65
- **DUS Threshold:** final_dus_score >= 0.7
- **Composite Formula:** (5/3) * (MD_to_Code + Code_to_MD + DUS)

## Execution Results

### Iteration Comparison

| Iteration | F_Quality | MD_to_Code | Code_to_MD | DUS Score | Composite | Status |
|-----------|-----------|------------|------------|-----------|-----------|--------|
| 1 | 0.9988408446944028 | 0.99819 | 1.0 | 0.7628634063596114 | 4.601755677266019 | Best |
| 2 | — | — | — | — | — | Skipped |
| 3 | — | — | — | — | — | Skipped |
| 4 | — | — | — | — | — | Skipped |
| 5 | — | — | — | — | — | Skipped |

### Final Selection
- **Selected Iteration:** 1
- **Final Composite Score:** 4.601755677266019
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

Iterations 2–5 were not executed; no documents or reports were generated for them.

## Quality Progression

The initial generation passed every threshold, so the pipeline exited after one verification. All quality scores came from a fresh md-verifier evaluation of the saved iteration document; the composite was obtained by calling the supplied metrics.calculate_composite_score function.

Remaining recommendations from verification:
- P1: Fix relative source links, inventory path, and unreachable URLs.
- P2: Use task-specific headings and add API-reference rationale.
- P2: Replace ungrounded process claims; shorten citation-heavy contracts.

The full quality report and DUS JSON retain the detailed evaluation.
