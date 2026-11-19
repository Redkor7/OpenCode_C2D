# Quality Report

## Evaluation Summary

| Metric | Score | Status |
|--------|-------|--------|
| MD_to_Code_Score | 1.0 | Excellent grounding in reviewed sources |
| Code_to_MD_Score | 1.0 | All extracted package groups covered |
| F_Quality_Score | 1.0 | High quality under the grounding/coverage rubric |
| final_dus_score | 0.8029251700680271 | Good developer usefulness; pipeline threshold met |

## Evaluated Document
- **Path:** `D:/VSOpenCode/C2D_skills/java-doc-test/spring-petclinic-microservices/.opencode/tmp/generated_document_iteration_2.md`
- **Repository:** `D:/VSOpenCode/C2D_skills/java-doc-test/spring-petclinic-microservices`
- **Invocation:** Fresh `md-verifier` evaluation after iteration 2 was fully written and checked nonempty.
- **Source state:** Existing deleted README, CONTRIBUTING and documentation images were not restored or used as evidence.
- **Scope:** Documentation validation only; no Maven build, service startup, AI request or destructive launch script was executed.

## Hallucinated Content Blocks

None detected in the 370 evaluated claims. The sequential claim ledger is saved in `fidelity_verdicts_iteration_2.json`, including code fences as single claims and table data rows as contract claims. Navigation and table header rows are excluded; the tokenizer's merged sentence after `256M.` was split manually before metric calculation.

The current document was independently read against the cited implementations. Particular checks included optional owner reads, wildcard owner paths, missing pet-type behavior, the visit-only aggregation fallback, POST retry configuration, tool write capabilities, the startup-only vector loader, and advisor order versus memory length. Illustrative owner, pet and visit payloads were checked as examples, not assertions about existing stored data.

## Undocumented Code Components

None among the extractor's 31 public architectural blocks in 17 package-directory groups. The cached `code_blocks.json` from the first verified iteration was reused as allowed by the skill because the source tree was unchanged; coverage verdicts were freshly assigned against iteration 2. The coverage metric is not proof of exhaustive method-level API coverage.

The provided extractor omits Java records and package-private controllers, and its multi-module package labels include the filesystem prefix `module.src.main.java`. Evaluation maps that prefix to the actual Java namespace and service chapter context. Controllers, DTO records, cache configuration, AI tools and browser helpers were additionally inspected outside the package metric.

## Detailed Block Analysis

| Block ID | Type | Found in Codebase | Notes |
|----------|------|-------------------|-------|
| B001 | Class | Yes | SpringBootAdminApplication; monitoring namespace, framework UI and dependencies in chapter 11 |
| B002 | Class | Yes | ApiGatewayApplication; load-balanced clients, SPA routing and timeout in chapter 8 |
| B003 | Class | Yes | CustomersServiceClient; owner lookup role and reactive signature in chapter 8 |
| B004 | Class | Yes | VisitsServiceClient; batch IDs and reactive result in chapter 8 |
| B005 | Class | Yes | ApiGatewayController; sequencing, merge and visits-only fallback in chapter 8 |
| B006 | Class | Yes | FallbackController; supported HTTP methods and 503 status in chapter 8 |
| B007 | Class | Yes | ConfigServerApplication; external settings boundary and two backend choices in chapter 3 |
| B008 | Class | Yes | CustomersServiceApplication; owner/pet service boundary in chapter 5 |
| B009 | Class | Yes | Customers MetricConfig; application tag and timing support in chapter 5 |
| B010 | Class | Yes | Owner; eager pet loading, sorted view and validation in chapter 5 |
| B011 | Interface | Yes | OwnerRepository; inherited JPA persistence in chapter 5 |
| B012 | Class | Yes | Pet; owner/type relations and JSON back-reference exclusion in chapter 5 |
| B013 | Interface | Yes | PetRepository; ordered types and optional type lookup in chapter 5 |
| B014 | Class | Yes | PetType; local persistence relation in chapter 5 |
| B015 | Class | Yes | ResourceNotFoundException; web package's 404 translation in chapter 5 |
| B016 | Interface | Yes | Mapper; request-to-entity boundary in chapter 5 |
| B017 | Class | Yes | OwnerEntityMapper; mutating map contract in chapter 5 |
| B018 | Class | Yes | DiscoveryServerApplication; Eureka lookup and registration context in chapter 4 |
| B019 | Class | Yes | AIBeanConfiguration; vector-store and WebClient construction in chapter 10 |
| B020 | Class | Yes | AIDataProvider; customer calls, first-instance selection and top-K search in chapter 10 |
| B021 | Class | Yes | GenAIServiceApplication; chat service namespace and startup in chapter 10 |
| B022 | Class | Yes | PetclinicChatClient; HTTP input, advisors, tool writes and exception behavior in chapter 10 |
| B023 | Class | Yes | VectorStoreController; startup event, snapshot/rebuild path and helper in chapter 10 |
| B024 | Class | Yes | VetsServiceApplication; read-only directory context in chapter 7 |
| B025 | Class | Yes | Specialty; veterinarian relation and sorted output in chapter 7 |
| B026 | Class | Yes | Vet; directory JPA model in chapter 7 |
| B027 | Interface | Yes | VetRepository; read persistence role in chapter 7 |
| B028 | Class | Yes | VisitsServiceApplication; visit-history boundary in chapter 6 |
| B029 | Class | Yes | Visits MetricConfig; common tags and timing support in chapter 6 |
| B030 | Class | Yes | Visit; date default, description limit and pet ID in chapter 6 |
| B031 | Interface | Yes | VisitRepository; single and batch query methods in chapter 6 |

