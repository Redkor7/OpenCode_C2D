# Quality Report

## Evaluation Summary

| Metric | Score | Status |
|--------|-------|--------|
| MD_to_Code_Score | 1.0 | Excellent documentation grounding |
| Code_to_MD_Score | 1.0 | All extracted package groups covered |
| F_Quality_Score | 1.0 | High quality under the grounding/coverage rubric |
| final_dus_score | 0.6710544217687076 | Below pipeline threshold 0.7 |

## Evaluated Document
- **Path:** `D:/VSOpenCode/C2D_skills/java-doc-test/spring-petclinic-microservices/.opencode/tmp/generated_document_iteration_1.md`
- **Repository:** `D:/VSOpenCode/C2D_skills/java-doc-test/spring-petclinic-microservices`
- **Method:** Fresh `md-verifier` invocation after the nonempty document was saved; source-body inspection, Tree-sitter extraction, utility calculations and internal `evaluate-dus` invocation.

## Hallucinated Content Blocks

None detected in the reviewed claims. Request examples were evaluated as illustrative payloads, not assertions about existing database rows. Framework behavior is explicitly attributed to starter integrations; commands were not claimed to have been executed successfully.

The full sequential claim ledger is `fidelity_verdicts_iteration_1.json`. It contains 364 sentence, table-row and code-block verdicts. Table headers and navigation are not factual claims; a sentence boundary after a URL required correction after initial automated extraction.

## Undocumented Code Components

None among the 31 extracted public architectural blocks across 17 package-directory groups. This is not exhaustive public-API coverage: the supplied extraction utility omits records and package-private controllers. The verifier separately inspected the documented owner/pet/visit/vet controllers, gateway DTO records, AI tool class and UI helpers.

The extractor uses a synthetic multi-module package name containing `module.src.main.java`; evaluation resolves this to the declared Java namespace and service chapter context. The guide explains subpackages under their fully qualified parent namespace rather than repeating the synthetic filesystem prefix.

## Detailed Block Analysis

| Block ID | Type | Found in Codebase | Notes |
|----------|------|-------------------|-------|
| B001 | Class | Yes | SpringBootAdminApplication; package purpose, framework UI and setup in chapter 11 |
| B002 | Class | Yes | ApiGatewayApplication; client beans, SPA routing and time limiter in chapter 8 |
| B003 | Class | Yes | CustomersServiceClient; application-layer owner lookup in chapter 8 |
| B004 | Class | Yes | VisitsServiceClient; comma-separated batch query and reactive result in chapter 8 |
| B005 | Class | Yes | ApiGatewayController; owner/visit aggregation and visit-only fallback in chapter 8 |
| B006 | Class | Yes | FallbackController; GET/POST 503 contract in chapter 8 |
| B007 | Class | Yes | ConfigServerApplication; Git/native backend and entry point in chapter 3 |
| B008 | Class | Yes | CustomersServiceApplication; customers service boundary in chapter 5 |
| B009 | Class | Yes | Customers MetricConfig; common application tag and timing aspect in chapter 5 |
| B010 | Class | Yes | Owner; eager pet relation and validation in chapter 5 |
| B011 | Interface | Yes | OwnerRepository; JPA persistence role in chapter 5 |
| B012 | Class | Yes | Pet; owner/type relations and JSON owner exclusion in chapter 5 |
| B013 | Interface | Yes | PetRepository; type queries and optional lookup in chapter 5 |
| B014 | Class | Yes | PetType; type entity and schema relationship in chapter 5 |
| B015 | Class | Yes | ResourceNotFoundException; 404 role in web package in chapter 5 |
| B016 | Interface | Yes | Mapper; request mapping boundary in chapter 5 |
| B017 | Class | Yes | OwnerEntityMapper; owner field copying in chapter 5 |
| B018 | Class | Yes | DiscoveryServerApplication; Eureka registry role in chapter 4 |
| B019 | Class | Yes | AIBeanConfiguration; vector store and client configuration in chapter 10 |
| B020 | Class | Yes | AIDataProvider; live owner writes, first-instance selection and top-K search in chapter 10 |
| B021 | Class | Yes | GenAIServiceApplication; application entry point and namespace in chapter 10 |
| B022 | Class | Yes | PetclinicChatClient; endpoint, tools, memory and exception response in chapter 10 |
| B023 | Class | Yes | VectorStoreController; startup loading, fallback embeddings and helper in chapter 10 |
| B024 | Class | Yes | VetsServiceApplication; veterinarian directory boundary in chapter 7 |
| B025 | Class | Yes | Specialty; many-to-many relation and sorted output in chapter 7 |
| B026 | Class | Yes | Vet; JPA directory model in chapter 7 |
| B027 | Interface | Yes | VetRepository; repository role in chapter 7 |
| B028 | Class | Yes | VisitsServiceApplication; visit service boundary in chapter 6 |
| B029 | Class | Yes | Visits MetricConfig; common tags and timing in chapter 6 |
| B030 | Class | Yes | Visit; date, description limit and integer pet reference in chapter 6 |
| B031 | Interface | Yes | VisitRepository; single/batch pet queries in chapter 6 |

