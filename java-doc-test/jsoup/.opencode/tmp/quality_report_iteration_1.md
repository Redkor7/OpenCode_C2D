# Quality Report

## Evaluation Summary

| Metric | Score | Status |
|--------|-------|--------|
| MD_to_Code_Score | 0.98777 | Excellent grounding; four rejected compound claims |
| Code_to_MD_Score | 1.0 | All eight extracted production packages covered |
| F_Quality_Score | 0.9921381860053443 | High combined grounding and package coverage |
| final_dus_score | 0.7445832037555349 | Passes pipeline threshold; editorial refinement remains useful |

The metrics meet the orchestrator's early-exit thresholds. Coverage is measured at package level, not exhaustive method documentation; the guide's tables summarize representative API families and must not be mistaken for a full generated Javadoc reference.

## Evaluated Document

- **Path:** `D:\VSOpenCode\C2D_skills\java-doc-test\jsoup\.opencode\tmp\generated_document_iteration_1.md`
- **Repository:** `D:\VSOpenCode\C2D_skills\java-doc-test\jsoup`
- **Language:** English, as required by the generator skill.
- **Scope:** Current local source files, POM, workflows, test layout and security policy; pre-existing deleted documentation was not restored.
- **Method:** Fresh sequential verification after the nonempty document was saved; deterministic Tree-sitter extraction through `verifier_utils.codebase_to_blocks` and semantic review of all extracted claims.
- **Limitations:** Maven builds, Java compilation, snippet execution and PlantUML rendering were not performed. Syntax inspection of snippets is not a compilation or behavioral test.

## Hallucinated Content Blocks

### Block C058 — Overlong exception reference

- **Location:** Chapter 3, API, document line 154.
- **Content Preview:** “The package also defines Progress for response progress callbacks, HttpStatusException for rejected…”
- **Issue:** The types and descriptions are grounded, but the linked `HttpStatusException.java#L1-L35` range exceeds the local file's 25 lines. The compound claim is rejected conservatively for inaccurate coordinates.
- **Expected Evidence:** `src/main/java/org/jsoup/HttpStatusException.java:1-25`.

### Block C273 — Overlong example references

- **Location:** Chapter 10, Overview, document line 681.
- **Content Preview:** “The package includes HtmlToPlainText, ListLinks, and Wikipedia.”
- **Issue:** All classes exist, but references end at line 65 for the 60-line ListLinks file and line 60 for the 30-line Wikipedia file.
- **Expected Evidence:** `src/main/java/org/jsoup/examples/ListLinks.java:1-60` and `src/main/java/org/jsoup/examples/Wikipedia.java:1-30`.

### Block C278 — Helper visibility omitted

- **Location:** Chapter 10, API table beginning at document line 703.
- **Content Preview:** “HtmlToPlainText.getPlainText(Element) … Produces formatted text using a traversal visitor.”
- **Issue:** The method exists but is package-private. Its inclusion under API entry points needs an explicit visibility qualification to avoid implying that applications can call it as a public method.
- **Expected Evidence:** `src/main/java/org/jsoup/examples/HtmlToPlainText.java:57-67`, with package-private visibility stated.

### Block C282 — Argument-check statement too broad

- **Location:** Chapter 10, API, document line 710.
- **Content Preview:** “The code supplies its own argument checks and output behavior…”
- **Issue:** The statement generalizes across examples, but Wikipedia ignores arguments and uses a fixed URL rather than performing argument validation.
- **Expected Evidence:** Restrict the argument-check statement to programs that validate input; `src/main/java/org/jsoup/examples/Wikipedia.java:16-25` demonstrates the exception.

No fabricated service, database, REST endpoint, or deployment subsystem was found. Reference-coordinate defects and visibility/generalization issues remain genuine defects even though package-level coverage is complete.

## Undocumented Code Components

No extracted production package is undocumented under the specified package-level rule. All 70 public top-level entities are acknowledged within chapters explaining their parent package's purpose.

The document is not an exhaustive per-method reference: individual overload details, default values, nested evaluator variants, authentication callback details, and lower-level utility parameters remain better served by source Javadoc. The supplied extractor visits top-level declarations only, so its emitted JSON does not include nested override/main method records despite the broader advertised significance filter; Java 11 overlay files were inspected separately by the generator and are outside this utility's baseline extraction scope.

## Detailed Block Analysis

“Yes” below means the entity's parent package satisfies the verifier's package-level coverage rule, not that every method on that entity is individually documented. Actual file paths are retained in `code_blocks.json`.