## Improvement Recommendations

### Priority 1 - Critical
- No documentation mismatch blocks final selection under the configured thresholds.
- Keep the existing distinction between checked-in settings and externally supplied Config Server values. Do not add unverified remote database credentials or claim successful runtime validation.

### Priority 2 - Important
- Before production use, independently build the applications and test the shared Dockerfile against the resulting JARs; documentation validation does not verify container compatibility.
- Retain warnings about wildcard ownership, POST retries, tool writes, chat memory and destructive helper scripts.
- The six mandatory one-word module headings continue to depress title scoring. Changing them requires changing the skill's template requirement, not silently exempting them from evaluation.

### Priority 3 - Optional
- Simplify dense reference paragraphs containing qualified names and method signatures where this can preserve accuracy.
- Add an operational smoke-test transcript only after executing it in a suitable environment with explicit credentials and service configuration.

## Metrics Calculation Details

### MD-to-Code Breakdown
- Total content claims: 370.
- Found (`yes`): 370; not found (`no`): 0.
- Absolute document path: `D:/VSOpenCode/C2D_skills/java-doc-test/spring-petclinic-microservices/.opencode/tmp/generated_document_iteration_2.md`.
- Tool invoked: `verifier_utils.calculate_coverage_adjusted_fidelity`.
- Returned MD_to_Code_Score: 1.0.
- Fresh verdicts are saved in `fidelity_verdicts_iteration_2.json`; no first-iteration verdicts or scores were copied.

### Code-to-MD Breakdown
- Extraction source: deterministic Tree-sitter `verifier_utils.codebase_to_blocks` output in `code_blocks.json`.
- Total package-directory groups: 17; public blocks: 31.
- Documented package groups: 17; undocumented package groups: 0.
- Tool invoked: `verifier_utils.calculate_correct_verdicts_ratio`.
- Returned Code_to_MD_Score: 1.0.
- Fresh package decisions are saved in `coverage_verdicts_iteration_2.json`.

### Harmonic Quality Calculation
- Tool invoked: `verifier_utils.calculate_f_quality_score`.
- Inputs: `md_to_code=1.0`, `code_to_md=1.0`, default beta 0.75.
- Returned F_Quality_Score: 1.0.

### DUS Score Breakdown
- Source: fresh internal `evaluate-dus` invocation for iteration 2.
- Unified `md_quality_metrics.get_total_info` call count for this iteration: exactly one.
- Extracted items: 80 headings, 98 paragraphs, 2 Java snippets, 4 unique URL strings, 84 unique referenced files.
- Raw URL score: 0.75; raw filepath score: 1.0; network available: true.
- Three upstream URLs are reachable. The single local gateway base is not running during evaluation; its failed reachability is not a malformed API contract.
- Mean title score: 0.325; mean paragraph score: 0.939625850340136; mean Java snippet score: 1.0.
- Both Java snippets have zero syntax errors. The first has one indentation-style finding, within the per-snippet rubric allowance.
- Extracted JSON field `final_dus_score`: 0.8029251700680271; no penalty branch applied.
- Full per-item results: `dus_result_iteration_2.json`; raw tool output: `dus_tool_metrics_iteration_2.json`.

### Source and Navigation Checks
- Independently checked 106 source-link occurrences against actual file line counts: zero invalid ranges.
- Checked table-of-contents anchors against generated heading slugs: zero missing anchors.
- Filepath validation uses the repository-root normalized source paths; iteration copies intentionally retain the final document's link base.
- Grounding, coverage and DUS thresholds are all met. Stop the generation loop and let the orchestrator select using the composite utility.
