# Documentation Pipeline Summary

## Configuration
- **Repository:** D:\VSOpenCode\C2D_skills\java-doc-test\jsoup
- **Max Iterations:** 5
- **Standard Thresholds:** MD_to_Code >= 0.65 AND F_Quality >= 0.65
- **Code-to-MD Threshold:** Code_to_MD >= 0.65
- **DUS Threshold:** final_dus_score >= 0.7
- **Composite Formula:** (5/3) * (MD_to_Code + Code_to_MD + DUS)

## Execution Results

### Iteration Comparison

| Iteration | F_Quality          | MD_to_Code | Code_to_MD | DUS Score          | Composite         | Status   |
| --------- | ------------------ | ---------- | ---------- | ------------------ | ----------------- | -------- |
| 1         | 0.9994494295433866 | 0.99914    | 1.0        | 0.4640599099042329 | 4.105333183173722 | Not Best |
| 2         | 1.0                | 1.0        | 1.0        | 0.7276616161616161 | 4.546102693602694 | Best     |
| 3         | —                  | —          | —          | —                  | —                 | Skipped  |
| 4         | —                  | —          | —          | —                  | —                 | Skipped  |
| 5         | —                  | —          | —          | —                  | —                 | Skipped  |

### Final Selection
- **Selected Iteration:** 2
- **Final Composite Score:** 4.546102693602694
- **Thresholds Met:** Yes
- **Reason:** All thresholds achieved

### Generated Files

| File | Path |
|------|------|
| Final Document | `.opencode/generated_document.md` |
| Iteration 1 Document | `.opencode/tmp/generated_document_iteration_1.md` |
| Iteration 1 Report | `.opencode/tmp/quality_report_iteration_1.md` |
| Iteration 1 DUS Result | `.opencode/tmp/dus_result_iteration_1.json` |
| Iteration 2 Document | `.opencode/tmp/generated_document_iteration_2.md` |
| Iteration 2 Report | `.opencode/tmp/quality_report_iteration_2.md` |
| Iteration 2 DUS Result | `.opencode/tmp/dus_result_iteration_2.json` |
| Pipeline Summary | `.opencode/pipeline_summary.md` |
| Doc Structure | `.opencode/tmp/documentation_structure.json` |
| Package Set | `.opencode/tmp/code_blocks.json` |

Iterations 3–5 were not executed; no documents or reports were generated for them.

## Quality Progression

Iteration 1 passed the standard quality thresholds but failed usefulness. Its declaration-heavy reference prompted recommendations for runnable examples, clearer headings, corrected source links, and removal of unsupported claims.

Fresh generation in iteration 2 reduced the document from 685,080 to 89,662 bytes. MD-to-Code increased from 0.99914 to 1.0, Code-to-MD remained 1.0, F_Quality increased from 0.9994494295433866 to 1.0, and DUS increased from 0.4640599099042329 to 0.7276616161616161. All thresholds passed, ending the pipeline early.

Remaining non-blocking recommendations from the second verifier: use task-specific headings, split oversized sections and add local examples, make checkout-specific links portable, and compile/run offline examples in CI.

Both iterations used the same generator session with separate assignments and fresh verifier sessions. Composite scores were obtained by importing the supplied `metrics.calculate_composite_score` function. Work was scoped to jsoup's `.opencode` directory; commons-lang was not targeted.