## Improvement Recommendations

### Priority 1 - Critical
- Retain all service and API explanations while distinguishing navigational documentation URLs from local API command targets. Nine of ten unique HTTP(S) strings are local/container service examples that were unreachable during evaluation; this is not evidence of an invalid REST route.
- Preserve the mandated six module headings. Their single-word lengths conflict with DUS title preferences and must be reported rather than silently exempted.

### Priority 2 - Important
- Use a single clearly defined gateway base URL for runnable examples and relative API paths elsewhere; include relevant upstream references already evidenced by configuration or license files.
- Keep paragraphs with strong local purpose and simplify dense dependency descriptions. Several technical paragraphs have reading-ease scores below 35.
- Source links resolve from the final document location, not the deeper iteration directory; keep that caveat visible.

### Priority 3 - Optional
- Provide an explicit command for the `css` Maven profile.
- After generation, perform an independent application build and smoke test if operational validation is desired. This evaluation did not execute Maven, launch services or call an AI provider.

## Metrics Calculation Details

### MD-to-Code Breakdown
- Total content blocks extracted and evaluated: 364.
- Blocks found in codebase (`yes`): 364.
- Blocks not found (`no`): 0.
- Absolute MD path: `D:/VSOpenCode/C2D_skills/java-doc-test/spring-petclinic-microservices/.opencode/tmp/generated_document_iteration_1.md`.
- Tool invoked: `verifier_utils.calculate_coverage_adjusted_fidelity`.
- Returned MD_to_Code_Score: 1.0.
- Verdicts were assigned by source review, not inferred from the metric utility or a name-matching heuristic.

### Code-to-MD Breakdown
- Tool invoked: `verifier_utils.codebase_to_blocks`, freshly executed for this evaluation.
- Exact extraction saved to `code_blocks.json`: 17 package-directory groups and 31 public class/interface blocks.
- Documented packages: 17; undocumented packages: 0.
- Tool invoked: `verifier_utils.calculate_correct_verdicts_ratio`.
- Returned Code_to_MD_Score: 1.0.
- Per-package decisions saved to `coverage_verdicts_iteration_1.json`.

### Harmonic Quality Calculation
- Tool invoked: `verifier_utils.calculate_f_quality_score`.
- Inputs: `md_to_code=1.0`, `code_to_md=1.0`, default beta 0.75.
- Returned F_Quality_Score: 1.0.

### DUS Score Breakdown
- Source: fresh internal `evaluate-dus` skill invocation.
- Unified tool: `md_quality_metrics.get_total_info`, called once for this document.
- Extracted: 80 titles, 98 paragraphs, 2 Java snippets, 10 unique URL strings and 82 unique source file paths.
- Raw URL score: 0.1; raw filepath score: 1.0; network available: true.
- Title mean: 0.325; paragraph mean: 0.9302721088435375; Java snippet mean: 1.0.
- Per-snippet syntax errors: zero; one indentation-style finding in the first snippet.
- No URL/filepath penalty branch applied because both raw scores are positive.
- Extracted JSON field `final_dus_score`: 0.6710544217687076.
- Complete per-item scores: `dus_result_iteration_1.json`; original tool response: `dus_tool_metrics_iteration_1.json`.
- This DUS value fails the orchestrator threshold even though grounding and extracted package coverage pass.
