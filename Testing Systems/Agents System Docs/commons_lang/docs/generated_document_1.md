# Table of contents

- [1. Navigate the library by task](#1-navigate-the-library-by-task)
  - [Start with a focused operation](#start-with-a-focused-operation)
  - [Open checkout-local source and contracts](#open-checkout-local-source-and-contracts)
  - [Understand the validation boundary](#understand-the-validation-boundary)
- [2. Install a local snapshot](#2-install-a-local-snapshot)
  - [Choose Java and Maven](#choose-java-and-maven)
  - [Build before consuming this version](#build-before-consuming-this-version)
  - [Run a downloaded program](#run-a-downloaded-program)
- [3. Map components and evidence](#3-map-components-and-evidence)
  - [Follow one artifact across packages](#follow-one-artifact-across-packages)
  - [Distinguish platform and test dependencies](#distinguish-platform-and-test-dependencies)
  - [Read references without guessing contracts](#read-references-without-guessing-contracts)
- [4. Core language operations](#4-core-language-operations)
  - [Overview](#overview)
    - [Choose strings arrays and guards](#choose-strings-arrays-and-guards)
  - [Architecture](#architecture)
    - [Primitive overload selection](#primitive-overload-selection)
  - [Public API](#public-api)
    - [String character and regex tools](#string-character-and-regex-tools)
    - [Array conversion and bit operations](#array-conversion-and-bit-operations)
    - [Values validation and range operations](#values-validation-and-range-operations)
    - [Platform resources and legacy adapters](#platform-resources-and-legacy-adapters)
    - [StringUtils isBlank contract](#stringutils-isblank-contract)
  - [Dependencies](#dependencies)
  - [Configuration](#configuration)
  - [Usage Examples](#usage-examples)
    - [Validate blank input](#validate-blank-input)
    - [Customize each joined element](#customize-each-joined-element)
    - [Insert into an integer array](#insert-into-an-integer-array)
- [5. Processor architecture model](#5-processor-architecture-model)
  - [Overview](#overview-2)
    - [Represent architecture without host assumptions](#represent-architecture-without-host-assumptions)
  - [Architecture](#architecture-2)
    - [Processor value construction](#processor-value-construction)
  - [Public API](#public-api-2)
    - [Architecture value contracts](#architecture-value-contracts)
    - [Processor is64Bit contract](#processor-is64bit-contract)
  - [Dependencies](#dependencies-2)
  - [Configuration](#configuration-2)
  - [Usage Examples](#usage-examples-2)
    - [Check an explicit processor](#check-an-explicit-processor)
- [6. Object methods and differences](#6-object-methods-and-differences)
  - [Overview](#overview-3)
    - [Select fields for object contracts](#select-fields-for-object-contracts)
  - [Architecture](#architecture-3)
    - [Explicit and reflective tradeoffs](#explicit-and-reflective-tradeoffs)
  - [Public API](#public-api-3)
    - [Object contract builder choices](#object-contract-builder-choices)
    - [ToStringBuilder append contract](#tostringbuilder-append-contract)
  - [Dependencies](#dependencies-3)
  - [Configuration](#configuration-3)
  - [Usage Examples](#usage-examples-3)
    - [Render selected diagnostic fields](#render-selected-diagnostic-fields)
- [7. Comparable decisions and predicates](#7-comparable-decisions-and-predicates)
  - [Overview](#overview-4)
    - [Make comparison boundaries readable](#make-comparison-boundaries-readable)
  - [Architecture](#architecture-4)
    - [Operand and predicate roles](#operand-and-predicate-roles)
  - [Public API](#public-api-4)
    - [Relational operation choices](#relational-operation-choices)
    - [ComparableUtils is contract](#comparableutils-is-contract)
  - [Dependencies](#dependencies-4)
  - [Configuration](#configuration-4)
  - [Usage Examples](#usage-examples-4)
    - [Test a strict boundary](#test-a-strict-boundary)
- [8. Concurrent work and initialization](#8-concurrent-work-and-initialization)
  - [Overview](#overview-5)
    - [Coordinate creation completion and limits](#coordinate-creation-completion-and-limits)
  - [Architecture](#architecture-5)
    - [Future publication and failure retention](#future-publication-and-failure-retention)
    - [Publish then await a future](#publish-then-await-a-future)
  - [Public API](#public-api-5)
    - [Initializer creation and publication contracts](#initializer-creation-and-publication-contracts)
    - [Admission limits and circuit state](#admission-limits-and-circuit-state)
    - [Futures computations and supporting types](#futures-computations-and-supporting-types)
    - [Memoizer compute contract](#memoizer-compute-contract)
  - [Dependencies](#dependencies-5)
  - [Configuration](#configuration-5)
  - [Usage Examples](#usage-examples-5)
    - [Verify one cached calculation](#verify-one-cached-calculation)
- [9. Lock visitors for shared objects](#9-lock-visitors-for-shared-objects)
  - [Overview](#overview-6)
    - [Keep access inside a lock protocol](#keep-access-inside-a-lock-protocol)
  - [Architecture](#architecture-6)
    - [Lock selection and callback execution](#lock-selection-and-callback-execution)
  - [Public API](#public-api-6)
    - [Locked callback contracts](#locked-callback-contracts)
    - [LockingVisitors reentrantLockVisitor contract](#lockingvisitors-reentrantlockvisitor-contract)
  - [Dependencies](#dependencies-6)
  - [Configuration](#configuration-6)
  - [Usage Examples](#usage-examples-6)
    - [Read after a protected write](#read-after-a-protected-write)
- [10. Event listeners and dispatch](#10-event-listeners-and-dispatch)
  - [Overview](#overview-7)
    - [Register before delivering local events](#register-before-delivering-local-events)
  - [Architecture](#architecture-7)
    - [Proxy dispatch and registration state](#proxy-dispatch-and-registration-state)
    - [Trace one listener callback](#trace-one-listener-callback)
  - [Public API](#public-api-7)
    - [Listener management contracts](#listener-management-contracts)
    - [EventListenerSupport create contract](#eventlistenersupport-create-contract)
  - [Dependencies](#dependencies-7)
  - [Configuration](#configuration-7)
  - [Usage Examples](#usage-examples-7)
    - [Assert listener receipt](#assert-listener-receipt)
- [11. Failure context and cause inspection](#11-failure-context-and-cause-inspection)
  - [Overview](#overview-8)
    - [Attach diagnostic state to failures](#attach-diagnostic-state-to-failures)
  - [Architecture](#architecture-8)
    - [Context storage and exception wrappers](#context-storage-and-exception-wrappers)
  - [Public API](#public-api-8)
    - [Throwable and context choices](#throwable-and-context-choices)
    - [ContextedRuntimeException addContextValue contract](#contextedruntimeexception-addcontextvalue-contract)
  - [Dependencies](#dependencies-8)
  - [Configuration](#configuration-8)
  - [Usage Examples](#usage-examples-8)
    - [Check an attached item identifier](#check-an-attached-item-identifier)
- [12. Throwable-aware functional operations](#12-throwable-aware-functional-operations)
  - [Overview](#overview-9)
    - [Keep checked failures in lambda contracts](#keep-checked-failures-in-lambda-contracts)
  - [Architecture](#architecture-9)
    - [Checked contracts and adapter boundaries](#checked-contracts-and-adapter-boundaries)
  - [Public API](#public-api-9)
    - [Failable scalar function contracts](#failable-scalar-function-contracts)
    - [Failable multiargument function contracts](#failable-multiargument-function-contracts)
    - [Adapters and complementary functional contracts](#adapters-and-complementary-functional-contracts)
    - [Failable apply contract](#failable-apply-contract)
  - [Dependencies](#dependencies-9)
  - [Configuration](#configuration-9)
  - [Usage Examples](#usage-examples-9)
    - [Load a known class through a function](#load-a-known-class-through-a-function)
- [13. Number conversion and fractions](#13-number-conversion-and-fractions)
  - [Overview](#overview-10)
    - [Distinguish fallback parsing from rejection](#distinguish-fallback-parsing-from-rejection)
  - [Architecture](#architecture-10)
    - [Parsing policy versus value representation](#parsing-policy-versus-value-representation)
  - [Public API](#public-api-10)
    - [Numeric representation choices](#numeric-representation-choices)
    - [NumberUtils toInt contract](#numberutils-toint-contract)
  - [Dependencies](#dependencies-10)
  - [Configuration](#configuration-10)
  - [Usage Examples](#usage-examples-10)
    - [Combine fallback parsing and rational addition](#combine-fallback-parsing-and-rational-addition)
- [14. Mutable primitive and reference wrappers](#14-mutable-primitive-and-reference-wrappers)
  - [Overview](#overview-11)
    - [Retain a wrapper while changing values](#retain-a-wrapper-while-changing-values)
  - [Architecture](#architecture-11)
    - [Instance mutation without atomicity](#instance-mutation-without-atomicity)
  - [Public API](#public-api-11)
    - [Mutable value wrapper choices](#mutable-value-wrapper-choices)
    - [MutableInt increment contract](#mutableint-increment-contract)
  - [Dependencies](#dependencies-11)
  - [Configuration](#configuration-11)
  - [Usage Examples](#usage-examples-11)
    - [Increment a local wrapper](#increment-a-local-wrapper)
- [15. Member access and generic types](#15-member-access-and-generic-types)
  - [Overview](#overview-12)
    - [Reflect without assuming extra permissions](#reflect-without-assuming-extra-permissions)
  - [Architecture](#architecture-12)
    - [Matching access and type analysis](#matching-access-and-type-analysis)
  - [Public API](#public-api-12)
    - [Reflection operation families](#reflection-operation-families)
    - [MethodUtils invokeMethod contract](#methodutils-invokemethod-contract)
  - [Dependencies](#dependencies-12)
  - [Configuration](#configuration-12)
  - [Usage Examples](#usage-examples-12)
    - [Invoke a public substring method](#invoke-a-public-substring-method)
- [16. Stream sources and reductions](#16-stream-sources-and-reductions)
  - [Overview](#overview-13)
    - [Compose then consume a stream](#compose-then-consume-a-stream)
  - [Architecture](#architecture-13)
    - [Source reduction and failure boundaries](#source-reduction-and-failure-boundaries)
  - [Public API](#public-api-13)
    - [Stream stage entry points](#stream-stage-entry-points)
    - [LangCollectors joining contract](#langcollectors-joining-contract)
  - [Dependencies](#dependencies-13)
  - [Configuration](#configuration-13)
  - [Usage Examples](#usage-examples-13)
    - [Reduce object values to text](#reduce-object-values-to-text)
- [17. Legacy text API compatibility](#17-legacy-text-api-compatibility)
  - [Overview](#overview-14)
    - [Understand existing deprecated text code](#understand-existing-deprecated-text-code)
  - [Architecture](#architecture-14)
    - [Lookup formatting and tokenizer state](#lookup-formatting-and-tokenizer-state)
  - [Public API](#public-api-14)
    - [Legacy text operation families](#legacy-text-operation-families)
    - [StrSubstitutor replace contract](#strsubstitutor-replace-contract)
  - [Dependencies](#dependencies-14)
  - [Configuration](#configuration-14)
  - [Usage Examples](#usage-examples-14)
    - [Resolve a map-backed placeholder](#resolve-a-map-backed-placeholder)
- [18. Legacy escape and translation building blocks](#18-legacy-escape-and-translation-building-blocks)
  - [Overview](#overview-15)
    - [Compose context-specific translation rules](#compose-context-specific-translation-rules)
  - [Architecture](#architecture-15)
    - [Traversal and rule composition](#traversal-and-rule-composition)
  - [Public API](#public-api-15)
    - [Translation rule families](#translation-rule-families)
    - [CharSequenceTranslator translate contract](#charsequencetranslator-translate-contract)
  - [Dependencies](#dependencies-15)
  - [Configuration](#configuration-15)
  - [Usage Examples](#usage-examples-15)
    - [Apply one ampersand lookup](#apply-one-ampersand-lookup)
- [19. Date formats durations and timing](#19-date-formats-durations-and-timing)
  - [Overview](#overview-16)
    - [Make temporal inputs explicit](#make-temporal-inputs-explicit)
  - [Architecture](#architecture-16)
    - [Parser printer cache and stopwatch state](#parser-printer-cache-and-stopwatch-state)
    - [Separate parsing from printing](#separate-parsing-from-printing)
  - [Public API](#public-api-16)
    - [Temporal representation choices](#temporal-representation-choices)
    - [FastDateFormat getInstance contract](#fastdateformat-getinstance-contract)
  - [Dependencies](#dependencies-16)
  - [Configuration](#configuration-16)
  - [Usage Examples](#usage-examples-16)
    - [Format the epoch reproducibly](#format-the-epoch-reproducibly)
- [20. Ordered pair and triple values](#20-ordered-pair-and-triple-values)
  - [Overview](#overview-17)
    - [Choose container mutability deliberately](#choose-container-mutability-deliberately)
  - [Architecture](#architecture-17)
    - [Positions container state and element state](#positions-container-state-and-element-state)
    - [Read the in-memory value shape](#read-the-in-memory-value-shape)
  - [Public API](#public-api-17)
    - [Tuple construction choices](#tuple-construction-choices)
    - [Pair of contract](#pair-of-contract)
  - [Dependencies](#dependencies-17)
  - [Configuration](#configuration-17)
  - [Usage Examples](#usage-examples-17)
    - [Read a named pair consistently](#read-a-named-pair-consistently)
- [21. Fluent bit sets and token iteration](#21-fluent-bit-sets-and-token-iteration)
  - [Overview](#overview-18)
    - [Wrap selected Java utility operations](#wrap-selected-java-utility-operations)
  - [Architecture](#architecture-18)
    - [Bit state and token traversal](#bit-state-and-token-traversal)
  - [Public API](#public-api-18)
    - [Utility wrapper entry points](#utility-wrapper-entry-points)
    - [FluentBitSet set contract](#fluentbitset-set-contract)
  - [Dependencies](#dependencies-18)
  - [Configuration](#configuration-18)
  - [Usage Examples](#usage-examples-18)
    - [Verify two bit updates](#verify-two-bit-updates)
- [22. Build verify and diagnose changes](#22-build-verify-and-diagnose-changes)
  - [Use the configured quality gates](#use-the-configured-quality-gates)
  - [Measure a real workload](#measure-a-real-workload)
  - [Choose a source-backed remedy](#choose-a-source-backed-remedy)
- [23. Locate configuration and reference material](#23-locate-configuration-and-reference-material)
  - [Find the controlling configuration](#find-the-controlling-configuration)
  - [Separate migration history from current setup](#separate-migration-history-from-current-setup)
  - [Open the full evidence and API indexes](#open-the-full-evidence-and-api-indexes)

<a id="1-navigate-the-library-by-task"></a>

# 1. Navigate the library by task

<a id="start-with-a-focused-operation"></a>

## Start with a focused operation

Apache Commons Lang adds utilities around Java's core language and library types. This checkout builds one `commons-lang3` artifact at version **3.22.0-SNAPSHOT** and targets Java 8. Choose a package below, run its small example, then open the exact declaration when you need an overload's input or failure rules. [pom.xml:L22-44](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L22-L44) [pom.xml:L126-145](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L126-L145)

| Task | Chapter |
|---|---|
| Clean input, manipulate arrays or inspect core values | [Core operations](#4-core-language-operations) |
| Build object contracts or test comparison boundaries | [Builders](#6-object-methods-and-differences), [comparisons](#7-comparable-decisions-and-predicates) |
| Publish work or protect shared state | [Concurrency](#8-concurrent-work-and-initialization), [lock visitors](#9-lock-visitors-for-shared-objects) |
| Deliver local events or preserve failures | [Events](#10-event-listeners-and-dispatch), [exceptions](#11-failure-context-and-cause-inspection) |
| Use lambdas, numeric values or stream reductions | [Functions](#12-throwable-aware-functional-operations), [math](#13-number-conversion-and-fractions), [streams](#16-stream-sources-and-reductions) |
| Inspect types, format time or maintain legacy text | [Reflection](#15-member-access-and-generic-types), [time](#19-date-formats-durations-and-timing), [text](#17-legacy-text-api-compatibility) |

<a id="open-checkout-local-source-and-contracts"></a>

## Open checkout-local source and contracts

This is a local Windows checkout guide. Every non-web file link uses a drive-qualified absolute path, and source citations include their actual local line range. Markdown-it retains these paths as hyperlinks; use a Windows-aware local Markdown viewer to open them, since a hosted web renderer may reject local drive navigation. The same destinations resolve without rebasing from both `.opencode` and `.opencode/tmp`; moving the checkout to another path requires regeneration.

The reference separates type indexes from member-contract pages so readers can find an overload without expanding an API dump. Its source links point to this checkout, not a moving remote branch. The [source map](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/source_map_iteration_3.json) records each exact path and range; the [complete API index](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/index.md) provides the package/type entry point.

<a id="understand-the-validation-boundary"></a>

## Understand the validation boundary

The source inventory matches the prior tree-sitter analysis, and source hashes confirm that production files did not change. This assignment recompiled production Java, compiled twenty complete examples with `--release 8`, and ran them on the local JDK. Each program now includes its own conditional check, including the listener example; the harness also compared its output. This is not a Maven suite run or proof of behavior on a Java 8 runtime.

<analysis_results>

Purpose: a single Java utility library. Boundaries: 18 production packages, explicit public/protected contracts and internal private/package-private helpers. Evidence: retained depth-five repository utility output, unchanged production hashes, Java AST declarations, exact parameter lists, package imports and source Javadoc. Revision priorities: location-independent local links; a checked event example; complete summaries; package-specific prose within the fixed module template. No service endpoints, deployment gateway or database layer were identified in the inspected production tree.

</analysis_results>

<a id="2-install-a-local-snapshot"></a>

# 2. Install a local snapshot

<a id="choose-java-and-maven"></a>

## Choose Java and Maven

The child POM sets Java source and target to 1.8 and inherits Commons Parent 107. Use Maven for the repository lifecycle; Maven was not on this assignment's PATH, so the commands here are instructions rather than a claimed Maven result. The CI file shows its actual JDK/OS matrix and experimental entry. [pom.xml:L22-25](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L22-L25) [pom.xml:L126-127](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L126-L127) [.github/workflows/maven.yml:L28-59](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.github/workflows/maven.yml#L28-L59)

<a id="build-before-consuming-this-version"></a>

## Build before consuming this version

Install the checkout locally before using its snapshot coordinates to avoid assuming an unreleased artifact exists in a remote repository. The dependency below comes from the child artifact/version and parent group declarations. For released artifacts and project documentation, consult the [Apache Commons Lang website](https://commons.apache.org/proper/commons-lang/). [pom.xml:L22-45](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L22-L45)

```xml
<dependency>
  <groupId>org.apache.commons</groupId>
  <artifactId>commons-lang3</artifactId>
  <version>3.22.0-SNAPSHOT</version>
</dependency>
```

From the repository root, an explicit lifecycle command builds the local artifact; a bare Maven invocation selects the longer POM default goal list. The building guide documents the JAR under `target`. Start with a focused test while changing one helper, then use the wider checks before submitting a change. [src/site/xdoc/building.xml:L46-59](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/xdoc/building.xml#L46-L59) [pom.xml:L179-180](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L179-L180)

```bash
mvn install
mvn test -Dtest=StringUtilsTest
mvn
```

<a id="run-a-downloaded-program"></a>

## Run a downloaded program

Each Java fence below is a complete compilation unit whose public class name matches the linked source filename. Save it in your example working directory and put the built Lang JAR on the classpath. Windows uses a semicolon between classpath entries; POSIX shells use a colon.

```powershell
javac -cp target/commons-lang3-3.22.0-SNAPSHOT.jar CoreDemo.java
java -cp '.;target/commons-lang3-3.22.0-SNAPSHOT.jar' CoreDemo
```

Local verification used JDK 21.0.6. Production compilation used Java 8 source/target settings and reported bootstrap-classpath and obsolete-option warnings; examples used `--release 8` and ran against those production classes. Inspect [example execution results](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_results_iteration_3.json) and the [production compiler log](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/javac_production_iteration_3.log) for the scope of that check.

<a id="3-map-components-and-evidence"></a>

# 3. Map components and evidence

<a id="follow-one-artifact-across-packages"></a>

## Follow one artifact across packages

Production packages share the `org.apache.commons.lang3` namespace inside one Maven artifact. A package chapter is a logical boundary, not a separately deployed service. Static transformations coexist with stateful builders, listener registrations, wrappers, caches and timing objects. [pom.xml:L22-44](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L22-L44)

| Area | Responsibility |
|---|---|
| `src/main/java` | API declarations and implementation |
| `src/test/java`, `src/test/resources` | Unit tests, regression fixtures and benchmark inputs |
| `src/conf` | PMD, SpotBugs and import controls |
| `src/assembly` | Binary/source archive descriptors |
| `src/site`, `src/media` | Site guides, reporting resources and artwork |
| `src/changes` | Changes and release-note generation |
| `.github/workflows` | Maven, CodeQL, dependency-review and scorecard automation |
| `LICENSE.txt`, `NOTICE.txt` | License and attribution |

<a id="distinguish-platform-and-test-dependencies"></a>

## Distinguish platform and test dependencies

The default dependency list is test-scoped, so those entries do not add third-party runtime libraries to a consumer's default classpath. Java platform collections, streams, reflection, locks and executors supply the main runtime building blocks. Javadoc additional dependencies and links serve documentation rather than establishing a gateway to another service. [pom.xml:L60-103](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L60-L103) [pom.xml:L229-240](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L229-L240)

The following collaboration uses ordinary Java calls. Stream wrappers import throwable-aware functional contracts, and reflective event binding imports method utilities. This design keeps utility integration inside the application instead of requiring a service bootstrap. [Streams](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/Streams.java#L77-L854) [EventUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventUtils.java#L35-L149)

```plantuml
@startuml
actor Application
package "commons-lang3" {
  component "Core operations" as Core
  component "Function contracts" as Function
  component "Stream wrappers" as Stream
  component "Event binding" as Event
  component "Method utilities" as Reflect
}
Application --> Core : Java calls
Stream --> Function : imports
Event --> Reflect : imports
@enduml
```

<a id="read-references-without-guessing-contracts"></a>

## Read references without guessing contracts

API tables preserve a complete first purpose sentence rather than ending a claim with an ellipsis. Linked type pages retain full class contracts and deprecation tags; member pages retain explicit signatures, parameters, returns and declared failures. Signatures use inline API notation, not standalone Java fences, and source-embedded historical pseudocode is not advertised as runnable.

Dependency diagrams show resolved explicit imports between production packages, not every runtime call or inherited dependency. Public and protected declarations form the reference surface; private and package-private helpers remain internal. Initializer subclasses, styles, listener interfaces, functional contracts and translators provide Java-level extension points rather than a plugin loader.

<a id="4-core-language-operations"></a>

# 4. Core language operations

<a id="overview"></a>

## Overview

<a id="choose-strings-arrays-and-guards"></a>

### Choose strings arrays and guards

The root package supplies everyday operations on strings, characters, arrays, objects and booleans. It also exposes ranges, enum helpers, random generation, class-loading tools, system-property access, serialization and resource closing. Start with the narrow operation you need: the package has no universal null or mutation policy. [Primary contract](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/StringUtils.java#L142-L9467)

**Package boundary:** `org.apache.commons.lang3`.

<a id="architecture"></a>

## Architecture

<a id="primitive-overload-selection"></a>

### Primitive overload selection

Static helpers keep common transformations at the call site, while configured string policies and appendable joiners let callers reuse choices. Primitive-array overloads avoid forcing every value through an object array. Keep an operation's copying behavior distinct from an in-place mutation when adapting a call. [Implementation context](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/StringUtils.java#L142-L9467)

```plantuml
@startuml
package "org.apache.commons.lang3" as Current
package "org.apache.commons.lang3.arch" as D0
Current --> D0 : imports
package "org.apache.commons.lang3.builder" as D1
Current --> D1 : imports
package "org.apache.commons.lang3.exception" as D2
Current --> D2 : imports
package "org.apache.commons.lang3.function" as D3
Current --> D3 : imports
package "org.apache.commons.lang3.math" as D4
Current --> D4 : imports
package "org.apache.commons.lang3.mutable" as D5
Current --> D5 : imports
package "org.apache.commons.lang3.stream" as D6
Current --> D6 : imports
package "org.apache.commons.lang3.text" as D7
Current --> D7 : imports
package "org.apache.commons.lang3.text.translate" as D8
Current --> D8 : imports
package "org.apache.commons.lang3.time" as D9
Current --> D9 : imports
@enduml
```

<a id="public-api"></a>

## Public API

Separate input checking, transformation and platform inspection when choosing a helper. The table covers the complete top-level surface, including legacy entry points whose type contracts carry deprecation guidance.

<a id="string-character-and-regex-tools"></a>

### String character and regex tools

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [AppendableJoiner](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/AppendableJoiner.java#L84-L313) | Joins an array or `Iterable` into an existing `Appendable` like a `StringBuilder`; with the goal for call sites to avoid creating intermediary Strings. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/AppendableJoiner.md) |
| [CharEncoding](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/CharEncoding.java#L44-L138) | Character encoding names required of every implementation of the Java platform. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/CharEncoding.md) |
| [CharSequenceUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/CharSequenceUtils.java#L26-L461) | Operations on `CharSequence` that are `null` safe. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/CharSequenceUtils.md) |
| [CharSet](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/CharSet.java#L40-L328) | A set of characters. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/CharSet.md) |
| [CharSetUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/CharSetUtils.java#L37-L257) | Operations on `CharSet` instances. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/CharSetUtils.md) |
| [CharUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/CharUtils.java#L36-L638) | Operations on char primitives and Character objects. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/CharUtils.md) |
| [RandomStringUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/RandomStringUtils.java#L81-L1080) | Generates random `String`s. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/RandomStringUtils.md) |
| [RegExUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/RegExUtils.java#L29-L791) | Helpers to process Strings using regular expressions. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/RegExUtils.md) |
| [StringEscapeUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/StringEscapeUtils.java#L46-L877) | Escapes and unescapes `String`s for Java, Java Script, HTML and XML. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/StringEscapeUtils.md) |
| [Strings](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/Strings.java#L32-L1478) | String operations where you choose case-sensitive `#CS` vs. case-insensitive `#CI` through a singleton instance. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/Strings.md) |
| [StringUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/StringUtils.java#L142-L9467) | Operations on `String` that are `null` safe. - IsEmpty/IsBlank - checks if a String contains text - Trim/Strip - removes leading and trailing whitespace - Equals/Compare - compares two strings in a null-safe manner - startsWith - check if a String starts with a prefix in a null-safe manner - endsWith - check if a String ends with a suffix in a null-safe manner - IndexOf/LastIndexOf/Contains - null-safe index-of checks - IndexOfAny/LastIndexOfAny/IndexOfAnyBut/LastIndexOfAnyBut - index-of any of a set of Strings - ContainsOnly/ContainsNone/ContainsAny - checks if String contains only/none/any of these characters - Substring/Left/Right/Mid - null-safe substring extractions - SubstringBefore/SubstringAfter/SubstringBetween - substring extraction relative to other strings - Split/Join - splits a String into an array of substrings and vice versa - Remove/Delete - removes part of a String - Replace/Overlay - Searches a String and replaces one String with another - Chomp/Chop - removes the last part of a String - AppendIfMissing - appends a suffix to the end of the String if not present - PrependIfMissing - prepends a prefix to the start of the String if not present - Wrap - wraps a String with a character or another String - WrapIfMissing - wraps a String only where the wrapping character or String is missing - Unwrap - removes matching wrapping characters or Strings from both ends of a String - LeftPad/RightPad/Center/Repeat - pads a String - UpperCase/LowerCase/SwapCase/Capitalize/Uncapitalize - changes the case of a String - CountMatches - counts the number of occurrences of one String in another - IsAlpha/IsNumeric/IsWhitespace/IsAsciiPrintable - checks the characters in a String - DefaultString - protects against a null input String - Rotate - rotate (circular shift) a String - Reverse/ReverseDelimited - reverses a String - Abbreviate - abbreviates a string using ellipses or another given String - Difference - compares Strings and reports on their differences - LevenshteinDistance - the number of changes needed to change one String into another The `StringUtils` class defines certain words related to String handling. - null - `null` - empty - a zero-length string (`""`) - space - the space character (`' '`, char 32) - whitespace - the characters defined by `Character#isWhitespace(char)` - trim - the characters <= 32 as in `String#trim()` `StringUtils` handles `null` input Strings quietly. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/StringUtils.md) |

<a id="array-conversion-and-bit-operations"></a>

### Array conversion and bit operations

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [ArrayFill](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ArrayFill.java#L30-L275) | Fills and returns arrays in the fluent style. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/ArrayFill.md) |
| [ArraySorter](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ArraySorter.java#L29-L171) | Sorts and returns arrays in the fluent style. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/ArraySorter.md) |
| [ArrayUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ArrayUtils.java#L61-L9848) | Operations on arrays, primitive arrays (like `int[]`) and primitive wrapper arrays (like `Integer[]`). | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/ArrayUtils.md) |
| [BitField](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/BitField.java#L73-L455) | Supports operations on bit-mapped fields. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/BitField.md) |
| [Conversion](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/Conversion.java#L62-L1412) | Static methods to convert a type into another, with endianness and bit ordering awareness. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/Conversion.md) |

<a id="values-validation-and-range-operations"></a>

### Values validation and range operations

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [AnnotationUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/AnnotationUtils.java#L53-L424) | Helper methods for working with `Annotation` instances. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/AnnotationUtils.md) |
| [BooleanUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/BooleanUtils.java#L41-L1258) | Operations on boolean primitives and Boolean objects. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/BooleanUtils.md) |
| [DoubleRange](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/DoubleRange.java#L29-L112) | Specializes `NumberRange` for `Double`s. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/DoubleRange.md) |
| [EnumUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/EnumUtils.java#L42-L516) | Provides methods for Java enums. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/EnumUtils.md) |
| [IntegerRange](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/IntegerRange.java#L31-L121) | Specializes `NumberRange` for `Integer`s. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/IntegerRange.md) |
| [LongRange](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/LongRange.java#L31-L122) | Specializes `NumberRange` for `Long`s. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/LongRange.md) |
| [NotImplementedException](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/NotImplementedException.java#L45-L138) | Thrown to indicate that a block of code has not been implemented. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/NotImplementedException.md) |
| [NumberRange](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/NumberRange.java#L31-L49) | Specializes `Range` for `Number`s. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/NumberRange.md) |
| [ObjectUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ObjectUtils.java#L62-L1348) | Operations on `Object`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/ObjectUtils.md) |
| [Range](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/Range.java#L41-L675) | An immutable range of objects from a minimum to maximum point inclusive. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/Range.md) |
| [Validate](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/Validate.java#L52-L1346) | This class assists in validating arguments. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/Validate.md) |

<a id="platform-resources-and-legacy-adapters"></a>

### Platform resources and legacy adapters

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [ArchUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ArchUtils.java#L33-L149) | Provides methods for identifying the architecture of the current JVM based on the `"os.arch"` system property. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/ArchUtils.md) |
| [AutoCloseables](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/AutoCloseables.java#L35-L146) | Static operations on `AutoCloseable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/AutoCloseables.md) |
| [ClassLoaderUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ClassLoaderUtils.java#L30-L90) | Helps work with `ClassLoader`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/ClassLoaderUtils.md) |
| [ClassPathUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ClassPathUtils.java#L31-L213) | Operations regarding the classpath. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/ClassPathUtils.md) |
| [ClassUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ClassUtils.java#L52-L1885) | Operates on classes without using reflection. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/ClassUtils.md) |
| [Functions](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/Functions.java#L75-L684) | This class provides utility functions, and classes for working with the `java.util.function` package, or more generally, with Java 8 lambdas. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/Functions.md) |
| [JavaVersion](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/JavaVersion.java#L27-L438) | Enumerates all known versions of the Java specification. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/JavaVersion.md) |
| [LocaleUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/LocaleUtils.java#L44-L478) | Operations to assist when working with a `Locale`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/LocaleUtils.md) |
| [RandomUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/RandomUtils.java#L71-L477) | Supplements the standard `Random` class. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/RandomUtils.md) |
| [RuntimeEnvironment](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/RuntimeEnvironment.java#L31-L147) | Helps query the runtime environment. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/RuntimeEnvironment.md) |
| [SerializationException](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/SerializationException.java#L32-L81) | Exception thrown when the Serialization process fails. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/SerializationException.md) |
| [SerializationUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/SerializationUtils.java#L56-L301) | Performs additional functionality for serialization. - Deep clone using serialization - Serialize managing finally and IOException - Deserialize managing finally and IOException This class throws exceptions for invalid `null` inputs. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/SerializationUtils.md) |
| [Streams](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/Streams.java#L71-L576) | Provides utility functions, and classes for working with the `java.util.stream` package, or more generally, with Java 8 lambdas. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/Streams.md) |
| [SystemProperties](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/SystemProperties.java#L35-L4282) | Accesses current System Property names and values. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/SystemProperties.md) |
| [SystemUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/SystemUtils.java#L37-L2504) | Helpers for `System`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/SystemUtils.md) |
| [ThreadUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ThreadUtils.java#L42-L543) | Helpers for `Thread` and `ThreadGroup`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/core/ThreadUtils.md) |

<a id="stringutils-isblank-contract"></a>

### StringUtils isBlank contract

[StringUtils.isBlank](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/StringUtils.java#L3607-L3615) — `public static boolean isBlank(final CharSequence cs)`

| Contract item | Exact source description |
|---|---|
| param | cs The CharSequence to check, may be null. |
| return | `true` if the CharSequence is null, empty or whitespace only. |

<a id="dependencies"></a>

## Dependencies

| Explicit import direction | Production packages |
|---|---|
| Outgoing | `org.apache.commons.lang3.arch`, `org.apache.commons.lang3.builder`, `org.apache.commons.lang3.exception`, `org.apache.commons.lang3.function`, `org.apache.commons.lang3.math`, `org.apache.commons.lang3.mutable`, `org.apache.commons.lang3.stream`, `org.apache.commons.lang3.text`, `org.apache.commons.lang3.text.translate`, `org.apache.commons.lang3.time` |
| Incoming | `org.apache.commons.lang3.builder`, `org.apache.commons.lang3.compare`, `org.apache.commons.lang3.concurrent`, `org.apache.commons.lang3.event`, `org.apache.commons.lang3.exception`, `org.apache.commons.lang3.math`, `org.apache.commons.lang3.mutable`, `org.apache.commons.lang3.reflect`, `org.apache.commons.lang3.stream`, `org.apache.commons.lang3.text`, `org.apache.commons.lang3.text.translate`, `org.apache.commons.lang3.time`, `org.apache.commons.lang3.util` |

**Import evidence:** [AnnotationUtils.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/AnnotationUtils.java#L1-L45), [AppendableJoiner.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/AppendableJoiner.java#L1-L45), [ArchUtils.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ArchUtils.java#L1-L45).

<a id="configuration"></a>

## Configuration

Choose null defaults, bounds, delimiters and case policy through method arguments or factories. JVM property helpers read the properties named by their APIs; serialization methods consume objects or streams rather than configuring a storage backend. [Relevant setup contracts](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/StringUtils.java#L142-L9467)

<a id="usage-examples"></a>

## Usage Examples

<a id="validate-blank-input"></a>

### Validate blank input

Check blankness and null-to-empty conversion separately so an absent value does not require a repeated guard at the call site. [StringUtils.isBlank](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/StringUtils.java#L3607-L3615)

**Program:** `CoreDemo` · **Expected stdout:** `true` · [Complete Java source](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/scripts/examples_iteration_3/CoreDemo.java)

```java
import org.apache.commons.lang3.StringUtils;

public final class CoreDemo {
    public static void main(String[] args) throws Exception {
        boolean missing = StringUtils.isBlank("  ");
        String safe = StringUtils.defaultString(null);
        if (!missing || !safe.isEmpty()) {
            throw new IllegalStateException("Unexpected defaults");
        }
        System.out.println(missing);
    }
}
```

<a id="customize-each-joined-element"></a>

### Customize each joined element

A custom appender controls element rendering without building an intermediate string for every joined value. The builder is the joiner's nested type, not the general builder interface. The two-argument lambda and complete class below compile as shown. [AppendableJoiner.Builder.setElementAppender](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/AppendableJoiner.java#L137-L140)

**Program:** `JoinerDemo` · **Expected stdout:** `[A,B]` · [Complete Java source](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/scripts/examples_iteration_3/JoinerDemo.java)

```java
import java.util.Locale;
import org.apache.commons.lang3.AppendableJoiner;

public final class JoinerDemo {
    public static void main(String[] args) throws Exception {
        AppendableJoiner<String> joiner = AppendableJoiner.<String>builder()
            .setPrefix("[").setSuffix("]").setDelimiter(",")
            .setElementAppender((target, value) ->
                target.append(value.toUpperCase(Locale.ROOT))).get();
        String result = joiner.join(new StringBuilder(), "a", "b").toString();
        if (!"[A,B]".equals(result)) {
            throw new IllegalStateException("Unexpected joining result");
        }
        System.out.println(result);
    }
}
```

<a id="insert-into-an-integer-array"></a>

### Insert into an integer array

Choose the primitive integer overload when the source is an `int[]`. This source link names that exact overload instead of selecting the first method called insert. The program checks the entire result array. [insert(int, int\[\], int...)](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ArrayUtils.java#L3402-L3421)

**Program:** `ArrayInsertDemo` · **Expected stdout:** `[1, 2, 3]` · [Complete Java source](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/scripts/examples_iteration_3/ArrayInsertDemo.java)

```java
import java.util.Arrays;
import org.apache.commons.lang3.ArrayUtils;

public final class ArrayInsertDemo {
    public static void main(String[] args) throws Exception {
        int[] original = {1, 3};
        int[] result = ArrayUtils.insert(1, original, 2);
        if (!Arrays.equals(result, new int[] {1, 2, 3})) {
            throw new IllegalStateException("Unexpected integer insertion");
        }
        System.out.println(Arrays.toString(result));
    }
}
```

<a id="5-processor-architecture-model"></a>

# 5. Processor architecture model

<a id="overview-2"></a>

## Overview

<a id="represent-architecture-without-host-assumptions"></a>

### Represent architecture without host assumptions

The architecture package models processor bit width and family. The root architecture helper uses it to interpret operating-system architecture names. Use an explicit model when testing a branch that should not depend on the machine running the test. [Primary contract](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253)

**Package boundary:** `org.apache.commons.lang3.arch`.

<a id="architecture-2"></a>

## Architecture

<a id="processor-value-construction"></a>

### Processor value construction

A processor combines architecture and type enums, then exposes predicates over that pair. This separates the value model from the root package's name-to-model lookup. It does not probe individual hardware instructions. [Implementation context](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253)

```plantuml
@startuml
package "org.apache.commons.lang3.arch" as Current
package "Java platform" as Platform
Current --> Platform : platform types
@enduml
```

<a id="public-api-2"></a>

## Public API

Choose the processor value for a small, explicit representation of architecture. Its nested enums define the accepted model values and have their own linked contracts.

<a id="architecture-value-contracts"></a>

### Architecture value contracts

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [Processor](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253) | Represents a microprocessor and defines some properties like architecture and type. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/arch/Processor.md) |

<a id="processor-is64bit-contract"></a>

### Processor is64Bit contract

[Processor.is64Bit](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/arch/Processor.java#L195-L197) — `public boolean is64Bit()`

| Contract item | Exact source description |
|---|---|
| return | `true`, if [Processor](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253) is [Arch#BIT_64](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/arch/Processor.java#L47-L47), else `false`. |

<a id="dependencies-2"></a>

## Dependencies

| Explicit import direction | Production packages |
|---|---|
| Outgoing | No cross-package production type import |
| Incoming | `org.apache.commons.lang3` |

<a id="configuration-2"></a>

## Configuration

Pass architecture and processor type to the constructor. Host detection is a separate choice in the root helper, which documents its use of the JVM's operating-system architecture property. [Relevant setup contracts](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253)

<a id="usage-examples-2"></a>

## Usage Examples

<a id="check-an-explicit-processor"></a>

### Check an explicit processor

Construct a 64-bit x86 model explicitly so this check does not change with the host running it. [Processor.is64Bit](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/arch/Processor.java#L195-L197)

**Program:** `ArchitectureDemo` · **Expected stdout:** `true` · [Complete Java source](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/scripts/examples_iteration_3/ArchitectureDemo.java)

```java
import org.apache.commons.lang3.arch.Processor;

public final class ArchitectureDemo {
    public static void main(String[] args) throws Exception {
        Processor processor = new Processor(
            Processor.Arch.BIT_64, Processor.Type.X86);
        boolean wide = processor.is64Bit();
        if (!wide) {
            throw new IllegalStateException("Expected 64-bit model");
        }
        System.out.println(wide);
    }
}
```

<a id="6-object-methods-and-differences"></a>

# 6. Object methods and differences

<a id="overview-3"></a>

## Overview

<a id="select-fields-for-object-contracts"></a>

### Select fields for object contracts

Builder classes help implement equality, hash codes, ordering, string descriptions and object differences. Select explicit fields when reviewability matters; choose reflection only after considering access and traversal. Builder instances accumulate state and the package does not promise thread safety. [Primary contract](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java#L110-L1180)

**Package boundary:** `org.apache.commons.lang3.builder`.

<a id="architecture-3"></a>

## Architecture

<a id="explicit-and-reflective-tradeoffs"></a>

### Explicit and reflective tradeoffs

Append-based builders compute a result from caller-selected values. Reflection variants inspect fields, styles control rendering, and difference builders retain comparisons between two objects. The explicit path avoids reflective field discovery and makes the chosen object contract visible. [Implementation context](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java#L110-L1180)

```plantuml
@startuml
package "org.apache.commons.lang3.builder" as Current
package "org.apache.commons.lang3" as D0
Current --> D0 : imports
package "org.apache.commons.lang3.function" as D1
Current --> D1 : imports
package "org.apache.commons.lang3.mutable" as D2
Current --> D2 : imports
package "org.apache.commons.lang3.reflect" as D3
Current --> D3 : imports
package "org.apache.commons.lang3.stream" as D4
Current --> D4 : imports
package "org.apache.commons.lang3.tuple" as D5
Current --> D5 : imports
@enduml
```

<a id="public-api-3"></a>

## Public API

Match the operation to the object method you are implementing, then check its style or exclusion policy. Difference results are separate from equality checks: they report selected changes rather than merely returning a boolean.

<a id="object-contract-builder-choices"></a>

### Object contract builder choices

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [AbstractReflection](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/AbstractReflection.java#L38-L217) | Abstracts reflection access for reflection-based classes in this package. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/builder/AbstractReflection.md) |
| [AbstractSupplier](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/AbstractSupplier.java#L30-L55) | Abstracts supplying an instance of `T`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/builder/AbstractSupplier.md) |
| [Builder](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/Builder.java#L75-L85) | The Builder interface is designed to designate a class as a builder object in the Builder design pattern. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/builder/Builder.md) |
| [CompareToBuilder](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java#L118-L1030) | Assists in implementing `Comparable#compareTo(Object)` methods. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/builder/CompareToBuilder.md) |
| [Diff](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/Diff.java#L36-L108) | A `Diff` contains the differences between two `Diffable` class fields. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/builder/Diff.md) |
| [Diffable](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/Diffable.java#L44-L56) | `Diffable` classes can be compared with other objects for differences. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/builder/Diffable.md) |
| [DiffBuilder](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/DiffBuilder.java#L75-L630) | Assists in implementing `Diffable#diff(Object)` methods. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/builder/DiffBuilder.md) |
| [DiffExclude](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/DiffExclude.java#L30-L34) | Excludes a field from being used by the `ReflectionDiffBuilder`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/builder/DiffExclude.md) |
| [DiffResult](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/DiffResult.java#L39-L195) | A `DiffResult` contains a collection of the differences between two `Diffable` objects. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/builder/DiffResult.md) |
| [EqualsBuilder](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L110-L1172) | Assists in implementing `Object#equals(Object)` methods. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/builder/EqualsBuilder.md) |
| [EqualsExclude](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/EqualsExclude.java#L30-L34) | Excludes a field from being used by the various `reflectionEquals` methods defined on `EqualsBuilder`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/builder/EqualsExclude.md) |
| [HashCodeBuilder](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/HashCodeBuilder.java#L110-L1012) | Assists in implementing `Object#hashCode()` methods. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/builder/HashCodeBuilder.md) |
| [HashCodeExclude](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/HashCodeExclude.java#L30-L34) | Exclude a field from being used by the various `reflectionHashcode` methods defined on `HashCodeBuilder`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/builder/HashCodeExclude.md) |
| [MultilineRecursiveToStringStyle](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/MultilineRecursiveToStringStyle.java#L67-L217) | Works with `ToStringBuilder` to create a "deep" `toString`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/builder/MultilineRecursiveToStringStyle.md) |
| [RecursiveToStringStyle](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/RecursiveToStringStyle.java#L64-L230) | Works with `ToStringBuilder` to create a "deep" `toString`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/builder/RecursiveToStringStyle.md) |
| [ReflectionDiffBuilder](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ReflectionDiffBuilder.java#L82-L345) | Assists in implementing `Diffable#diff(Object)` methods. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/builder/ReflectionDiffBuilder.md) |
| [ReflectionToStringBuilder](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ReflectionToStringBuilder.java#L100-L853) | Assists in implementing `Object#toString()` methods using reflection. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/builder/ReflectionToStringBuilder.md) |
| [StandardToStringStyle](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/StandardToStringStyle.java#L36-L560) | Works with `ToStringBuilder` to create a `toString`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/builder/StandardToStringStyle.md) |
| [ToStringBuilder](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java#L110-L1180) | Assists in implementing `Object#toString()` methods. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/builder/ToStringBuilder.md) |
| [ToStringExclude](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ToStringExclude.java#L30-L34) | Excludes a field from being used by the `ReflectionToStringBuilder`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/builder/ToStringExclude.md) |
| [ToStringStyle](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ToStringStyle.java#L75-L2614) | Controls `String` formatting for `ToStringBuilder`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/builder/ToStringStyle.md) |
| [ToStringSummary](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ToStringSummary.java#L36-L40) | Use this annotation on the fields to get the summary instead of the detailed information when using `ReflectionToStringBuilder`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/builder/ToStringSummary.md) |

<a id="tostringbuilder-append-contract"></a>

### ToStringBuilder append contract

[ToStringBuilder.append](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java#L890-L892) — `public ToStringBuilder append(final String fieldName, final Object obj)`

| Contract item | Exact source description |
|---|---|
| param | fieldName The field name |
| param | obj The value to add to the `toString` |
| return | `this` instance. |

<a id="dependencies-3"></a>

## Dependencies

| Explicit import direction | Production packages |
|---|---|
| Outgoing | `org.apache.commons.lang3`, `org.apache.commons.lang3.function`, `org.apache.commons.lang3.mutable`, `org.apache.commons.lang3.reflect`, `org.apache.commons.lang3.stream`, `org.apache.commons.lang3.tuple` |
| Incoming | `org.apache.commons.lang3`, `org.apache.commons.lang3.concurrent`, `org.apache.commons.lang3.concurrent.locks`, `org.apache.commons.lang3.reflect`, `org.apache.commons.lang3.text`, `org.apache.commons.lang3.tuple` |

**Import evidence:** [AbstractReflection.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/AbstractReflection.java#L1-L45), [AbstractSupplier.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/AbstractSupplier.java#L1-L45), [CompareToBuilder.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java#L1-L45).

<a id="configuration-3"></a>

## Configuration

Set field selections, styles and reflection exclusions through constructors, builders and append calls. Reflection access depends on the application's permissions and module boundaries; do not copy test-only JVM opens into every consumer. [Relevant setup contracts](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java#L110-L1180)

<a id="usage-examples-3"></a>

## Usage Examples

<a id="render-selected-diagnostic-fields"></a>

### Render selected diagnostic fields

Check the selected field text rather than the identity-dependent prefix so the result remains stable across runs. [ToStringBuilder.append](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java#L890-L892)

**Program:** `BuilderDemo` · **Expected stdout:** `true` · [Complete Java source](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/scripts/examples_iteration_3/BuilderDemo.java)

```java
import org.apache.commons.lang3.builder.ToStringBuilder;

public final class BuilderDemo {
    public static void main(String[] args) throws Exception {
        Object subject = new Object();
        String text = new ToStringBuilder(subject)
            .append("name", "Ada").toString();
        if (!text.contains("name=Ada")) {
            throw new IllegalStateException("Missing field");
        }
        System.out.println(text.contains("name=Ada"));
    }
}
```

<a id="7-comparable-decisions-and-predicates"></a>

# 7. Comparable decisions and predicates

<a id="overview-4"></a>

## Overview

<a id="make-comparison-boundaries-readable"></a>

### Make comparison boundaries readable

Comparison utilities turn Comparable results into relational checks and reusable predicates. They help make strict and inclusive boundaries visible in calling code. The object-to-string comparator is a separate ordering policy, not a replacement for a domain's natural order. [Primary contract](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L36-L250)

**Package boundary:** `org.apache.commons.lang3.compare`.

<a id="architecture-4"></a>

## Architecture

<a id="operand-and-predicate-roles"></a>

### Operand and predicate roles

The fluent check builder retains an operand and exposes boolean comparisons. Predicate factories capture bounds for later testing, while the comparator compares string representations. Keeping those roles separate helps avoid accidentally changing ordering semantics. [Implementation context](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L36-L250)

```plantuml
@startuml
package "org.apache.commons.lang3.compare" as Current
package "org.apache.commons.lang3" as D0
Current --> D0 : imports
@enduml
```

<a id="public-api-4"></a>

## Public API

Choose fluent checks for one decision and predicate factories for repeated filtering. Consult the specific operation before assuming that equality or reversed bounds behave as you intend.

<a id="relational-operation-choices"></a>

### Relational operation choices

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [ComparableUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L36-L250) | Helper translating `Comparable#compareTo` results to booleans. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/compare/ComparableUtils.md) |
| [ObjectToStringComparator](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/compare/ObjectToStringComparator.java#L30-L79) | Compares Object's `Object#toString()` values. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/compare/ObjectToStringComparator.md) |

<a id="comparableutils-is-contract"></a>

### ComparableUtils is contract

[ComparableUtils.is](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L186-L188) — `public static <A extends Comparable<A>> ComparableCheckBuilder<A> is(final A a)`

| Contract item | Exact source description |
|---|---|
| param | a base object in the further comparison |
| param | type parameter A type of the base object |
| return | A builder object with further methods |

<a id="dependencies-4"></a>

## Dependencies

| Explicit import direction | Production packages |
|---|---|
| Outgoing | `org.apache.commons.lang3` |
| Incoming | No cross-package production type import |

**Import evidence:** [ComparableUtils.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L1-L45), [ObjectToStringComparator.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/compare/ObjectToStringComparator.java#L1-L45).

<a id="configuration-4"></a>

## Configuration

Supply operands and predicate bounds directly in Java. There is no process-wide comparison mode in this package's public surface. [Relevant setup contracts](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L36-L250)

<a id="usage-examples-4"></a>

## Usage Examples

<a id="test-a-strict-boundary"></a>

### Test a strict boundary

Test both a smaller value and equality at the limit to distinguish strict comparison from an inclusive boundary. [ComparableUtils.is](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L186-L188)

**Program:** `CompareDemo` · **Expected stdout:** `true` · [Complete Java source](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/scripts/examples_iteration_3/CompareDemo.java)

```java
import org.apache.commons.lang3.compare.ComparableUtils;

public final class CompareDemo {
    public static void main(String[] args) throws Exception {
        boolean beforeLimit = ComparableUtils.is(3).lessThan(5);
        boolean atLimit = ComparableUtils.is(5).lessThan(5);
        if (!beforeLimit || atLimit) {
            throw new IllegalStateException("Unexpected boundary");
        }
        System.out.println(beforeLimit);
    }
}
```

<a id="8-concurrent-work-and-initialization"></a>

# 8. Concurrent work and initialization

<a id="overview-5"></a>

## Overview

<a id="coordinate-creation-completion-and-limits"></a>

### Coordinate creation completion and limits

This package coordinates work inside one JVM: deferred initialization, background tasks, futures, memoization, circuit breaking and timed permit limits. Choose the helper for the resource or state transition you need to control. It does not provide a remote cache or distributed lock. [Primary contract](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L170)

**Package boundary:** `org.apache.commons.lang3.concurrent`.

<a id="architecture-5"></a>

## Architecture

<a id="future-publication-and-failure-retention"></a>

### Future publication and failure retention

Initializers control publication, futures expose completion, and breakers and semaphores hold policy state. Memoization installs one future per input key so concurrent callers can share work without running that calculation under a map lock. Failure retention and capacity are separate concerns. [Implementation context](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L170)

```plantuml
@startuml
package "org.apache.commons.lang3.concurrent" as Current
package "org.apache.commons.lang3" as D0
Current --> D0 : imports
package "org.apache.commons.lang3.builder" as D1
Current --> D1 : imports
package "org.apache.commons.lang3.exception" as D2
Current --> D2 : imports
package "org.apache.commons.lang3.function" as D3
Current --> D3 : imports
@enduml
```

<a id="publish-then-await-a-future"></a>

### Publish then await a future

A memoizer caller looks up the future, installs a task with `putIfAbsent` if needed, and runs a winning task outside map locks. Other callers wait on that future. Cancellation removes the entry and retries; a computation failure removes it only with recalculate enabled, then propagates the laundered cause. [src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java:L132-168](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L132-L168)

```plantuml
@startuml
start
repeat
  :Look up future;
  if (Missing?) then (yes)
    :Create task and putIfAbsent;
    if (Installed here?) then (yes)
      :Run outside map locks;
    endif
  endif
  :Get result;
  if (Cancelled?) then (yes)
    :Remove matching entry;
  else (no)
    if (Computation failed?) then (yes)
      if (recalculate?) then (yes)
        :Remove matching entry;
      endif
      :Throw laundered cause;
      stop
    else (no)
      :Return result;
      stop
    endif
  endif
repeat while (Retry after cancellation?) is (yes)
stop
@enduml
```

<a id="public-api-5"></a>

## Public API

Select an initializer for creation, a future wrapper for completion, or a limit/breaker for admission decisions. Read lifecycle and exception contracts before sharing an instance or supplying an executor.

<a id="initializer-creation-and-publication-contracts"></a>

### Initializer creation and publication contracts

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [AbstractConcurrentInitializer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/AbstractConcurrentInitializer.java#L34-L204) | Abstracts and defines operations for `ConcurrentInitializer` implementations. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/AbstractConcurrentInitializer.md) |
| [AtomicInitializer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/AtomicInitializer.java#L68-L171) | A specialized implementation of the `ConcurrentInitializer` interface based on an `AtomicReference` variable. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/AtomicInitializer.md) |
| [AtomicSafeInitializer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/AtomicSafeInitializer.java#L59-L173) | A specialized `ConcurrentInitializer` implementation which is similar to `AtomicInitializer`, but ensures that the `#initialize()` method is called only once. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/AtomicSafeInitializer.md) |
| [BackgroundInitializer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/BackgroundInitializer.java#L88-L411) | A class that allows complex initialization operations in a background task. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/BackgroundInitializer.md) |
| [CallableBackgroundInitializer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/CallableBackgroundInitializer.java#L67-L127) | A specialized `BackgroundInitializer` implementation that wraps a `Callable` object. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/CallableBackgroundInitializer.md) |
| [ConcurrentInitializer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/ConcurrentInitializer.java#L43-L45) | Defines the thread-safe initialization of objects. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/ConcurrentInitializer.md) |
| [ConstantInitializer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/ConstantInitializer.java#L39-L135) | A very simple implementation of the `ConcurrentInitializer` interface which always returns the same object. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/ConstantInitializer.md) |
| [LazyInitializer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L72-L176) | This class provides a generic implementation of the lazy initialization pattern. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/LazyInitializer.md) |
| [MultiBackgroundInitializer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/MultiBackgroundInitializer.java#L96-L362) | A specialized `BackgroundInitializer` implementation that can deal with multiple background initialization tasks. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/MultiBackgroundInitializer.md) |

<a id="admission-limits-and-circuit-state"></a>

### Admission limits and circuit state

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [AbstractCircuitBreaker](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/AbstractCircuitBreaker.java#L29-L175) | Base class for circuit breakers. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/AbstractCircuitBreaker.md) |
| [CircuitBreaker](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/CircuitBreaker.java#L41-L94) | An interface describing a Circuit Breaker component. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/CircuitBreaker.md) |
| [CircuitBreakingException](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/CircuitBreakingException.java#L25-L66) | An exception class used for reporting runtime error conditions related to circuit breakers. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/CircuitBreakingException.md) |
| [EventCountCircuitBreaker](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/EventCountCircuitBreaker.java#L139-L596) | A simple implementation of the Circuit Breaker pattern that counts specific events. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/EventCountCircuitBreaker.md) |
| [ThresholdCircuitBreaker](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/ThresholdCircuitBreaker.java#L55-L147) | A simple implementation of the Circuit Breaker pattern that opens if the requested increment amount is greater than a given threshold. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/ThresholdCircuitBreaker.md) |
| [TimedSemaphore](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/TimedSemaphore.java#L115-L543) | A specialized semaphore implementation that provides a number of permits in a given time frame. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/TimedSemaphore.md) |

<a id="futures-computations-and-supporting-types"></a>

### Futures computations and supporting types

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [AbstractFutureProxy](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/AbstractFutureProxy.java#L31-L78) | Proxies to a `Future` for subclassing. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/AbstractFutureProxy.md) |
| [BasicThreadFactory](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/BasicThreadFactory.java#L90-L402) | An implementation of the `ThreadFactory` interface that provides some configuration options for the threads it creates. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/BasicThreadFactory.md) |
| [Computable](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/Computable.java#L37-L49) | Definition of an interface for a wrapper around a calculation that takes a single parameter and returns a result. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/Computable.md) |
| [ConcurrentException](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/ConcurrentException.java#L32-L78) | An exception class used for reporting error conditions related to accessing data of background tasks. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/ConcurrentException.md) |
| [ConcurrentRuntimeException](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/ConcurrentRuntimeException.java#L34-L70) | An exception class used for reporting runtime error conditions related to accessing data of background tasks. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/ConcurrentRuntimeException.md) |
| [ConcurrentUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/ConcurrentUtils.java#L33-L358) | A utility class providing functionality related to the package. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/ConcurrentUtils.md) |
| [FutureTasks](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/FutureTasks.java#L27-L45) | Consists of utility methods that work with `FutureTask`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/FutureTasks.md) |
| [Memoizer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L170) | Definition of an interface for a wrapper around a calculation that takes a single parameter and returns a result. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/Memoizer.md) |
| [UncheckedExecutionException](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/UncheckedExecutionException.java#L28-L42) | Unchecked `ExecutionException`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/UncheckedExecutionException.md) |
| [UncheckedFuture](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/UncheckedFuture.java#L38-L100) | An `Future` that throws unchecked instead checked exceptions. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/UncheckedFuture.md) |
| [UncheckedTimeoutException](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/UncheckedTimeoutException.java#L28-L42) | Unchecked `TimeoutException`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/UncheckedTimeoutException.md) |

<a id="memoizer-compute-contract"></a>

### Memoizer compute contract

[Memoizer.compute](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L132-L158) — `@Override public O compute(final I arg) throws InterruptedException`

| Contract item | Exact source description |
|---|---|
| param | arg The argument for the calculation |
| return | The result of the calculation |
| throws | InterruptedException Thrown if the calculation is interrupted. |

<a id="dependencies-5"></a>

## Dependencies

| Explicit import direction | Production packages |
|---|---|
| Outgoing | `org.apache.commons.lang3`, `org.apache.commons.lang3.builder`, `org.apache.commons.lang3.exception`, `org.apache.commons.lang3.function` |
| Incoming | No cross-package production type import |

**Import evidence:** [AbstractCircuitBreaker.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/AbstractCircuitBreaker.java#L1-L45), [AbstractConcurrentInitializer.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/AbstractConcurrentInitializer.java#L1-L45), [AbstractFutureProxy.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/AbstractFutureProxy.java#L1-L45).

<a id="configuration-5"></a>

## Configuration

Set suppliers, executors, thresholds and time periods on the chosen helper. Memoizer's recalculate flag changes failed-entry retention but does not add eviction; shut down a timed semaphore when its lifecycle ends. [Relevant setup contracts](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L170)

<a id="usage-examples-5"></a>

## Usage Examples

<a id="verify-one-cached-calculation"></a>

### Verify one cached calculation

Call the same key twice and count the underlying calculation to confirm that the cached future prevents repeated work. [Memoizer.compute](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L132-L158)

**Program:** `ConcurrentDemo` · **Expected stdout:** `1` · [Complete Java source](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/scripts/examples_iteration_3/ConcurrentDemo.java)

```java
import java.util.concurrent.atomic.AtomicInteger;
import java.util.function.Function;
import org.apache.commons.lang3.concurrent.Memoizer;

public final class ConcurrentDemo {
    public static void main(String[] args) throws Exception {
        AtomicInteger calls = new AtomicInteger();
        Function<String, Integer> calculation = value -> {
            calls.incrementAndGet();
            return value.length();
        };
        Memoizer<String, Integer> cache = new Memoizer<>(calculation);
        int first = cache.compute("hello");
        int second = cache.compute("hello");
        if (first != 5 || second != 5 || calls.get() != 1) {
            throw new IllegalStateException("Computation was not shared");
        }
        System.out.println(calls.get());
    }
}
```

<a id="9-lock-visitors-for-shared-objects"></a>

# 9. Lock visitors for shared objects

<a id="overview-6"></a>

## Overview

<a id="keep-access-inside-a-lock-protocol"></a>

### Keep access inside a lock protocol

Locking visitors associate a value with a lock and run callbacks under that lock. They make read/write access explicit at each call site. Protection still depends on callers not bypassing the visitor through another reference to the raw value. [Primary contract](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L137-L706)

**Package boundary:** `org.apache.commons.lang3.concurrent.locks`.

<a id="architecture-6"></a>

## Architecture

<a id="lock-selection-and-callback-execution"></a>

### Lock selection and callback execution

The visitor combines the monitor and visitor patterns with failable consumers and functions. A reentrant visitor uses an exclusive lock for both read and write operations; read/write and stamped variants follow their underlying lock semantics. Choose the lock for the access pattern, not merely for the name of the callback method. [Implementation context](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L137-L706)

```plantuml
@startuml
package "org.apache.commons.lang3.concurrent.locks" as Current
package "org.apache.commons.lang3.builder" as D0
Current --> D0 : imports
package "org.apache.commons.lang3.function" as D1
Current --> D1 : imports
@enduml
```

<a id="public-api-6"></a>

## Public API

Start with a visitor factory, then choose a consumer for side effects or a function for a returned value. The accessible nested visitor types define the concrete read/write operations.

<a id="locked-callback-contracts"></a>

### Locked callback contracts

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [LockingVisitors](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L137-L706) | Combines the monitor and visitor pattern to work with `Lock`s as an alternative to synchronization. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/concurrent/locks/LockingVisitors.md) |

<a id="lockingvisitors-reentrantlockvisitor-contract"></a>

### LockingVisitors reentrantLockVisitor contract

[LockingVisitors.reentrantLockVisitor](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L668-L670) — `public static <O> ReentrantLockVisitor<O> reentrantLockVisitor(final O object)`

| Contract item | Exact source description |
|---|---|
| param | type parameter O The type of the object to protect. |
| param | object The object to protect. |
| return | A new [ReentrantLockVisitor](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L492-L557). |

<a id="dependencies-6"></a>

## Dependencies

| Explicit import direction | Production packages |
|---|---|
| Outgoing | `org.apache.commons.lang3.builder`, `org.apache.commons.lang3.function` |
| Incoming | No cross-package production type import |

**Import evidence:** [LockingVisitors.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L1-L45).

<a id="configuration-6"></a>

## Configuration

Choose a supplied or factory-created lock and keep shared reads and writes within the same protocol. A read callback permits concurrent readers only if the underlying lock does. [Relevant setup contracts](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L137-L706)

<a id="usage-examples-6"></a>

## Usage Examples

<a id="read-after-a-protected-write"></a>

### Read after a protected write

Use the same visitor for the write and read so both operations follow one access protocol. [LockingVisitors.reentrantLockVisitor](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L668-L670)

**Program:** `LocksDemo` · **Expected stdout:** `hello` · [Complete Java source](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/scripts/examples_iteration_3/LocksDemo.java)

```java
import org.apache.commons.lang3.concurrent.locks.LockingVisitors;

public final class LocksDemo {
    public static void main(String[] args) throws Exception {
        LockingVisitors.ReentrantLockVisitor<StringBuilder> visitor =
            LockingVisitors.reentrantLockVisitor(new StringBuilder());
        visitor.acceptWriteLocked(value -> value.append("hello"));
        String result = visitor.applyReadLocked(StringBuilder::toString);
        if (!"hello".equals(result)) {
            throw new IllegalStateException("Unexpected value");
        }
        System.out.println(result);
    }
}
```

<a id="10-event-listeners-and-dispatch"></a>

# 10. Event listeners and dispatch

<a id="overview-7"></a>

## Overview

<a id="register-before-delivering-local-events"></a>

### Register before delivering local events

Event utilities manage Java listener registrations and bind event sources to target methods. Delivery consists of local interface calls, not a queue or network transport. Choose listener support when the event interface already describes the payload your callers need. [Primary contract](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L68-L364)

**Package boundary:** `org.apache.commons.lang3.event`.

<a id="architecture-7"></a>

## Architecture

<a id="proxy-dispatch-and-registration-state"></a>

### Proxy dispatch and registration state

Listener support holds registrations and returns a dynamic proxy from its fire method. The invocation handler calls each registered listener; event binding uses reflection helpers to connect methods. This avoids writing a forwarding loop for every listener interface. [Implementation context](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L68-L364)

```plantuml
@startuml
package "org.apache.commons.lang3.event" as Current
package "org.apache.commons.lang3" as D0
Current --> D0 : imports
package "org.apache.commons.lang3.exception" as D1
Current --> D1 : imports
package "org.apache.commons.lang3.function" as D2
Current --> D2 : imports
package "org.apache.commons.lang3.reflect" as D3
Current --> D3 : imports
@enduml
```

<a id="trace-one-listener-callback"></a>

### Trace one listener callback

The proxy path is synchronous interface dispatch. The invocation handler iterates registrations and invokes the requested listener method, rather than handing the event to an external message system. [src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java:L73-140](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L73-L140)

```plantuml
@startuml
actor Caller
participant EventListenerSupport as Support
participant Proxy
participant Listener
Caller -> Support : fire()
Support --> Caller : interface proxy
Caller -> Proxy : propertyChange(event)
loop registered listeners
Proxy -> Listener : invoke method(event)
end
@enduml
```

<a id="public-api-7"></a>

## Public API

Use listener support for registration and dispatch, or event utilities for reflective binding. Check duplicate-registration and serialization rules when listener identity or persistence matters.

<a id="listener-management-contracts"></a>

### Listener management contracts

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [EventListenerSupport](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L68-L364) | Manages a list of event listeners of a given generic type. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/event/EventListenerSupport.md) |
| [EventUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventUtils.java#L35-L149) | Provides some useful event-based utility methods. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/event/EventUtils.md) |

<a id="eventlistenersupport-create-contract"></a>

### EventListenerSupport create contract

[EventListenerSupport.create](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L154-L156) — `public static <T> EventListenerSupport<T> create(final Class<T> listenerInterface)`

| Contract item | Exact source description |
|---|---|
| param | type parameter T The type of the listener interface |
| param | listenerInterface The type of listener interface that will receive events posted using this class. |
| return | An EventListenerSupport object which supports the specified listener type. |
| throws | NullPointerException Thrown if `listenerInterface` is `null`. |
| throws | IllegalArgumentException Thrown if `listenerInterface` is not an interface. |

<a id="dependencies-7"></a>

## Dependencies

| Explicit import direction | Production packages |
|---|---|
| Outgoing | `org.apache.commons.lang3`, `org.apache.commons.lang3.exception`, `org.apache.commons.lang3.function`, `org.apache.commons.lang3.reflect` |
| Incoming | No cross-package production type import |

**Import evidence:** [EventListenerSupport.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L1-L45), [EventUtils.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventUtils.java#L1-L45).

<a id="configuration-7"></a>

## Configuration

Provide the listener interface and optionally a class loader. Registration overloads control duplicates; the class contract explains that serialization omits listeners that cannot be serialized. [Relevant setup contracts](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L68-L364)

<a id="usage-examples-7"></a>

## Usage Examples

<a id="assert-listener-receipt"></a>

### Assert listener receipt

Capture the delivered property name, check that the listener actually received it, then print the captured value. [EventListenerSupport.create](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L154-L156)

**Program:** `EventDemo` · **Expected stdout:** `name` · [Complete Java source](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/scripts/examples_iteration_3/EventDemo.java)

```java
import java.beans.PropertyChangeEvent;
import java.beans.PropertyChangeListener;
import java.util.concurrent.atomic.AtomicReference;
import org.apache.commons.lang3.event.EventListenerSupport;

public final class EventDemo {
    public static void main(String[] args) throws Exception {
        AtomicReference<String> received = new AtomicReference<>();
        EventListenerSupport<PropertyChangeListener> listeners =
            EventListenerSupport.create(PropertyChangeListener.class);
        listeners.addListener(event -> received.set(event.getPropertyName()));
        listeners.fire().propertyChange(new PropertyChangeEvent(
            listeners, "name", "old", "new"));
        if (!"name".equals(received.get())) {
            throw new IllegalStateException("Listener did not receive the event");
        }
        System.out.println(received.get());
    }
}
```

<a id="11-failure-context-and-cause-inspection"></a>

# 11. Failure context and cause inspection

<a id="overview-8"></a>

## Overview

<a id="attach-diagnostic-state-to-failures"></a>

### Attach diagnostic state to failures

Contextual exceptions attach labeled values to a failure so callers can inspect relevant state. Exception utilities handle cause chains, messages and stack traces, while unchecked wrappers adapt selected failures. These types do not configure a logging system. [Primary contract](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ContextedRuntimeException.java#L88-L257)

**Package boundary:** `org.apache.commons.lang3.exception`.

<a id="architecture-8"></a>

## Architecture

<a id="context-storage-and-exception-wrappers"></a>

### Context storage and exception wrappers

The context interface separates labeled values from the exception classes that expose them. A default context stores entries, and checked or runtime contextual exceptions delegate context operations. Keeping this state with the failure avoids a separate side channel for the caller. [Implementation context](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ContextedRuntimeException.java#L88-L257)

```plantuml
@startuml
package "org.apache.commons.lang3.exception" as Current
package "org.apache.commons.lang3" as D0
Current --> D0 : imports
package "org.apache.commons.lang3.reflect" as D1
Current --> D1 : imports
package "org.apache.commons.lang3.tuple" as D2
Current --> D2 : imports
package "org.apache.commons.lang3.util" as D3
Current --> D3 : imports
@enduml
```

<a id="public-api-8"></a>

## Public API

Choose contextual exceptions when extra values matter and static exception helpers when examining an existing throwable. Wrapper names express which checked failure they adapt; inspect their exact constructor and propagation contracts.

<a id="throwable-and-context-choices"></a>

### Throwable and context choices

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [CloneFailedException](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/CloneFailedException.java#L25-L56) | Exception thrown when a clone cannot be created. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/exception/CloneFailedException.md) |
| [ContextedException](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L88-L256) | An exception that provides an easy and safe way to add contextual information. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/exception/ContextedException.md) |
| [ContextedRuntimeException](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ContextedRuntimeException.java#L88-L257) | A runtime exception that provides an easy and safe way to add contextual information. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/exception/ContextedRuntimeException.md) |
| [DefaultExceptionContext](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/DefaultExceptionContext.java#L42-L150) | Default implementation of the context storing the label-value pairs for contexted exceptions. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/exception/DefaultExceptionContext.md) |
| [ExceptionContext](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ExceptionContext.java#L36-L103) | Allows the storage and retrieval of contextual information based on label-value pairs for exceptions. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/exception/ExceptionContext.md) |
| [ExceptionUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java#L45-L1127) | Provides utilities for manipulating and examining `Throwable` objects. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/exception/ExceptionUtils.md) |
| [UncheckedException](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/UncheckedException.java#L27-L41) | Abstracts the concept of wrapping a checked exception as unchecked. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/exception/UncheckedException.md) |
| [UncheckedIllegalAccessException](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/UncheckedIllegalAccessException.java#L25-L39) | Unchecked `IllegalAccessException`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/exception/UncheckedIllegalAccessException.md) |
| [UncheckedInterruptedException](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/UncheckedInterruptedException.java#L24-L38) | Unchecked `InterruptedException`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/exception/UncheckedInterruptedException.md) |
| [UncheckedReflectiveOperationException](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/UncheckedReflectiveOperationException.java#L24-L38) | Unchecked `ReflectiveOperationException`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/exception/UncheckedReflectiveOperationException.md) |

<a id="contextedruntimeexception-addcontextvalue-contract"></a>

### ContextedRuntimeException addContextValue contract

[ContextedRuntimeException.addContextValue](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ContextedRuntimeException.java#L170-L174) — `@Override public ContextedRuntimeException addContextValue(final String label, final Object value)`

| Contract item | Exact source description |
|---|---|
| param | label A textual label associated with information, `null` not recommended |
| param | value information needed to understand exception, may be `null` |
| return | `this`, for method chaining, not `null` |

<a id="dependencies-8"></a>

## Dependencies

| Explicit import direction | Production packages |
|---|---|
| Outgoing | `org.apache.commons.lang3`, `org.apache.commons.lang3.reflect`, `org.apache.commons.lang3.tuple`, `org.apache.commons.lang3.util` |
| Incoming | `org.apache.commons.lang3`, `org.apache.commons.lang3.concurrent`, `org.apache.commons.lang3.event`, `org.apache.commons.lang3.function`, `org.apache.commons.lang3.time` |

**Import evidence:** [ContextedException.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L1-L45), [ContextedRuntimeException.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ContextedRuntimeException.java#L1-L45), [DefaultExceptionContext.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/DefaultExceptionContext.java#L1-L45).

<a id="configuration-8"></a>

## Configuration

Pass the cause and context labels or values in Java. Keep secrets out of diagnostic values because formatting can expose attached state to callers. [Relevant setup contracts](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ContextedRuntimeException.java#L88-L257)

<a id="usage-examples-8"></a>

## Usage Examples

<a id="check-an-attached-item-identifier"></a>

### Check an attached item identifier

Attach an item identifier and inspect its stored context without deliberately terminating the program with that exception. [ContextedRuntimeException.addContextValue](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ContextedRuntimeException.java#L170-L174)

**Program:** `ExceptionDemo` · **Expected stdout:** `1` · [Complete Java source](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/scripts/examples_iteration_3/ExceptionDemo.java)

```java
import org.apache.commons.lang3.exception.ContextedRuntimeException;

public final class ExceptionDemo {
    public static void main(String[] args) throws Exception {
        ContextedRuntimeException failure =
            new ContextedRuntimeException("Unable to process item");
        failure.addContextValue("item", 42);
        int values = failure.getContextValues("item").size();
        if (values != 1) {
            throw new IllegalStateException("Missing failure context");
        }
        System.out.println(values);
    }
}
```

<a id="12-throwable-aware-functional-operations"></a>

# 12. Throwable-aware functional operations

<a id="overview-9"></a>

## Overview

<a id="keep-checked-failures-in-lambda-contracts"></a>

### Keep checked failures in lambda contracts

Failable interfaces let a lambda declare a throwable type instead of hiding every checked failure in a local catch block. The package also adds primitive and tri-argument contracts alongside adapters and invocation helpers. Choose a contract that preserves the failure information the caller needs. [Primary contract](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/Failable.java#L73-L692)

**Package boundary:** `org.apache.commons.lang3.function`.

<a id="architecture-9"></a>

## Architecture

<a id="checked-contracts-and-adapter-boundaries"></a>

### Checked contracts and adapter boundaries

Generic throwable parameters carry failure types through failable operations. Invocation helpers execute them, and adapters cross into ordinary Java functional interfaces that cannot declare the same checked failure. That boundary is where the rethrow policy matters. [Implementation context](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/Failable.java#L73-L692)

```plantuml
@startuml
package "org.apache.commons.lang3.function" as Current
package "org.apache.commons.lang3.exception" as D0
Current --> D0 : imports
package "org.apache.commons.lang3.stream" as D1
Current --> D1 : imports
@enduml
```

<a id="public-api-9"></a>

## Public API

Primitive names describe input/output specialization; Failable marks a throwable-aware contract. Invocation and composition helpers complement those interfaces rather than creating a separate execution service.

<a id="failable-scalar-function-contracts"></a>

### Failable scalar function contracts

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [Failable](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/Failable.java#L73-L692) | This class provides utility functions, and classes for working with the `java.util.function` package, or more generally, with Java 8 lambdas. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/Failable.md) |
| [FailableBooleanSupplier](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableBooleanSupplier.java#L28-L38) | A functional interface like `BooleanSupplier` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableBooleanSupplier.md) |
| [FailableByteConsumer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableByteConsumer.java#L29-L70) | A functional interface like `ByteConsumer` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableByteConsumer.md) |
| [FailableByteSupplier](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableByteSupplier.java#L28-L38) | A functional interface like `IntSupplier`, but for a byte, that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableByteSupplier.md) |
| [FailableCallable](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableCallable.java#L27-L37) | A functional interface like `java.util.concurrent.Callable` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableCallable.md) |
| [FailableConsumer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableConsumer.java#L35-L92) | A functional interface like `Consumer` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableConsumer.md) |
| [FailableDoubleConsumer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableDoubleConsumer.java#L29-L69) | A functional interface like `DoubleConsumer` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableDoubleConsumer.md) |
| [FailableDoubleFunction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableDoubleFunction.java#L29-L56) | A functional interface like `DoubleFunction` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableDoubleFunction.md) |
| [FailableDoublePredicate](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableDoublePredicate.java#L29-L103) | A functional interface like `DoublePredicate` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableDoublePredicate.md) |
| [FailableDoubleSupplier](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableDoubleSupplier.java#L28-L38) | A functional interface like `DoubleSupplier` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableDoubleSupplier.md) |
| [FailableDoubleToIntFunction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableDoubleToIntFunction.java#L28-L54) | A functional interface like `DoubleToIntFunction` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableDoubleToIntFunction.md) |
| [FailableDoubleToLongFunction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableDoubleToLongFunction.java#L28-L54) | A functional interface like `DoubleToLongFunction` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableDoubleToLongFunction.md) |
| [FailableDoubleUnaryOperator](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableDoubleUnaryOperator.java#L29-L94) | A functional interface like `DoubleUnaryOperator` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableDoubleUnaryOperator.md) |
| [FailableFunction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L31-L111) | A functional interface like `Function` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableFunction.md) |
| [FailableIntConsumer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntConsumer.java#L29-L70) | A functional interface like `IntConsumer` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableIntConsumer.md) |
| [FailableIntFunction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntFunction.java#L29-L56) | A functional interface like `IntFunction` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableIntFunction.md) |
| [FailableIntPredicate](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntPredicate.java#L29-L103) | A functional interface like `IntPredicate` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableIntPredicate.md) |
| [FailableIntSupplier](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntSupplier.java#L28-L38) | A functional interface like `IntSupplier` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableIntSupplier.md) |
| [FailableIntToDoubleFunction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntToDoubleFunction.java#L28-L54) | A functional interface like `IntToDoubleFunction` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableIntToDoubleFunction.md) |
| [FailableIntToFloatFunction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntToFloatFunction.java#L28-L54) | A functional interface like `IntToDoubleFunction` but for `float` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableIntToFloatFunction.md) |
| [FailableIntToLongFunction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntToLongFunction.java#L28-L54) | A functional interface like `IntToLongFunction` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableIntToLongFunction.md) |
| [FailableIntUnaryOperator](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntUnaryOperator.java#L29-L90) | A functional interface like `IntUnaryOperator` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableIntUnaryOperator.md) |
| [FailableLongConsumer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableLongConsumer.java#L29-L69) | A functional interface like `LongConsumer` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableLongConsumer.md) |
| [FailableLongFunction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableLongFunction.java#L29-L56) | A functional interface like `LongFunction` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableLongFunction.md) |
| [FailableLongPredicate](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableLongPredicate.java#L29-L103) | A functional interface like `LongPredicate` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableLongPredicate.md) |
| [FailableLongSupplier](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableLongSupplier.java#L28-L38) | A functional interface like `LongSupplier` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableLongSupplier.md) |
| [FailableLongToDoubleFunction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableLongToDoubleFunction.java#L28-L54) | A functional interface like `LongToDoubleFunction` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableLongToDoubleFunction.md) |
| [FailableLongToIntFunction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableLongToIntFunction.java#L28-L54) | A functional interface like `LongToIntFunction` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableLongToIntFunction.md) |
| [FailableLongUnaryOperator](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableLongUnaryOperator.java#L29-L90) | A functional interface like `LongUnaryOperator` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableLongUnaryOperator.md) |
| [FailablePredicate](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailablePredicate.java#L30-L106) | A functional interface like `Predicate` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailablePredicate.md) |
| [FailableRunnable](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableRunnable.java#L26-L35) | A functional interface like `Runnable` that declares a kind of `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableRunnable.md) |
| [FailableShortSupplier](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableShortSupplier.java#L28-L38) | A functional interface like `IntSupplier` but for `short` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableShortSupplier.md) |
| [FailableSupplier](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableSupplier.java#L29-L66) | A functional interface like `Supplier` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableSupplier.md) |
| [FailableToBooleanFunction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableToBooleanFunction.java#L27-L54) | A functional interface like a `ToBooleanFunction` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableToBooleanFunction.md) |
| [FailableToDoubleFunction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableToDoubleFunction.java#L29-L56) | A functional interface like `ToDoubleFunction` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableToDoubleFunction.md) |
| [FailableToIntFunction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableToIntFunction.java#L29-L56) | A functional interface like `ToIntFunction` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableToIntFunction.md) |
| [FailableToLongFunction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableToLongFunction.java#L29-L56) | A functional interface like `ToLongFunction` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableToLongFunction.md) |

<a id="failable-multiargument-function-contracts"></a>

### Failable multiargument function contracts

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [FailableBiConsumer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableBiConsumer.java#L31-L74) | A functional interface like `BiConsumer` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableBiConsumer.md) |
| [FailableBiFunction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableBiFunction.java#L33-L76) | A functional interface like `BiFunction` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableBiFunction.md) |
| [FailableBiPredicate](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableBiPredicate.java#L31-L110) | A functional interface like `BiPredicate` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableBiPredicate.md) |
| [FailableDoubleBinaryOperator](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableDoubleBinaryOperator.java#L28-L40) | A functional interface like `DoubleBinaryOperator` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableDoubleBinaryOperator.md) |
| [FailableIntBinaryOperator](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntBinaryOperator.java#L28-L40) | A functional interface like `IntBinaryOperator` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableIntBinaryOperator.md) |
| [FailableLongBinaryOperator](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableLongBinaryOperator.java#L28-L40) | A functional interface like `LongBinaryOperator` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableLongBinaryOperator.md) |
| [FailableObjDoubleConsumer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableObjDoubleConsumer.java#L29-L56) | A functional interface like `ObjDoubleConsumer` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableObjDoubleConsumer.md) |
| [FailableObjIntConsumer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableObjIntConsumer.java#L29-L56) | A functional interface like `ObjIntConsumer` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableObjIntConsumer.md) |
| [FailableObjLongConsumer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableObjLongConsumer.java#L29-L56) | A functional interface like `ObjLongConsumer` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableObjLongConsumer.md) |
| [FailableToDoubleBiFunction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableToDoubleBiFunction.java#L30-L59) | A functional interface like `ToDoubleBiFunction` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableToDoubleBiFunction.md) |
| [FailableToIntBiFunction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableToIntBiFunction.java#L30-L59) | A functional interface like `ToIntBiFunction` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableToIntBiFunction.md) |
| [FailableToLongBiFunction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableToLongBiFunction.java#L30-L59) | A functional interface like `ToLongBiFunction` that declares a `Throwable`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/FailableToLongBiFunction.md) |

<a id="adapters-and-complementary-functional-contracts"></a>

### Adapters and complementary functional contracts

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [BooleanConsumer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/BooleanConsumer.java#L29-L68) | A functional interface like `IntConsumer` but for `boolean`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/BooleanConsumer.md) |
| [ByteConsumer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/ByteConsumer.java#L29-L68) | A functional interface like `IntConsumer` but for `byte`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/ByteConsumer.md) |
| [ByteSupplier](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/ByteSupplier.java#L27-L36) | A functional interface like `IntSupplier`, but for a byte. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/ByteSupplier.md) |
| [Consumers](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/Consumers.java#L28-L62) | Provides `Consumer` instances. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/Consumers.md) |
| [Functions](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/Functions.java#L29-L151) | Factory for `Function`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/Functions.md) |
| [IntToCharFunction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/IntToCharFunction.java#L33-L43) | Represents a function that accepts an int-valued argument and produces a char-valued result. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/IntToCharFunction.md) |
| [MethodInvokers](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/MethodInvokers.java#L71-L259) | Converts `Method` objects to lambdas. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/MethodInvokers.md) |
| [Predicates](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/Predicates.java#L27-L62) | Factory for `Predicate`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/Predicates.md) |
| [Suppliers](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/Suppliers.java#L27-L73) | Helps use `Supplier`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/Suppliers.md) |
| [ToBooleanBiFunction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/ToBooleanBiFunction.java#L31-L42) | A function that accepts two arguments and produces a boolean result. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/ToBooleanBiFunction.md) |
| [TriConsumer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/TriConsumer.java#L40-L70) | Represents an operation that accepts three input arguments and returns no result. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/TriConsumer.md) |
| [TriFunction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/TriFunction.java#L38-L65) | Represents a function that accepts three arguments and produces a result. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/function/TriFunction.md) |

<a id="failable-apply-contract"></a>

### Failable apply contract

[Failable.apply](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/Failable.java#L162-L164) — `public static <T, R, E extends Throwable> R apply(final FailableFunction<T, R, E> function, final T input)`

| Contract item | Exact source description |
|---|---|
| param | function The function to apply |
| param | input The input to apply `function` on |
| param | type parameter T The type of the argument the function accepts |
| param | type parameter R The return type of the function |
| param | type parameter E The type of checked exception the function may throw |
| return | The value returned from the function |

<a id="dependencies-9"></a>

## Dependencies

| Explicit import direction | Production packages |
|---|---|
| Outgoing | `org.apache.commons.lang3.exception`, `org.apache.commons.lang3.stream` |
| Incoming | `org.apache.commons.lang3`, `org.apache.commons.lang3.builder`, `org.apache.commons.lang3.concurrent`, `org.apache.commons.lang3.concurrent.locks`, `org.apache.commons.lang3.event`, `org.apache.commons.lang3.stream`, `org.apache.commons.lang3.time`, `org.apache.commons.lang3.tuple` |

**Import evidence:** [BooleanConsumer.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/BooleanConsumer.java#L1-L45), [ByteConsumer.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/ByteConsumer.java#L1-L45), [ByteSupplier.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/ByteSupplier.java#L1-L36).

<a id="configuration-9"></a>

## Configuration

Specify the throwable parameter and choose direct invocation, composition or adaptation. Read an adapter's rethrow contract before using it as an unchecked boundary. [Relevant setup contracts](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/Failable.java#L73-L692)

<a id="usage-examples-9"></a>

## Usage Examples

<a id="load-a-known-class-through-a-function"></a>

### Load a known class through a function

Use a known class name to demonstrate successful checked-function invocation before considering the adapter's failure path. [Failable.apply](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/Failable.java#L162-L164)

**Program:** `FunctionDemo` · **Expected stdout:** `String` · [Complete Java source](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/scripts/examples_iteration_3/FunctionDemo.java)

```java
import org.apache.commons.lang3.function.Failable;
import org.apache.commons.lang3.function.FailableFunction;

public final class FunctionDemo {
    public static void main(String[] args) throws Exception {
        FailableFunction<String, Class<?>, ClassNotFoundException> load =
            Class::forName;
        Class<?> type = Failable.apply(load, "java.lang.String");
        if (type != String.class) {
            throw new IllegalStateException("Unexpected class");
        }
        System.out.println(type.getSimpleName());
    }
}
```

<a id="13-number-conversion-and-fractions"></a>

# 13. Number conversion and fractions

<a id="overview-10"></a>

## Overview

<a id="distinguish-fallback-parsing-from-rejection"></a>

### Distinguish fallback parsing from rejection

The math package provides basic business-oriented number helpers and rational arithmetic. It is not the Commons Math scientific-computation library. Use fallback parsing only when an application-defined default is the desired response to bad input. [Primary contract](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L34-L1700)

**Package boundary:** `org.apache.commons.lang3.math`.

<a id="architecture-10"></a>

## Architecture

<a id="parsing-policy-versus-value-representation"></a>

### Parsing policy versus value representation

Number utilities cover conversions and numeric checks, Fraction represents rational values, and IEEE754r helpers define documented floating-point comparisons. The types keep parsing policy separate from arithmetic representation. A generic number factory can return different Number implementations. [Implementation context](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L34-L1700)

```plantuml
@startuml
package "org.apache.commons.lang3.math" as Current
package "org.apache.commons.lang3" as D0
Current --> D0 : imports
@enduml
```

<a id="public-api-10"></a>

## Public API

Choose a conversion by both its input policy and result type. Fraction's arithmetic retains a rational representation instead of requiring a floating-point approximation.

<a id="numeric-representation-choices"></a>

### Numeric representation choices

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [Fraction](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/Fraction.java#L38-L971) | `Fraction` is a `Number` implementation that stores fractions accurately. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/math/Fraction.md) |
| [IEEE754rUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/IEEE754rUtils.java#L32-L279) | Provides IEEE-754r variants of NumberUtils methods. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/math/IEEE754rUtils.md) |
| [NumberUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L34-L1700) | Provides extra functionality for Java Number classes. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/math/NumberUtils.md) |

<a id="numberutils-toint-contract"></a>

### NumberUtils toInt contract

[NumberUtils.toInt](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L1441-L1447) — `public static int toInt(final String str, final int defaultValue)`

| Contract item | Exact source description |
|---|---|
| param | str The string to convert, may be null. |
| param | defaultValue The default value. |
| return | The int represented by the string, or the default if conversion fails. |

<a id="dependencies-10"></a>

## Dependencies

| Explicit import direction | Production packages |
|---|---|
| Outgoing | `org.apache.commons.lang3` |
| Incoming | `org.apache.commons.lang3`, `org.apache.commons.lang3.time` |

**Import evidence:** [Fraction.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/Fraction.java#L1-L45), [IEEE754rUtils.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/IEEE754rUtils.java#L1-L45), [NumberUtils.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L1-L45).

<a id="configuration-10"></a>

## Configuration

Supply numeric strings, scales and fallback values to individual operations. Check divide-by-zero, overflow and malformed-input contracts before replacing a standard numeric call. [Relevant setup contracts](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L34-L1700)

<a id="usage-examples-10"></a>

## Usage Examples

<a id="combine-fallback-parsing-and-rational-addition"></a>

### Combine fallback parsing and rational addition

Combine an explicit parsing fallback with fraction addition to keep input policy distinct from rational arithmetic. [NumberUtils.toInt](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L1441-L1447)

**Program:** `MathDemo` · **Expected stdout:** `7:3/4` · [Complete Java source](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/scripts/examples_iteration_3/MathDemo.java)

```java
import org.apache.commons.lang3.math.Fraction;
import org.apache.commons.lang3.math.NumberUtils;

public final class MathDemo {
    public static void main(String[] args) throws Exception {
        int fallback = NumberUtils.toInt("bad input", 7);
        Fraction sum = Fraction.getFraction(1, 2)
            .add(Fraction.getFraction(1, 4));
        if (fallback != 7 || !"3/4".equals(sum.toString())) {
            throw new IllegalStateException("Unexpected calculation");
        }
        System.out.println(fallback + ":" + sum);
    }
}
```

<a id="14-mutable-primitive-and-reference-wrappers"></a>

# 14. Mutable primitive and reference wrappers

<a id="overview-11"></a>

## Overview

<a id="retain-a-wrapper-while-changing-values"></a>

### Retain a wrapper while changing values

Mutable wrappers keep object identity while replacing a primitive or reference value. They are useful when a surrounding API retains a wrapper rather than a local primitive. They are not thread-safe and do not provide atomic-counter semantics. [Primary contract](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L34-L373)

**Package boundary:** `org.apache.commons.lang3.mutable`.

<a id="architecture-11"></a>

## Architecture

<a id="instance-mutation-without-atomicity"></a>

### Instance mutation without atomicity

The mutable contract exposes value access, and primitive wrappers add arithmetic and conversion operations. Changes belong to each instance rather than a global setting. This makes local mutation convenient but leaves shared-access coordination to the caller. [Implementation context](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L34-L373)

```plantuml
@startuml
package "org.apache.commons.lang3.mutable" as Current
package "org.apache.commons.lang3" as D0
Current --> D0 : imports
@enduml
```

<a id="public-api-11"></a>

## Public API

Pick the wrapper that matches the stored value and required conversion methods. Do not treat inheritance from Number as a promise of atomicity or immutability.

<a id="mutable-value-wrapper-choices"></a>

### Mutable value wrapper choices

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [Mutable](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/Mutable.java#L36-L66) | Provides mutable access to a value. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/mutable/Mutable.md) |
| [MutableBoolean](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableBoolean.java#L38-L212) | A mutable `boolean` wrapper. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/mutable/MutableBoolean.md) |
| [MutableByte](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableByte.java#L34-L383) | A mutable `byte` wrapper. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/mutable/MutableByte.md) |
| [MutableDouble](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableDouble.java#L36-L409) | A mutable `double` wrapper. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/mutable/MutableDouble.md) |
| [MutableFloat](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableFloat.java#L36-L412) | A mutable `float` wrapper. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/mutable/MutableFloat.md) |
| [MutableInt](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L34-L373) | A mutable `int` wrapper. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/mutable/MutableInt.md) |
| [MutableLong](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableLong.java#L34-L373) | A mutable `long` wrapper. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/mutable/MutableLong.md) |
| [MutableObject](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableObject.java#L34-L128) | A mutable `Object` wrapper. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/mutable/MutableObject.md) |
| [MutableShort](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableShort.java#L34-L383) | A mutable `short` wrapper. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/mutable/MutableShort.md) |

<a id="mutableint-increment-contract"></a>

### MutableInt increment contract

[MutableInt.increment](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L276-L278) — `public void increment()`

Increments the value.

<a id="dependencies-11"></a>

## Dependencies

| Explicit import direction | Production packages |
|---|---|
| Outgoing | `org.apache.commons.lang3` |
| Incoming | `org.apache.commons.lang3`, `org.apache.commons.lang3.builder` |

**Import evidence:** [Mutable.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/Mutable.java#L1-L45), [MutableBoolean.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableBoolean.java#L1-L45), [MutableByte.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableByte.java#L1-L45).

<a id="configuration-11"></a>

## Configuration

Set the initial value through a constructor or setter. For shared updates, choose external synchronization or a suitable java.util.concurrent.atomic type instead of assuming an increment is atomic. [Relevant setup contracts](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L34-L373)

<a id="usage-examples-11"></a>

## Usage Examples

<a id="increment-a-local-wrapper"></a>

### Increment a local wrapper

Keep the mutable wrapper local so the increment does not imply a cross-thread atomicity guarantee. [MutableInt.increment](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L276-L278)

**Program:** `MutableDemo` · **Expected stdout:** `1` · [Complete Java source](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/scripts/examples_iteration_3/MutableDemo.java)

```java
import org.apache.commons.lang3.mutable.MutableInt;

public final class MutableDemo {
    public static void main(String[] args) throws Exception {
        MutableInt count = new MutableInt(0);
        count.increment();
        int result = count.intValue();
        if (result != 1) {
            throw new IllegalStateException("Unexpected count");
        }
        System.out.println(result);
    }
}
```

<a id="15-member-access-and-generic-types"></a>

# 15. Member access and generic types

<a id="overview-12"></a>

## Overview

<a id="reflect-without-assuming-extra-permissions"></a>

### Reflect without assuming extra permissions

Reflection helpers locate or invoke constructors, methods and fields and inspect inheritance or generic types. They remove repeated Java reflection plumbing. They do not grant permissions or remove module encapsulation. [Primary contract](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L70-L1148)

**Package boundary:** `org.apache.commons.lang3.reflect`.

<a id="architecture-12"></a>

## Architecture

<a id="matching-access-and-type-analysis"></a>

### Matching access and type analysis

Public utilities wrap Java reflection and type APIs, while matching helpers remain implementation details. Different methods expose different matching and accessibility policies. Start with ordinary public access to avoid unnecessary overrides. [Implementation context](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L70-L1148)

```plantuml
@startuml
package "org.apache.commons.lang3.reflect" as Current
package "org.apache.commons.lang3" as D0
Current --> D0 : imports
package "org.apache.commons.lang3.builder" as D1
Current --> D1 : imports
package "org.apache.commons.lang3.stream" as D2
Current --> D2 : imports
@enduml
```

<a id="public-api-12"></a>

## Public API

Separate member invocation from generic-type inspection when choosing an entry point. Method names, argument arrays and requested types are part of overload selection, not just incidental metadata.

<a id="reflection-operation-families"></a>

### Reflection operation families

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [ConstructorUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/ConstructorUtils.java#L42-L343) | Utility reflection methods focused on constructors, modeled after `MethodUtils`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/reflect/ConstructorUtils.md) |
| [FieldUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/FieldUtils.java#L46-L929) | Utilities for working with `Field`s by reflection. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/reflect/FieldUtils.md) |
| [InheritanceUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/InheritanceUtils.java#L26-L69) | Utility methods focusing on inheritance. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/reflect/InheritanceUtils.md) |
| [MethodUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L70-L1148) | Utility reflection methods focused on `Method`s, originally from Commons BeanUtils. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/reflect/MethodUtils.md) |
| [Typed](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/Typed.java#L28-L37) | Generalization of "has a type." | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/reflect/Typed.md) |
| [TypeLiteral](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java#L77-L124) | Type literal comparable to `javax.enterprise.util.TypeLiteral`, made generally available outside the JEE context. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/reflect/TypeLiteral.md) |
| [TypeUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/TypeUtils.java#L51-L2024) | Utility methods focusing on type inspection, particularly with regard to generics. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/reflect/TypeUtils.md) |

<a id="methodutils-invokemethod-contract"></a>

### MethodUtils invokeMethod contract

[MethodUtils.invokeMethod](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L931-L935) — `public static Object invokeMethod(final Object object, final String methodName, final Object... args) throws NoSuchMethodException, IllegalAccessException, InvocationTargetException`

| Contract item | Exact source description |
|---|---|
| param | object invoke method on this object. |
| param | methodName get method with this name. |
| param | args use these arguments - treat null as empty array. |
| return | The value returned by the invoked method. |
| throws | NoSuchMethodException Thrown if there is no such accessible method. |
| throws | InvocationTargetException Thrown to wrap an exception thrown by the method invoked. |
| throws | IllegalAccessException Thrown if the requested method is not accessible via reflection. |
| throws | NullPointerException Thrown if the object or method name are `null`. |
| throws | SecurityException Thrown if an underlying accessible object's method denies the request. |

<a id="dependencies-12"></a>

## Dependencies

| Explicit import direction | Production packages |
|---|---|
| Outgoing | `org.apache.commons.lang3`, `org.apache.commons.lang3.builder`, `org.apache.commons.lang3.stream` |
| Incoming | `org.apache.commons.lang3.builder`, `org.apache.commons.lang3.event`, `org.apache.commons.lang3.exception` |

**Import evidence:** [AccessibleObjects.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/AccessibleObjects.java#L1-L45), [ConstructorUtils.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/ConstructorUtils.java#L1-L45), [FieldUtils.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/FieldUtils.java#L1-L45).

<a id="configuration-12"></a>

## Configuration

Supply the target, member name, arguments and optional type information. The Java 9+ build profile opens JDK packages for tests; consumer access policy remains a separate application decision. [Relevant setup contracts](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L70-L1148)

<a id="usage-examples-12"></a>

## Usage Examples

<a id="invoke-a-public-substring-method"></a>

### Invoke a public substring method

Invoke an ordinary public method and propagate checked reflection failures instead of forcing an access override. [MethodUtils.invokeMethod](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L931-L935)

**Program:** `ReflectDemo` · **Expected stdout:** `ello` · [Complete Java source](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/scripts/examples_iteration_3/ReflectDemo.java)

```java
import org.apache.commons.lang3.reflect.MethodUtils;

public final class ReflectDemo {
    public static void main(String[] args) throws Exception {
        Object value = MethodUtils.invokeMethod(
            "hello", "substring", Integer.valueOf(1));
        if (!"ello".equals(value)) {
            throw new IllegalStateException("Unexpected invocation result");
        }
        System.out.println(value);
    }
}
```

<a id="16-stream-sources-and-reductions"></a>

# 16. Stream sources and reductions

<a id="overview-13"></a>

## Overview

<a id="compose-then-consume-a-stream"></a>

### Compose then consume a stream

Stream utilities complement Java's stream API with primitive sources, object collectors and failable operations. Use a collector for a reduction rather than manually accumulating results in shared state. Terminal operations still require attention to stream consumption rules. [Primary contract](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L43-L218)

**Package boundary:** `org.apache.commons.lang3.stream`.

<a id="architecture-13"></a>

## Architecture

<a id="source-reduction-and-failure-boundaries"></a>

### Source reduction and failure boundaries

Integer helpers build primitive streams, collectors describe reductions, and stream wrappers connect ordinary or failable functions. The failable path depends on the function package's throwable-aware contracts. This keeps exception behavior at the functional boundary. [Implementation context](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L43-L218)

```plantuml
@startuml
package "org.apache.commons.lang3.stream" as Current
package "org.apache.commons.lang3" as D0
Current --> D0 : imports
package "org.apache.commons.lang3.function" as D1
Current --> D1 : imports
@enduml
```

<a id="public-api-13"></a>

## Public API

Choose a source helper, collector or wrapper according to the stage of the pipeline. Inspect the selected wrapper's consumption contract before attempting a second terminal operation.

<a id="stream-stage-entry-points"></a>

### Stream stage entry points

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [IntStreams](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/IntStreams.java#L29-L72) | Factory for `IntStream`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/stream/IntStreams.md) |
| [LangCollectors](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L43-L218) | Implementations of `Collector` that implement various reduction operations. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/stream/LangCollectors.md) |
| [Streams](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/Streams.java#L77-L854) | Provides utility functions, and classes for working with the `java.util.stream` package, or more generally, with Java 8 lambdas. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/stream/Streams.md) |

<a id="langcollectors-joining-contract"></a>

### LangCollectors joining contract

[LangCollectors.joining](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L154-L156) — `public static Collector<Object, ?, String> joining(final CharSequence delimiter)`

| Contract item | Exact source description |
|---|---|
| param | delimiter The delimiter to be used between each element. |
| return | A `Collector` which concatenates Object elements, separated by the specified delimiter, in encounter order. |

<a id="dependencies-13"></a>

## Dependencies

| Explicit import direction | Production packages |
|---|---|
| Outgoing | `org.apache.commons.lang3`, `org.apache.commons.lang3.function` |
| Incoming | `org.apache.commons.lang3`, `org.apache.commons.lang3.builder`, `org.apache.commons.lang3.function`, `org.apache.commons.lang3.reflect` |

**Import evidence:** [IntStreams.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/IntStreams.java#L1-L45), [LangCollectors.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L1-L45), [Streams.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/Streams.java#L1-L45).

<a id="configuration-13"></a>

## Configuration

Provide source values and reduction choices in Java. A collector or adapter's failure behavior follows its own contract rather than a package-wide environment switch. [Relevant setup contracts](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L43-L218)

<a id="usage-examples-13"></a>

## Usage Examples

<a id="reduce-object-values-to-text"></a>

### Reduce object values to text

Use a terminal collector to reduce the values into one string without maintaining a separate append loop. [LangCollectors.joining](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L154-L156)

**Program:** `StreamDemo` · **Expected stdout:** `1,2,3` · [Complete Java source](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/scripts/examples_iteration_3/StreamDemo.java)

```java
import java.util.stream.Stream;
import org.apache.commons.lang3.stream.LangCollectors;

public final class StreamDemo {
    public static void main(String[] args) throws Exception {
        String joined = Stream.of(1, 2, 3)
            .collect(LangCollectors.joining(","));
        if (!"1,2,3".equals(joined)) {
            throw new IllegalStateException("Unexpected reduction");
        }
        System.out.println(joined);
    }
}
```

<a id="17-legacy-text-api-compatibility"></a>

# 17. Legacy text API compatibility

<a id="overview-14"></a>

## Overview

<a id="understand-existing-deprecated-text-code"></a>

### Understand existing deprecated text code

This package retains deprecated formatting, substitution, tokenization and string-building APIs. Its guidance directs new text work to Commons Text. Use this chapter to maintain existing calls rather than silently treating the legacy surface as the preferred new API. [Primary contract](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L154-L1295)

**Package boundary:** `org.apache.commons.lang3.text`.

<a id="architecture-14"></a>

## Architecture

<a id="lookup-formatting-and-tokenizer-state"></a>

### Lookup formatting and tokenizer state

Most text classes keep instance configuration rather than exposing only static helpers. Substitution combines lookup and delimiter matching; message formatting can use factories, while tokenizers retain iteration state. Those distinct roles matter when reusing an instance. [Implementation context](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L154-L1295)

```plantuml
@startuml
package "org.apache.commons.lang3.text" as Current
package "org.apache.commons.lang3" as D0
Current --> D0 : imports
package "org.apache.commons.lang3.builder" as D1
Current --> D1 : imports
@enduml
```

<a id="public-api-14"></a>

## Public API

Choose the class that matches the existing call and inspect its deprecation tag before replacing it. The original source remains the authority for delimiter, lookup and formatting details.

<a id="legacy-text-operation-families"></a>

### Legacy text operation families

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [CompositeFormat](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/CompositeFormat.java#L33-L120) | Formats using one formatter and parses using a different formatter. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/text/CompositeFormat.md) |
| [ExtendedMessageFormat](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/ExtendedMessageFormat.java#L85-L533) | Extends `java.text.MessageFormat` to allow pluggable/additional formatting options for embedded format elements. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/text/ExtendedMessageFormat.md) |
| [FormatFactory](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/FormatFactory.java#L30-L43) | Format factory. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/text/FormatFactory.md) |
| [FormattableUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/FormattableUtils.java#L41-L155) | Provides utilities for working with the `Formattable` interface. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/text/FormattableUtils.md) |
| [StrBuilder](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/StrBuilder.java#L85-L3086) | Builds a string from constituent parts providing a more flexible and powerful API than StringBuffer. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/text/StrBuilder.md) |
| [StrLookup](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/StrLookup.java#L46-L186) | Lookup a String key to a String value. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/text/StrLookup.md) |
| [StrMatcher](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/StrMatcher.java#L38-L451) | A matcher class that can be queried to determine if a character array portion matches. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/text/StrMatcher.md) |
| [StrSubstitutor](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L154-L1295) | Substitutes variables within a string by values. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/text/StrSubstitutor.md) |
| [StrTokenizer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/StrTokenizer.java#L96-L1114) | Tokenizes a string based on delimiters (separators) and supporting quoting and ignored character concepts. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/text/StrTokenizer.md) |
| [WordUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/WordUtils.java#L39-L797) | Operations on Strings that contain words. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/text/WordUtils.md) |

<a id="strsubstitutor-replace-contract"></a>

### StrSubstitutor replace contract

[StrSubstitutor.replace](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L203-L205) — `public static <V> String replace(final Object source, final Map<String, V> valueMap)`

| Contract item | Exact source description |
|---|---|
| param | type parameter V The type of the values in the map. |
| param | source The source text containing the variables to substitute, null returns null. |
| param | valueMap The map with the values, may be null. |
| return | The result of the replace operation. |

<a id="dependencies-14"></a>

## Dependencies

| Explicit import direction | Production packages |
|---|---|
| Outgoing | `org.apache.commons.lang3`, `org.apache.commons.lang3.builder` |
| Incoming | `org.apache.commons.lang3` |

**Import evidence:** [CompositeFormat.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/CompositeFormat.java#L1-L45), [ExtendedMessageFormat.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/ExtendedMessageFormat.java#L1-L45), [FormatFactory.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/FormatFactory.java#L1-L43).

<a id="configuration-14"></a>

## Configuration

Set lookup maps, delimiters, locale and format factories through the relevant API. Changing to Commons Text is an explicit dependency and migration choice, not a default runtime requirement of Lang. [Relevant setup contracts](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L154-L1295)

<a id="usage-examples-14"></a>

## Usage Examples

<a id="resolve-a-map-backed-placeholder"></a>

### Resolve a map-backed placeholder

Resolve an existing map-backed placeholder through the deprecated API to understand the compatibility path. [StrSubstitutor.replace](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L203-L205)

**Program:** `TextDemo` · **Expected stdout:** `Hello Ada` · [Complete Java source](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/scripts/examples_iteration_3/TextDemo.java)

```java
import java.util.Collections;
import java.util.Map;
import org.apache.commons.lang3.text.StrSubstitutor;

public final class TextDemo {
    public static void main(String[] args) throws Exception {
        Map<String, String> values =
            Collections.singletonMap("name", "Ada");
        String result = StrSubstitutor.replace("Hello ${name}", values);
        if (!"Hello Ada".equals(result)) {
            throw new IllegalStateException("Unexpected replacement");
        }
        System.out.println(result);
    }
}
```

<a id="18-legacy-escape-and-translation-building-blocks"></a>

# 18. Legacy escape and translation building blocks

<a id="overview-15"></a>

## Overview

<a id="compose-context-specific-translation-rules"></a>

### Compose context-specific translation rules

Translation APIs retain composable character and code-point operations for existing escape/unescape code. The package is deprecated in favor of Commons Text. Pick rules for the destination context: no single translation table is a general security sanitizer. [Primary contract](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L38-L149)

**Package boundary:** `org.apache.commons.lang3.text.translate`.

<a id="architecture-15"></a>

## Architecture

<a id="traversal-and-rule-composition"></a>

### Traversal and rule composition

The character-sequence translator coordinates traversal, code-point translators handle focused replacements, and aggregate translators compose smaller rules. Lookup, Unicode and numeric-entity classes supply concrete translations. Composition lets callers reuse building blocks rather than rewrite the traversal. [Implementation context](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L38-L149)

```plantuml
@startuml
package "org.apache.commons.lang3.text.translate" as Current
package "org.apache.commons.lang3" as D0
Current --> D0 : imports
@enduml
```

<a id="public-api-15"></a>

## Public API

Begin with the translation base contract, then select lookup or code-point rules. Escaping and unescaping share an API because their behavior depends on context rather than a universal pair of signatures.

<a id="translation-rule-families"></a>

### Translation rule families

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [AggregateTranslator](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/AggregateTranslator.java#L33-L63) | Executes a sequence of translators one after the other. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/text/translate/AggregateTranslator.md) |
| [CharSequenceTranslator](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L38-L149) | An API for translating text. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/text/translate/CharSequenceTranslator.md) |
| [CodePointTranslator](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/CodePointTranslator.java#L31-L62) | Helper subclass to CharSequenceTranslator to allow for translations that will replace up to one character at a time. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/text/translate/CodePointTranslator.md) |
| [EntityArrays](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/EntityArrays.java#L29-L482) | Class holding various entity data for HTML and XML - generally for use with the LookupTranslator. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/text/translate/EntityArrays.md) |
| [JavaUnicodeEscaper](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/JavaUnicodeEscaper.java#L27-L94) | Translates code points to their Unicode escaped value suitable for Java source. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/text/translate/JavaUnicodeEscaper.md) |
| [LookupTranslator](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java#L32-L95) | Translates a value using a lookup table. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/text/translate/LookupTranslator.md) |
| [NumericEntityEscaper](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/NumericEntityEscaper.java#L30-L122) | Translates code points to their XML numeric entity escaped value. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/text/translate/NumericEntityEscaper.md) |
| [NumericEntityUnescaper](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/NumericEntityUnescaper.java#L37-L162) | Translate XML numeric entities of the form &#[xX]?\d+;? to the specific code point. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/text/translate/NumericEntityUnescaper.md) |
| [OctalUnescaper](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/OctalUnescaper.java#L37-L81) | Translate escaped octal Strings back to their octal values. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/text/translate/OctalUnescaper.md) |
| [UnicodeEscaper](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/UnicodeEscaper.java#L32-L148) | Translates code points to their Unicode escaped value. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/text/translate/UnicodeEscaper.md) |
| [UnicodeUnescaper](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/UnicodeUnescaper.java#L37-L82) | Translates escaped Unicode values of the form \\u+\d\d\d\d back to Unicode. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/text/translate/UnicodeUnescaper.md) |
| [UnicodeUnpairedSurrogateRemover](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/UnicodeUnpairedSurrogateRemover.java#L29-L49) | Helper subclass to CharSequenceTranslator to remove unpaired surrogates. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/text/translate/UnicodeUnpairedSurrogateRemover.md) |

<a id="charsequencetranslator-translate-contract"></a>

### CharSequenceTranslator translate contract

[CharSequenceTranslator.translate](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L67-L79) — `public final String translate(final CharSequence input)`

| Contract item | Exact source description |
|---|---|
| param | input CharSequence to be translated. |
| return | String output of translation. |

<a id="dependencies-15"></a>

## Dependencies

| Explicit import direction | Production packages |
|---|---|
| Outgoing | `org.apache.commons.lang3` |
| Incoming | `org.apache.commons.lang3` |

**Import evidence:** [AggregateTranslator.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/AggregateTranslator.java#L1-L45), [CharSequenceTranslator.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L1-L45), [CodePointTranslator.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/CodePointTranslator.java#L1-L45).

<a id="configuration-15"></a>

## Configuration

Supply translation tables and compose translator instances in Java. Keep the output context explicit when adapting legacy rules or moving to Commons Text. [Relevant setup contracts](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L38-L149)

<a id="usage-examples-15"></a>

## Usage Examples

<a id="apply-one-ampersand-lookup"></a>

### Apply one ampersand lookup

Apply only one explicit ampersand rule; the result demonstrates lookup translation, not general HTML sanitization. [CharSequenceTranslator.translate](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L67-L79)

**Program:** `TranslateDemo` · **Expected stdout:** `A&amp;B` · [Complete Java source](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/scripts/examples_iteration_3/TranslateDemo.java)

```java
import org.apache.commons.lang3.text.translate.LookupTranslator;

public final class TranslateDemo {
    public static void main(String[] args) throws Exception {
        LookupTranslator translator = new LookupTranslator(
            new String[][] {{"&", "&amp;"}});
        String result = translator.translate("A&B");
        if (!"A&amp;B".equals(result)) {
            throw new IllegalStateException("Unexpected translation");
        }
        System.out.println(result);
    }
}
```

<a id="19-date-formats-durations-and-timing"></a>

# 19. Date formats durations and timing

<a id="overview-16"></a>

## Overview

<a id="make-temporal-inputs-explicit"></a>

### Make temporal inputs explicit

Time helpers cover date/calendar changes, parsing, printing, durations and elapsed-time measurement. Use an explicit locale and time zone when text must be reproducible. Stopwatch state differs from a reusable formatter and needs its own lifecycle. [Primary contract](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L91-L666)

**Package boundary:** `org.apache.commons.lang3.time`.

<a id="architecture-16"></a>

## Architecture

<a id="parser-printer-cache-and-stopwatch-state"></a>

### Parser printer cache and stopwatch state

The fast-format facade owns parser and printer components and obtains configurations through cached factories. Static date/duration utilities handle other temporal operations, while a stopwatch records mutable state transitions. Sharing a documented thread-safe formatter does not imply that every temporal object is thread-safe. [Implementation context](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L91-L666)

```plantuml
@startuml
package "org.apache.commons.lang3.time" as Current
package "org.apache.commons.lang3" as D0
Current --> D0 : imports
package "org.apache.commons.lang3.exception" as D1
Current --> D1 : imports
package "org.apache.commons.lang3.function" as D2
Current --> D2 : imports
package "org.apache.commons.lang3.math" as D3
Current --> D3 : imports
package "org.apache.commons.lang3.tuple" as D4
Current --> D4 : imports
@enduml
```

<a id="separate-parsing-from-printing"></a>

### Separate parsing from printing

The facade implements the parser and printer interfaces and delegates to owned parser/printer instances. This composition enables one configured formatter to support both paths without making the mutable stopwatch part of its state. [src/main/java/org/apache/commons/lang3/time/FastDateFormat.java:L365-399](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L365-L399)

```plantuml
@startuml
class FastDateFormat
class FastDateParser
class FastDatePrinter
interface DateParser
interface DatePrinter
FastDateFormat ..|> DateParser
FastDateFormat ..|> DatePrinter
FastDateParser ..|> DateParser
FastDatePrinter ..|> DatePrinter
FastDateFormat *-- FastDateParser
FastDateFormat *-- FastDatePrinter
@enduml
```

<a id="public-api-16"></a>

## Public API

Choose a helper by representation: calendar/date, instant, duration or elapsed time. The cached formatter's internal clear method is package-private in this checkout, not a public cache-management interface.

<a id="temporal-representation-choices"></a>

### Temporal representation choices

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [CalendarUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/CalendarUtils.java#L36-L241) | Helps use `Calendar`s. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/time/CalendarUtils.md) |
| [DateFormatUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/DateFormatUtils.java#L45-L427) | Date and time formatting utilities and constants. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/time/DateFormatUtils.md) |
| [DateParser](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/DateParser.java#L37-L125) | DateParser is the "missing" interface for the parsing methods of `java.text.DateFormat`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/time/DateParser.md) |
| [DatePrinter](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/DatePrinter.java#L36-L178) | DatePrinter is the "missing" interface for the format methods of `java.text.DateFormat`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/time/DatePrinter.md) |
| [DateUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/DateUtils.java#L65-L2042) | A suite of utilities surrounding the use of the `java.util.Calendar` and `java.util.Date` object. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/time/DateUtils.md) |
| [DurationFormatUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/DurationFormatUtils.java#L92-L780) | Duration formatting utilities and constants. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/time/DurationFormatUtils.md) |
| [DurationUtils](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/DurationUtils.java#L41-L301) | Utilities for `Duration`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/time/DurationUtils.md) |
| [FastDateFormat](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L91-L666) | FastDateFormat is a fast and thread-safe version of `java.text.SimpleDateFormat`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/time/FastDateFormat.md) |
| [FastDateParser](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastDateParser.java#L94-L1363) | FastDateParser is a fast and thread-safe version of `java.text.SimpleDateFormat`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/time/FastDateParser.md) |
| [FastDatePrinter](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastDatePrinter.java#L103-L1729) | FastDatePrinter is a fast and thread-safe version of `java.text.SimpleDateFormat`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/time/FastDatePrinter.md) |
| [FastTimeZone](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastTimeZone.java#L29-L104) | Faster methods to produce custom time zones. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/time/FastTimeZone.md) |
| [Instants](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/Instants.java#L27-L98) | Works with `Instant`s. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/time/Instants.md) |
| [StopWatch](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/StopWatch.java#L74-L842) | `StopWatch` provides a convenient API for timings. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/time/StopWatch.md) |
| [TimeZones](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/TimeZones.java#L34-L98) | Helps work with `java.util.TimeZone`s. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/time/TimeZones.md) |

<a id="fastdateformat-getinstance-contract"></a>

### FastDateFormat getInstance contract

[FastDateFormat.getInstance](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L313-L315) — `public static FastDateFormat getInstance(final String pattern, final TimeZone timeZone, final Locale locale)`

| Contract item | Exact source description |
|---|---|
| param | pattern `java.text.SimpleDateFormat` compatible pattern. |
| param | timeZone optional time zone, overrides time zone of formatted date. |
| param | locale optional locale, overrides system locale. |
| return | A pattern based date/time formatter. |
| throws | IllegalArgumentException Thrown if pattern is invalid or `null`. |

<a id="dependencies-16"></a>

## Dependencies

| Explicit import direction | Production packages |
|---|---|
| Outgoing | `org.apache.commons.lang3`, `org.apache.commons.lang3.exception`, `org.apache.commons.lang3.function`, `org.apache.commons.lang3.math`, `org.apache.commons.lang3.tuple` |
| Incoming | `org.apache.commons.lang3` |

**Import evidence:** [AbstractFormatCache.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/AbstractFormatCache.java#L1-L45), [CalendarUtils.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/CalendarUtils.java#L1-L45), [DateFormatUtils.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/DateFormatUtils.java#L1-L45).

<a id="configuration-16"></a>

## Configuration

Pass patterns, locale and time zone to formatter factories. Limit configurations to a validated application-defined set; the source documents cache retention and an internal bounded flush. [Relevant setup contracts](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L91-L666)

<a id="usage-examples-16"></a>

## Usage Examples

<a id="format-the-epoch-reproducibly"></a>

### Format the epoch reproducibly

Fix locale and time zone to keep the epoch's date text independent of machine defaults. [FastDateFormat.getInstance](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L313-L315)

**Program:** `TimeDemo` · **Expected stdout:** `1970-01-01` · [Complete Java source](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/scripts/examples_iteration_3/TimeDemo.java)

```java
import java.util.Date;
import java.util.Locale;
import java.util.TimeZone;
import org.apache.commons.lang3.time.FastDateFormat;

public final class TimeDemo {
    public static void main(String[] args) throws Exception {
        FastDateFormat format = FastDateFormat.getInstance(
            "yyyy-MM-dd", TimeZone.getTimeZone("UTC"), Locale.ROOT);
        String epoch = format.format(new Date(0));
        if (!"1970-01-01".equals(epoch)) {
            throw new IllegalStateException("Unexpected time zone");
        }
        System.out.println(epoch);
    }
}
```

<a id="20-ordered-pair-and-triple-values"></a>

# 20. Ordered pair and triple values

<a id="overview-17"></a>

## Overview

<a id="choose-container-mutability-deliberately"></a>

### Choose container mutability deliberately

Tuples hold two or three ordered values with mutable and immutable implementations. Pair also implements Map.Entry, mapping left to key and right to value. Prefer a named domain type when positional meaning would be unclear. [Primary contract](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276)

**Package boundary:** `org.apache.commons.lang3.tuple`.

<a id="architecture-17"></a>

## Architecture

<a id="positions-container-state-and-element-state"></a>

### Positions container state and element state

Abstract pair and triple contracts define positions and common operations, while concrete subclasses choose container mutability. An immutable container can still reference mutable elements. Keeping the two levels distinct avoids overstating immutability. [Implementation context](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276)

```plantuml
@startuml
package "org.apache.commons.lang3.tuple" as Current
package "org.apache.commons.lang3.builder" as D0
Current --> D0 : imports
package "org.apache.commons.lang3.function" as D1
Current --> D1 : imports
@enduml
```

<a id="read-the-in-memory-value-shape"></a>

### Read the in-memory value shape

Positions define the in-memory entity shape below; these are not database tables. Mutable and immutable subclasses change container behavior without changing the meaning of left, middle and right. [Pair](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276) [Triple](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Triple.java#L43-L208)

```plantuml
@startuml
entity Pair {
  left : L
  right : R
}
entity Triple {
  left : L
  middle : M
  right : R
}
Pair <|-- ImmutablePair
Pair <|-- MutablePair
Triple <|-- ImmutableTriple
Triple <|-- MutableTriple
@enduml
```

<a id="public-api-17"></a>

## Public API

Choose both null policy and mutability before selecting a factory. Pair's entry semantics are useful for map-related calls but do not assign business meaning to left and right.

<a id="tuple-construction-choices"></a>

### Tuple construction choices

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [ImmutablePair](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/ImmutablePair.java#L39-L203) | An immutable pair consisting of two `Object` elements. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/tuple/ImmutablePair.md) |
| [ImmutableTriple](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/ImmutableTriple.java#L39-L167) | An immutable triple consisting of three `Object` elements. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/tuple/ImmutableTriple.md) |
| [MutablePair](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/MutablePair.java#L33-L195) | A mutable pair consisting of two `Object` elements. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/tuple/MutablePair.md) |
| [MutableTriple](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/MutableTriple.java#L33-L172) | A mutable triple consisting of three `Object` elements. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/tuple/MutableTriple.md) |
| [Pair](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276) | A pair consisting of two elements. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/tuple/Pair.md) |
| [Triple](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Triple.java#L43-L208) | A triple consisting of three elements. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/tuple/Triple.md) |

<a id="pair-of-contract"></a>

### Pair of contract

[Pair.of](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L83-L85) — `public static <L, R> Pair<L, R> of(final L left, final R right)`

| Contract item | Exact source description |
|---|---|
| param | type parameter L The left element type. |
| param | type parameter R The right element type. |
| param | left The left element, may be null. |
| param | right The right element, may be null. |
| return | An immutable pair formed from the two parameters, not null. |

<a id="dependencies-17"></a>

## Dependencies

| Explicit import direction | Production packages |
|---|---|
| Outgoing | `org.apache.commons.lang3.builder`, `org.apache.commons.lang3.function` |
| Incoming | `org.apache.commons.lang3.builder`, `org.apache.commons.lang3.exception`, `org.apache.commons.lang3.time` |

**Import evidence:** [ImmutablePair.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/ImmutablePair.java#L1-L45), [ImmutableTriple.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/ImmutableTriple.java#L1-L45), [MutablePair.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/MutablePair.java#L1-L45).

<a id="configuration-17"></a>

## Configuration

Use nullable or non-null factories and the desired mutable/immutable implementation. Element objects retain their own mutability and comparison requirements. [Relevant setup contracts](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276)

<a id="usage-examples-17"></a>

## Usage Examples

<a id="read-a-named-pair-consistently"></a>

### Read a named pair consistently

Use explicit left and right access so the example keeps the key/value positions consistent. [Pair.of](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L83-L85)

**Program:** `TupleDemo` · **Expected stdout:** `answer=42` · [Complete Java source](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/scripts/examples_iteration_3/TupleDemo.java)

```java
import org.apache.commons.lang3.tuple.Pair;

public final class TupleDemo {
    public static void main(String[] args) throws Exception {
        Pair<String, Integer> pair = Pair.of("answer", 42);
        if (!"answer".equals(pair.getLeft()) || pair.getRight() != 42) {
            throw new IllegalStateException("Unexpected tuple");
        }
        System.out.println(pair.getLeft() + "=" + pair.getRight());
    }
}
```

<a id="21-fluent-bit-sets-and-token-iteration"></a>

# 21. Fluent bit sets and token iteration

<a id="overview-18"></a>

## Overview

<a id="wrap-selected-java-utility-operations"></a>

### Wrap selected Java utility operations

The utility package contains a fluent bit set and an iterable string tokenizer. It complements selected java.util classes rather than replacing collection APIs. Choose it when chaining or iteration makes the operation clearer. [Primary contract](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L38-L636)

**Package boundary:** `org.apache.commons.lang3.util`.

<a id="architecture-18"></a>

## Architecture

<a id="bit-state-and-token-traversal"></a>

### Bit state and token traversal

The bit-set wrapper exposes fluent operations over bit state. The tokenizer presents tokenization through an iterable surface. Both keep instance state, so mutation and iteration behavior belong to the selected operation's contract. [Implementation context](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L38-L636)

```plantuml
@startuml
package "org.apache.commons.lang3.util" as Current
package "org.apache.commons.lang3" as D0
Current --> D0 : imports
@enduml
```

<a id="public-api-18"></a>

## Public API

Use the bit-set API for compact boolean positions and the tokenizer for iterable token access. Check whether a fluent operation mutates the receiver or returns another result.

<a id="utility-wrapper-entry-points"></a>

### Utility wrapper entry points

| Type and exact source | Purpose | Declaration index |
|---|---|---|
| [FluentBitSet](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L38-L636) | A fluent `BitSet` with additional operations. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/util/FluentBitSet.md) |
| [IterableStringTokenizer](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L35-L114) | A `StringTokenizer` that implements `Iterable``<String>` and conversion methods `#toList()` and `#toStream()`. | [Overloads and nested types](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/util/IterableStringTokenizer.md) |

<a id="fluentbitset-set-contract"></a>

### FluentBitSet set contract

[FluentBitSet.set](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L460-L463) — `public FluentBitSet set(final int bitIndex)`

| Contract item | Exact source description |
|---|---|
| param | bitIndex A bit index |
| throws | IndexOutOfBoundsException Thrown if the specified index is negative. |
| return | `this` instance. |

<a id="dependencies-18"></a>

## Dependencies

| Explicit import direction | Production packages |
|---|---|
| Outgoing | `org.apache.commons.lang3` |
| Incoming | `org.apache.commons.lang3.exception` |

**Import evidence:** [FluentBitSet.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L1-L45), [IterableStringTokenizer.java](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L1-L45).

<a id="configuration-18"></a>

## Configuration

Provide initial bit sets or tokenizer text and delimiter choices in Java. Keep shared-state concerns separate from the convenience of method chaining. [Relevant setup contracts](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L38-L636)

<a id="usage-examples-18"></a>

## Usage Examples

<a id="verify-two-bit-updates"></a>

### Verify two bit updates

Read both a set bit and an unset bit to verify the two updates rather than merely observing that some bit is present. [FluentBitSet.set](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L460-L463)

**Program:** `UtilDemo` · **Expected stdout:** `true` · [Complete Java source](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/scripts/examples_iteration_3/UtilDemo.java)

```java
import org.apache.commons.lang3.util.FluentBitSet;

public final class UtilDemo {
    public static void main(String[] args) throws Exception {
        FluentBitSet bits = new FluentBitSet().set(1).set(3);
        boolean present = bits.get(1);
        if (!present || bits.get(2)) {
            throw new IllegalStateException("Unexpected bit state");
        }
        System.out.println(present);
    }
}
```

<a id="22-build-verify-and-diagnose-changes"></a>

# 22. Build verify and diagnose changes

<a id="use-the-configured-quality-gates"></a>

## Use the configured quality gates

A bare Maven invocation runs the POM's clean/verify and quality-check goal list, including license, Checkstyle, binary compatibility, SpotBugs, PMD and Javadoc work. Configured coverage ratios halt the build on failure; they are thresholds rather than measurements from this assignment. Keep a focused regression test alongside a change, then run the wider gates when the required tools are available. [pom.xml:L165-180](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L165-L180)

| Profile | Actual purpose |
|---|---|
| `setup-checkout` | Prepare SVN site content when missing |
| `java8` | Select a Java 8 SpotBugs filter and omit the default Javadoc goal |
| `java9+` | Open selected JDK packages for reflection tests |
| `java15` | Exclude a named Java 15 regression test |
| `java-21-up` | Preserve dynamic agent-loading options |
| `java-25-up` | Set a coverage property |
| `benchmark` | Compile and execute JMH benchmarks while skipping ordinary tests |
| `largeheap` | Set test heap and a large-heap system property |

These profile definitions are build/test policy, not mandatory consumer runtime options. Several dependency and plugin versions come from the parent, so inspect the effective POM instead of inventing inherited values. [pom.xml:L60-103](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L60-L103) [pom.xml:L433-611](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L433-L611)

<a id="measure-a-real-workload"></a>

## Measure a real workload

The benchmark profile binds JMH execution to the test phase and writes JSON under `target`. Use an actual benchmark class and workload before making a throughput or latency claim. Reflection-based string building documents additional work and access constraints compared with explicit field selection, but this assignment did not measure that difference. [pom.xml:L555-603](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L555-L603) [src/test/java/org/apache/commons/lang3/StringUtilsJoinBenchmark.java:L1-645](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/test/java/org/apache/commons/lang3/StringUtilsJoinBenchmark.java#L1-L645) [src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java:L65-82](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java#L65-L82)

```bash
mvn test -Dtest=StringUtilsTest
mvn test -Pbenchmark -Dbenchmark=org.apache.commons.lang3.StringUtilsJoinBenchmark
mvn site
```

<a id="choose-a-source-backed-remedy"></a>

## Choose a source-backed remedy

| Problem | Action and evidence |
|---|---|
| Java 8 remote Javadoc-link mismatch | Inspect its automatically activated profile; it omits the default Javadoc goal. [pom.xml:L475-486](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L475-L486) |
| Reflection tests cannot access JDK members | Inspect `extraArgs`; do not turn these test opens into a universal application requirement. [pom.xml:L489-497](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L489-L497) |
| Windows Javadoc regressions | Check the documented plugin-property pin. [pom.xml:L111-115](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L111-L115) |
| Site build requires SVN/network | Inspect pre-site checkout setup and the building guide. [pom.xml:L434-474](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L434-L474) [src/site/xdoc/building.xml:L51-55](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/xdoc/building.xml#L51-L55) |
| Memoized failures persist | Decide whether failed computations should be retried through recalculate. [src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java:L56-168](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L56-L168) |
| Unique keys accumulate indefinitely | Memoizer is unbounded, with no removal API; do not treat it as an eviction cache. [src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java:L30-49](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L30-L49) |
| Formatter configurations retain memory | Use a validated finite set of factory inputs; the internal clear method is package-private. [src/main/java/org/apache/commons/lang3/time/FastDateFormat.java:L100-110](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L100-L110) [src/main/java/org/apache/commons/lang3/time/FastDateFormat.java:L132-138](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L132-L138) |
| Mutable wrappers/builders race | Use an external access protocol or an appropriate atomic type. [src/main/java/org/apache/commons/lang3/mutable/package-info.java:L18-25](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/package-info.java#L18-L25) [src/main/java/org/apache/commons/lang3/builder/package-info.java:L18-35](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/package-info.java#L18-L35) |

<a id="23-locate-configuration-and-reference-material"></a>

# 23. Locate configuration and reference material

<a id="find-the-controlling-configuration"></a>

## Find the controlling configuration

Most configuration governs builds, analysis, archives and documentation rather than a server deployment. The following map identifies the files present in this checkout. Parent-managed versions require effective-POM inspection; source references below do not assume those versions.

- [.asf.yaml:L1-53](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.asf.yaml#L1-L53) — Repository/ASF metadata or Git policy.

- [.gitattributes:L1-24](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.gitattributes#L1-L24) — Repository/ASF metadata or Git policy.

- [.github/GH-ROBOTS.txt:L1-19](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.github/GH-ROBOTS.txt#L1-L19) — Repository automation or policy.

- [.github/dependabot.yml:L1-26](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.github/dependabot.yml#L1-L26) — Repository automation or policy.

- [.github/pull_request_template.md:L1-30](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.github/pull_request_template.md#L1-L30) — Repository automation or policy.

- [.github/workflows/codeql-analysis.yml:L1-86](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.github/workflows/codeql-analysis.yml#L1-L86) — Repository automation or policy.

- [.github/workflows/dependency-review.yml:L1-31](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.github/workflows/dependency-review.yml#L1-L31) — Repository automation or policy.

- [.github/workflows/maven.yml:L1-59](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.github/workflows/maven.yml#L1-L59) — Repository automation or policy.

- [.github/workflows/scorecards-analysis.yml:L1-69](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.github/workflows/scorecards-analysis.yml#L1-L69) — Repository automation or policy.

- [.gitignore:L1-29](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.gitignore#L1-L29) — Repository/ASF metadata or Git policy.

- [pom.xml:L1-1083](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L1-L1083) — Artifact, Java target, dependencies, plugins and profiles.

- [src/assembly/bin.xml:L1-49](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/assembly/bin.xml#L1-L49) — Distribution archive descriptor.

- [src/assembly/src.xml:L1-46](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/assembly/src.xml#L1-L46) — Distribution archive descriptor.

- [src/changes/release-notes.vm:L1-133](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/changes/release-notes.vm#L1-L133) — Release-note generation template.

- [src/conf/checkstyle/import-control.xml:L1-24](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/conf/checkstyle/import-control.xml#L1-L24) — Checkstyle or import policy.

- [src/conf/pmd-exclude.properties:L1-25](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/conf/pmd-exclude.properties#L1-L25) — PMD rules or exclusions.

- [src/conf/pmd-ruleset.xml:L1-27](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/conf/pmd-ruleset.xml#L1-L27) — PMD rules or exclusions.

- [src/conf/spotbugs-exclude-filter-java8-sb-4.8.6.xml:L1-247](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/conf/spotbugs-exclude-filter-java8-sb-4.8.6.xml#L1-L247) — SpotBugs exclusions.

- [src/conf/spotbugs-exclude-filter.xml:L1-246](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/conf/spotbugs-exclude-filter.xml#L1-L246) — SpotBugs exclusions.

- [src/site/resources/checkstyle/checkstyle-suppressions.xml:L1-29](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/resources/checkstyle/checkstyle-suppressions.xml#L1-L29) — Checkstyle or import policy.

- [src/site/resources/checkstyle/checkstyle.xml:L1-97](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/resources/checkstyle/checkstyle.xml#L1-L97) — Checkstyle or import policy.

- [src/site/site.xml:L1-50](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/site.xml#L1-L50) — Site navigation/report metadata.

- [src/test/resources/java.policy:L1-375](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/test/resources/java.policy#L1-L375) — Security-manager test resource; its related POM execution is commented.

<a id="separate-migration-history-from-current-setup"></a>

## Separate migration history from current setup

Lang 3 uses the `org.apache.commons.lang3` namespace, and the upgrade guide describes the Lang 2 transition. Historical building prose still mentions Ant, but no Ant build file exists in the inspected root, so those commands are not a validated workflow for this checkout. Prefer the actual POM's Java target and Maven lifecycle for current setup. [src/site/xdoc/upgradeto3_0.xml:L1-174](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/xdoc/upgradeto3_0.xml#L1-L174) [src/site/xdoc/building.xml:L62-70](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/xdoc/building.xml#L62-L70) [pom.xml:L126-127](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L126-L127)

<a id="open-the-full-evidence-and-api-indexes"></a>

## Open the full evidence and API indexes

The repository user guide directs readers to package Javadoc. This documentation follows that source while keeping runnable programs distinct from declaration notation and historical examples. Open the [complete API index](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/iteration-3/index.md) for all accessible types and member contracts. [src/site/xdoc/userguide.xml:L29-32](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/xdoc/userguide.xml#L29-L32)

License and attribution are in [LICENSE.txt:L1-202](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/LICENSE.txt#L1-L202) and [NOTICE.txt:L1-5](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/NOTICE.txt#L1-L5). Change history is in [src/changes/changes.xml:L1-2180](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/changes/changes.xml#L1-L2180). The [documentation plan](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/documentation_structure.json) maps sections to files, and [generation checks](D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/generation_validation_iteration_3.json) records local link/rendering checks without claiming a new DUS score.