| Block ID | Type | Found in Codebase | Notes |
|----------|------|-------------------|-------|
| B001 | interface Connection | Yes | Chapter 3; session/request/response contracts |
| B002 | class HttpStatusException | Yes | Chapter 3; exception described, coordinate defect C058 |
| B003 | class Jsoup | Yes | Chapters 1–3; facade and overload families |
| B004 | interface Progress | Yes | Chapter 3; progress callbacks |
| B005 | class SerializationException | Yes | Chapter 3; serialization failure |
| B006 | class UnsupportedMimeTypeException | Yes | Chapter 3; MIME rejection |
| B007 | class HtmlToPlainText | Yes | Chapter 10; formatter and entry point |
| B008 | class ListLinks | Yes | Chapter 10; link/media/import listing |
| B009 | class Wikipedia | Yes | Chapter 10; page extraction |
| B010 | class DataUtil | Yes | Chapter 8; input and charset loading |
| B011 | class HttpConnection | Yes | Chapter 8; HTTP implementation |
| B012 | class Regex | Yes | Chapter 8; optional regex engine |
| B013 | interface RequestAuthenticator | Yes | Chapter 8; authentication contract |
| B014 | class Validate | Yes | Chapter 8; validation helpers |
| B015 | class ValidationException | Yes | Chapter 8; validation failures |
| B016 | class W3CDom | Yes | Chapter 8; conversion and XPath |
| B017 | class ControllableInputStream | Yes | Chapter 9; controlled input |
| B018 | class CssMatching | Yes | Chapter 9; Web matching |
| B019 | class LegacyMatching | Yes | Chapter 9; legacy matching |
| B020 | class LineMap | Yes | Chapter 9; source coordinates |
| B021 | class NamespaceBindings | Yes | Chapter 9; namespace support |
| B022 | class Normalizer | Yes | Chapter 9; normalization |
| B023 | enum QueryMode | Yes | Chapters 6 and 9; migration modes |
| B024 | class QuietAppendable | Yes | Chapter 9; serialization helper |
| B025 | class SharedConstants | Yes | Chapter 9; shared property keys |
| B026 | class SimpleStreamReader | Yes | Chapter 9; input utilities |
| B027 | class SoftPool | Yes | Chapter 9; pooling |
| B028 | class StringUtil | Yes | Chapter 9; string/URL/whitespace helpers |
| B029 | class Attribute | Yes | Chapter 4; attribute entries |
| B030 | class Attributes | Yes | Chapter 4; attribute collection |
| B031 | class CDataNode | Yes | Chapter 4; CDATA representation |
| B032 | class Comment | Yes | Chapter 4; comment nodes |
| B033 | class DataNode | Yes | Chapter 4; raw data nodes |
| B034 | class Document | Yes | Chapter 4; document context/settings |
| B035 | class DocumentType | Yes | Chapter 4; doctype representation |
| B036 | class Element | Yes | Chapter 4; content/query/mutation |
| B037 | class Entities | Yes | Chapter 4; escaping and entities |
| B038 | class FormElement | Yes | Chapter 4; controls and submission |
| B039 | class LeafNode | Yes | Chapter 4; childless-node architecture |
| B040 | class Node | Yes | Chapter 4; navigation and mutation |
| B041 | class NodeInternals | Yes | Chapter 4; source-range bookkeeping |
| B042 | class NodeIterator | Yes | Chapter 4; typed traversal |
| B043 | class ProcessingInstruction | Yes | Chapter 4; target/data model |
| B044 | class Range | Yes | Chapters 4 and 9; source positions |
| B045 | class TextNode | Yes | Chapter 4; text representation |
| B046 | class XmlDeclaration | Yes | Chapter 4; declaration nodes |
| B047 | class CharacterReader | Yes | Chapter 5; reader utility |
| B048 | class HtmlTreeBuilder | Yes | Chapter 5; HTML construction |
| B049 | class ParseError | Yes | Chapter 5; error details |
| B050 | class ParseErrorList | Yes | Chapter 5; bounded error list |
| B051 | class Parser | Yes | Chapter 5; configuration and parsing |
| B052 | class ParseSettings | Yes | Chapter 5; case rules |
| B053 | class StreamParser | Yes | Chapter 5; progressive parsing |
| B054 | class Tag | Yes | Chapter 5; tag identity/options |
| B055 | class TagSet | Yes | Chapter 5; tag configuration |
| B056 | class TokenQueue | Yes | Chapter 5; token utilities |
| B057 | class XmlTreeBuilder | Yes | Chapter 5; XML construction |
| B058 | class Cleaner | Yes | Chapter 7; body cleaning |
| B059 | class Safelist | Yes | Chapter 7; filtering policy |
| B060 | class Collector | Yes | Chapter 6; result collection |
| B061 | class CombiningEvaluator | Yes | Chapter 6; AND/OR combinations |
| B062 | class Elements | Yes | Chapter 6; element collections |
| B063 | class Evaluator | Yes | Chapter 6; compiled matching |
| B064 | class EvaluatorInternals | Yes | Chapter 6; implementation bridge |
| B065 | interface NodeFilter | Yes | Chapter 6; controlled traversal |
| B066 | class Nodes | Yes | Chapter 6; DOM-aware collections |
| B067 | class NodeTraversor | Yes | Chapter 6; tree walks |
| B068 | interface NodeVisitor | Yes | Chapter 6; visitor callbacks |
| B069 | class QueryParser | Yes | Chapter 6; selector parsing |
| B070 | class Selector | Yes | Chapter 6; selector API |

