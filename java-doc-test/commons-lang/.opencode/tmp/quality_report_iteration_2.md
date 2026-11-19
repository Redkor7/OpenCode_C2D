# Quality Report

## Evaluation Summary

| Metric | Score | Status |
|--------|-------|--------|
| MD_to_Code_Score | 0.99766 | Excellent grounding; one minor dependency claim is unsupported |
| Code_to_MD_Score | 1.0 | All production packages have architectural coverage |
| F_Quality_Score | 0.9985011373581104 | High grounding and package-level coverage |
| final_dus_score | 0.7990133944787139 | Good developer usefulness; exceeds 0.70 pipeline threshold |

## Evaluated Document
- **Path:** `D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/generated_document_iteration_2.md`
- **Repository:** `D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang`

## Hallucinated Content Blocks

### Block 1
- **Location:** Chapter 21, Dependencies, sentence 2; claim C368.
- **Content Preview:** "The tokenizer's stream conversion uses the Lang stream utilities..."
- **Issue:** `IterableStringTokenizer.toStream()` calls JDK `StreamSupport.stream(spliterator(), false)` directly, rather than the Lang Streams utility. This does not invalidate the public tokenizer example or its returned stream contract, but it misstates the internal dependency.
- **Expected Evidence:** A call to Lang Streams would have been required; actual evidence is `src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java:111-113`.
- **Erratum for readers:** Interpret that sentence as "The tokenizer's stream conversion uses JDK StreamSupport."

The iteration-1 exception-wrapper error and out-of-bounds source ranges are no longer present. A separate local-link check found all 218 local link occurrences resolve, with all stated line endpoints within their files.

## Undocumented Code Components

No production package fails the package-level architectural rubric. All 18 extracted packages have a dedicated purpose, principal components, API entry points and usage guidance. This does not mean every overload, nested public type, annotation, deprecated method or inherited member has a dedicated prose description; generated Javadoc and the source remain necessary for complete member-level lookup.

## Improvement Recommendations

### Priority 1 - Critical
- None affecting the documented public workflows was detected.

### Priority 2 - Important
- Correct the Chapter 21 internal-dependency sentence in a future generator pass; the verifier does not edit the document it scores.
- Add more exact contracts for nested builders, mutable tuple methods and rarely used root utilities when expanding this guide into a full reference.

### Priority 3 - Optional
- Repeated one-word module labels are mandated by the generator template and receive low title-length scores. Keep chapter context visible when presenting this as a documentation website.
- Several sections remain dense because of long Java type names and references; split them into smaller pages if a website is generated.
- The unified filepath utility reports 0.9339622641509434 even though all normalized paths exist in the independent filesystem check. Preserve its raw value rather than replacing it with an inferred perfect score.
- Java snippets are illustrative fragments; syntax/style analysis is not compilation or a Maven test run.

## Metrics Calculation Details

### MD-to-Code Breakdown
- Total content blocks extracted: 428, sequentially covering all chapters, list entries, table rows and complete fenced blocks.
- Blocks found in codebase: 427.
- Blocks not found in codebase: 1, C368.
- Absolute path to MD: `D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/generated_document_iteration_2.md`.
- Tool Invoked: `verifier_utils.calculate_coverage_adjusted_fidelity`.
- MD_to_Code_Score: 0.99766.
- Evidence: `generated_document_iteration_2/claims.json` and `generated_document_iteration_2/fidelity_verdicts.json`.
- Occasional sentence fragments at Java wildcard/type punctuation inherit their original sentence's source evidence; the full document is the authority for claim wording.

### Code-to-MD Breakdown
- Extracted architecture: 18 production packages, 229 entities.
- Documented packages: 18; undocumented packages: 0.
- Tool Invoked: `verifier_utils.calculate_correct_verdicts_ratio`.
- Code_to_MD_Score: 1.0.
- Source: cached deterministic `verifier_utils.codebase_to_blocks` output in `code_blocks.json`, reused only for the unchanged codebase; coverage verdicts were freshly evaluated for this document.
- Coverage evidence: `generated_document_iteration_2/coverage_verdicts.json`.
- The supplied extractor mainly returns top-level public types; it does not enumerate ordinary public methods or all nested contracts.

### Harmonic Quality Calculation
- Tool Invoked: `verifier_utils.calculate_f_quality_score`.
- Inputs: `md_to_code=0.99766`, `code_to_md=1.0`.
- F_Quality_Score: 0.9985011373581104.
- Standard utility results: `generated_document_iteration_2/standard_scores.json`.

### DUS Score Breakdown
- Source: fresh `evaluate-dus` skill invocation on the fully saved iteration-2 document.
- Unified tool: `md_quality_metrics.get_total_info`, called once for this iteration.
- Raw output: `generated_document_iteration_2/dus_tool_metrics.json`.
- Parsed result: `generated_document_iteration_2/dus_result.json`.
- Items: 137 titles, 114 prose groups, 19 Java snippets, 3 distinct URLs and 106 normalized local paths.
- Mean title score: 0.20437956204379562.
- Mean paragraph score: 0.8567251461988304.
- Mean code score: 1.0.
- Raw URL score: 1.0; raw filepath score: 0.9339622641509434.
- Network availability: available; no missing-anchor penalty applied.
- Extracted JSON field `final_dus_score`: 0.7990133944787139.
- Zero Java syntax or style errors were reported by the snippet analyzer; semantic compilation and Maven execution were not performed.
- Extraction correction: fenced comments no longer count as Markdown headings, and diagram blocks do not leak into prose/code-frequency statistics. DUS progression therefore reflects both a better document and corrected extraction boundaries; it is not a perfectly controlled same-parser comparison with iteration 1.

