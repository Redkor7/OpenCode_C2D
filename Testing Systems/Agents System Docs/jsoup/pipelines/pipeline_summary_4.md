# Documentation Pipeline Summary

## Configuration
- **Repository:** D:\VSOpenCode\C2D_skills\java-doc-test\jsoup
- **Max Iterations:** 5
- **Standard Thresholds:** MD_to_Code >= 0.65 AND F_Quality >= 0.65
- **DUS Threshold:** final_dus_score >= 0.7
- **Composite Formula:** (5/3) * (MD_to_Code + Code_to_MD + DUS)
- Early exit additionally requires Code_to_MD >= 0.65.

## Execution Results

### Iteration Comparison

| Iteration | F_Quality | MD_to_Code | Code_to_MD | DUS Score | Composite | Status |
|-----------|-----------|------------|------------|-----------|-----------|--------|
| 1 | 0.9998975941014203 | 0.99984 | 1.0 | 0.6797592271276482 | 4.465998711879413 | Not Best |
| 2 | 0.9903349390826073 | 0.98498 | 1.0 | 0.8129580979447544 | 4.663230163241257 | Best |
| 3 | — | — | — | — | — | Skipped |
| 4 | — | — | — | — | — | Skipped |
| 5 | — | — | — | — | — | Skipped |

### Final Selection
- **Selected Iteration:** 2
- **Final Composite Score:** 4.663230163241257
- **Thresholds Met:** Yes
- **Reason:** All thresholds achieved

### Generated Files

| File | Path |
|------|------|
| Final Document | `.opencode/generated_document.md` |
| Iteration 1 Document | `.opencode/tmp/generated_document_iteration_1.md` |
| Iteration 1 Report | `.opencode/tmp/quality_report_iteration_1.md` |
| Iteration 2 Document | `.opencode/tmp/generated_document_iteration_2.md` |
| Iteration 2 Report | `.opencode/tmp/quality_report_iteration_2.md` |
| Iteration 1 DUS Result | `.opencode/tmp/dus_result_iteration_1.json` |
| Iteration 2 DUS Result | `.opencode/tmp/dus_result_iteration_2.json` |
| Pipeline Summary | `.opencode/pipeline_summary.md` |
| Doc Structure | `.opencode/tmp/documentation_structure.json` |
| Package Set | `.opencode/tmp/code_blocks.json` |

Iterations 3–5 were not executed and have no corresponding artifacts.

## Quality Progression

Iteration 1 had excellent source grounding and package-level completeness but missed the usefulness threshold. The same generator session produced a fresh, substantially shorter second document addressing navigation, source-link targeting, headings, and oversized reference material. Each saved iteration received a fresh verifier session and delegated DUS evaluation.

MD-to-Code changed from 0.99984 to 0.98498 and F_Quality from 0.9998975941014203 to 0.9903349390826073; both remained above threshold. Package-level Code-to-MD remained 1.0. DUS improved from 0.6797592271276482 to 0.8129580979447544, raising the composite and satisfying early-exit requirements. Composite values came from the supplied metrics.py calculate_composite_score function.

## Validation and Limitations

- Both generated documents and both full quality reports were verified present and non-empty before subsequent pipeline stages.
- Iteration 2 was selected by composite score and copied unchanged to the final document path.
- Standard scores describe source grounding and package coverage, not exhaustive method-level coverage or runtime certification.
- No Maven build, Java example compilation, test execution, network examples, benchmarks, or diagram rendering were performed. Validation was static.
- Absolute local source links accommodate the final and snapshot locations but depend on this checkout path and Markdown viewer support; moving the checkout may break them.
- Some generation-provenance statements and viewer-behavior claims lack independent source evidence, as detailed in the second report.
- Generation-time statements that no verifier had run describe generation only; both saved iterations were subsequently verified by this pipeline.
- No applicable AGENTS.md was found in the repository or searched ancestor hierarchy.
- Remaining recommendations: compile examples and execute Maven checks, record iteration-specific execution provenance, and improve link portability and long-section readability.