## Improvement Recommendations

### Priority 1 - Critical

- No missing architectural package or invented subsystem requires blocking generation.
- Correct the three out-of-bounds source ranges in a future generator invocation; do not edit this evaluated iteration in place.
- Qualify the package-private example helper and narrow the argument-validation statement.

### Priority 2 - Important

- Pin external source links to the checkout's commit instead of moving `HEAD`, and consider local source links for offline reading.
- Expand representative API-family tables into a full public-method reference if exhaustive API documentation is required.
- Recheck live URLs when network access is available; the current utility reports an unavailable network and a raw URL metric of 0.8, which must not be represented as proof of successful HTTP requests.
- Review the filepath metric manually: it includes valid directory paths that the file validator may reject; its raw value is retained unchanged.

### Priority 3 - Optional

- Reduce dense, reference-heavy prose and long sentences in the parser/helper and development sections.
- Preserve the generator's mandated one-word module headings even though DUS penalizes their token length; do not rename them merely to raise the score.
- Compile and execute examples and render PlantUML as a separate validation task if requested.

## Metrics Calculation Details

### MD-to-Code Breakdown

- Total factual content blocks extracted: **327**.
- Blocks found in codebase (`yes`): **323**.
- Blocks rejected (`no`): **4**, IDs C058, C273, C278, C282.
- Extraction includes one claim per prose sentence, each table row as a claim, and every fenced block as a single claim; headings and navigation-only ToC entries are excluded.
- Full sequential claims: `claims.json`; individual verdicts: `fidelity_verdicts.json`; manual decisions: `review_decisions.json`.
- Absolute path: `D:\VSOpenCode\C2D_skills\java-doc-test\jsoup\.opencode\tmp\generated_document_iteration_1.md`.
- Tool invoked: `verifier_utils.calculate_coverage_adjusted_fidelity` from the supplied skill utility through Python.
- Returned MD_to_Code_Score: **0.98777**.

### Code-to-MD Breakdown

- Tool invoked: `verifier_utils.codebase_to_blocks(repository_path)`.
- Exact extracted payload: `code_blocks.json`.
- Packages extracted: **8**; public top-level entities emitted: **70**.
- Packages documented: **8**; packages undocumented: **0**.
- Tool invoked: `verifier_utils.calculate_correct_verdicts_ratio` on the eight explicitly reviewed package verdicts.
- Returned Code_to_MD_Score: **1.0**.

### Harmonic Quality Calculation

- Tool invoked: `verifier_utils.calculate_f_quality_score`.
- Inputs: `md_to_code=0.98777`, `code_to_md=1.0`.
- Returned F_Quality_Score: **0.9921381860053443**.
- Raw standard metric results: `standard_metrics.json`.

### DUS Score Breakdown

- Source: fresh `evaluate-dus` skill invocation for this saved iteration.
- Unified utility: `md_quality_metrics.get_total_info`, invoked exactly once.
- Extraction: **61** titles, **82** prose paragraphs/text blocks, **8** Java snippets, **115** distinct URL strings, **54** distinct local source/config paths.
- Raw utility metrics: `dus_tool_metrics.json`; input lists: `document_extraction.json`.
- Tool reports no snippet syntax or style errors; this does not establish Java type checking or successful execution.
- Raw URL score: **0.8**; raw filepath score: **0.8703703703703703**.
- Network status: **unavailable**. The raw URL value is passed through unchanged despite this limitation.
- Average title score: **0.21311475409836064**; 48 fixed one-word module labels receive zero under the title-length rubric.
- Average paragraph score: **0.8394308943089431**; each paragraph has six recorded criterion values.
- Average code score: **1.0**.
- Penalty score: **0.0**, following the skill's condition on positive raw anchor scores.
- Full per-item evaluation JSON: `dus_result_iteration_1.json`.
- Extracted JSON field `final_dus_score`: **0.7445832037555349**.

## Verification Artifacts

`source_inventory.json` captures Tree-sitter declaration coordinates for baseline and overlay sources. `reference_issues.json` records the three overlong linked ranges; these defects were identified locally rather than inferred from unreachable remote pages.

The guide was not changed during verification. The orchestrator should select this iteration because all four required thresholds have been met, while retaining this report's limitations and improvement recommendations.
