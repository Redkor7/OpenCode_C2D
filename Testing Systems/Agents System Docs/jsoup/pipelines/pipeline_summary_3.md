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
| 1 | 0.9998975941014203 | 0.99984 | 1.0 | 0.5694833555465535 | 4.282205592577589 | Not Best |
| 2 | 1.0 | 1.0 | 1.0 | 0.6903197175405743 | 4.483866195900958 | Not Best |
| 3 | 1.0 | 1.0 | 1.0 | 0.7035037878787879 | 4.505839646464647 | Best |
| 4 | — | — | — | — | — | Skipped |
| 5 | — | — | — | — | — | Skipped |

### Final Selection
- **Selected Iteration:** 3
- **Final Composite Score:** 4.505839646464647
- **Thresholds Met:** Yes
- **Reason:** All thresholds achieved

### Generated Files

Paths are relative to the repository. Iterations 4 and 5 were not executed.

| File | Path |
|------|------|
| Final Document | `.opencode/generated_document.md` |
| Iteration 1 Document | `.opencode/tmp/generated_document_iteration_1.md` |
| Iteration 1 Report | `.opencode/tmp/quality_report_iteration_1.md` |
| Iteration 1 DUS Result | `.opencode/tmp/dus_result_iteration_1.json` |
| Iteration 2 Document | `.opencode/tmp/generated_document_iteration_2.md` |
| Iteration 2 Report | `.opencode/tmp/quality_report_iteration_2.md` |
| Iteration 2 DUS Result | `.opencode/tmp/dus_result_iteration_2.json` |
| Iteration 3 Document | `.opencode/tmp/generated_document_iteration_3.md` |
| Iteration 3 Report | `.opencode/tmp/quality_report_iteration_3.md` |
| Iteration 3 DUS Result | `.opencode/tmp/dus_result_iteration_3.json` |
| Pipeline Summary | `.opencode/pipeline_summary.md` |
| Doc Structure | `.opencode/tmp/documentation_structure.json` |
| Package Set | `.opencode/tmp/code_blocks.json` |

## Quality Progression

Iteration 1 had strong grounding and complete package coverage, but broken location-dependent links and oversized declaration dumps limited usefulness. Iteration 2 reduced the document from 782,229 to 88,343 bytes, addressed reference presentation, and raised MD-to-Code from 0.99984 to 1.0, F_Quality from 0.9998975941014203 to 1.0, and DUS from 0.5694833555465535 to 0.6903197175405743.

Iteration 3 refined structure, rationale, and references, reducing the document to 33,673 bytes. MD-to-Code, Code-to-MD, and F_Quality remained 1.0; DUS increased to 0.7035037878787879, meeting the final exit threshold. All scores came from fresh verifier assignments; composite scores came from the supplied metrics.calculate_composite_score function.

Remaining recommendations are to shorten long headings, split oversized sections, and make the HTTP excerpt self-contained while preserving compatibility caveats, bundled evidence, and illustrative-URL labels. Passing these documentation metrics does not establish that every example builds or every artifact is validated; see the saved reports and document caveats.