## Detailed Block Analysis

Entities inherit their parent package's architectural coverage verdict. The table is not an assertion that every entity has its own exhaustive API subsection.

| Block ID | Type | Found in Codebase | Notes |
|----------|------|-------------------|-------|
| B001 | class | Yes | org.apache.commons.lang3; AnnotationUtils; src/main/java/org/apache/commons/lang3/AnnotationUtils.java |
| B002 | class | Yes | org.apache.commons.lang3; AppendableJoiner; src/main/java/org/apache/commons/lang3/AppendableJoiner.java |
| B003 | class | Yes | org.apache.commons.lang3; ArchUtils; src/main/java/org/apache/commons/lang3/ArchUtils.java |
| B004 | class | Yes | org.apache.commons.lang3; ArrayFill; src/main/java/org/apache/commons/lang3/ArrayFill.java |
| B005 | class | Yes | org.apache.commons.lang3; ArraySorter; src/main/java/org/apache/commons/lang3/ArraySorter.java |
| B006 | class | Yes | org.apache.commons.lang3; ArrayUtils; src/main/java/org/apache/commons/lang3/ArrayUtils.java |
| B007 | class | Yes | org.apache.commons.lang3; AutoCloseables; src/main/java/org/apache/commons/lang3/AutoCloseables.java |
| B008 | class | Yes | org.apache.commons.lang3; BitField; src/main/java/org/apache/commons/lang3/BitField.java |
| B009 | class | Yes | org.apache.commons.lang3; BooleanUtils; src/main/java/org/apache/commons/lang3/BooleanUtils.java |
| B010 | class | Yes | org.apache.commons.lang3; CharEncoding; src/main/java/org/apache/commons/lang3/CharEncoding.java |
| B011 | class | Yes | org.apache.commons.lang3; CharSequenceUtils; src/main/java/org/apache/commons/lang3/CharSequenceUtils.java |
| B012 | class | Yes | org.apache.commons.lang3; CharSet; src/main/java/org/apache/commons/lang3/CharSet.java |
| B013 | class | Yes | org.apache.commons.lang3; CharSetUtils; src/main/java/org/apache/commons/lang3/CharSetUtils.java |
| B014 | class | Yes | org.apache.commons.lang3; CharUtils; src/main/java/org/apache/commons/lang3/CharUtils.java |
| B015 | class | Yes | org.apache.commons.lang3; ClassLoaderUtils; src/main/java/org/apache/commons/lang3/ClassLoaderUtils.java |
| B016 | class | Yes | org.apache.commons.lang3; ClassPathUtils; src/main/java/org/apache/commons/lang3/ClassPathUtils.java |
| B017 | class | Yes | org.apache.commons.lang3; ClassUtils; src/main/java/org/apache/commons/lang3/ClassUtils.java |
| B018 | class | Yes | org.apache.commons.lang3; Conversion; src/main/java/org/apache/commons/lang3/Conversion.java |
| B019 | class | Yes | org.apache.commons.lang3; DoubleRange; src/main/java/org/apache/commons/lang3/DoubleRange.java |
| B020 | class | Yes | org.apache.commons.lang3; EnumUtils; src/main/java/org/apache/commons/lang3/EnumUtils.java |
| B021 | class | Yes | org.apache.commons.lang3; Functions; src/main/java/org/apache/commons/lang3/Functions.java |
| B022 | class | Yes | org.apache.commons.lang3; IntegerRange; src/main/java/org/apache/commons/lang3/IntegerRange.java |
| B023 | enum | Yes | org.apache.commons.lang3; JavaVersion; src/main/java/org/apache/commons/lang3/JavaVersion.java |
| B024 | class | Yes | org.apache.commons.lang3; LocaleUtils; src/main/java/org/apache/commons/lang3/LocaleUtils.java |
| B025 | class | Yes | org.apache.commons.lang3; LongRange; src/main/java/org/apache/commons/lang3/LongRange.java |
| B026 | class | Yes | org.apache.commons.lang3; NotImplementedException; src/main/java/org/apache/commons/lang3/NotImplementedException.java |
| B027 | class | Yes | org.apache.commons.lang3; NumberRange; src/main/java/org/apache/commons/lang3/NumberRange.java |
| B028 | class | Yes | org.apache.commons.lang3; ObjectUtils; src/main/java/org/apache/commons/lang3/ObjectUtils.java |
| B029 | class | Yes | org.apache.commons.lang3; RandomStringUtils; src/main/java/org/apache/commons/lang3/RandomStringUtils.java |
| B030 | class | Yes | org.apache.commons.lang3; RandomUtils; src/main/java/org/apache/commons/lang3/RandomUtils.java |
| B031 | class | Yes | org.apache.commons.lang3; Range; src/main/java/org/apache/commons/lang3/Range.java |
| B032 | class | Yes | org.apache.commons.lang3; RegExUtils; src/main/java/org/apache/commons/lang3/RegExUtils.java |
| B033 | class | Yes | org.apache.commons.lang3; RuntimeEnvironment; src/main/java/org/apache/commons/lang3/RuntimeEnvironment.java |
| B034 | class | Yes | org.apache.commons.lang3; SerializationException; src/main/java/org/apache/commons/lang3/SerializationException.java |
| B035 | class | Yes | org.apache.commons.lang3; SerializationUtils; src/main/java/org/apache/commons/lang3/SerializationUtils.java |
| B036 | class | Yes | org.apache.commons.lang3; Streams; src/main/java/org/apache/commons/lang3/Streams.java |
| B037 | class | Yes | org.apache.commons.lang3; StringEscapeUtils; src/main/java/org/apache/commons/lang3/StringEscapeUtils.java |
| B038 | class | Yes | org.apache.commons.lang3; Strings; src/main/java/org/apache/commons/lang3/Strings.java |
| B039 | class | Yes | org.apache.commons.lang3; StringUtils; src/main/java/org/apache/commons/lang3/StringUtils.java |
| B040 | class | Yes | org.apache.commons.lang3; SystemProperties; src/main/java/org/apache/commons/lang3/SystemProperties.java |
| B041 | class | Yes | org.apache.commons.lang3; SystemUtils; src/main/java/org/apache/commons/lang3/SystemUtils.java |
| B042 | class | Yes | org.apache.commons.lang3; ThreadUtils; src/main/java/org/apache/commons/lang3/ThreadUtils.java |
| B043 | class | Yes | org.apache.commons.lang3; Validate; src/main/java/org/apache/commons/lang3/Validate.java |
| B044 | class | Yes | org.apache.commons.lang3.arch; Processor; src/main/java/org/apache/commons/lang3/arch/Processor.java |
| B045 | class | Yes | org.apache.commons.lang3.builder; AbstractReflection; src/main/java/org/apache/commons/lang3/builder/AbstractReflection.java |
| B046 | class | Yes | org.apache.commons.lang3.builder; AbstractSupplier; src/main/java/org/apache/commons/lang3/builder/AbstractSupplier.java |
| B047 | interface | Yes | org.apache.commons.lang3.builder; Builder; src/main/java/org/apache/commons/lang3/builder/Builder.java |
| B048 | class | Yes | org.apache.commons.lang3.builder; CompareToBuilder; src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java |
| B049 | class | Yes | org.apache.commons.lang3.builder; Diff; src/main/java/org/apache/commons/lang3/builder/Diff.java |
| B050 | interface | Yes | org.apache.commons.lang3.builder; Diffable; src/main/java/org/apache/commons/lang3/builder/Diffable.java |
| B051 | class | Yes | org.apache.commons.lang3.builder; DiffBuilder; src/main/java/org/apache/commons/lang3/builder/DiffBuilder.java |
| B052 | class | Yes | org.apache.commons.lang3.builder; DiffResult; src/main/java/org/apache/commons/lang3/builder/DiffResult.java |
| B053 | class | Yes | org.apache.commons.lang3.builder; EqualsBuilder; src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java |
| B054 | class | Yes | org.apache.commons.lang3.builder; HashCodeBuilder; src/main/java/org/apache/commons/lang3/builder/HashCodeBuilder.java |
| B055 | class | Yes | org.apache.commons.lang3.builder; MultilineRecursiveToStringStyle; src/main/java/org/apache/commons/lang3/builder/MultilineRecursiveToStringStyle.java |
| B056 | class | Yes | org.apache.commons.lang3.builder; RecursiveToStringStyle; src/main/java/org/apache/commons/lang3/builder/RecursiveToStringStyle.java |
| B057 | class | Yes | org.apache.commons.lang3.builder; ReflectionDiffBuilder; src/main/java/org/apache/commons/lang3/builder/ReflectionDiffBuilder.java |
| B058 | class | Yes | org.apache.commons.lang3.builder; ReflectionToStringBuilder; src/main/java/org/apache/commons/lang3/builder/ReflectionToStringBuilder.java |
| B059 | class | Yes | org.apache.commons.lang3.builder; StandardToStringStyle; src/main/java/org/apache/commons/lang3/builder/StandardToStringStyle.java |
| B060 | class | Yes | org.apache.commons.lang3.builder; ToStringBuilder; src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java |
| B061 | class | Yes | org.apache.commons.lang3.builder; ToStringStyle; src/main/java/org/apache/commons/lang3/builder/ToStringStyle.java |
| B062 | class | Yes | org.apache.commons.lang3.compare; ComparableUtils; src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java |
| B063 | class | Yes | org.apache.commons.lang3.compare; ObjectToStringComparator; src/main/java/org/apache/commons/lang3/compare/ObjectToStringComparator.java |
| B064 | class | Yes | org.apache.commons.lang3.concurrent; AbstractCircuitBreaker; src/main/java/org/apache/commons/lang3/concurrent/AbstractCircuitBreaker.java |
| B065 | class | Yes | org.apache.commons.lang3.concurrent; AbstractConcurrentInitializer; src/main/java/org/apache/commons/lang3/concurrent/AbstractConcurrentInitializer.java |
| B066 | class | Yes | org.apache.commons.lang3.concurrent; AbstractFutureProxy; src/main/java/org/apache/commons/lang3/concurrent/AbstractFutureProxy.java |
| B067 | class | Yes | org.apache.commons.lang3.concurrent; AtomicInitializer; src/main/java/org/apache/commons/lang3/concurrent/AtomicInitializer.java |
| B068 | class | Yes | org.apache.commons.lang3.concurrent; AtomicSafeInitializer; src/main/java/org/apache/commons/lang3/concurrent/AtomicSafeInitializer.java |
| B069 | class | Yes | org.apache.commons.lang3.concurrent; BackgroundInitializer; src/main/java/org/apache/commons/lang3/concurrent/BackgroundInitializer.java |
| B070 | class | Yes | org.apache.commons.lang3.concurrent; BasicThreadFactory; src/main/java/org/apache/commons/lang3/concurrent/BasicThreadFactory.java |
| B071 | class | Yes | org.apache.commons.lang3.concurrent; CallableBackgroundInitializer; src/main/java/org/apache/commons/lang3/concurrent/CallableBackgroundInitializer.java |
| B072 | interface | Yes | org.apache.commons.lang3.concurrent; CircuitBreaker; src/main/java/org/apache/commons/lang3/concurrent/CircuitBreaker.java |
| B073 | class | Yes | org.apache.commons.lang3.concurrent; CircuitBreakingException; src/main/java/org/apache/commons/lang3/concurrent/CircuitBreakingException.java |
| B074 | interface | Yes | org.apache.commons.lang3.concurrent; Computable; src/main/java/org/apache/commons/lang3/concurrent/Computable.java |
| B075 | class | Yes | org.apache.commons.lang3.concurrent; ConcurrentException; src/main/java/org/apache/commons/lang3/concurrent/ConcurrentException.java |
| B076 | interface | Yes | org.apache.commons.lang3.concurrent; ConcurrentInitializer; src/main/java/org/apache/commons/lang3/concurrent/ConcurrentInitializer.java |
| B077 | class | Yes | org.apache.commons.lang3.concurrent; ConcurrentRuntimeException; src/main/java/org/apache/commons/lang3/concurrent/ConcurrentRuntimeException.java |
| B078 | class | Yes | org.apache.commons.lang3.concurrent; ConcurrentUtils; src/main/java/org/apache/commons/lang3/concurrent/ConcurrentUtils.java |
| B079 | class | Yes | org.apache.commons.lang3.concurrent; ConstantInitializer; src/main/java/org/apache/commons/lang3/concurrent/ConstantInitializer.java |
| B080 | class | Yes | org.apache.commons.lang3.concurrent; EventCountCircuitBreaker; src/main/java/org/apache/commons/lang3/concurrent/EventCountCircuitBreaker.java |
| B081 | class | Yes | org.apache.commons.lang3.concurrent; FutureTasks; src/main/java/org/apache/commons/lang3/concurrent/FutureTasks.java |
| B082 | class | Yes | org.apache.commons.lang3.concurrent; LazyInitializer; src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java |
| B083 | class | Yes | org.apache.commons.lang3.concurrent; Memoizer; src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java |
| B084 | class | Yes | org.apache.commons.lang3.concurrent; MultiBackgroundInitializer; src/main/java/org/apache/commons/lang3/concurrent/MultiBackgroundInitializer.java |
| B085 | class | Yes | org.apache.commons.lang3.concurrent; ThresholdCircuitBreaker; src/main/java/org/apache/commons/lang3/concurrent/ThresholdCircuitBreaker.java |
| B086 | class | Yes | org.apache.commons.lang3.concurrent; TimedSemaphore; src/main/java/org/apache/commons/lang3/concurrent/TimedSemaphore.java |
| B087 | class | Yes | org.apache.commons.lang3.concurrent; UncheckedExecutionException; src/main/java/org/apache/commons/lang3/concurrent/UncheckedExecutionException.java |
| B088 | interface | Yes | org.apache.commons.lang3.concurrent; UncheckedFuture; src/main/java/org/apache/commons/lang3/concurrent/UncheckedFuture.java |
| B089 | class | Yes | org.apache.commons.lang3.concurrent; UncheckedTimeoutException; src/main/java/org/apache/commons/lang3/concurrent/UncheckedTimeoutException.java |
| B090 | class | Yes | org.apache.commons.lang3.concurrent.locks; LockingVisitors; src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java |
| B091 | class | Yes | org.apache.commons.lang3.event; EventListenerSupport; src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java |
| B092 | class | Yes | org.apache.commons.lang3.event; EventUtils; src/main/java/org/apache/commons/lang3/event/EventUtils.java |
| B093 | class | Yes | org.apache.commons.lang3.exception; CloneFailedException; src/main/java/org/apache/commons/lang3/exception/CloneFailedException.java |
| B094 | class | Yes | org.apache.commons.lang3.exception; ContextedException; src/main/java/org/apache/commons/lang3/exception/ContextedException.java |
| B095 | class | Yes | org.apache.commons.lang3.exception; ContextedRuntimeException; src/main/java/org/apache/commons/lang3/exception/ContextedRuntimeException.java |
| B096 | class | Yes | org.apache.commons.lang3.exception; DefaultExceptionContext; src/main/java/org/apache/commons/lang3/exception/DefaultExceptionContext.java |
| B097 | interface | Yes | org.apache.commons.lang3.exception; ExceptionContext; src/main/java/org/apache/commons/lang3/exception/ExceptionContext.java |
| B098 | class | Yes | org.apache.commons.lang3.exception; ExceptionUtils; src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java |
| B099 | class | Yes | org.apache.commons.lang3.exception; UncheckedException; src/main/java/org/apache/commons/lang3/exception/UncheckedException.java |
| B100 | class | Yes | org.apache.commons.lang3.exception; UncheckedIllegalAccessException; src/main/java/org/apache/commons/lang3/exception/UncheckedIllegalAccessException.java |
| B101 | class | Yes | org.apache.commons.lang3.exception; UncheckedInterruptedException; src/main/java/org/apache/commons/lang3/exception/UncheckedInterruptedException.java |
| B102 | class | Yes | org.apache.commons.lang3.exception; UncheckedReflectiveOperationException; src/main/java/org/apache/commons/lang3/exception/UncheckedReflectiveOperationException.java |
| B103 | interface | Yes | org.apache.commons.lang3.function; BooleanConsumer; src/main/java/org/apache/commons/lang3/function/BooleanConsumer.java |
| B104 | interface | Yes | org.apache.commons.lang3.function; ByteConsumer; src/main/java/org/apache/commons/lang3/function/ByteConsumer.java |
| B105 | interface | Yes | org.apache.commons.lang3.function; ByteSupplier; src/main/java/org/apache/commons/lang3/function/ByteSupplier.java |
| B106 | class | Yes | org.apache.commons.lang3.function; Consumers; src/main/java/org/apache/commons/lang3/function/Consumers.java |
| B107 | class | Yes | org.apache.commons.lang3.function; Failable; src/main/java/org/apache/commons/lang3/function/Failable.java |
| B108 | interface | Yes | org.apache.commons.lang3.function; FailableBiConsumer; src/main/java/org/apache/commons/lang3/function/FailableBiConsumer.java |
| B109 | interface | Yes | org.apache.commons.lang3.function; FailableBiFunction; src/main/java/org/apache/commons/lang3/function/FailableBiFunction.java |
| B110 | interface | Yes | org.apache.commons.lang3.function; FailableBiPredicate; src/main/java/org/apache/commons/lang3/function/FailableBiPredicate.java |
| B111 | interface | Yes | org.apache.commons.lang3.function; FailableBooleanSupplier; src/main/java/org/apache/commons/lang3/function/FailableBooleanSupplier.java |
| B112 | interface | Yes | org.apache.commons.lang3.function; FailableByteConsumer; src/main/java/org/apache/commons/lang3/function/FailableByteConsumer.java |
| B113 | interface | Yes | org.apache.commons.lang3.function; FailableByteSupplier; src/main/java/org/apache/commons/lang3/function/FailableByteSupplier.java |
| B114 | interface | Yes | org.apache.commons.lang3.function; FailableCallable; src/main/java/org/apache/commons/lang3/function/FailableCallable.java |
| B115 | interface | Yes | org.apache.commons.lang3.function; FailableConsumer; src/main/java/org/apache/commons/lang3/function/FailableConsumer.java |
| B116 | interface | Yes | org.apache.commons.lang3.function; FailableDoubleBinaryOperator; src/main/java/org/apache/commons/lang3/function/FailableDoubleBinaryOperator.java |
| B117 | interface | Yes | org.apache.commons.lang3.function; FailableDoubleConsumer; src/main/java/org/apache/commons/lang3/function/FailableDoubleConsumer.java |
| B118 | interface | Yes | org.apache.commons.lang3.function; FailableDoubleFunction; src/main/java/org/apache/commons/lang3/function/FailableDoubleFunction.java |
| B119 | interface | Yes | org.apache.commons.lang3.function; FailableDoublePredicate; src/main/java/org/apache/commons/lang3/function/FailableDoublePredicate.java |
| B120 | interface | Yes | org.apache.commons.lang3.function; FailableDoubleSupplier; src/main/java/org/apache/commons/lang3/function/FailableDoubleSupplier.java |
| B121 | interface | Yes | org.apache.commons.lang3.function; FailableDoubleToIntFunction; src/main/java/org/apache/commons/lang3/function/FailableDoubleToIntFunction.java |
| B122 | interface | Yes | org.apache.commons.lang3.function; FailableDoubleToLongFunction; src/main/java/org/apache/commons/lang3/function/FailableDoubleToLongFunction.java |
| B123 | interface | Yes | org.apache.commons.lang3.function; FailableDoubleUnaryOperator; src/main/java/org/apache/commons/lang3/function/FailableDoubleUnaryOperator.java |
| B124 | interface | Yes | org.apache.commons.lang3.function; FailableFunction; src/main/java/org/apache/commons/lang3/function/FailableFunction.java |
| B125 | interface | Yes | org.apache.commons.lang3.function; FailableIntBinaryOperator; src/main/java/org/apache/commons/lang3/function/FailableIntBinaryOperator.java |
| B126 | interface | Yes | org.apache.commons.lang3.function; FailableIntConsumer; src/main/java/org/apache/commons/lang3/function/FailableIntConsumer.java |
| B127 | interface | Yes | org.apache.commons.lang3.function; FailableIntFunction; src/main/java/org/apache/commons/lang3/function/FailableIntFunction.java |
| B128 | interface | Yes | org.apache.commons.lang3.function; FailableIntPredicate; src/main/java/org/apache/commons/lang3/function/FailableIntPredicate.java |
| B129 | interface | Yes | org.apache.commons.lang3.function; FailableIntSupplier; src/main/java/org/apache/commons/lang3/function/FailableIntSupplier.java |
| B130 | interface | Yes | org.apache.commons.lang3.function; FailableIntToDoubleFunction; src/main/java/org/apache/commons/lang3/function/FailableIntToDoubleFunction.java |
| B131 | interface | Yes | org.apache.commons.lang3.function; FailableIntToFloatFunction; src/main/java/org/apache/commons/lang3/function/FailableIntToFloatFunction.java |
| B132 | interface | Yes | org.apache.commons.lang3.function; FailableIntToLongFunction; src/main/java/org/apache/commons/lang3/function/FailableIntToLongFunction.java |
| B133 | interface | Yes | org.apache.commons.lang3.function; FailableIntUnaryOperator; src/main/java/org/apache/commons/lang3/function/FailableIntUnaryOperator.java |
| B134 | interface | Yes | org.apache.commons.lang3.function; FailableLongBinaryOperator; src/main/java/org/apache/commons/lang3/function/FailableLongBinaryOperator.java |
| B135 | interface | Yes | org.apache.commons.lang3.function; FailableLongConsumer; src/main/java/org/apache/commons/lang3/function/FailableLongConsumer.java |
| B136 | interface | Yes | org.apache.commons.lang3.function; FailableLongFunction; src/main/java/org/apache/commons/lang3/function/FailableLongFunction.java |
| B137 | interface | Yes | org.apache.commons.lang3.function; FailableLongPredicate; src/main/java/org/apache/commons/lang3/function/FailableLongPredicate.java |
| B138 | interface | Yes | org.apache.commons.lang3.function; FailableLongSupplier; src/main/java/org/apache/commons/lang3/function/FailableLongSupplier.java |
| B139 | interface | Yes | org.apache.commons.lang3.function; FailableLongToDoubleFunction; src/main/java/org/apache/commons/lang3/function/FailableLongToDoubleFunction.java |
| B140 | interface | Yes | org.apache.commons.lang3.function; FailableLongToIntFunction; src/main/java/org/apache/commons/lang3/function/FailableLongToIntFunction.java |
| B141 | interface | Yes | org.apache.commons.lang3.function; FailableLongUnaryOperator; src/main/java/org/apache/commons/lang3/function/FailableLongUnaryOperator.java |
| B142 | interface | Yes | org.apache.commons.lang3.function; FailableObjDoubleConsumer; src/main/java/org/apache/commons/lang3/function/FailableObjDoubleConsumer.java |
| B143 | interface | Yes | org.apache.commons.lang3.function; FailableObjIntConsumer; src/main/java/org/apache/commons/lang3/function/FailableObjIntConsumer.java |
| B144 | interface | Yes | org.apache.commons.lang3.function; FailableObjLongConsumer; src/main/java/org/apache/commons/lang3/function/FailableObjLongConsumer.java |
| B145 | interface | Yes | org.apache.commons.lang3.function; FailablePredicate; src/main/java/org/apache/commons/lang3/function/FailablePredicate.java |
| B146 | interface | Yes | org.apache.commons.lang3.function; FailableRunnable; src/main/java/org/apache/commons/lang3/function/FailableRunnable.java |
| B147 | interface | Yes | org.apache.commons.lang3.function; FailableShortSupplier; src/main/java/org/apache/commons/lang3/function/FailableShortSupplier.java |
| B148 | interface | Yes | org.apache.commons.lang3.function; FailableSupplier; src/main/java/org/apache/commons/lang3/function/FailableSupplier.java |
| B149 | interface | Yes | org.apache.commons.lang3.function; FailableToBooleanFunction; src/main/java/org/apache/commons/lang3/function/FailableToBooleanFunction.java |
| B150 | interface | Yes | org.apache.commons.lang3.function; FailableToDoubleBiFunction; src/main/java/org/apache/commons/lang3/function/FailableToDoubleBiFunction.java |
| B151 | interface | Yes | org.apache.commons.lang3.function; FailableToDoubleFunction; src/main/java/org/apache/commons/lang3/function/FailableToDoubleFunction.java |
| B152 | interface | Yes | org.apache.commons.lang3.function; FailableToIntBiFunction; src/main/java/org/apache/commons/lang3/function/FailableToIntBiFunction.java |
| B153 | interface | Yes | org.apache.commons.lang3.function; FailableToIntFunction; src/main/java/org/apache/commons/lang3/function/FailableToIntFunction.java |
| B154 | interface | Yes | org.apache.commons.lang3.function; FailableToLongBiFunction; src/main/java/org/apache/commons/lang3/function/FailableToLongBiFunction.java |
| B155 | interface | Yes | org.apache.commons.lang3.function; FailableToLongFunction; src/main/java/org/apache/commons/lang3/function/FailableToLongFunction.java |
| B156 | class | Yes | org.apache.commons.lang3.function; Functions; src/main/java/org/apache/commons/lang3/function/Functions.java |
| B157 | interface | Yes | org.apache.commons.lang3.function; IntToCharFunction; src/main/java/org/apache/commons/lang3/function/IntToCharFunction.java |
| B158 | class | Yes | org.apache.commons.lang3.function; MethodInvokers; src/main/java/org/apache/commons/lang3/function/MethodInvokers.java |
| B159 | class | Yes | org.apache.commons.lang3.function; Predicates; src/main/java/org/apache/commons/lang3/function/Predicates.java |
| B160 | class | Yes | org.apache.commons.lang3.function; Suppliers; src/main/java/org/apache/commons/lang3/function/Suppliers.java |
| B161 | interface | Yes | org.apache.commons.lang3.function; ToBooleanBiFunction; src/main/java/org/apache/commons/lang3/function/ToBooleanBiFunction.java |
| B162 | interface | Yes | org.apache.commons.lang3.function; TriConsumer; src/main/java/org/apache/commons/lang3/function/TriConsumer.java |
| B163 | interface | Yes | org.apache.commons.lang3.function; TriFunction; src/main/java/org/apache/commons/lang3/function/TriFunction.java |
| B164 | class | Yes | org.apache.commons.lang3.math; Fraction; src/main/java/org/apache/commons/lang3/math/Fraction.java |
| B165 | class | Yes | org.apache.commons.lang3.math; IEEE754rUtils; src/main/java/org/apache/commons/lang3/math/IEEE754rUtils.java |
| B166 | class | Yes | org.apache.commons.lang3.math; NumberUtils; src/main/java/org/apache/commons/lang3/math/NumberUtils.java |
| B167 | interface | Yes | org.apache.commons.lang3.mutable; Mutable; src/main/java/org/apache/commons/lang3/mutable/Mutable.java |
| B168 | class | Yes | org.apache.commons.lang3.mutable; MutableBoolean; src/main/java/org/apache/commons/lang3/mutable/MutableBoolean.java |
| B169 | class | Yes | org.apache.commons.lang3.mutable; MutableByte; src/main/java/org/apache/commons/lang3/mutable/MutableByte.java |
| B170 | class | Yes | org.apache.commons.lang3.mutable; MutableDouble; src/main/java/org/apache/commons/lang3/mutable/MutableDouble.java |
| B171 | class | Yes | org.apache.commons.lang3.mutable; MutableFloat; src/main/java/org/apache/commons/lang3/mutable/MutableFloat.java |
| B172 | class | Yes | org.apache.commons.lang3.mutable; MutableInt; src/main/java/org/apache/commons/lang3/mutable/MutableInt.java |
| B173 | class | Yes | org.apache.commons.lang3.mutable; MutableLong; src/main/java/org/apache/commons/lang3/mutable/MutableLong.java |
| B174 | class | Yes | org.apache.commons.lang3.mutable; MutableObject; src/main/java/org/apache/commons/lang3/mutable/MutableObject.java |
| B175 | class | Yes | org.apache.commons.lang3.mutable; MutableShort; src/main/java/org/apache/commons/lang3/mutable/MutableShort.java |
| B176 | class | Yes | org.apache.commons.lang3.reflect; ConstructorUtils; src/main/java/org/apache/commons/lang3/reflect/ConstructorUtils.java |
| B177 | class | Yes | org.apache.commons.lang3.reflect; FieldUtils; src/main/java/org/apache/commons/lang3/reflect/FieldUtils.java |
| B178 | class | Yes | org.apache.commons.lang3.reflect; InheritanceUtils; src/main/java/org/apache/commons/lang3/reflect/InheritanceUtils.java |
| B179 | class | Yes | org.apache.commons.lang3.reflect; MethodUtils; src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java |
| B180 | interface | Yes | org.apache.commons.lang3.reflect; Typed; src/main/java/org/apache/commons/lang3/reflect/Typed.java |
| B181 | class | Yes | org.apache.commons.lang3.reflect; TypeLiteral; src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java |
| B182 | class | Yes | org.apache.commons.lang3.reflect; TypeUtils; src/main/java/org/apache/commons/lang3/reflect/TypeUtils.java |
| B183 | class | Yes | org.apache.commons.lang3.stream; IntStreams; src/main/java/org/apache/commons/lang3/stream/IntStreams.java |
| B184 | class | Yes | org.apache.commons.lang3.stream; LangCollectors; src/main/java/org/apache/commons/lang3/stream/LangCollectors.java |
| B185 | class | Yes | org.apache.commons.lang3.stream; Streams; src/main/java/org/apache/commons/lang3/stream/Streams.java |
| B186 | class | Yes | org.apache.commons.lang3.text; CompositeFormat; src/main/java/org/apache/commons/lang3/text/CompositeFormat.java |
| B187 | class | Yes | org.apache.commons.lang3.text; ExtendedMessageFormat; src/main/java/org/apache/commons/lang3/text/ExtendedMessageFormat.java |
| B188 | interface | Yes | org.apache.commons.lang3.text; FormatFactory; src/main/java/org/apache/commons/lang3/text/FormatFactory.java |
| B189 | class | Yes | org.apache.commons.lang3.text; FormattableUtils; src/main/java/org/apache/commons/lang3/text/FormattableUtils.java |
| B190 | class | Yes | org.apache.commons.lang3.text; StrBuilder; src/main/java/org/apache/commons/lang3/text/StrBuilder.java |
| B191 | class | Yes | org.apache.commons.lang3.text; StrLookup; src/main/java/org/apache/commons/lang3/text/StrLookup.java |
| B192 | class | Yes | org.apache.commons.lang3.text; StrMatcher; src/main/java/org/apache/commons/lang3/text/StrMatcher.java |
| B193 | class | Yes | org.apache.commons.lang3.text; StrSubstitutor; src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java |
| B194 | class | Yes | org.apache.commons.lang3.text; StrTokenizer; src/main/java/org/apache/commons/lang3/text/StrTokenizer.java |
| B195 | class | Yes | org.apache.commons.lang3.text; WordUtils; src/main/java/org/apache/commons/lang3/text/WordUtils.java |
| B196 | class | Yes | org.apache.commons.lang3.text.translate; AggregateTranslator; src/main/java/org/apache/commons/lang3/text/translate/AggregateTranslator.java |
| B197 | class | Yes | org.apache.commons.lang3.text.translate; CharSequenceTranslator; src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java |
| B198 | class | Yes | org.apache.commons.lang3.text.translate; CodePointTranslator; src/main/java/org/apache/commons/lang3/text/translate/CodePointTranslator.java |
| B199 | class | Yes | org.apache.commons.lang3.text.translate; EntityArrays; src/main/java/org/apache/commons/lang3/text/translate/EntityArrays.java |
| B200 | class | Yes | org.apache.commons.lang3.text.translate; JavaUnicodeEscaper; src/main/java/org/apache/commons/lang3/text/translate/JavaUnicodeEscaper.java |
| B201 | class | Yes | org.apache.commons.lang3.text.translate; LookupTranslator; src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java |
| B202 | class | Yes | org.apache.commons.lang3.text.translate; NumericEntityEscaper; src/main/java/org/apache/commons/lang3/text/translate/NumericEntityEscaper.java |
| B203 | class | Yes | org.apache.commons.lang3.text.translate; NumericEntityUnescaper; src/main/java/org/apache/commons/lang3/text/translate/NumericEntityUnescaper.java |
| B204 | class | Yes | org.apache.commons.lang3.text.translate; OctalUnescaper; src/main/java/org/apache/commons/lang3/text/translate/OctalUnescaper.java |
| B205 | class | Yes | org.apache.commons.lang3.text.translate; UnicodeEscaper; src/main/java/org/apache/commons/lang3/text/translate/UnicodeEscaper.java |
| B206 | class | Yes | org.apache.commons.lang3.text.translate; UnicodeUnescaper; src/main/java/org/apache/commons/lang3/text/translate/UnicodeUnescaper.java |
| B207 | class | Yes | org.apache.commons.lang3.text.translate; UnicodeUnpairedSurrogateRemover; src/main/java/org/apache/commons/lang3/text/translate/UnicodeUnpairedSurrogateRemover.java |
| B208 | class | Yes | org.apache.commons.lang3.time; CalendarUtils; src/main/java/org/apache/commons/lang3/time/CalendarUtils.java |
| B209 | class | Yes | org.apache.commons.lang3.time; DateFormatUtils; src/main/java/org/apache/commons/lang3/time/DateFormatUtils.java |
| B210 | interface | Yes | org.apache.commons.lang3.time; DateParser; src/main/java/org/apache/commons/lang3/time/DateParser.java |
| B211 | interface | Yes | org.apache.commons.lang3.time; DatePrinter; src/main/java/org/apache/commons/lang3/time/DatePrinter.java |
| B212 | class | Yes | org.apache.commons.lang3.time; DateUtils; src/main/java/org/apache/commons/lang3/time/DateUtils.java |
| B213 | class | Yes | org.apache.commons.lang3.time; DurationFormatUtils; src/main/java/org/apache/commons/lang3/time/DurationFormatUtils.java |
| B214 | class | Yes | org.apache.commons.lang3.time; DurationUtils; src/main/java/org/apache/commons/lang3/time/DurationUtils.java |
| B215 | class | Yes | org.apache.commons.lang3.time; FastDateFormat; src/main/java/org/apache/commons/lang3/time/FastDateFormat.java |
| B216 | class | Yes | org.apache.commons.lang3.time; FastDateParser; src/main/java/org/apache/commons/lang3/time/FastDateParser.java |
| B217 | class | Yes | org.apache.commons.lang3.time; FastDatePrinter; src/main/java/org/apache/commons/lang3/time/FastDatePrinter.java |
| B218 | class | Yes | org.apache.commons.lang3.time; FastTimeZone; src/main/java/org/apache/commons/lang3/time/FastTimeZone.java |
| B219 | class | Yes | org.apache.commons.lang3.time; Instants; src/main/java/org/apache/commons/lang3/time/Instants.java |
| B220 | class | Yes | org.apache.commons.lang3.time; StopWatch; src/main/java/org/apache/commons/lang3/time/StopWatch.java |
| B221 | class | Yes | org.apache.commons.lang3.time; TimeZones; src/main/java/org/apache/commons/lang3/time/TimeZones.java |
| B222 | class | Yes | org.apache.commons.lang3.tuple; ImmutablePair; src/main/java/org/apache/commons/lang3/tuple/ImmutablePair.java |
| B223 | class | Yes | org.apache.commons.lang3.tuple; ImmutableTriple; src/main/java/org/apache/commons/lang3/tuple/ImmutableTriple.java |
| B224 | class | Yes | org.apache.commons.lang3.tuple; MutablePair; src/main/java/org/apache/commons/lang3/tuple/MutablePair.java |
| B225 | class | Yes | org.apache.commons.lang3.tuple; MutableTriple; src/main/java/org/apache/commons/lang3/tuple/MutableTriple.java |
| B226 | class | Yes | org.apache.commons.lang3.tuple; Pair; src/main/java/org/apache/commons/lang3/tuple/Pair.java |
| B227 | class | Yes | org.apache.commons.lang3.tuple; Triple; src/main/java/org/apache/commons/lang3/tuple/Triple.java |
| B228 | class | Yes | org.apache.commons.lang3.util; FluentBitSet; src/main/java/org/apache/commons/lang3/util/FluentBitSet.java |
| B229 | class | Yes | org.apache.commons.lang3.util; IterableStringTokenizer; src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java |
