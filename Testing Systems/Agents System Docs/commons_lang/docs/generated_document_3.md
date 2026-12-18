# Table of contents

- [1. Find the right operation and read its contract](#c1)
  - [Read contracts and source links accurately](#c1-read-contracts-and-source-links-accurately)
- [2. Build the jar and run a complete example](#c2)
  - [Build and install this exact snapshot](#c2-build-and-install-this-exact-snapshot)
  - [Compile one example and observe its result](#c2-compile-one-example-and-observe-its-result)
- [3. Navigate source boundaries and ownership](#c3)
  - [Locate implementation, tests and build policy](#c3-locate-implementation-tests-and-build-policy)
  - [Separate runtime use from build dependencies](#c3-separate-runtime-use-from-build-dependencies)
  - [Recognize state ownership before sharing instances](#c3-recognize-state-ownership-before-sharing-instances)
- [4. Core language utilities](#c4)
  - [Overview](#c4-overview)
    - [Choose null handling and array mutation deliberately](#c4-choose-null-handling-and-array-mutation-deliberately)
  - [Architecture](#c4-architecture)
  - [Public API](#c4-public-api)
    - [Compare declared results before choosing an overload](#c4-compare-declared-results-before-choosing-an-overload)
    - [Type responsibilities and complete overload reference](#c4-type-responsibilities-and-complete-overload-reference)
  - [Dependencies](#c4-dependencies)
  - [Configuration](#c4-configuration)
  - [Usage Examples](#c4-usage-examples)
    - [Normalize input, validate it, and extend an array](#c4-normalize-input-validate-it-and-extend-an-array)
- [5. Processor architecture](#c5)
  - [Overview](#c5-overview)
    - [Separate JVM architecture from operating-system assumptions](#c5-separate-jvm-architecture-from-operating-system-assumptions)
  - [Architecture](#c5-architecture)
  - [Public API](#c5-public-api)
    - [Compare declared results before choosing an overload](#c5-compare-declared-results-before-choosing-an-overload)
    - [Type responsibilities and complete overload reference](#c5-type-responsibilities-and-complete-overload-reference)
  - [Dependencies](#c5-dependencies)
  - [Configuration](#c5-configuration)
  - [Usage Examples](#c5-usage-examples)
    - [Distinguish a known mapping from an unsupported name](#c5-distinguish-a-known-mapping-from-an-unsupported-name)
- [6. Object builders and reflection](#c6)
  - [Overview](#c6-overview)
    - [Make field order and disclosure explicit](#c6-make-field-order-and-disclosure-explicit)
  - [Architecture](#c6-architecture)
  - [Public API](#c6-public-api)
    - [Compare declared results before choosing an overload](#c6-compare-declared-results-before-choosing-an-overload)
    - [Type responsibilities and complete overload reference](#c6-type-responsibilities-and-complete-overload-reference)
  - [Dependencies](#c6-dependencies)
  - [Configuration](#c6-configuration)
  - [Usage Examples](#c6-usage-examples)
    - [Apply an explicit, stable field priority when ordering](#c6-apply-an-explicit-stable-field-priority-when-ordering)
- [7. Comparable predicates](#c7)
  - [Overview](#c7-overview)
    - [Define inclusive or exclusive boundaries](#c7-define-inclusive-or-exclusive-boundaries)
  - [Architecture](#c7-architecture)
  - [Public API](#c7-public-api)
    - [Compare declared results before choosing an overload](#c7-compare-declared-results-before-choosing-an-overload)
    - [Type responsibilities and complete overload reference](#c7-type-responsibilities-and-complete-overload-reference)
  - [Dependencies](#c7-dependencies)
  - [Configuration](#c7-configuration)
  - [Usage Examples](#c7-usage-examples)
    - [Choose inclusive or exclusive comparable bounds](#c7-choose-inclusive-or-exclusive-comparable-bounds)
- [8. Concurrent initialization and control](#c8)
  - [Overview](#c8-overview)
    - [Choose initialization lifetime before choosing an implementation](#c8-choose-initialization-lifetime-before-choosing-an-implementation)
  - [Architecture](#c8-architecture)
  - [Public API](#c8-public-api)
    - [Compare declared results before choosing an overload](#c8-compare-declared-results-before-choosing-an-overload)
    - [Type responsibilities and complete overload reference](#c8-type-responsibilities-and-complete-overload-reference)
  - [Dependencies](#c8-dependencies)
  - [Configuration](#c8-configuration)
  - [Usage Examples](#c8-usage-examples)
    - [Observe that a repeated key reuses its computation](#c8-observe-that-a-repeated-key-reuses-its-computation)
- [9. Locking visitors](#c9)
  - [Overview](#c9-overview)
    - [Protect access rather than merely wrapping an object](#c9-protect-access-rather-than-merely-wrapping-an-object)
  - [Architecture](#c9-architecture)
  - [Public API](#c9-public-api)
    - [Compare declared results before choosing an overload](#c9-compare-declared-results-before-choosing-an-overload)
    - [Type responsibilities and complete overload reference](#c9-type-responsibilities-and-complete-overload-reference)
  - [Dependencies](#c9-dependencies)
  - [Configuration](#c9-configuration)
  - [Usage Examples](#c9-usage-examples)
    - [Keep reads and writes inside lock-scoped callbacks](#c9-keep-reads-and-writes-inside-lock-scoped-callbacks)
- [10. Listener dispatch](#c10)
  - [Overview](#c10-overview)
    - [Own listener registration and dispatch locally](#c10-own-listener-registration-and-dispatch-locally)
  - [Architecture](#c10-architecture)
  - [Public API](#c10-public-api)
    - [Compare declared results before choosing an overload](#c10-compare-declared-results-before-choosing-an-overload)
    - [Type responsibilities and complete overload reference](#c10-type-responsibilities-and-complete-overload-reference)
  - [Dependencies](#c10-dependencies)
  - [Configuration](#c10-configuration)
  - [Usage Examples](#c10-usage-examples)
    - [Register, dispatch to, and remove a listener](#c10-register-dispatch-to-and-remove-a-listener)
- [11. Exception context and inspection](#c11)
  - [Overview](#c11-overview)
    - [Preserve diagnostics without exposing sensitive values](#c11-preserve-diagnostics-without-exposing-sensitive-values)
  - [Architecture](#c11-architecture)
  - [Public API](#c11-public-api)
    - [Compare declared results before choosing an overload](#c11-compare-declared-results-before-choosing-an-overload)
    - [Type responsibilities and complete overload reference](#c11-type-responsibilities-and-complete-overload-reference)
  - [Dependencies](#c11-dependencies)
  - [Configuration](#c11-configuration)
  - [Usage Examples](#c11-usage-examples)
    - [Accumulate context, then replace a label's values](#c11-accumulate-context-then-replace-a-label-s-values)
- [12. Functional and failable interfaces](#c12)
  - [Overview](#c12-overview)
    - [Keep exception policy at the adapter boundary](#c12-keep-exception-policy-at-the-adapter-boundary)
  - [Architecture](#c12-architecture)
  - [Public API](#c12-public-api)
    - [Compare declared results before choosing an overload](#c12-compare-declared-results-before-choosing-an-overload)
    - [Type responsibilities and complete overload reference](#c12-type-responsibilities-and-complete-overload-reference)
  - [Dependencies](#c12-dependencies)
  - [Configuration](#c12-configuration)
  - [Usage Examples](#c12-usage-examples)
    - [Adapt a checked-exception callback to a JDK supplier](#c12-adapt-a-checked-exception-callback-to-a-jdk-supplier)
- [13. Numeric utilities and fractions](#c13)
  - [Overview](#c13-overview)
    - [Choose parsing rules separately from numeric representation](#c13-choose-parsing-rules-separately-from-numeric-representation)
  - [Architecture](#c13-architecture)
  - [Public API](#c13-public-api)
    - [Compare declared results before choosing an overload](#c13-compare-declared-results-before-choosing-an-overload)
    - [Type responsibilities and complete overload reference](#c13-type-responsibilities-and-complete-overload-reference)
  - [Dependencies](#c13-dependencies)
  - [Configuration](#c13-configuration)
  - [Usage Examples](#c13-usage-examples)
    - [Use rational arithmetic and handle an invalid denominator](#c13-use-rational-arithmetic-and-handle-an-invalid-denominator)
- [14. Mutable value wrappers](#c14)
  - [Overview](#c14-overview)
    - [Use stable holder identity without assuming atomicity](#c14-use-stable-holder-identity-without-assuming-atomicity)
  - [Architecture](#c14-architecture)
  - [Public API](#c14-public-api)
    - [Compare declared results before choosing an overload](#c14-compare-declared-results-before-choosing-an-overload)
    - [Type responsibilities and complete overload reference](#c14-type-responsibilities-and-complete-overload-reference)
  - [Dependencies](#c14-dependencies)
  - [Configuration](#c14-configuration)
  - [Usage Examples](#c14-usage-examples)
    - [Update a captured wrapper in a sequential operation](#c14-update-a-captured-wrapper-in-a-sequential-operation)
- [15. Reflection and generic types](#c15)
  - [Overview](#c15-overview)
    - [Preserve generic types and respect member access](#c15-preserve-generic-types-and-respect-member-access)
  - [Architecture](#c15-architecture)
  - [Public API](#c15-public-api)
    - [Compare declared results before choosing an overload](#c15-compare-declared-results-before-choosing-an-overload)
    - [Type responsibilities and complete overload reference](#c15-type-responsibilities-and-complete-overload-reference)
  - [Dependencies](#c15-dependencies)
  - [Configuration](#c15-configuration)
  - [Usage Examples](#c15-usage-examples)
    - [Capture a generic type and invoke a public method](#c15-capture-a-generic-type-and-invoke-a-public-method)
- [16. Stream adapters and collectors](#c16)
  - [Overview](#c16-overview)
    - [Treat pipelines as consumable operations](#c16-treat-pipelines-as-consumable-operations)
  - [Architecture](#c16-architecture)
  - [Public API](#c16-public-api)
    - [Compare declared results before choosing an overload](#c16-compare-declared-results-before-choosing-an-overload)
    - [Type responsibilities and complete overload reference](#c16-type-responsibilities-and-complete-overload-reference)
  - [Dependencies](#c16-dependencies)
  - [Configuration](#c16-configuration)
  - [Usage Examples](#c16-usage-examples)
    - [Select null-safe factories and consume failable mapping](#c16-select-null-safe-factories-and-consume-failable-mapping)
- [17. Legacy text tools](#c17)
  - [Overview](#c17-overview)
    - [Maintain compatibility while planning text migration](#c17-maintain-compatibility-while-planning-text-migration)
  - [Architecture](#c17-architecture)
  - [Public API](#c17-public-api)
    - [Compare declared results before choosing an overload](#c17-compare-declared-results-before-choosing-an-overload)
    - [Type responsibilities and complete overload reference](#c17-type-responsibilities-and-complete-overload-reference)
  - [Dependencies](#c17-dependencies)
  - [Configuration](#c17-configuration)
  - [Usage Examples](#c17-usage-examples)
    - [Maintain a legacy map-based substitution call](#c17-maintain-a-legacy-map-based-substitution-call)
- [18. Legacy translators](#c18)
  - [Overview](#c18-overview)
    - [Choose translation consumption and composition rules](#c18-choose-translation-consumption-and-composition-rules)
  - [Architecture](#c18-architecture)
  - [Public API](#c18-public-api)
    - [Compare declared results before choosing an overload](#c18-compare-declared-results-before-choosing-an-overload)
    - [Type responsibilities and complete overload reference](#c18-type-responsibilities-and-complete-overload-reference)
  - [Dependencies](#c18-dependencies)
  - [Configuration](#c18-configuration)
  - [Usage Examples](#c18-usage-examples)
    - [Use a compatibility lookup translator](#c18-use-a-compatibility-lookup-translator)
- [19. Dates, durations and timing](#c19)
  - [Overview](#c19-overview)
    - [Make time-zone, locale and state choices visible](#c19-make-time-zone-locale-and-state-choices-visible)
  - [Architecture](#c19-architecture)
  - [Public API](#c19-public-api)
    - [Compare declared results before choosing an overload](#c19-compare-declared-results-before-choosing-an-overload)
    - [Type responsibilities and complete overload reference](#c19-type-responsibilities-and-complete-overload-reference)
  - [Dependencies](#c19-dependencies)
  - [Configuration](#c19-configuration)
  - [Usage Examples](#c19-usage-examples)
    - [Make locale and time zone explicit while timing work](#c19-make-locale-and-time-zone-explicit-while-timing-work)
- [20. Pairs and triples](#c20)
  - [Overview](#c20-overview)
    - [Choose container mutability independently of element mutability](#c20-choose-container-mutability-independently-of-element-mutability)
  - [Architecture](#c20-architecture)
  - [Public API](#c20-public-api)
    - [Compare declared results before choosing an overload](#c20-compare-declared-results-before-choosing-an-overload)
    - [Type responsibilities and complete overload reference](#c20-type-responsibilities-and-complete-overload-reference)
  - [Dependencies](#c20-dependencies)
  - [Configuration](#c20-configuration)
  - [Usage Examples](#c20-usage-examples)
    - [Choose immutable or mutable tuple containers](#c20-choose-immutable-or-mutable-tuple-containers)
- [21. Fluent JDK utility wrappers](#c21)
  - [Overview](#c21-overview)
    - [Account for mutable bits and consumable tokens](#c21-account-for-mutable-bits-and-consumable-tokens)
  - [Architecture](#c21-architecture)
  - [Public API](#c21-public-api)
    - [Compare declared results before choosing an overload](#c21-compare-declared-results-before-choosing-an-overload)
    - [Type responsibilities and complete overload reference](#c21-type-responsibilities-and-complete-overload-reference)
  - [Dependencies](#c21-dependencies)
  - [Configuration](#c21-configuration)
  - [Usage Examples](#c21-usage-examples)
    - [Chain bit operations and consume tokenizer state](#c21-chain-bit-operations-and-consume-tokenizer-state)
- [22. Trace state transitions and extension points](#c22)
  - [Follow a memoized calculation to completion](#c22-follow-a-memoized-calculation-to-completion)
  - [Keep callbacks inside the lock boundary](#c22-keep-callbacks-inside-the-lock-boundary)
  - [Extend through explicit Java contracts](#c22-extend-through-explicit-java-contracts)
  - [Read the in-memory tuple model](#c22-read-the-in-memory-tuple-model)
- [23. Build, measure and maintain trustworthy documentation](#c23)
  - [Choose the smallest useful build command](#c23-choose-the-smallest-useful-build-command)
  - [Identify profile effects before overriding JVM arguments](#c23-identify-profile-effects-before-overriding-jvm-arguments)
  - [Measure performance without confusing cache lifetime](#c23-measure-performance-without-confusing-cache-lifetime)
  - [Diagnose failures by their actual boundary](#c23-diagnose-failures-by-their-actual-boundary)
  - [Maintain examples and generated references independently](#c23-maintain-examples-and-generated-references-independently)

- [Complete overload and extension reference](api-reference/index.md)

<a id="c1"></a>

# 1. Find the right operation and read its contract

Commons Lang adds utility operations and small types around core JDK APIs. It is an **in-process library**, not a service with endpoints or an application database. The current checkout builds `org.apache.commons:commons-lang3:3.22.0-SNAPSHOT` using Java 8 source/target settings and `commons-parent` 107. Source: [pom.xml:L22-44](../pom.xml#L22-L44) and [pom.xml:L122-145](../pom.xml#L122-L145).

Start with the task you need to complete:

| Task | Chapters |
|---|---|
| Normalize inputs, work with arrays or inspect runtime values | [Core utilities](#c4), [architecture](#c5), [numeric helpers](#c13) |
| Implement object methods or carry values | [Builders](#c6), [mutable holders](#c14), [tuples](#c20) |
| Initialize shared data, govern access or dispatch callbacks | [Concurrency](#c8), [locking](#c9), [listeners](#c10) |
| Adapt exception-throwing callbacks or generic/member metadata | [Exceptions](#c11), [functions](#c12), [reflection](#c15), [streams](#c16) |
| Maintain older text callers or make date output deterministic | [Legacy text](#c17), [translation](#c18), [time](#c19) |
| Build, extend or contribute | [Setup](#c2), [repository map](#c3), [state flows](#c22), [development workflow](#c23) |

The package chapters provide decisions, selected contracts, type responsibilities and complete examples. The [declared API reference](api-reference/index.md) holds the full overload/nested-type/protected-member catalog; this guide is not an exhaustive member listing.

<a id="c1-read-contracts-and-source-links-accurately"></a>

## Read contracts and source links accurately

Signatures show the actual declared parameters and return type. A missing `@return` tag does not make a method void; only a declared `void` return means “no value.” A local parameter description can also be absent even when the signature has parameters.

Source links resolve relative to the generated Markdown's location in the repository. Keep `.opencode`, `src`, `pom.xml` and the other referenced files in their existing relative layout when publishing or moving the checkout. API pages compute their own relative links. Moving only a Markdown file into another directory requires rebasing its links; it is not a self-contained archive.

For general background, use the [Apache Commons Lang project site](https://commons.apache.org/proper/commons-lang/) and [published package Javadoc](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/package-summary.html). Those pages describe published releases; the local source links define this snapshot's exact contracts.


<a id="c2"></a>

# 2. Build the jar and run a complete example

<a id="c2-build-and-install-this-exact-snapshot"></a>

## Build and install this exact snapshot

Use an installed Maven and a suitable JDK. The POM targets Java 8 but inherits several tool versions; this checkout does not provide a Maven wrapper or declare a separate minimum Maven version. Run from the repository root:

```bash
mvn package
mvn install
```

Packaging writes the jar under `target`; installation makes the snapshot available to local Maven consumers. See [src/site/xdoc/building.xml:L46-54](../src/site/xdoc/building.xml#L46-L54). The [Maven Getting Started Guide](https://maven.apache.org/guides/getting-started/index.html) explains the lifecycle and local repository if these commands are unfamiliar.

After local installation, a consuming Maven project's dependency is:

```xml
<dependency>
  <groupId>org.apache.commons</groupId>
  <artifactId>commons-lang3</artifactId>
  <version>3.22.0-SNAPSHOT</version>
</dependency>
```

These are checkout coordinates, not a promise of public snapshot availability. The module declares only test-scoped dependencies and names its automatic Java module `org.apache.commons.lang3`. Evidence: [pom.xml:L60-103](../pom.xml#L60-L103) and [pom.xml:L282-297](../pom.xml#L282-L297).

<a id="c2-compile-one-example-and-observe-its-result"></a>

## Compile one example and observe its result

Each example is a complete Java class saved under [.opencode/examples](examples). After packaging, compile the first example:

```bash
javac -cp target/commons-lang3-3.22.0-SNAPSHOT.jar -d .opencode/examples/classes .opencode/examples/NormalizeInput.java
```

On Windows PowerShell, use a semicolon between classpath entries:

```powershell
java -cp "target/commons-lang3-3.22.0-SNAPSHOT.jar;.opencode/examples/classes" NormalizeInput
```

On a POSIX shell, use a colon:

```bash
java -cp "target/commons-lang3-3.22.0-SNAPSHOT.jar:.opencode/examples/classes" NormalizeInput
```

Substitute the file/class name to run another chapter's example. Expected observations are explained beside each program; they are not execution logs for this generation assignment. Newer APIs in the examples require this checkout's jar.


<a id="c3"></a>

# 3. Navigate source boundaries and ownership

<a id="c3-locate-implementation-tests-and-build-policy"></a>

## Locate implementation, tests and build policy

The artifact is organized by Java packages, with development resources beside the implementation:

| Location | Responsibility |
|---|---|
| `src/main/java/org/apache/commons/lang3` | Production classes, interfaces, enums, annotations and package Javadocs |
| `src/main/java/org/apache/commons/lang3/doc-files` | Supplemental Javadoc resources |
| `src/test/java`, `src/test/resources` | JUnit tests, fixtures, benchmarks, test data and stored benchmark output |
| [pom.xml:L1-1083](../pom.xml#L1-L1083) | Coordinates, Java target, dependencies, plugins, profiles and release/coverage settings |
| [src/assembly/bin.xml:L1-49](../src/assembly/bin.xml#L1-L49), [src/assembly/src.xml:L1-46](../src/assembly/src.xml#L1-L46) | Distribution assembly descriptors |
| [src/conf/pmd-ruleset.xml:L1-27](../src/conf/pmd-ruleset.xml#L1-L27), [src/conf/pmd-exclude.properties:L1-25](../src/conf/pmd-exclude.properties#L1-L25) | PMD policy |
| [src/conf/spotbugs-exclude-filter.xml:L1-246](../src/conf/spotbugs-exclude-filter.xml#L1-L246), [src/conf/spotbugs-exclude-filter-java8-sb-4.8.6.xml:L1-247](../src/conf/spotbugs-exclude-filter-java8-sb-4.8.6.xml#L1-L247) | SpotBugs filters and Java 8 override |
| [src/site/resources/checkstyle/checkstyle.xml:L1-97](../src/site/resources/checkstyle/checkstyle.xml#L1-L97), [src/site/resources/checkstyle/checkstyle-suppressions.xml:L1-29](../src/site/resources/checkstyle/checkstyle-suppressions.xml#L1-L29) | Checkstyle rules and suppressions |
| [src/site/site.xml:L1-50](../src/site/site.xml#L1-L50), `src/site/xdoc`, `src/site/resources`, `src/media` | Site navigation, pages, resources and artwork |
| [src/changes/changes.xml:L1-2180](../src/changes/changes.xml#L1-L2180), [src/changes/release-notes.vm:L1-133](../src/changes/release-notes.vm#L1-L133) | Change history and release-note template |
| [.github/workflows/maven.yml:L1-59](../.github/workflows/maven.yml#L1-L59) | Platform/JDK CI and Maven invocation |
| [.github/workflows/codeql-analysis.yml:L1-86](../.github/workflows/codeql-analysis.yml#L1-L86), [.github/workflows/dependency-review.yml:L1-31](../.github/workflows/dependency-review.yml#L1-L31), [.github/workflows/scorecards-analysis.yml:L1-69](../.github/workflows/scorecards-analysis.yml#L1-L69) | Repository security workflows |
| [.asf.yaml:L1-53](../.asf.yaml#L1-L53), [.gitattributes:L1-24](../.gitattributes#L1-L24), [.gitignore:L1-29](../.gitignore#L1-L29) | Repository administration and Git policy |
| [LICENSE.txt:L1-202](../LICENSE.txt#L1-L202), [NOTICE.txt:L1-5](../NOTICE.txt#L1-L5) | Distribution legal information |

The old user-guide page now points to package Javadoc ([src/site/xdoc/userguide.xml:L29-32](../src/site/xdoc/userguide.xml#L29-L32)). Its historical Ant instructions are not a build entry point for this checkout, which has no root Ant build file.

<a id="c3-separate-runtime-use-from-build-dependencies"></a>

## Separate runtime use from build dependencies

Production code imports JDK APIs. JUnit Jupiter/Pioneer, EasyMock, Mockito and JMH support tests or benchmarks. Commons Text is test-scoped for Javadoc links; Commons IO is an additional Javadoc dependency, not a runtime dependency of Lang.

EasyMock is pinned to 5.6.0; Commons Text to 1.15.0; the Commons IO Javadoc property to 2.22.0. Other versions may be inherited. See [pom.xml:L60-103](../pom.xml#L60-L103), [pom.xml:L175-177](../pom.xml#L175-L177) and [pom.xml:L229-240](../pom.xml#L229-L240). Preserve ISO-8859-1 source encoding and UTF-8 reporting output ([pom.xml:L122-123](../pom.xml#L122-L123)).

<a id="c3-recognize-state-ownership-before-sharing-instances"></a>

## Recognize state ownership before sharing instances

Top-level utilities often behave like standalone functions. Builders accumulate state, wrappers retain values, listeners retain registrations, and concurrent initializers/caches manage publication or reuse. The package overview distinguishes these styles and explicitly cautions about character-set thread safety: [src/main/java/org/apache/commons/lang3/package-info.java:L18-29](../src/main/java/org/apache/commons/lang3/package-info.java#L18-L29).

```plantuml
@startuml
title Application-owned in-process library calls
actor Application
component "Utility operations" as U
component "Builders and containers" as V
component "Initialization, locks and listeners" as S
component "Reflection, functions and streams" as A
Application --> U : values and operation arguments
Application --> V : create / append / read
Application --> S : own state and lifecycle
Application --> A : supply types and callbacks
@enduml
```

Package dependency lists below are **explicit-import maps**, not runtime call graphs. Imports resolve to the most-specific actual declaring type, so importing a subpackage does not count as importing its parent. Same-package and fully qualified references without imports are outside that map.


<a id="c4"></a>

# 4. Core language utilities

<a id="c4-overview"></a>

## Overview

<a id="c4-choose-null-handling-and-array-mutation-deliberately"></a>

### Choose null handling and array mutation deliberately

`org.apache.commons.lang3` — Stateless utility methods complement Java language, array, object, string, enum, class-path, serialization, validation, random and runtime APIs. Range types and character sets add small reusable models.

Check each operation's policy instead of treating “null-safe” as a promise about every overload.

| Need | Primary types | Selection rule |
|---|---|---|
| String and character handling | [StringUtils](../src/main/java/org/apache/commons/lang3/StringUtils.java#L142-L9467), [Strings](../src/main/java/org/apache/commons/lang3/Strings.java#L32-L1478), [CharSequenceUtils](../src/main/java/org/apache/commons/lang3/CharSequenceUtils.java#L26-L461), [CharSetUtils](../src/main/java/org/apache/commons/lang3/CharSetUtils.java#L37-L257), [CharSet](../src/main/java/org/apache/commons/lang3/CharSet.java#L40-L328), [CharUtils](../src/main/java/org/apache/commons/lang3/CharUtils.java#L36-L638) | Normalize or inspect text; choose case sensitivity rather than silently relying on it. |
| Arrays and binary values | [ArrayUtils](../src/main/java/org/apache/commons/lang3/ArrayUtils.java#L61-L9848), [ArrayFill](../src/main/java/org/apache/commons/lang3/ArrayFill.java#L30-L275), [ArraySorter](../src/main/java/org/apache/commons/lang3/ArraySorter.java#L29-L171), [Conversion](../src/main/java/org/apache/commons/lang3/Conversion.java#L62-L1412), [BitField](../src/main/java/org/apache/commons/lang3/BitField.java#L73-L455) | Distinguish copying operations from in-place mutation; check each overload's bounds policy. |
| Objects, classes and validation | [ObjectUtils](../src/main/java/org/apache/commons/lang3/ObjectUtils.java#L62-L1348), [ClassUtils](../src/main/java/org/apache/commons/lang3/ClassUtils.java#L52-L1885), [Validate](../src/main/java/org/apache/commons/lang3/Validate.java#L52-L1346), [EnumUtils](../src/main/java/org/apache/commons/lang3/EnumUtils.java#L42-L516), [AnnotationUtils](../src/main/java/org/apache/commons/lang3/AnnotationUtils.java#L53-L424) | Resolve null/default behavior or validate caller assumptions before reflection. |
| Runtime, serialization and random values | [SystemProperties](../src/main/java/org/apache/commons/lang3/SystemProperties.java#L35-L4282), [SystemUtils](../src/main/java/org/apache/commons/lang3/SystemUtils.java#L37-L2504), [ArchUtils](../src/main/java/org/apache/commons/lang3/ArchUtils.java#L33-L149), [SerializationUtils](../src/main/java/org/apache/commons/lang3/SerializationUtils.java#L56-L301), [RandomUtils](../src/main/java/org/apache/commons/lang3/RandomUtils.java#L71-L477), [RandomStringUtils](../src/main/java/org/apache/commons/lang3/RandomStringUtils.java#L81-L1080) | Choose runtime lookup, trusted serialization input, or an explicit random-strength factory. |

<a id="c4-architecture"></a>

## Architecture

```plantuml
@startuml
title Core language utilities
class "StringUtils" as N0
class "Strings" as N1
class "ArrayUtils" as N2
class "Validate" as N3
class "RandomStringUtils" as N4
class "CharSequenceUtils" as N5
class "RandomUtils" as N6
class "ArchUtils" as N7
class "Processor" as N8
N0 ..> N5
N4 ..> N6
N7 ..> N8
@enduml
```

Cross-package participants: [Processor](../src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253).

<a id="c4-public-api"></a>

## Public API

<a id="c4-compare-declared-results-before-choosing-an-overload"></a>

### Compare declared results before choosing an overload

| Source declaration | Result and contract |
|---|---|
| [`public static boolean isBlank(final CharSequence cs)`](../src/main/java/org/apache/commons/lang3/StringUtils.java#L3607-L3615) | `boolean`: `true` if the CharSequence is null, empty or whitespace only. |
| [`public static <T extends CharSequence> T notBlank(final T chars)`](../src/main/java/org/apache/commons/lang3/Validate.java#L814-L816) | `T`: The validated character sequence (never `null` method for chaining). |
| [`public static boolean[] add(final boolean[] array, final boolean element)`](../src/main/java/org/apache/commons/lang3/ArrayUtils.java#L240-L244) | `boolean[]`: A new array containing the existing elements plus the new element. |
| [`public static RandomStringUtils secure()`](../src/main/java/org/apache/commons/lang3/RandomStringUtils.java#L705-L707) | `RandomStringUtils`: The singleton instance based on `SecureRandom#SecureRandom()`. |

<a id="c4-type-responsibilities-and-complete-overload-reference"></a>

### Type responsibilities and complete overload reference

| Declaring type | Purpose | Reference |
|---|---|---|
| [AnnotationUtils](../src/main/java/org/apache/commons/lang3/AnnotationUtils.java#L53-L424) | Helper methods for working with `Annotation` instances. | [Contracts](api-reference/core/AnnotationUtils.md) |
| [AppendableJoiner](../src/main/java/org/apache/commons/lang3/AppendableJoiner.java#L84-L313) | Joins an array or `Iterable` into an existing `Appendable` like a `StringBuilder`; with the goal for call sites to avoid creating intermediary Strings. | [Contracts](api-reference/core/AppendableJoiner.md) |
| [ArchUtils](../src/main/java/org/apache/commons/lang3/ArchUtils.java#L33-L149) | Provides methods for identifying the architecture of the current JVM based on the `"os.arch"` system property. | [Contracts](api-reference/core/ArchUtils.md) |
| [ArrayFill](../src/main/java/org/apache/commons/lang3/ArrayFill.java#L30-L275) | Fills and returns arrays in the fluent style. | [Contracts](api-reference/core/ArrayFill.md) |
| [ArraySorter](../src/main/java/org/apache/commons/lang3/ArraySorter.java#L29-L171) | Sorts and returns arrays in the fluent style. | [Contracts](api-reference/core/ArraySorter.md) |
| [ArrayUtils](../src/main/java/org/apache/commons/lang3/ArrayUtils.java#L61-L9848) | Operations on arrays, primitive arrays (like `int[]`) and primitive wrapper arrays (like `Integer[]`). | [Contracts](api-reference/core/ArrayUtils.md) |
| [AutoCloseables](../src/main/java/org/apache/commons/lang3/AutoCloseables.java#L35-L146) | Static operations on `AutoCloseable`. | [Contracts](api-reference/core/AutoCloseables.md) |
| [BitField](../src/main/java/org/apache/commons/lang3/BitField.java#L73-L455) | Supports operations on bit-mapped fields. | [Contracts](api-reference/core/BitField.md) |
| [BooleanUtils](../src/main/java/org/apache/commons/lang3/BooleanUtils.java#L41-L1258) | Operations on boolean primitives and Boolean objects. | [Contracts](api-reference/core/BooleanUtils.md) |
| [CachedRandomBits](../src/main/java/org/apache/commons/lang3/CachedRandomBits.java#L38-L140) | Generates random integers of specific bit length. **Package-private implementation.** | [Boundary](api-reference/core/CachedRandomBits.md) |
| [CharEncoding](../src/main/java/org/apache/commons/lang3/CharEncoding.java#L44-L138) | Character encoding names required of every implementation of the Java platform. | [Contracts](api-reference/core/CharEncoding.md) |
| [CharRange](../src/main/java/org/apache/commons/lang3/CharRange.java#L43-L444) | See the source contract and the per-type reference for this declaration. **Package-private implementation.** | [Boundary](api-reference/core/CharRange.md) |
| [CharSequenceUtils](../src/main/java/org/apache/commons/lang3/CharSequenceUtils.java#L26-L461) | Operations on `CharSequence` that are `null` safe. | [Contracts](api-reference/core/CharSequenceUtils.md) |
| [CharSet](../src/main/java/org/apache/commons/lang3/CharSet.java#L40-L328) | A set of characters. | [Contracts](api-reference/core/CharSet.md) |
| [Charsets](../src/main/java/org/apache/commons/lang3/Charsets.java#L35-L68) | Internal use only. **Package-private implementation.** | [Boundary](api-reference/core/Charsets.md) |
| [CharSetUtils](../src/main/java/org/apache/commons/lang3/CharSetUtils.java#L37-L257) | Operations on `CharSet` instances. | [Contracts](api-reference/core/CharSetUtils.md) |
| [CharUtils](../src/main/java/org/apache/commons/lang3/CharUtils.java#L36-L638) | Operations on char primitives and Character objects. | [Contracts](api-reference/core/CharUtils.md) |
| [ClassLoaderUtils](../src/main/java/org/apache/commons/lang3/ClassLoaderUtils.java#L30-L90) | Helps work with `ClassLoader`. | [Contracts](api-reference/core/ClassLoaderUtils.md) |
| [ClassPathUtils](../src/main/java/org/apache/commons/lang3/ClassPathUtils.java#L31-L213) | See the source contract and the per-type reference for this declaration. | [Contracts](api-reference/core/ClassPathUtils.md) |
| [ClassUtils](../src/main/java/org/apache/commons/lang3/ClassUtils.java#L52-L1885) | Operates on classes without using reflection. | [Contracts](api-reference/core/ClassUtils.md) |
| [Conversion](../src/main/java/org/apache/commons/lang3/Conversion.java#L62-L1412) | Static methods to convert a type into another, with endianness and bit ordering awareness. | [Contracts](api-reference/core/Conversion.md) |
| [DoubleRange](../src/main/java/org/apache/commons/lang3/DoubleRange.java#L29-L112) | Specializes `NumberRange` for `Double`s. | [Contracts](api-reference/core/DoubleRange.md) |
| [EnumUtils](../src/main/java/org/apache/commons/lang3/EnumUtils.java#L42-L516) | Provides methods for Java enums. | [Contracts](api-reference/core/EnumUtils.md) |
| [Functions](../src/main/java/org/apache/commons/lang3/Functions.java#L75-L684) | This class provides utility functions, and classes for working with the `java.util.function` package, or more generally, with Java 8 lambdas. | [Contracts](api-reference/core/Functions.md) |
| [IntegerRange](../src/main/java/org/apache/commons/lang3/IntegerRange.java#L31-L121) | Specializes `NumberRange` for `Integer`s. | [Contracts](api-reference/core/IntegerRange.md) |
| [JavaVersion](../src/main/java/org/apache/commons/lang3/JavaVersion.java#L27-L438) | Enumerates all known versions of the Java specification. | [Contracts](api-reference/core/JavaVersion.md) |
| [LocaleUtils](../src/main/java/org/apache/commons/lang3/LocaleUtils.java#L44-L478) | Operations to assist when working with a `Locale`. | [Contracts](api-reference/core/LocaleUtils.md) |
| [LongRange](../src/main/java/org/apache/commons/lang3/LongRange.java#L31-L122) | Specializes `NumberRange` for `Long`s. | [Contracts](api-reference/core/LongRange.md) |
| [NotImplementedException](../src/main/java/org/apache/commons/lang3/NotImplementedException.java#L45-L138) | Thrown to indicate that a block of code has not been implemented. | [Contracts](api-reference/core/NotImplementedException.md) |
| [NumberRange](../src/main/java/org/apache/commons/lang3/NumberRange.java#L31-L49) | Specializes `Range` for `Number`s. | [Contracts](api-reference/core/NumberRange.md) |
| [ObjectUtils](../src/main/java/org/apache/commons/lang3/ObjectUtils.java#L62-L1348) | See the source contract and the per-type reference for this declaration. | [Contracts](api-reference/core/ObjectUtils.md) |
| [RandomStringUtils](../src/main/java/org/apache/commons/lang3/RandomStringUtils.java#L81-L1080) | Generates random `String`s. | [Contracts](api-reference/core/RandomStringUtils.md) |
| [RandomUtils](../src/main/java/org/apache/commons/lang3/RandomUtils.java#L71-L477) | Supplements the standard `Random` class. | [Contracts](api-reference/core/RandomUtils.md) |
| [Range](../src/main/java/org/apache/commons/lang3/Range.java#L41-L675) | An immutable range of objects from a minimum to maximum point inclusive. | [Contracts](api-reference/core/Range.md) |
| [RegExUtils](../src/main/java/org/apache/commons/lang3/RegExUtils.java#L29-L791) | Helpers to process Strings using regular expressions. | [Contracts](api-reference/core/RegExUtils.md) |
| [RuntimeEnvironment](../src/main/java/org/apache/commons/lang3/RuntimeEnvironment.java#L31-L147) | Helps query the runtime environment. | [Contracts](api-reference/core/RuntimeEnvironment.md) |
| [SerializableObject](../src/main/java/org/apache/commons/lang3/SerializableObject.java#L25-L28) | A simple serializable object for allowing Object locks to be final. **Package-private implementation.** | [Boundary](api-reference/core/SerializableObject.md) |
| [SerializationException](../src/main/java/org/apache/commons/lang3/SerializationException.java#L32-L81) | Exception thrown when the Serialization process fails. | [Contracts](api-reference/core/SerializationException.md) |
| [SerializationUtils](../src/main/java/org/apache/commons/lang3/SerializationUtils.java#L56-L301) | Performs additional functionality for serialization. | [Contracts](api-reference/core/SerializationUtils.md) |
| [Streams](../src/main/java/org/apache/commons/lang3/Streams.java#L71-L576) | Provides utility functions, and classes for working with the `java.util.stream` package, or more generally, with Java 8 lambdas. | [Contracts](api-reference/core/Streams.md) |
| [StringEscapeUtils](../src/main/java/org/apache/commons/lang3/StringEscapeUtils.java#L46-L877) | Escapes and unescapes `String`s for Java, Java Script, HTML and XML. | [Contracts](api-reference/core/StringEscapeUtils.md) |
| [Strings](../src/main/java/org/apache/commons/lang3/Strings.java#L32-L1478) | String operations where you choose case-sensitive `#CS` vs. case-insensitive `#CI` through a singleton instance. | [Contracts](api-reference/core/Strings.md) |
| [StringUtils](../src/main/java/org/apache/commons/lang3/StringUtils.java#L142-L9467) | Provides null-aware string and character-sequence inspection, extraction, joining and transformation helpers. | [Contracts](api-reference/core/StringUtils.md) |
| [SystemProperties](../src/main/java/org/apache/commons/lang3/SystemProperties.java#L35-L4282) | Accesses current System Property names and values. | [Contracts](api-reference/core/SystemProperties.md) |
| [SystemUtils](../src/main/java/org/apache/commons/lang3/SystemUtils.java#L37-L2504) | Helpers for `System`. | [Contracts](api-reference/core/SystemUtils.md) |
| [ThreadUtils](../src/main/java/org/apache/commons/lang3/ThreadUtils.java#L42-L543) | Helpers for `Thread` and `ThreadGroup`. | [Contracts](api-reference/core/ThreadUtils.md) |
| [Validate](../src/main/java/org/apache/commons/lang3/Validate.java#L52-L1346) | This class assists in validating arguments. | [Contracts](api-reference/core/Validate.md) |

<a id="c4-dependencies"></a>

## Dependencies

| Direction | Exact production packages |
|---|---|
| Imports from | [org.apache.commons.lang3.arch](#c5), [org.apache.commons.lang3.builder](#c6), [org.apache.commons.lang3.exception](#c11), [org.apache.commons.lang3.function](#c12), [org.apache.commons.lang3.math](#c13), [org.apache.commons.lang3.mutable](#c14), [org.apache.commons.lang3.stream](#c16), [org.apache.commons.lang3.text](#c17), [org.apache.commons.lang3.text.translate](#c18), [org.apache.commons.lang3.time](#c19) |
| Imported by | [org.apache.commons.lang3.builder](#c6), [org.apache.commons.lang3.compare](#c7), [org.apache.commons.lang3.concurrent](#c8), [org.apache.commons.lang3.event](#c10), [org.apache.commons.lang3.exception](#c11), [org.apache.commons.lang3.math](#c13), [org.apache.commons.lang3.mutable](#c14), [org.apache.commons.lang3.reflect](#c15), [org.apache.commons.lang3.stream](#c16), [org.apache.commons.lang3.text](#c17), [org.apache.commons.lang3.text.translate](#c18), [org.apache.commons.lang3.time](#c19), [org.apache.commons.lang3.util](#c21) |

[Import declarations and their defining packages](api-reference/dependencies.md#org-apache-commons-lang3).

<a id="c4-configuration"></a>

## Configuration

Use static methods for the utility families. Choose case behavior through Strings.CS or Strings.CI; choose random strength explicitly. SystemProperties reads current Java system properties; SystemUtils exposes environment-derived constants. These are JVM properties, not a required application .env file. Random secureStrong uses the Java security property securerandom.strongAlgorithms; insecure is not suitable for cryptographic use.

<a id="c4-usage-examples"></a>

## Usage Examples

<a id="c4-normalize-input-validate-it-and-extend-an-array"></a>

### Normalize input, validate it, and extend an array

[NormalizeInput.java](examples/NormalizeInput.java) · [StringUtils](../src/main/java/org/apache/commons/lang3/StringUtils.java#L142-L9467), [Validate](../src/main/java/org/apache/commons/lang3/Validate.java#L52-L1346), [ArrayUtils](../src/main/java/org/apache/commons/lang3/ArrayUtils.java#L61-L9848).

```java
import java.util.Arrays;
import org.apache.commons.lang3.ArrayUtils;
import org.apache.commons.lang3.StringUtils;
import org.apache.commons.lang3.Validate;

public class NormalizeInput {
    public static void main(String[] args) {
        String name = StringUtils.trimToEmpty("  Ada  ");
        Validate.notBlank(name);
        int[] original = {1, 2};
        int[] extended = ArrayUtils.add(original, 3);
        System.out.println("name=" + name);
        System.out.println("missing=" + StringUtils.isBlank(null));
        System.out.println("original=" + Arrays.toString(original));
        System.out.println("extended=" + Arrays.toString(extended));
    }
}
```

**Expected observation:** name=Ada; missing=true; original=[1, 2]; extended=[1, 2, 3] (one item per line).

Read edge-case assertions in [ArrayUtilsTest.java](../src/test/java/org/apache/commons/lang3/ArrayUtilsTest.java#L1-L7081), [RandomStringUtilsTest.java](../src/test/java/org/apache/commons/lang3/RandomStringUtilsTest.java#L1-L1087).


<a id="c5"></a>

# 5. Processor architecture

<a id="c5-overview"></a>

## Overview

<a id="c5-separate-jvm-architecture-from-operating-system-assumptions"></a>

### Separate JVM architecture from operating-system assumptions

`org.apache.commons.lang3.arch` — A processor description separates bitness from processor family. The root architecture utility maps architecture names to these descriptions.

The lookup recognizes JVM architecture names; unknown aliases are an ordinary null result, not a discovery failure.

| Need | Primary types | Selection rule |
|---|---|---|
| Describe a processor | [Processor](../src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253) | Use architecture bitness and family independently; the root ArchUtils lookup is based on JVM architecture names, not an operating-system probe. |

<a id="c5-architecture"></a>

## Architecture

```plantuml
@startuml
title Processor architecture
class "Processor" as N0
class "ArchUtils" as N1
N1 ..> N0
@enduml
```

Cross-package participants: [ArchUtils](../src/main/java/org/apache/commons/lang3/ArchUtils.java#L33-L149).

<a id="c5-public-api"></a>

## Public API

<a id="c5-compare-declared-results-before-choosing-an-overload"></a>

### Compare declared results before choosing an overload

| Source declaration | Result and contract |
|---|---|
| [`public Arch getArch()`](../src/main/java/org/apache/commons/lang3/arch/Processor.java#L166-L168) | `Arch`: A `Arch` enum. |
| [`public Type getType()`](../src/main/java/org/apache/commons/lang3/arch/Processor.java#L177-L179) | `Type`: A `Type` enum. |
| [`public static Processor getProcessor()`](../src/main/java/org/apache/commons/lang3/ArchUtils.java#L76-L78) | `Processor`: A `Processor` when supported, else `null`. |

<a id="c5-type-responsibilities-and-complete-overload-reference"></a>

### Type responsibilities and complete overload reference

| Declaring type | Purpose | Reference |
|---|---|---|
| [Processor](../src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253) | Represents a microprocessor and defines some properties like architecture and type. | [Contracts](api-reference/arch/Processor.md) |

<a id="c5-dependencies"></a>

## Dependencies

| Direction | Exact production packages |
|---|---|
| Imports from | No other production package explicitly imported |
| Imported by | [org.apache.commons.lang3](#c4) |

[Import declarations and their defining packages](api-reference/dependencies.md#org-apache-commons-lang3-arch).

<a id="c5-configuration"></a>

## Configuration

Construct processor descriptions with the nested architecture and type enum values. Architecture lookup is provided by the root utility; this package does not configure or detect hardware by contacting a service.

The no-argument [ArchUtils.getProcessor](../src/main/java/org/apache/commons/lang3/ArchUtils.java#L76-L78) reads `os.arch`; it describes the JVM's architecture, not an independent hardware/OS probe.

<a id="c5-usage-examples"></a>

## Usage Examples

<a id="c5-distinguish-a-known-mapping-from-an-unsupported-name"></a>

### Distinguish a known mapping from an unsupported name

[InspectArchitecture.java](examples/InspectArchitecture.java) · [ArchUtils](../src/main/java/org/apache/commons/lang3/ArchUtils.java#L33-L149), [Processor](../src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253).

```java
import org.apache.commons.lang3.ArchUtils;
import org.apache.commons.lang3.arch.Processor;

public class InspectArchitecture {
    public static void main(String[] args) {
        Processor known = ArchUtils.getProcessor("amd64");
        Processor unknown = ArchUtils.getProcessor("not-a-jvm-architecture");
        if (known == null) {
            throw new IllegalStateException("Expected a known alias");
        }
        System.out.println("64-bit=" + known.is64Bit());
        System.out.println("x86=" + known.isX86());
        System.out.println("unsupported=" + (unknown == null));
    }
}
```

**Expected observation:** 64-bit=true; x86=true; unsupported=true.

Read edge-case assertions in [ProcessorTest.java](../src/test/java/org/apache/commons/lang3/arch/ProcessorTest.java#L1-L85).


<a id="c6"></a>

# 6. Object builders and reflection

<a id="c6-overview"></a>

## Overview

<a id="c6-make-field-order-and-disclosure-explicit"></a>

### Make field order and disclosure explicit

`org.apache.commons.lang3.builder` — Fluent builders assemble equality, hash codes, ordering, string representations and object differences. Reflection variants inspect fields, while exclusion annotations control selected fields.

Explicit builders let the caller choose fields and their order; reflection variants trade that control for field traversal and exclusion settings.

| Need | Primary types | Selection rule |
|---|---|---|
| Explicit field traversal | [EqualsBuilder](../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L110-L1172), [HashCodeBuilder](../src/main/java/org/apache/commons/lang3/builder/HashCodeBuilder.java#L110-L1012), [CompareToBuilder](../src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java#L118-L1030), [ToStringBuilder](../src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java#L110-L1180) | Append fields in the intended order and keep equality/hash-code choices consistent. |
| Reflection and differences | [ReflectionToStringBuilder](../src/main/java/org/apache/commons/lang3/builder/ReflectionToStringBuilder.java#L100-L853), [ReflectionDiffBuilder](../src/main/java/org/apache/commons/lang3/builder/ReflectionDiffBuilder.java#L82-L345), [DiffBuilder](../src/main/java/org/apache/commons/lang3/builder/DiffBuilder.java#L75-L630), [ToStringStyle](../src/main/java/org/apache/commons/lang3/builder/ToStringStyle.java#L75-L2614) | Use exclusions and styles deliberately; a reflected representation can expose field values. |

<a id="c6-architecture"></a>

## Architecture

```plantuml
@startuml
title Object builders and reflection
interface "Builder" as N0
class "CompareToBuilder" as N1
class "EqualsBuilder" as N2
class "HashCodeBuilder" as N3
class "ToStringBuilder" as N4
class "ReflectionDiffBuilder" as N5
class "DiffBuilder" as N6
class "ToStringStyle" as N7
N1 ..|> N0
N5 ..> N6
N4 ..> N7
@enduml
```

<a id="c6-public-api"></a>

## Public API

<a id="c6-compare-declared-results-before-choosing-an-overload"></a>

### Compare declared results before choosing an overload

| Source declaration | Result and contract |
|---|---|
| [`public CompareToBuilder append(final boolean lhs, final boolean rhs)`](../src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java#L423-L429) | `CompareToBuilder`: `this` instance. |
| [`public int toComparison()`](../src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java#L1027-L1029) | `int`: final comparison result. |
| [`public boolean isEquals()`](../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L947-L949) | `boolean`: boolean |
| [`public int toHashCode()`](../src/main/java/org/apache/commons/lang3/builder/HashCodeBuilder.java#L1008-L1010) | `int`: `hashCode` based on the fields appended |

<a id="c6-type-responsibilities-and-complete-overload-reference"></a>

### Type responsibilities and complete overload reference

| Declaring type | Purpose | Reference |
|---|---|---|
| [AbstractReflection](../src/main/java/org/apache/commons/lang3/builder/AbstractReflection.java#L38-L217) | Abstracts reflection access for reflection-based classes in this package. | [Contracts](api-reference/builder/AbstractReflection.md) |
| [AbstractSupplier](../src/main/java/org/apache/commons/lang3/builder/AbstractSupplier.java#L30-L55) | Abstracts supplying an instance of `T`. | [Contracts](api-reference/builder/AbstractSupplier.md) |
| [Builder](../src/main/java/org/apache/commons/lang3/builder/Builder.java#L75-L85) | The Builder interface is designed to designate a class as a builder object in the Builder design pattern. | [Contracts](api-reference/builder/Builder.md) |
| [CompareToBuilder](../src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java#L118-L1030) | Assists in implementing `Comparable#compareTo(Object)` methods. | [Contracts](api-reference/builder/CompareToBuilder.md) |
| [Diff](../src/main/java/org/apache/commons/lang3/builder/Diff.java#L36-L108) | A `Diff` contains the differences between two `Diffable` class fields. | [Contracts](api-reference/builder/Diff.md) |
| [Diffable](../src/main/java/org/apache/commons/lang3/builder/Diffable.java#L44-L56) | `Diffable` classes can be compared with other objects for differences. | [Contracts](api-reference/builder/Diffable.md) |
| [DiffBuilder](../src/main/java/org/apache/commons/lang3/builder/DiffBuilder.java#L75-L630) | Assists in implementing `Diffable#diff(Object)` methods. | [Contracts](api-reference/builder/DiffBuilder.md) |
| [DiffExclude](../src/main/java/org/apache/commons/lang3/builder/DiffExclude.java#L30-L34) | Excludes a field from being used by the `ReflectionDiffBuilder`. | [Contracts](api-reference/builder/DiffExclude.md) |
| [DiffResult](../src/main/java/org/apache/commons/lang3/builder/DiffResult.java#L39-L195) | A `DiffResult` contains a collection of the differences between two `Diffable` objects. | [Contracts](api-reference/builder/DiffResult.md) |
| [EqualsBuilder](../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L110-L1172) | Assists in implementing `Object#equals(Object)` methods. | [Contracts](api-reference/builder/EqualsBuilder.md) |
| [EqualsExclude](../src/main/java/org/apache/commons/lang3/builder/EqualsExclude.java#L30-L34) | Excludes a field from being used by the various `reflectionEquals` methods defined on `EqualsBuilder`. | [Contracts](api-reference/builder/EqualsExclude.md) |
| [HashCodeBuilder](../src/main/java/org/apache/commons/lang3/builder/HashCodeBuilder.java#L110-L1012) | Assists in implementing `Object#hashCode()` methods. | [Contracts](api-reference/builder/HashCodeBuilder.md) |
| [HashCodeExclude](../src/main/java/org/apache/commons/lang3/builder/HashCodeExclude.java#L30-L34) | Exclude a field from being used by the various `reflectionHashcode` methods defined on `HashCodeBuilder`. | [Contracts](api-reference/builder/HashCodeExclude.md) |
| [IDKey](../src/main/java/org/apache/commons/lang3/builder/IDKey.java#L27-L74) | Wrap an identity key (System.identityHashCode()) so that an object can only be equal() to itself. **Package-private implementation.** | [Boundary](api-reference/builder/IDKey.md) |
| [MultilineRecursiveToStringStyle](../src/main/java/org/apache/commons/lang3/builder/MultilineRecursiveToStringStyle.java#L67-L217) | Works with `ToStringBuilder` to create a "deep" `toString`. | [Contracts](api-reference/builder/MultilineRecursiveToStringStyle.md) |
| [RecursiveToStringStyle](../src/main/java/org/apache/commons/lang3/builder/RecursiveToStringStyle.java#L64-L230) | Works with `ToStringBuilder` to create a "deep" `toString`. | [Contracts](api-reference/builder/RecursiveToStringStyle.md) |
| [Reflection](../src/main/java/org/apache/commons/lang3/builder/Reflection.java#L26-L44) | Package-private reflection code. **Package-private implementation.** | [Boundary](api-reference/builder/Reflection.md) |
| [ReflectionDiffBuilder](../src/main/java/org/apache/commons/lang3/builder/ReflectionDiffBuilder.java#L82-L345) | Assists in implementing `Diffable#diff(Object)` methods. | [Contracts](api-reference/builder/ReflectionDiffBuilder.md) |
| [ReflectionToStringBuilder](../src/main/java/org/apache/commons/lang3/builder/ReflectionToStringBuilder.java#L100-L853) | Assists in implementing `Object#toString()` methods using reflection. | [Contracts](api-reference/builder/ReflectionToStringBuilder.md) |
| [StandardToStringStyle](../src/main/java/org/apache/commons/lang3/builder/StandardToStringStyle.java#L36-L560) | Works with `ToStringBuilder` to create a `toString`. | [Contracts](api-reference/builder/StandardToStringStyle.md) |
| [ToStringBuilder](../src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java#L110-L1180) | Assists in implementing `Object#toString()` methods. | [Contracts](api-reference/builder/ToStringBuilder.md) |
| [ToStringExclude](../src/main/java/org/apache/commons/lang3/builder/ToStringExclude.java#L30-L34) | Excludes a field from being used by the `ReflectionToStringBuilder`. | [Contracts](api-reference/builder/ToStringExclude.md) |
| [ToStringStyle](../src/main/java/org/apache/commons/lang3/builder/ToStringStyle.java#L75-L2614) | Controls `String` formatting for `ToStringBuilder`. | [Contracts](api-reference/builder/ToStringStyle.md) |
| [ToStringSummary](../src/main/java/org/apache/commons/lang3/builder/ToStringSummary.java#L36-L40) | Use this annotation on the fields to get the summary instead of the detailed information when using `ReflectionToStringBuilder`. | [Contracts](api-reference/builder/ToStringSummary.md) |

<a id="c6-dependencies"></a>

## Dependencies

| Direction | Exact production packages |
|---|---|
| Imports from | [org.apache.commons.lang3](#c4), [org.apache.commons.lang3.function](#c12), [org.apache.commons.lang3.mutable](#c14), [org.apache.commons.lang3.reflect](#c15), [org.apache.commons.lang3.stream](#c16), [org.apache.commons.lang3.tuple](#c20) |
| Imported by | [org.apache.commons.lang3](#c4), [org.apache.commons.lang3.concurrent](#c8), [org.apache.commons.lang3.concurrent.locks](#c9), [org.apache.commons.lang3.reflect](#c15), [org.apache.commons.lang3.text](#c17), [org.apache.commons.lang3.tuple](#c20) |

[Import declarations and their defining packages](api-reference/dependencies.md#org-apache-commons-lang3-builder).

<a id="c6-configuration"></a>

## Configuration

Configure state through builder calls, styles, exclusion fields, and reflection options. Reflection access depends on Java access rules and module openness; no package-specific environment variable is declared.

<a id="c6-usage-examples"></a>

## Usage Examples

<a id="c6-apply-an-explicit-stable-field-priority-when-ordering"></a>

### Apply an explicit, stable field priority when ordering

[OrderTickets.java](examples/OrderTickets.java) · [CompareToBuilder](../src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java#L118-L1030).

```java
import org.apache.commons.lang3.builder.CompareToBuilder;

public class OrderTickets {
    static final class Ticket implements Comparable<Ticket> {
        private final int priority;
        private final String title;

        Ticket(int priority, String title) {
            this.priority = priority;
            this.title = title;
        }

        @Override
        public int compareTo(Ticket other) {
            return new CompareToBuilder()
                .append(priority, other.priority)
                .append(title, other.title)
                .toComparison();
        }
    }

    public static void main(String[] args) {
        Ticket first = new Ticket(1, "alpha");
        Ticket second = new Ticket(1, "beta");
        System.out.println("first before second=" + (first.compareTo(second) < 0));
    }
}
```

**Expected observation:** first before second=true.

Read edge-case assertions in [CompareToBuilderTest.java](../src/test/java/org/apache/commons/lang3/builder/CompareToBuilderTest.java#L1-L1210), [DiffBuilderTest.java](../src/test/java/org/apache/commons/lang3/builder/DiffBuilderTest.java#L1-L628).


<a id="c7"></a>

# 7. Comparable predicates

<a id="c7-overview"></a>

## Overview

<a id="c7-define-inclusive-or-exclusive-boundaries"></a>

### Define inclusive or exclusive boundaries

`org.apache.commons.lang3.compare` — Comparison helpers provide readable checks and predicates around Comparable values, plus an object-to-string comparator.

Predicates and one-off checks share Comparable-based ordering; choose endpoint inclusion before reusing a condition.

| Need | Primary types | Selection rule |
|---|---|---|
| Reusable conditions | [ComparableUtils](../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L36-L250) | Build a predicate for repeated checks, or an instance check for a single value. |
| String-based ordering | [ObjectToStringComparator](../src/main/java/org/apache/commons/lang3/compare/ObjectToStringComparator.java#L30-L79) | Use only when ordering by string representation is the intended semantics. |

<a id="c7-architecture"></a>

## Architecture

```plantuml
@startuml
title Comparable predicates
class "ComparableUtils" as N0
class "ObjectToStringComparator" as N1
note "Package entry points; no relationship implied by placement" as N
@enduml
```

<a id="c7-public-api"></a>

## Public API

<a id="c7-compare-declared-results-before-choosing-an-overload"></a>

### Compare declared results before choosing an overload

| Source declaration | Result and contract |
|---|---|
| [`public static <A extends Comparable<A>> Predicate<A> between(final A b, final A c)`](../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L140-L142) | `Predicate<A>`: A predicate for true if the tested object is between b and c |
| [`public static <A extends Comparable<A>> Predicate<A> betweenExclusive(final A b, final A c)`](../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L152-L154) | `Predicate<A>`: A predicate for true if the tested object is between b and c and not equal to those |
| [`public static <A extends Comparable<A>> ComparableCheckBuilder<A> is(final A a)`](../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L186-L188) | `ComparableCheckBuilder<A>`: A builder object with further methods |

<a id="c7-type-responsibilities-and-complete-overload-reference"></a>

### Type responsibilities and complete overload reference

| Declaring type | Purpose | Reference |
|---|---|---|
| [ComparableUtils](../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L36-L250) | Helper translating `Comparable#compareTo` results to booleans. | [Contracts](api-reference/compare/ComparableUtils.md) |
| [ObjectToStringComparator](../src/main/java/org/apache/commons/lang3/compare/ObjectToStringComparator.java#L30-L79) | Compares Object's `Object#toString()` values. | [Contracts](api-reference/compare/ObjectToStringComparator.md) |

<a id="c7-dependencies"></a>

## Dependencies

| Direction | Exact production packages |
|---|---|
| Imports from | [org.apache.commons.lang3](#c4) |
| Imported by | No other production package explicitly imports a declared type here |

[Import declarations and their defining packages](api-reference/dependencies.md#org-apache-commons-lang3-compare).

<a id="c7-configuration"></a>

## Configuration

Supply Comparable values or predicate bounds as method arguments. Inclusive and exclusive bounds are distinct APIs.

<a id="c7-usage-examples"></a>

## Usage Examples

<a id="c7-choose-inclusive-or-exclusive-comparable-bounds"></a>

### Choose inclusive or exclusive comparable bounds

[CheckBounds.java](examples/CheckBounds.java) · [ComparableUtils](../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L36-L250).

```java
import java.util.function.Predicate;
import org.apache.commons.lang3.compare.ComparableUtils;

public class CheckBounds {
    public static void main(String[] args) {
        Predicate<Integer> inclusive = ComparableUtils.between(1, 10);
        Predicate<Integer> exclusive = ComparableUtils.betweenExclusive(1, 10);
        System.out.println("inclusive endpoint=" + inclusive.test(1));
        System.out.println("exclusive endpoint=" + exclusive.test(1));
        System.out.println("interior=" + ComparableUtils.is(5).between(1, 10));
        System.out.println("outside=" + inclusive.test(11));
    }
}
```

**Expected observation:** inclusive endpoint=true; exclusive endpoint=false; interior=true; outside=false.

Read edge-case assertions in [ComparableUtilsTest.java](../src/test/java/org/apache/commons/lang3/compare/ComparableUtilsTest.java#L1-L525), [ObjectToStringComparatorTest.java](../src/test/java/org/apache/commons/lang3/compare/ObjectToStringComparatorTest.java#L1-L123).


<a id="c8"></a>

# 8. Concurrent initialization and control

<a id="c8-overview"></a>

## Overview

<a id="c8-choose-initialization-lifetime-before-choosing-an-implementation"></a>

### Choose initialization lifetime before choosing an implementation

`org.apache.commons.lang3.concurrent` — Initializers defer or schedule creation; memoization shares computations by key; thread factories customize workers; circuit breakers and timed semaphores govern access. Future adapters expose unchecked exception variants.

Constant, lazy, atomic and background initializers solve different creation/lifecycle needs. Memoization additionally retains one future per key.

| Need | Primary types | Selection rule |
|---|---|---|
| Initialization | [ConstantInitializer](../src/main/java/org/apache/commons/lang3/concurrent/ConstantInitializer.java#L39-L135), [LazyInitializer](../src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L72-L176), [AtomicInitializer](../src/main/java/org/apache/commons/lang3/concurrent/AtomicInitializer.java#L68-L171), [AtomicSafeInitializer](../src/main/java/org/apache/commons/lang3/concurrent/AtomicSafeInitializer.java#L59-L173), [BackgroundInitializer](../src/main/java/org/apache/commons/lang3/concurrent/BackgroundInitializer.java#L88-L411), [MultiBackgroundInitializer](../src/main/java/org/apache/commons/lang3/concurrent/MultiBackgroundInitializer.java#L96-L362) | Choose eager constant, on-demand creation or executor-backed creation based on lifecycle needs. |
| Caching and admission | [Memoizer](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L170), [TimedSemaphore](../src/main/java/org/apache/commons/lang3/concurrent/TimedSemaphore.java#L115-L543), [EventCountCircuitBreaker](../src/main/java/org/apache/commons/lang3/concurrent/EventCountCircuitBreaker.java#L139-L596), [ThresholdCircuitBreaker](../src/main/java/org/apache/commons/lang3/concurrent/ThresholdCircuitBreaker.java#L55-L147) | Separate result reuse from time-based limits or breaker state. |
| Worker and future integration | [BasicThreadFactory](../src/main/java/org/apache/commons/lang3/concurrent/BasicThreadFactory.java#L90-L402), [UncheckedFuture](../src/main/java/org/apache/commons/lang3/concurrent/UncheckedFuture.java#L38-L100), [FutureTasks](../src/main/java/org/apache/commons/lang3/concurrent/FutureTasks.java#L27-L45), [ConcurrentUtils](../src/main/java/org/apache/commons/lang3/concurrent/ConcurrentUtils.java#L33-L358) | Keep executor ownership and exception policy explicit. |

<a id="c8-architecture"></a>

## Architecture

```plantuml
@startuml
title Concurrent initialization and control
interface "ConcurrentInitializer" as N0
class "LazyInitializer" as N1
class "BackgroundInitializer" as N2
class "Memoizer" as N3
interface "Computable" as N4
class "AbstractConcurrentInitializer" as N5
class "EventCountCircuitBreaker" as N6
class "AbstractCircuitBreaker" as N7
N1 --|> N5
N3 ..|> N4
N2 ..> N0
N6 --|> N7
@enduml
```

<a id="c8-public-api"></a>

## Public API

<a id="c8-compare-declared-results-before-choosing-an-overload"></a>

### Compare declared results before choosing an overload

| Source declaration | Result and contract |
|---|---|
| [`@Override public T get() throws ConcurrentException`](../src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L141-L155) | `T`: the initialized value, created on first access and retained by this initializer. |
| [`@SuppressWarnings("unchecked") @Override public I get()`](../src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L90-L94) | `I`: a newly constructed lazy initializer using the builder's initializer and closer. |
| [`@Override public O compute(final I arg) throws InterruptedException`](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L132-L158) | `O`: The result of the calculation |
| [`public synchronized boolean start()`](../src/main/java/org/apache/commons/lang3/concurrent/BackgroundInitializer.java#L395-L410) | `boolean`: A flag whether the initializer could be started successfully. |

<a id="c8-type-responsibilities-and-complete-overload-reference"></a>

### Type responsibilities and complete overload reference

| Declaring type | Purpose | Reference |
|---|---|---|
| [AbstractCircuitBreaker](../src/main/java/org/apache/commons/lang3/concurrent/AbstractCircuitBreaker.java#L29-L175) | Base class for circuit breakers. | [Contracts](api-reference/concurrent/AbstractCircuitBreaker.md) |
| [AbstractConcurrentInitializer](../src/main/java/org/apache/commons/lang3/concurrent/AbstractConcurrentInitializer.java#L34-L204) | Abstracts and defines operations for `ConcurrentInitializer` implementations. | [Contracts](api-reference/concurrent/AbstractConcurrentInitializer.md) |
| [AbstractFutureProxy](../src/main/java/org/apache/commons/lang3/concurrent/AbstractFutureProxy.java#L31-L78) | Proxies to a `Future` for subclassing. | [Contracts](api-reference/concurrent/AbstractFutureProxy.md) |
| [AtomicInitializer](../src/main/java/org/apache/commons/lang3/concurrent/AtomicInitializer.java#L68-L171) | A specialized implementation of the `ConcurrentInitializer` interface based on an `AtomicReference` variable. | [Contracts](api-reference/concurrent/AtomicInitializer.md) |
| [AtomicSafeInitializer](../src/main/java/org/apache/commons/lang3/concurrent/AtomicSafeInitializer.java#L59-L173) | A specialized `ConcurrentInitializer` implementation which is similar to `AtomicInitializer`, but ensures that the `#initialize()` method is called only once. | [Contracts](api-reference/concurrent/AtomicSafeInitializer.md) |
| [BackgroundInitializer](../src/main/java/org/apache/commons/lang3/concurrent/BackgroundInitializer.java#L88-L411) | A class that allows complex initialization operations in a background task. | [Contracts](api-reference/concurrent/BackgroundInitializer.md) |
| [BasicThreadFactory](../src/main/java/org/apache/commons/lang3/concurrent/BasicThreadFactory.java#L90-L402) | An implementation of the `ThreadFactory` interface that provides some configuration options for the threads it creates. | [Contracts](api-reference/concurrent/BasicThreadFactory.md) |
| [CallableBackgroundInitializer](../src/main/java/org/apache/commons/lang3/concurrent/CallableBackgroundInitializer.java#L67-L127) | A specialized `BackgroundInitializer` implementation that wraps a `Callable` object. | [Contracts](api-reference/concurrent/CallableBackgroundInitializer.md) |
| [CircuitBreaker](../src/main/java/org/apache/commons/lang3/concurrent/CircuitBreaker.java#L41-L94) | An interface describing a Circuit Breaker component. | [Contracts](api-reference/concurrent/CircuitBreaker.md) |
| [CircuitBreakingException](../src/main/java/org/apache/commons/lang3/concurrent/CircuitBreakingException.java#L25-L66) | An exception class used for reporting runtime error conditions related to circuit breakers. | [Contracts](api-reference/concurrent/CircuitBreakingException.md) |
| [Computable](../src/main/java/org/apache/commons/lang3/concurrent/Computable.java#L37-L49) | Definition of an interface for a wrapper around a calculation that takes a single parameter and returns a result. | [Contracts](api-reference/concurrent/Computable.md) |
| [ConcurrentException](../src/main/java/org/apache/commons/lang3/concurrent/ConcurrentException.java#L32-L78) | An exception class used for reporting error conditions related to accessing data of background tasks. | [Contracts](api-reference/concurrent/ConcurrentException.md) |
| [ConcurrentInitializer](../src/main/java/org/apache/commons/lang3/concurrent/ConcurrentInitializer.java#L43-L45) | Defines the thread-safe initialization of objects. | [Contracts](api-reference/concurrent/ConcurrentInitializer.md) |
| [ConcurrentRuntimeException](../src/main/java/org/apache/commons/lang3/concurrent/ConcurrentRuntimeException.java#L34-L70) | An exception class used for reporting runtime error conditions related to accessing data of background tasks. | [Contracts](api-reference/concurrent/ConcurrentRuntimeException.md) |
| [ConcurrentUtils](../src/main/java/org/apache/commons/lang3/concurrent/ConcurrentUtils.java#L33-L358) | A utility class providing functionality related to the `java.util.concurrent` package. | [Contracts](api-reference/concurrent/ConcurrentUtils.md) |
| [ConstantInitializer](../src/main/java/org/apache/commons/lang3/concurrent/ConstantInitializer.java#L39-L135) | A very simple implementation of the `ConcurrentInitializer` interface which always returns the same object. | [Contracts](api-reference/concurrent/ConstantInitializer.md) |
| [EventCountCircuitBreaker](../src/main/java/org/apache/commons/lang3/concurrent/EventCountCircuitBreaker.java#L139-L596) | A simple implementation of the Circuit Breaker pattern that counts specific events. | [Contracts](api-reference/concurrent/EventCountCircuitBreaker.md) |
| [FutureTasks](../src/main/java/org/apache/commons/lang3/concurrent/FutureTasks.java#L27-L45) | Consists of utility methods that work with `FutureTask`. | [Contracts](api-reference/concurrent/FutureTasks.md) |
| [LazyInitializer](../src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L72-L176) | Creates and publishes a value lazily, then returns the retained value on subsequent access. | [Contracts](api-reference/concurrent/LazyInitializer.md) |
| [Memoizer](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L170) | Retains futures for keyed computations and shares their values or failures with later callers. | [Contracts](api-reference/concurrent/Memoizer.md) |
| [MultiBackgroundInitializer](../src/main/java/org/apache/commons/lang3/concurrent/MultiBackgroundInitializer.java#L96-L362) | A specialized `BackgroundInitializer` implementation that can deal with multiple background initialization tasks. | [Contracts](api-reference/concurrent/MultiBackgroundInitializer.md) |
| [ThresholdCircuitBreaker](../src/main/java/org/apache/commons/lang3/concurrent/ThresholdCircuitBreaker.java#L55-L147) | A simple implementation of the Circuit Breaker pattern that opens if the requested increment amount is greater than a given threshold. | [Contracts](api-reference/concurrent/ThresholdCircuitBreaker.md) |
| [TimedSemaphore](../src/main/java/org/apache/commons/lang3/concurrent/TimedSemaphore.java#L115-L543) | A specialized semaphore implementation that provides a number of permits in a given time frame. | [Contracts](api-reference/concurrent/TimedSemaphore.md) |
| [UncheckedExecutionException](../src/main/java/org/apache/commons/lang3/concurrent/UncheckedExecutionException.java#L28-L42) | Unchecked `ExecutionException`. | [Contracts](api-reference/concurrent/UncheckedExecutionException.md) |
| [UncheckedFuture](../src/main/java/org/apache/commons/lang3/concurrent/UncheckedFuture.java#L38-L100) | An `Future` that throws unchecked instead checked exceptions. | [Contracts](api-reference/concurrent/UncheckedFuture.md) |
| [UncheckedFutureImpl](../src/main/java/org/apache/commons/lang3/concurrent/UncheckedFutureImpl.java#L34-L66) | An `Future` implementation that throws unchecked instead of checked exceptions. **Package-private implementation.** | [Boundary](api-reference/concurrent/UncheckedFutureImpl.md) |
| [UncheckedTimeoutException](../src/main/java/org/apache/commons/lang3/concurrent/UncheckedTimeoutException.java#L28-L42) | Unchecked `TimeoutException`. | [Contracts](api-reference/concurrent/UncheckedTimeoutException.md) |

<a id="c8-dependencies"></a>

## Dependencies

| Direction | Exact production packages |
|---|---|
| Imports from | [org.apache.commons.lang3](#c4), [org.apache.commons.lang3.builder](#c6), [org.apache.commons.lang3.exception](#c11), [org.apache.commons.lang3.function](#c12) |
| Imported by | No other production package explicitly imports a declared type here |

[Import declarations and their defining packages](api-reference/dependencies.md#org-apache-commons-lang3-concurrent).

<a id="c8-configuration"></a>

## Configuration

Configure executors, factory settings, thresholds, time intervals and memoization retry through constructors/builders. Executor lifecycle and blocking behavior must be handled by the caller. Memoizer is unbounded, without entry removal; failed computations remain cached by default, while recalculate=true permits retries.

Two getters have different jobs: [LazyInitializer.Builder.get](../src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L90-L94) returns a new initializer of type `I`; [LazyInitializer.get](../src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L141-L155) returns its lazily initialized value `T`. Neither is void. [Memoizer.compute](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L132-L158) may wait or throw `InterruptedException`; a failed call is not automatically retried in that same call when recalculation is enabled.

<a id="c8-usage-examples"></a>

## Usage Examples

<a id="c8-observe-that-a-repeated-key-reuses-its-computation"></a>

### Observe that a repeated key reuses its computation

[MemoizeWork.java](examples/MemoizeWork.java) · [Memoizer](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L170).

```java
import java.util.concurrent.atomic.AtomicInteger;
import java.util.function.Function;
import org.apache.commons.lang3.concurrent.Memoizer;

public class MemoizeWork {
    public static void main(String[] args) throws InterruptedException {
        AtomicInteger calls = new AtomicInteger();
        Function<Integer, Integer> square = input -> {
            calls.incrementAndGet();
            return input * input;
        };
        Memoizer<Integer, Integer> memo = new Memoizer<>(square);
        System.out.println("first=" + memo.compute(4));
        System.out.println("again=" + memo.compute(4));
        System.out.println("calculations=" + calls.get());
    }
}
```

**Expected observation:** first=16; again=16; calculations=1.

Read edge-case assertions in [BackgroundInitializerTest.java](../src/test/java/org/apache/commons/lang3/concurrent/BackgroundInitializerTest.java#L1-L429), [BasicThreadFactoryTest.java](../src/test/java/org/apache/commons/lang3/concurrent/BasicThreadFactoryTest.java#L1-L331).


<a id="c9"></a>

# 9. Locking visitors

<a id="c9-overview"></a>

## Overview

<a id="c9-protect-access-rather-than-merely-wrapping-an-object"></a>

### Protect access rather than merely wrapping an object

`org.apache.commons.lang3.concurrent.locks` — Visitors execute consumers or functions while holding read or write locks around a wrapped object. Reentrant, read-write and stamped variants keep synchronization at the access boundary.

Sharing the wrapper is insufficient if callers also mutate its underlying object outside the locked callbacks.

| Need | Primary types | Selection rule |
|---|---|---|
| Exclusive vs. shared access | [LockingVisitors](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L137-L706) | Use a read/write visitor for a read/write lock. A ReentrantLock visitor is exclusive even for read callbacks. |

<a id="c9-architecture"></a>

## Architecture

```plantuml
@startuml
title Locking visitors
class "LockingVisitors" as N0
note "Package entry points; no relationship implied by placement" as N
@enduml
```

<a id="c9-public-api"></a>

## Public API

<a id="c9-compare-declared-results-before-choosing-an-overload"></a>

### Compare declared results before choosing an overload

| Source declaration | Result and contract |
|---|---|
| [`public static <O> ReadWriteLockVisitor<O> reentrantReadWriteLockVisitor(final O object)`](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L680-L682) | `ReadWriteLockVisitor<O>`: A new `ReadWriteLockVisitor`. |
| [`public void acceptWriteLocked(final FailableConsumer<O, ?> consumer)`](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L314-L316) | `void`: no return value. |
| [`public <T> T applyReadLocked(final FailableFunction<O, T, ?> function)`](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L330-L332) | `T`: The function result. |

<a id="c9-type-responsibilities-and-complete-overload-reference"></a>

### Type responsibilities and complete overload reference

| Declaring type | Purpose | Reference |
|---|---|---|
| [LockingVisitors](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L137-L706) | Combines the monitor and visitor pattern to work with `Lock`s as an alternative to synchronization. | [Contracts](api-reference/concurrent/locks/LockingVisitors.md) |

<a id="c9-dependencies"></a>

## Dependencies

| Direction | Exact production packages |
|---|---|
| Imports from | [org.apache.commons.lang3.builder](#c6), [org.apache.commons.lang3.function](#c12) |
| Imported by | No other production package explicitly imports a declared type here |

[Import declarations and their defining packages](api-reference/dependencies.md#org-apache-commons-lang3-concurrent-locks).

<a id="c9-configuration"></a>

## Configuration

Choose the appropriate lock visitor and keep access to the wrapped object within locked callbacks. Shared reads are possible only when the underlying lock supports them; a reentrant exclusive lock serializes both read and write operations.

<a id="c9-usage-examples"></a>

## Usage Examples

<a id="c9-keep-reads-and-writes-inside-lock-scoped-callbacks"></a>

### Keep reads and writes inside lock-scoped callbacks

[ProtectBuffer.java](examples/ProtectBuffer.java) · [LockingVisitors](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L137-L706).

```java
import org.apache.commons.lang3.concurrent.locks.LockingVisitors;
import org.apache.commons.lang3.concurrent.locks.LockingVisitors.ReadWriteLockVisitor;

public class ProtectBuffer {
    public static void main(String[] args) {
        ReadWriteLockVisitor<StringBuilder> guarded =
            LockingVisitors.reentrantReadWriteLockVisitor(new StringBuilder());
        guarded.acceptWriteLocked(buffer -> buffer.append("entry"));
        String snapshot = guarded.applyReadLocked(StringBuilder::toString);
        int length = guarded.applyReadLocked(StringBuilder::length);
        System.out.println("snapshot=" + snapshot);
        System.out.println("length=" + length);
    }
}
```

**Expected observation:** snapshot=entry; length=5.

Read edge-case assertions in [LockingVisitorsTest.java](../src/test/java/org/apache/commons/lang3/concurrent/locks/LockingVisitorsTest.java#L1-L331).


<a id="c10"></a>

# 10. Listener dispatch

<a id="c10-overview"></a>

## Overview

<a id="c10-own-listener-registration-and-dispatch-locally"></a>

### Own listener registration and dispatch locally

`org.apache.commons.lang3.event` — Listener support manages typed listener collections and dispatches calls through a dynamic proxy. Event utilities bind listener methods to target methods.

Registration, proxy invocation and removal belong to one support instance. There is no broker, queue or automatic asynchronous dispatch.

| Need | Primary types | Selection rule |
|---|---|---|
| Typed listener collections | [EventListenerSupport](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L68-L364) | Dispatch method calls to registered interface listeners through a local proxy. |
| Reflective event binding | [EventUtils](../src/main/java/org/apache/commons/lang3/event/EventUtils.java#L35-L149) | Bind listener callbacks to a target method; this is not asynchronous messaging. |

<a id="c10-architecture"></a>

## Architecture

```plantuml
@startuml
title Listener dispatch
class "EventListenerSupport" as N0
class "EventUtils" as N1
class "MethodUtils" as N2
N1 ..> N2
@enduml
```

Cross-package participants: [MethodUtils](../src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L70-L1148).

<a id="c10-public-api"></a>

## Public API

<a id="c10-compare-declared-results-before-choosing-an-overload"></a>

### Compare declared results before choosing an overload

| Source declaration | Result and contract |
|---|---|
| [`public static <T> EventListenerSupport<T> create(final Class<T> listenerInterface)`](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L154-L156) | `EventListenerSupport<T>`: An EventListenerSupport object which supports the specified listener type. |
| [`public void addListener(final L listener)`](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L227-L229) | `void`: no return value. |
| [`public L fire()`](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L278-L280) | `L`: A proxy object which can be used to call listener methods on all of the registered event listeners |
| [`public void removeListener(final L listener)`](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L337-L339) | `void`: no return value. |

<a id="c10-type-responsibilities-and-complete-overload-reference"></a>

### Type responsibilities and complete overload reference

| Declaring type | Purpose | Reference |
|---|---|---|
| [EventListenerSupport](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L68-L364) | Manages a list of event listeners of a given generic type. | [Contracts](api-reference/event/EventListenerSupport.md) |
| [EventUtils](../src/main/java/org/apache/commons/lang3/event/EventUtils.java#L35-L149) | Provides some useful event-based utility methods. | [Contracts](api-reference/event/EventUtils.md) |

<a id="c10-dependencies"></a>

## Dependencies

| Direction | Exact production packages |
|---|---|
| Imports from | [org.apache.commons.lang3](#c4), [org.apache.commons.lang3.exception](#c11), [org.apache.commons.lang3.function](#c12), [org.apache.commons.lang3.reflect](#c15) |
| Imported by | No other production package explicitly imports a declared type here |

[Import declarations and their defining packages](api-reference/dependencies.md#org-apache-commons-lang3-event).

<a id="c10-configuration"></a>

## Configuration

Provide a listener interface and, when needed, a class loader. Listener registration is local to the support instance, not a message broker. Serialization drops listeners that are not serializable.

<a id="c10-usage-examples"></a>

## Usage Examples

<a id="c10-register-dispatch-to-and-remove-a-listener"></a>

### Register, dispatch to, and remove a listener

[DispatchChanges.java](examples/DispatchChanges.java) · [EventListenerSupport](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L68-L364).

```java
import java.beans.PropertyChangeEvent;
import java.beans.PropertyChangeListener;
import java.util.concurrent.atomic.AtomicInteger;
import org.apache.commons.lang3.event.EventListenerSupport;

public class DispatchChanges {
    public static void main(String[] args) {
        AtomicInteger count = new AtomicInteger();
        EventListenerSupport<PropertyChangeListener> support =
            EventListenerSupport.create(PropertyChangeListener.class);
        PropertyChangeListener listener = event -> count.incrementAndGet();
        support.addListener(listener);
        support.fire().propertyChange(
            new PropertyChangeEvent(support, "status", "old", "new"));
        support.removeListener(listener);
        support.fire().propertyChange(
            new PropertyChangeEvent(support, "status", "new", "done"));
        System.out.println("received=" + count.get());
    }
}
```

**Expected observation:** received=1.

Read edge-case assertions in [EventListenerSupportTest.java](../src/test/java/org/apache/commons/lang3/event/EventListenerSupportTest.java#L1-L276), [EventUtilsTest.java](../src/test/java/org/apache/commons/lang3/event/EventUtilsTest.java#L1-L254).


<a id="c11"></a>

# 11. Exception context and inspection

<a id="c11-overview"></a>

## Overview

<a id="c11-preserve-diagnostics-without-exposing-sensitive-values"></a>

### Preserve diagnostics without exposing sensitive values

`org.apache.commons.lang3.exception` — Checked and runtime context exceptions attach labeled diagnostic values. Exception utilities inspect throwable chains and stack traces; unchecked wrappers adapt selected checked exceptions.

Context is useful because it appears in formatted messages; select labels and values for the audience that may receive those messages.

| Need | Primary types | Selection rule |
|---|---|---|
| Diagnostic context | [ContextedException](../src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L88-L256), [ContextedRuntimeException](../src/main/java/org/apache/commons/lang3/exception/ContextedRuntimeException.java#L88-L257), [DefaultExceptionContext](../src/main/java/org/apache/commons/lang3/exception/DefaultExceptionContext.java#L42-L150), [ExceptionContext](../src/main/java/org/apache/commons/lang3/exception/ExceptionContext.java#L36-L103) | Add multiple values per label, or replace them with a setter. |
| Throwable traversal | [ExceptionUtils](../src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java#L45-L1127) | Inspect causes/stack traces or apply the documented rethrow policy. |

<a id="c11-architecture"></a>

## Architecture

```plantuml
@startuml
title Exception context and inspection
class "ContextedException" as N0
class "ContextedRuntimeException" as N1
interface "ExceptionContext" as N2
class "DefaultExceptionContext" as N3
class "ExceptionUtils" as N4
class "Pair" as N5
N0 ..|> N2
N0 ..> N3
N3 ..> N5
@enduml
```

Cross-package participants: [Pair](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276).

<a id="c11-public-api"></a>

## Public API

<a id="c11-compare-declared-results-before-choosing-an-overload"></a>

### Compare declared results before choosing an overload

| Source declaration | Result and contract |
|---|---|
| [`@Override public ContextedException addContextValue(final String label, final Object value)`](../src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L170-L174) | `ContextedException`: `this`, for method chaining, not `null` |
| [`@Override public ContextedException setContextValue(final String label, final Object value)`](../src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L251-L255) | `ContextedException`: `this`, for method chaining, not `null` |
| [`public static Throwable getRootCause(final Throwable throwable)`](../src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java#L326-L329) | `Throwable`: The root cause of the `Throwable`, `null` if null throwable input. |

<a id="c11-type-responsibilities-and-complete-overload-reference"></a>

### Type responsibilities and complete overload reference

| Declaring type | Purpose | Reference |
|---|---|---|
| [CloneFailedException](../src/main/java/org/apache/commons/lang3/exception/CloneFailedException.java#L25-L56) | Exception thrown when a clone cannot be created. | [Contracts](api-reference/exception/CloneFailedException.md) |
| [ContextedException](../src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L88-L256) | An exception that provides an easy and safe way to add contextual information. | [Contracts](api-reference/exception/ContextedException.md) |
| [ContextedRuntimeException](../src/main/java/org/apache/commons/lang3/exception/ContextedRuntimeException.java#L88-L257) | A runtime exception that provides an easy and safe way to add contextual information. | [Contracts](api-reference/exception/ContextedRuntimeException.md) |
| [DefaultExceptionContext](../src/main/java/org/apache/commons/lang3/exception/DefaultExceptionContext.java#L42-L150) | Default implementation of the context storing the label-value pairs for contexted exceptions. | [Contracts](api-reference/exception/DefaultExceptionContext.md) |
| [ExceptionContext](../src/main/java/org/apache/commons/lang3/exception/ExceptionContext.java#L36-L103) | Allows the storage and retrieval of contextual information based on label-value pairs for exceptions. | [Contracts](api-reference/exception/ExceptionContext.md) |
| [ExceptionUtils](../src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java#L45-L1127) | Provides utilities for manipulating and examining `Throwable` objects. | [Contracts](api-reference/exception/ExceptionUtils.md) |
| [UncheckedException](../src/main/java/org/apache/commons/lang3/exception/UncheckedException.java#L27-L41) | Abstracts the concept of wrapping a checked exception as unchecked. | [Contracts](api-reference/exception/UncheckedException.md) |
| [UncheckedIllegalAccessException](../src/main/java/org/apache/commons/lang3/exception/UncheckedIllegalAccessException.java#L25-L39) | Unchecked `IllegalAccessException`. | [Contracts](api-reference/exception/UncheckedIllegalAccessException.md) |
| [UncheckedInterruptedException](../src/main/java/org/apache/commons/lang3/exception/UncheckedInterruptedException.java#L24-L38) | Unchecked `InterruptedException`. | [Contracts](api-reference/exception/UncheckedInterruptedException.md) |
| [UncheckedReflectiveOperationException](../src/main/java/org/apache/commons/lang3/exception/UncheckedReflectiveOperationException.java#L24-L38) | Unchecked `ReflectiveOperationException`. | [Contracts](api-reference/exception/UncheckedReflectiveOperationException.md) |

<a id="c11-dependencies"></a>

## Dependencies

| Direction | Exact production packages |
|---|---|
| Imports from | [org.apache.commons.lang3](#c4), [org.apache.commons.lang3.reflect](#c15), [org.apache.commons.lang3.tuple](#c20), [org.apache.commons.lang3.util](#c21) |
| Imported by | [org.apache.commons.lang3](#c4), [org.apache.commons.lang3.concurrent](#c8), [org.apache.commons.lang3.event](#c10), [org.apache.commons.lang3.function](#c12), [org.apache.commons.lang3.time](#c19) |

[Import declarations and their defining packages](api-reference/dependencies.md#org-apache-commons-lang3-exception).

<a id="c11-configuration"></a>

## Configuration

Choose context labels and values in application code. Context becomes part of the formatted exception message, so callers should decide what diagnostic data may be exposed.

<a id="c11-usage-examples"></a>

## Usage Examples

<a id="c11-accumulate-context-then-replace-a-label-s-values"></a>

### Accumulate context, then replace a label's values

[AttachContext.java](examples/AttachContext.java) · [ContextedException](../src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L88-L256).

```java
import org.apache.commons.lang3.exception.ContextedException;

public class AttachContext {
    public static void main(String[] args) {
        ContextedException failure = new ContextedException("Unable to process")
            .addContextValue("recordId", 42)
            .addContextValue("recordId", 43);
        System.out.println("values=" + failure.getContextValues("recordId").size());
        failure.setContextValue("recordId", 44);
        System.out.println("after replacement="
            + failure.getContextValues("recordId").size());
        System.out.println("recordId=" + failure.getFirstContextValue("recordId"));
        System.out.println("base=" + failure.getRawMessage());
    }
}
```

**Expected observation:** values=2; after replacement=1; recordId=44; base=Unable to process.

Read edge-case assertions in [ContextedExceptionTest.java](../src/test/java/org/apache/commons/lang3/exception/ContextedExceptionTest.java#L1-L118), [ContextedRuntimeExceptionTest.java](../src/test/java/org/apache/commons/lang3/exception/ContextedRuntimeExceptionTest.java#L1-L117).


<a id="c12"></a>

# 12. Functional and failable interfaces

<a id="c12-overview"></a>

## Overview

<a id="c12-keep-exception-policy-at-the-adapter-boundary"></a>

### Keep exception policy at the adapter boundary

`org.apache.commons.lang3.function` — Primitive and multi-argument function types extend JDK functional shapes. Failable interfaces carry a Throwable type parameter; adapters convert them into JDK interfaces with centralized exception handling.

A failable callback declares its exception type. Adapting it to a JDK functional interface changes how that failure reaches the caller.

| Need | Primary types | Selection rule |
|---|---|---|
| Throwing callbacks | [Failable](../src/main/java/org/apache/commons/lang3/function/Failable.java#L73-L692), [FailableFunction](../src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L31-L111), [FailableSupplier](../src/main/java/org/apache/commons/lang3/function/FailableSupplier.java#L29-L66) | Keep a declared exception type until adapting to an API that cannot declare it. |
| Additional function shapes | [TriFunction](../src/main/java/org/apache/commons/lang3/function/TriFunction.java#L38-L65), [TriConsumer](../src/main/java/org/apache/commons/lang3/function/TriConsumer.java#L40-L70), [MethodInvokers](../src/main/java/org/apache/commons/lang3/function/MethodInvokers.java#L71-L259), [Consumers](../src/main/java/org/apache/commons/lang3/function/Consumers.java#L28-L62), [Suppliers](../src/main/java/org/apache/commons/lang3/function/Suppliers.java#L27-L73), [Predicates](../src/main/java/org/apache/commons/lang3/function/Predicates.java#L27-L62) | Use the shape that matches the arguments and result rather than hiding them in an unrelated container. |

<a id="c12-architecture"></a>

## Architecture

```plantuml
@startuml
title Functional and failable interfaces
class "Failable" as N0
interface "FailableFunction" as N1
interface "FailableSupplier" as N2
interface "TriFunction" as N3
interface "TriConsumer" as N4
N0 ..> N2
N0 ..> N1
@enduml
```

<a id="c12-public-api"></a>

## Public API

<a id="c12-compare-declared-results-before-choosing-an-overload"></a>

### Compare declared results before choosing an overload

| Source declaration | Result and contract |
|---|---|
| [`public static <T> Supplier<T> asSupplier(final FailableSupplier<T, ?> supplier)`](../src/main/java/org/apache/commons/lang3/function/Failable.java#L384-L386) | `Supplier<T>`: A standard `Supplier` |
| [`public static RuntimeException rethrow(final Throwable throwable)`](../src/main/java/org/apache/commons/lang3/function/Failable.java#L516-L523) | `RuntimeException`: Never returns anything, this method never terminates normally. |
| [`R apply(T input) throws E;`](../src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L96-L96) | `R`: The result of the function |

<a id="c12-type-responsibilities-and-complete-overload-reference"></a>

### Type responsibilities and complete overload reference

| Declaring type | Purpose | Reference |
|---|---|---|
| [BooleanConsumer](../src/main/java/org/apache/commons/lang3/function/BooleanConsumer.java#L29-L68) | A functional interface like `IntConsumer` but for `boolean`. | [Contracts](api-reference/function/BooleanConsumer.md) |
| [ByteConsumer](../src/main/java/org/apache/commons/lang3/function/ByteConsumer.java#L29-L68) | A functional interface like `IntConsumer` but for `byte`. | [Contracts](api-reference/function/ByteConsumer.md) |
| [ByteSupplier](../src/main/java/org/apache/commons/lang3/function/ByteSupplier.java#L27-L36) | A functional interface like `IntSupplier`, but for a byte. | [Contracts](api-reference/function/ByteSupplier.md) |
| [Consumers](../src/main/java/org/apache/commons/lang3/function/Consumers.java#L28-L62) | Provides `Consumer` instances. | [Contracts](api-reference/function/Consumers.md) |
| [Failable](../src/main/java/org/apache/commons/lang3/function/Failable.java#L73-L692) | This class provides utility functions, and classes for working with the `java.util.function` package, or more generally, with Java 8 lambdas. | [Contracts](api-reference/function/Failable.md) |
| [FailableBiConsumer](../src/main/java/org/apache/commons/lang3/function/FailableBiConsumer.java#L31-L74) | A functional interface like `BiConsumer` that declares a `Throwable`. | [Contracts](api-reference/function/FailableBiConsumer.md) |
| [FailableBiFunction](../src/main/java/org/apache/commons/lang3/function/FailableBiFunction.java#L33-L76) | A functional interface like `BiFunction` that declares a `Throwable`. | [Contracts](api-reference/function/FailableBiFunction.md) |
| [FailableBiPredicate](../src/main/java/org/apache/commons/lang3/function/FailableBiPredicate.java#L31-L110) | A functional interface like `BiPredicate` that declares a `Throwable`. | [Contracts](api-reference/function/FailableBiPredicate.md) |
| [FailableBooleanSupplier](../src/main/java/org/apache/commons/lang3/function/FailableBooleanSupplier.java#L28-L38) | A functional interface like `BooleanSupplier` that declares a `Throwable`. | [Contracts](api-reference/function/FailableBooleanSupplier.md) |
| [FailableByteConsumer](../src/main/java/org/apache/commons/lang3/function/FailableByteConsumer.java#L29-L70) | A functional interface like `ByteConsumer` that declares a `Throwable`. | [Contracts](api-reference/function/FailableByteConsumer.md) |
| [FailableByteSupplier](../src/main/java/org/apache/commons/lang3/function/FailableByteSupplier.java#L28-L38) | A functional interface like `IntSupplier`, but for a byte, that declares a `Throwable`. | [Contracts](api-reference/function/FailableByteSupplier.md) |
| [FailableCallable](../src/main/java/org/apache/commons/lang3/function/FailableCallable.java#L27-L37) | A functional interface like `java.util.concurrent.Callable` that declares a `Throwable`. | [Contracts](api-reference/function/FailableCallable.md) |
| [FailableConsumer](../src/main/java/org/apache/commons/lang3/function/FailableConsumer.java#L35-L92) | A functional interface like `Consumer` that declares a `Throwable`. | [Contracts](api-reference/function/FailableConsumer.md) |
| [FailableDoubleBinaryOperator](../src/main/java/org/apache/commons/lang3/function/FailableDoubleBinaryOperator.java#L28-L40) | A functional interface like `DoubleBinaryOperator` that declares a `Throwable`. | [Contracts](api-reference/function/FailableDoubleBinaryOperator.md) |
| [FailableDoubleConsumer](../src/main/java/org/apache/commons/lang3/function/FailableDoubleConsumer.java#L29-L69) | A functional interface like `DoubleConsumer` that declares a `Throwable`. | [Contracts](api-reference/function/FailableDoubleConsumer.md) |
| [FailableDoubleFunction](../src/main/java/org/apache/commons/lang3/function/FailableDoubleFunction.java#L29-L56) | A functional interface like `DoubleFunction` that declares a `Throwable`. | [Contracts](api-reference/function/FailableDoubleFunction.md) |
| [FailableDoublePredicate](../src/main/java/org/apache/commons/lang3/function/FailableDoublePredicate.java#L29-L103) | A functional interface like `DoublePredicate` that declares a `Throwable`. | [Contracts](api-reference/function/FailableDoublePredicate.md) |
| [FailableDoubleSupplier](../src/main/java/org/apache/commons/lang3/function/FailableDoubleSupplier.java#L28-L38) | A functional interface like `DoubleSupplier` that declares a `Throwable`. | [Contracts](api-reference/function/FailableDoubleSupplier.md) |
| [FailableDoubleToIntFunction](../src/main/java/org/apache/commons/lang3/function/FailableDoubleToIntFunction.java#L28-L54) | A functional interface like `DoubleToIntFunction` that declares a `Throwable`. | [Contracts](api-reference/function/FailableDoubleToIntFunction.md) |
| [FailableDoubleToLongFunction](../src/main/java/org/apache/commons/lang3/function/FailableDoubleToLongFunction.java#L28-L54) | A functional interface like `DoubleToLongFunction` that declares a `Throwable`. | [Contracts](api-reference/function/FailableDoubleToLongFunction.md) |
| [FailableDoubleUnaryOperator](../src/main/java/org/apache/commons/lang3/function/FailableDoubleUnaryOperator.java#L29-L94) | A functional interface like `DoubleUnaryOperator` that declares a `Throwable`. | [Contracts](api-reference/function/FailableDoubleUnaryOperator.md) |
| [FailableFunction](../src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L31-L111) | A functional interface like `Function` that declares a `Throwable`. | [Contracts](api-reference/function/FailableFunction.md) |
| [FailableIntBinaryOperator](../src/main/java/org/apache/commons/lang3/function/FailableIntBinaryOperator.java#L28-L40) | A functional interface like `IntBinaryOperator` that declares a `Throwable`. | [Contracts](api-reference/function/FailableIntBinaryOperator.md) |
| [FailableIntConsumer](../src/main/java/org/apache/commons/lang3/function/FailableIntConsumer.java#L29-L70) | A functional interface like `IntConsumer` that declares a `Throwable`. | [Contracts](api-reference/function/FailableIntConsumer.md) |
| [FailableIntFunction](../src/main/java/org/apache/commons/lang3/function/FailableIntFunction.java#L29-L56) | A functional interface like `IntFunction` that declares a `Throwable`. | [Contracts](api-reference/function/FailableIntFunction.md) |
| [FailableIntPredicate](../src/main/java/org/apache/commons/lang3/function/FailableIntPredicate.java#L29-L103) | A functional interface like `IntPredicate` that declares a `Throwable`. | [Contracts](api-reference/function/FailableIntPredicate.md) |
| [FailableIntSupplier](../src/main/java/org/apache/commons/lang3/function/FailableIntSupplier.java#L28-L38) | A functional interface like `IntSupplier` that declares a `Throwable`. | [Contracts](api-reference/function/FailableIntSupplier.md) |
| [FailableIntToDoubleFunction](../src/main/java/org/apache/commons/lang3/function/FailableIntToDoubleFunction.java#L28-L54) | A functional interface like `IntToDoubleFunction` that declares a `Throwable`. | [Contracts](api-reference/function/FailableIntToDoubleFunction.md) |
| [FailableIntToFloatFunction](../src/main/java/org/apache/commons/lang3/function/FailableIntToFloatFunction.java#L28-L54) | A functional interface like `IntToDoubleFunction` but for `float` that declares a `Throwable`. | [Contracts](api-reference/function/FailableIntToFloatFunction.md) |
| [FailableIntToLongFunction](../src/main/java/org/apache/commons/lang3/function/FailableIntToLongFunction.java#L28-L54) | A functional interface like `IntToLongFunction` that declares a `Throwable`. | [Contracts](api-reference/function/FailableIntToLongFunction.md) |
| [FailableIntUnaryOperator](../src/main/java/org/apache/commons/lang3/function/FailableIntUnaryOperator.java#L29-L90) | A functional interface like `IntUnaryOperator` that declares a `Throwable`. | [Contracts](api-reference/function/FailableIntUnaryOperator.md) |
| [FailableLongBinaryOperator](../src/main/java/org/apache/commons/lang3/function/FailableLongBinaryOperator.java#L28-L40) | A functional interface like `LongBinaryOperator` that declares a `Throwable`. | [Contracts](api-reference/function/FailableLongBinaryOperator.md) |
| [FailableLongConsumer](../src/main/java/org/apache/commons/lang3/function/FailableLongConsumer.java#L29-L69) | A functional interface like `LongConsumer` that declares a `Throwable`. | [Contracts](api-reference/function/FailableLongConsumer.md) |
| [FailableLongFunction](../src/main/java/org/apache/commons/lang3/function/FailableLongFunction.java#L29-L56) | A functional interface like `LongFunction` that declares a `Throwable`. | [Contracts](api-reference/function/FailableLongFunction.md) |
| [FailableLongPredicate](../src/main/java/org/apache/commons/lang3/function/FailableLongPredicate.java#L29-L103) | A functional interface like `LongPredicate` that declares a `Throwable`. | [Contracts](api-reference/function/FailableLongPredicate.md) |
| [FailableLongSupplier](../src/main/java/org/apache/commons/lang3/function/FailableLongSupplier.java#L28-L38) | A functional interface like `LongSupplier` that declares a `Throwable`. | [Contracts](api-reference/function/FailableLongSupplier.md) |
| [FailableLongToDoubleFunction](../src/main/java/org/apache/commons/lang3/function/FailableLongToDoubleFunction.java#L28-L54) | A functional interface like `LongToDoubleFunction` that declares a `Throwable`. | [Contracts](api-reference/function/FailableLongToDoubleFunction.md) |
| [FailableLongToIntFunction](../src/main/java/org/apache/commons/lang3/function/FailableLongToIntFunction.java#L28-L54) | A functional interface like `LongToIntFunction` that declares a `Throwable`. | [Contracts](api-reference/function/FailableLongToIntFunction.md) |
| [FailableLongUnaryOperator](../src/main/java/org/apache/commons/lang3/function/FailableLongUnaryOperator.java#L29-L90) | A functional interface like `LongUnaryOperator` that declares a `Throwable`. | [Contracts](api-reference/function/FailableLongUnaryOperator.md) |
| [FailableObjDoubleConsumer](../src/main/java/org/apache/commons/lang3/function/FailableObjDoubleConsumer.java#L29-L56) | A functional interface like `ObjDoubleConsumer` that declares a `Throwable`. | [Contracts](api-reference/function/FailableObjDoubleConsumer.md) |
| [FailableObjIntConsumer](../src/main/java/org/apache/commons/lang3/function/FailableObjIntConsumer.java#L29-L56) | A functional interface like `ObjIntConsumer` that declares a `Throwable`. | [Contracts](api-reference/function/FailableObjIntConsumer.md) |
| [FailableObjLongConsumer](../src/main/java/org/apache/commons/lang3/function/FailableObjLongConsumer.java#L29-L56) | A functional interface like `ObjLongConsumer` that declares a `Throwable`. | [Contracts](api-reference/function/FailableObjLongConsumer.md) |
| [FailablePredicate](../src/main/java/org/apache/commons/lang3/function/FailablePredicate.java#L30-L106) | A functional interface like `Predicate` that declares a `Throwable`. | [Contracts](api-reference/function/FailablePredicate.md) |
| [FailableRunnable](../src/main/java/org/apache/commons/lang3/function/FailableRunnable.java#L26-L35) | A functional interface like `Runnable` that declares a kind of `Throwable`. | [Contracts](api-reference/function/FailableRunnable.md) |
| [FailableShortSupplier](../src/main/java/org/apache/commons/lang3/function/FailableShortSupplier.java#L28-L38) | A functional interface like `IntSupplier` but for `short` that declares a `Throwable`. | [Contracts](api-reference/function/FailableShortSupplier.md) |
| [FailableSupplier](../src/main/java/org/apache/commons/lang3/function/FailableSupplier.java#L29-L66) | A functional interface like `Supplier` that declares a `Throwable`. | [Contracts](api-reference/function/FailableSupplier.md) |
| [FailableToBooleanFunction](../src/main/java/org/apache/commons/lang3/function/FailableToBooleanFunction.java#L27-L54) | A functional interface like a `ToBooleanFunction` that declares a `Throwable`. | [Contracts](api-reference/function/FailableToBooleanFunction.md) |
| [FailableToDoubleBiFunction](../src/main/java/org/apache/commons/lang3/function/FailableToDoubleBiFunction.java#L30-L59) | A functional interface like `ToDoubleBiFunction` that declares a `Throwable`. | [Contracts](api-reference/function/FailableToDoubleBiFunction.md) |
| [FailableToDoubleFunction](../src/main/java/org/apache/commons/lang3/function/FailableToDoubleFunction.java#L29-L56) | A functional interface like `ToDoubleFunction` that declares a `Throwable`. | [Contracts](api-reference/function/FailableToDoubleFunction.md) |
| [FailableToIntBiFunction](../src/main/java/org/apache/commons/lang3/function/FailableToIntBiFunction.java#L30-L59) | A functional interface like `ToIntBiFunction` that declares a `Throwable`. | [Contracts](api-reference/function/FailableToIntBiFunction.md) |
| [FailableToIntFunction](../src/main/java/org/apache/commons/lang3/function/FailableToIntFunction.java#L29-L56) | A functional interface like `ToIntFunction` that declares a `Throwable`. | [Contracts](api-reference/function/FailableToIntFunction.md) |
| [FailableToLongBiFunction](../src/main/java/org/apache/commons/lang3/function/FailableToLongBiFunction.java#L30-L59) | A functional interface like `ToLongBiFunction` that declares a `Throwable`. | [Contracts](api-reference/function/FailableToLongBiFunction.md) |
| [FailableToLongFunction](../src/main/java/org/apache/commons/lang3/function/FailableToLongFunction.java#L29-L56) | A functional interface like `ToLongFunction` that declares a `Throwable`. | [Contracts](api-reference/function/FailableToLongFunction.md) |
| [Functions](../src/main/java/org/apache/commons/lang3/function/Functions.java#L29-L151) | Factory for `Function`. | [Contracts](api-reference/function/Functions.md) |
| [IntToCharFunction](../src/main/java/org/apache/commons/lang3/function/IntToCharFunction.java#L33-L43) | Represents a function that accepts an int-valued argument and produces a char-valued result. | [Contracts](api-reference/function/IntToCharFunction.md) |
| [MethodInvokers](../src/main/java/org/apache/commons/lang3/function/MethodInvokers.java#L71-L259) | Converts `Method` objects to lambdas. | [Contracts](api-reference/function/MethodInvokers.md) |
| [Predicates](../src/main/java/org/apache/commons/lang3/function/Predicates.java#L27-L62) | Factory for `Predicate`. | [Contracts](api-reference/function/Predicates.md) |
| [Suppliers](../src/main/java/org/apache/commons/lang3/function/Suppliers.java#L27-L73) | Helps use `Supplier`. | [Contracts](api-reference/function/Suppliers.md) |
| [ToBooleanBiFunction](../src/main/java/org/apache/commons/lang3/function/ToBooleanBiFunction.java#L31-L42) | A function that accepts two arguments and produces a boolean result. | [Contracts](api-reference/function/ToBooleanBiFunction.md) |
| [TriConsumer](../src/main/java/org/apache/commons/lang3/function/TriConsumer.java#L40-L70) | Represents an operation that accepts three input arguments and returns no result. | [Contracts](api-reference/function/TriConsumer.md) |
| [TriFunction](../src/main/java/org/apache/commons/lang3/function/TriFunction.java#L38-L65) | Represents a function that accepts three arguments and produces a result. | [Contracts](api-reference/function/TriFunction.md) |

<a id="c12-dependencies"></a>

## Dependencies

| Direction | Exact production packages |
|---|---|
| Imports from | [org.apache.commons.lang3.exception](#c11), [org.apache.commons.lang3.stream](#c16) |
| Imported by | [org.apache.commons.lang3](#c4), [org.apache.commons.lang3.builder](#c6), [org.apache.commons.lang3.concurrent](#c8), [org.apache.commons.lang3.concurrent.locks](#c9), [org.apache.commons.lang3.event](#c10), [org.apache.commons.lang3.stream](#c16), [org.apache.commons.lang3.time](#c19), [org.apache.commons.lang3.tuple](#c20) |

[Import declarations and their defining packages](api-reference/dependencies.md#org-apache-commons-lang3-function).

<a id="c12-configuration"></a>

## Configuration

Choose the checked exception type in generic parameters; use adapters where JDK functional interfaces are required. The adapter boundary determines whether exceptions remain declared or are rethrown unchecked.

<a id="c12-usage-examples"></a>

## Usage Examples

<a id="c12-adapt-a-checked-exception-callback-to-a-jdk-supplier"></a>

### Adapt a checked-exception callback to a JDK supplier

[AdaptCheckedWork.java](examples/AdaptCheckedWork.java) · [Failable](../src/main/java/org/apache/commons/lang3/function/Failable.java#L73-L692), [FailableSupplier](../src/main/java/org/apache/commons/lang3/function/FailableSupplier.java#L29-L66).

```java
import java.io.IOException;
import java.io.StringReader;
import java.util.function.Supplier;
import org.apache.commons.lang3.function.Failable;
import org.apache.commons.lang3.function.FailableSupplier;

public class AdaptCheckedWork {
    public static void main(String[] args) {
        FailableSupplier<Integer, IOException> readFirst = () -> {
            try (StringReader reader = new StringReader("Lang")) {
                return reader.read();
            }
        };
        Supplier<Integer> adapted = Failable.asSupplier(readFirst);
        System.out.println("first character=" + (char) adapted.get().intValue());
        System.out.println("code point=" + adapted.get());
    }
}
```

**Expected observation:** first character=L; code point=76. Each supplier call opens its own reader.

Read edge-case assertions in [FailableFunctionTest.java](../src/test/java/org/apache/commons/lang3/function/FailableFunctionTest.java#L1-L101), [FailableSupplierTest.java](../src/test/java/org/apache/commons/lang3/function/FailableSupplierTest.java#L1-L69).


<a id="c13"></a>

# 13. Numeric utilities and fractions

<a id="c13-overview"></a>

## Overview

<a id="c13-choose-parsing-rules-separately-from-numeric-representation"></a>

### Choose parsing rules separately from numeric representation

`org.apache.commons.lang3.math` — Numeric parsing and min/max helpers accompany IEEE-754r-oriented operations and immutable rational arithmetic.

Defaults, invalid formats, overflow and NaN rules depend on the selected numeric helper. Fraction provides exact ratio operations with explicit failure cases.

| Need | Primary types | Selection rule |
|---|---|---|
| Parsing and extrema | [NumberUtils](../src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L34-L1700), [IEEE754rUtils](../src/main/java/org/apache/commons/lang3/math/IEEE754rUtils.java#L32-L279) | Choose the documented parsing/default and NaN rules for the specific overload. |
| Exact ratios | [Fraction](../src/main/java/org/apache/commons/lang3/math/Fraction.java#L38-L971) | Use numerator/denominator arithmetic with documented overflow and zero checks. |

<a id="c13-architecture"></a>

## Architecture

```plantuml
@startuml
title Numeric utilities and fractions
class "NumberUtils" as N0
class "IEEE754rUtils" as N1
class "Fraction" as N2
note "Package entry points; no relationship implied by placement" as N
@enduml
```

<a id="c13-public-api"></a>

## Public API

<a id="c13-compare-declared-results-before-choosing-an-overload"></a>

### Compare declared results before choosing an overload

| Source declaration | Result and contract |
|---|---|
| [`public static int toInt(final String str)`](../src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L1419-L1421) | `int`: The int represented by the string, or `zero` if conversion fails. |
| [`public static Fraction getFraction(double value)`](../src/main/java/org/apache/commons/lang3/math/Fraction.java#L132-L181) | `Fraction`: A new fraction instance that is close to the value |
| [`public Fraction add(final Fraction fraction)`](../src/main/java/org/apache/commons/lang3/math/Fraction.java#L534-L536) | `Fraction`: A `Fraction` instance with the resulting values |

<a id="c13-type-responsibilities-and-complete-overload-reference"></a>

### Type responsibilities and complete overload reference

| Declaring type | Purpose | Reference |
|---|---|---|
| [Fraction](../src/main/java/org/apache/commons/lang3/math/Fraction.java#L38-L971) | `Fraction` is a `Number` implementation that stores fractions accurately. | [Contracts](api-reference/math/Fraction.md) |
| [IEEE754rUtils](../src/main/java/org/apache/commons/lang3/math/IEEE754rUtils.java#L32-L279) | Provides IEEE-754r variants of NumberUtils methods. | [Contracts](api-reference/math/IEEE754rUtils.md) |
| [NumberUtils](../src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L34-L1700) | Provides extra functionality for Java Number classes. | [Contracts](api-reference/math/NumberUtils.md) |

<a id="c13-dependencies"></a>

## Dependencies

| Direction | Exact production packages |
|---|---|
| Imports from | [org.apache.commons.lang3](#c4) |
| Imported by | [org.apache.commons.lang3](#c4), [org.apache.commons.lang3.time](#c19) |

[Import declarations and their defining packages](api-reference/dependencies.md#org-apache-commons-lang3-math).

<a id="c13-configuration"></a>

## Configuration

Pass strings, numeric values or fraction numerator/denominator arguments directly. Consult each overload for null defaults, invalid formats, overflow and zero-denominator exceptions.

<a id="c13-usage-examples"></a>

## Usage Examples

<a id="c13-use-rational-arithmetic-and-handle-an-invalid-denominator"></a>

### Use rational arithmetic and handle an invalid denominator

[AddFractions.java](examples/AddFractions.java) · [Fraction](../src/main/java/org/apache/commons/lang3/math/Fraction.java#L38-L971).

```java
import org.apache.commons.lang3.math.Fraction;

public class AddFractions {
    public static void main(String[] args) {
        Fraction half = Fraction.getFraction(1, 2);
        Fraction total = half.add(half).reduce();
        System.out.println("numerator=" + total.getNumerator());
        System.out.println("denominator=" + total.getDenominator());
        try {
            Fraction.getFraction(1, 0);
            throw new AssertionError("A zero denominator should fail");
        } catch (ArithmeticException expected) {
            System.out.println("zero denominator rejected");
        }
    }
}
```

**Expected observation:** numerator=1; denominator=1; zero denominator rejected.

Read edge-case assertions in [FractionTest.java](../src/test/java/org/apache/commons/lang3/math/FractionTest.java#L1-L1321), [IEEE754rUtilsTest.java](../src/test/java/org/apache/commons/lang3/math/IEEE754rUtilsTest.java#L1-L75).


<a id="c14"></a>

# 14. Mutable value wrappers

<a id="c14-overview"></a>

## Overview

<a id="c14-use-stable-holder-identity-without-assuming-atomicity"></a>

### Use stable holder identity without assuming atomicity

`org.apache.commons.lang3.mutable` — Mutable wrappers hold booleans, numeric primitives or object references where an immutable JDK wrapper cannot be updated in place.

A mutable wrapper changes its stored value in place. It does not turn a parallel stream or shared increment into a safe concurrent algorithm.

| Need | Primary types | Selection rule |
|---|---|---|
| Shared local value holder | [MutableInt](../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L34-L373), [MutableObject](../src/main/java/org/apache/commons/lang3/mutable/MutableObject.java#L34-L128), [Mutable](../src/main/java/org/apache/commons/lang3/mutable/Mutable.java#L36-L66) | Use a wrapper when object identity must remain stable while its value changes; do not assume atomicity. |

<a id="c14-architecture"></a>

## Architecture

```plantuml
@startuml
title Mutable value wrappers
interface "Mutable" as N0
class "MutableInt" as N1
class "MutableObject" as N2
N1 ..|> N0
@enduml
```

<a id="c14-public-api"></a>

## Public API

<a id="c14-compare-declared-results-before-choosing-an-overload"></a>

### Compare declared results before choosing an overload

| Source declaration | Result and contract |
|---|---|
| [`public void add(final int operand)`](../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L88-L90) | `void`: no return value. |
| [`public int incrementAndGet()`](../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L287-L290) | `int`: The value associated with the instance after it is incremented. |
| [`public void setValue(final int value)`](../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L318-L320) | `void`: no return value. |

<a id="c14-type-responsibilities-and-complete-overload-reference"></a>

### Type responsibilities and complete overload reference

| Declaring type | Purpose | Reference |
|---|---|---|
| [Mutable](../src/main/java/org/apache/commons/lang3/mutable/Mutable.java#L36-L66) | Provides mutable access to a value. | [Contracts](api-reference/mutable/Mutable.md) |
| [MutableBoolean](../src/main/java/org/apache/commons/lang3/mutable/MutableBoolean.java#L38-L212) | A mutable `boolean` wrapper. | [Contracts](api-reference/mutable/MutableBoolean.md) |
| [MutableByte](../src/main/java/org/apache/commons/lang3/mutable/MutableByte.java#L34-L383) | A mutable `byte` wrapper. | [Contracts](api-reference/mutable/MutableByte.md) |
| [MutableDouble](../src/main/java/org/apache/commons/lang3/mutable/MutableDouble.java#L36-L409) | A mutable `double` wrapper. | [Contracts](api-reference/mutable/MutableDouble.md) |
| [MutableFloat](../src/main/java/org/apache/commons/lang3/mutable/MutableFloat.java#L36-L412) | A mutable `float` wrapper. | [Contracts](api-reference/mutable/MutableFloat.md) |
| [MutableInt](../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L34-L373) | A mutable `int` wrapper. | [Contracts](api-reference/mutable/MutableInt.md) |
| [MutableLong](../src/main/java/org/apache/commons/lang3/mutable/MutableLong.java#L34-L373) | A mutable `long` wrapper. | [Contracts](api-reference/mutable/MutableLong.md) |
| [MutableObject](../src/main/java/org/apache/commons/lang3/mutable/MutableObject.java#L34-L128) | A mutable `Object` wrapper. | [Contracts](api-reference/mutable/MutableObject.md) |
| [MutableShort](../src/main/java/org/apache/commons/lang3/mutable/MutableShort.java#L34-L383) | A mutable `short` wrapper. | [Contracts](api-reference/mutable/MutableShort.md) |

<a id="c14-dependencies"></a>

## Dependencies

| Direction | Exact production packages |
|---|---|
| Imports from | [org.apache.commons.lang3](#c4) |
| Imported by | [org.apache.commons.lang3](#c4), [org.apache.commons.lang3.builder](#c6) |

[Import declarations and their defining packages](api-reference/dependencies.md#org-apache-commons-lang3-mutable).

<a id="c14-configuration"></a>

## Configuration

Initialize through constructors and update through setters/arithmetic methods. These wrappers are not a replacement for the concurrency package's synchronization facilities.

<a id="c14-usage-examples"></a>

## Usage Examples

<a id="c14-update-a-captured-wrapper-in-a-sequential-operation"></a>

### Update a captured wrapper in a sequential operation

[AccumulateValues.java](examples/AccumulateValues.java) · [MutableInt](../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L34-L373).

```java
import java.util.Arrays;
import org.apache.commons.lang3.mutable.MutableInt;

public class AccumulateValues {
    public static void main(String[] args) {
        MutableInt total = new MutableInt(0);
        Arrays.stream(new int[] {1, 2, 3}).forEach(value -> total.add(value));
        System.out.println("total=" + total.intValue());
        int next = total.incrementAndGet();
        System.out.println("next=" + next);
        total.setValue(0);
        System.out.println("reset=" + total.intValue());
    }
}
```

**Expected observation:** total=6; next=7; reset=0. This example deliberately uses a sequential stream.

Read edge-case assertions in [MutableIntTest.java](../src/test/java/org/apache/commons/lang3/mutable/MutableIntTest.java#L1-L285), [MutableObjectTest.java](../src/test/java/org/apache/commons/lang3/mutable/MutableObjectTest.java#L1-L107).


<a id="c15"></a>

# 15. Reflection and generic types

<a id="c15-overview"></a>

## Overview

<a id="c15-preserve-generic-types-and-respect-member-access"></a>

### Preserve generic types and respect member access

`org.apache.commons.lang3.reflect` — Helpers discover and invoke constructors/methods, access fields, inspect inheritance and manipulate generic Type values. Typed and TypeLiteral carry generic type tokens.

A raw Class cannot represent all parameterized types. Type tokens preserve that information, while member helpers still operate within Java access rules.

| Need | Primary types | Selection rule |
|---|---|---|
| Members | [ConstructorUtils](../src/main/java/org/apache/commons/lang3/reflect/ConstructorUtils.java#L42-L343), [FieldUtils](../src/main/java/org/apache/commons/lang3/reflect/FieldUtils.java#L46-L929), [MethodUtils](../src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L70-L1148), [InheritanceUtils](../src/main/java/org/apache/commons/lang3/reflect/InheritanceUtils.java#L26-L69) | Find/invoke a member using the intended accessibility and argument matching rules. |
| Generic type information | [TypeUtils](../src/main/java/org/apache/commons/lang3/reflect/TypeUtils.java#L51-L2024), [TypeLiteral](../src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java#L77-L124), [Typed](../src/main/java/org/apache/commons/lang3/reflect/Typed.java#L28-L37) | Carry parameterized Type information rather than reducing everything to a raw Class. |

<a id="c15-architecture"></a>

## Architecture

```plantuml
@startuml
title Reflection and generic types
class "ConstructorUtils" as N0
class "FieldUtils" as N1
class "MethodUtils" as N2
class "TypeUtils" as N3
class "TypeLiteral" as N4
interface "Typed" as N5
class "MemberUtils" as N6
N4 ..|> N5
N2 ..> N6
N0 ..> N6
@enduml
```

<a id="c15-public-api"></a>

## Public API

<a id="c15-compare-declared-results-before-choosing-an-overload"></a>

### Compare declared results before choosing an overload

| Source declaration | Result and contract |
|---|---|
| [`@Override public Type getType()`](../src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java#L110-L113) | `java.lang.reflect.Type`: the represented generic type stored in `value`; implements the [Typed.getType](../src/main/java/org/apache/commons/lang3/reflect/Typed.java#L36-L36) contract. |
| [`Type getType();`](../src/main/java/org/apache/commons/lang3/reflect/Typed.java#L36-L36) | `Type`: Type |
| [`public static Object invokeMethod(final Object object, final boolean forceAccess, final String methodName) throws NoSuchMethodException, IllegalAccessException, InvocationTargetException`](../src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L789-L792) | `Object`: The value returned by the invoked method. |
| [`public static Object readField(final Field field, final Object target) throws IllegalAccessException`](../src/main/java/org/apache/commons/lang3/reflect/FieldUtils.java#L375-L377) | `Object`: The field value |

<a id="c15-type-responsibilities-and-complete-overload-reference"></a>

### Type responsibilities and complete overload reference

| Declaring type | Purpose | Reference |
|---|---|---|
| [AccessibleObjects](../src/main/java/org/apache/commons/lang3/reflect/AccessibleObjects.java#L25-L51) | Null-safe operations on `AccessibleObject`. **Package-private implementation.** | [Boundary](api-reference/reflect/AccessibleObjects.md) |
| [ConstructorUtils](../src/main/java/org/apache/commons/lang3/reflect/ConstructorUtils.java#L42-L343) | Utility reflection methods focused on constructors, modeled after `MethodUtils`. | [Contracts](api-reference/reflect/ConstructorUtils.md) |
| [FieldUtils](../src/main/java/org/apache/commons/lang3/reflect/FieldUtils.java#L46-L929) | Utilities for working with `Field`s by reflection. | [Contracts](api-reference/reflect/FieldUtils.md) |
| [InheritanceUtils](../src/main/java/org/apache/commons/lang3/reflect/InheritanceUtils.java#L26-L69) | Utility methods focusing on inheritance. | [Contracts](api-reference/reflect/InheritanceUtils.md) |
| [MemberUtils](../src/main/java/org/apache/commons/lang3/reflect/MemberUtils.java#L31-L338) | Contains common code for working with `java.lang.reflect.Method Methods`/`java.lang.reflect.Constructor Constructors`, extracted and refactored from `MethodUtils` when it was imported from Commons BeanUtils. **Package-private implementation.** | [Boundary](api-reference/reflect/MemberUtils.md) |
| [MethodUtils](../src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L70-L1148) | Utility reflection methods focused on `Method`s, originally from Commons BeanUtils. | [Contracts](api-reference/reflect/MethodUtils.md) |
| [Typed](../src/main/java/org/apache/commons/lang3/reflect/Typed.java#L28-L37) | Generalization of "has a type." | [Contracts](api-reference/reflect/Typed.md) |
| [TypeLiteral](../src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java#L77-L124) | Type literal comparable to `javax.enterprise.util.TypeLiteral`, made generally available outside the JEE context. | [Contracts](api-reference/reflect/TypeLiteral.md) |
| [TypeUtils](../src/main/java/org/apache/commons/lang3/reflect/TypeUtils.java#L51-L2024) | Utility methods focusing on type inspection, particularly with regard to generics. | [Contracts](api-reference/reflect/TypeUtils.md) |

<a id="c15-dependencies"></a>

## Dependencies

| Direction | Exact production packages |
|---|---|
| Imports from | [org.apache.commons.lang3](#c4), [org.apache.commons.lang3.builder](#c6), [org.apache.commons.lang3.stream](#c16) |
| Imported by | [org.apache.commons.lang3.builder](#c6), [org.apache.commons.lang3.event](#c10), [org.apache.commons.lang3.exception](#c11) |

[Import declarations and their defining packages](api-reference/dependencies.md#org-apache-commons-lang3-reflect).

<a id="c15-configuration"></a>

## Configuration

Supply target objects/classes, member names, argument types and access flags as required by the overload. Java access checks and module boundaries still matter; the Maven test profile explicitly opens selected JDK packages.

[TypeLiteral.getType](../src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java#L110-L113) returns the represented `java.lang.reflect.Type`; the [Typed.getType](../src/main/java/org/apache/commons/lang3/reflect/Typed.java#L36-L36) interface supplies the corresponding contract. The example invokes a public method and does not require access overrides.

<a id="c15-usage-examples"></a>

## Usage Examples

<a id="c15-capture-a-generic-type-and-invoke-a-public-method"></a>

### Capture a generic type and invoke a public method

[CaptureAndInvoke.java](examples/CaptureAndInvoke.java) · [TypeLiteral](../src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java#L77-L124), [MethodUtils](../src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L70-L1148).

```java
import java.lang.reflect.Type;
import java.util.List;
import org.apache.commons.lang3.reflect.MethodUtils;
import org.apache.commons.lang3.reflect.TypeLiteral;

public class CaptureAndInvoke {
    public static void main(String[] args) throws ReflectiveOperationException {
        TypeLiteral<List<String>> token = new TypeLiteral<List<String>>() {};
        Type genericType = token.getType();
        System.out.println("type=" + genericType.getTypeName());
        Object result = MethodUtils.invokeMethod("Lang", "substring", 1);
        System.out.println("result=" + result);
        System.out.println("raw class=" + genericType.equals(List.class));
    }
}
```

**Expected observation:** type=java.util.List<java.lang.String>; result=ang; raw class=false.

Read edge-case assertions in [ConstructorUtilsTest.java](../src/test/java/org/apache/commons/lang3/reflect/ConstructorUtilsTest.java#L1-L308), [FieldUtilsTest.java](../src/test/java/org/apache/commons/lang3/reflect/FieldUtilsTest.java#L1-L948).


<a id="c16"></a>

# 16. Stream adapters and collectors

<a id="c16-overview"></a>

## Overview

<a id="c16-treat-pipelines-as-consumable-operations"></a>

### Treat pipelines as consumable operations

`org.apache.commons.lang3.stream` — Null-safe stream factories, collectors and primitive stream helpers complement a failable stream wrapper for callbacks that throw checked exceptions.

Null-safe creation and checked-exception callbacks do not make a stream reusable after a terminal operation.

| Need | Primary types | Selection rule |
|---|---|---|
| Stream creation and collection | [Streams](../src/main/java/org/apache/commons/lang3/stream/Streams.java#L77-L854), [IntStreams](../src/main/java/org/apache/commons/lang3/stream/IntStreams.java#L29-L72), [LangCollectors](../src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L43-L218) | Choose the correct overload for null inputs and the desired result container. |
| Throwing pipeline callbacks | [Streams](../src/main/java/org/apache/commons/lang3/stream/Streams.java#L77-L854), [Failable](../src/main/java/org/apache/commons/lang3/function/Failable.java#L73-L692) | Wrap a pipeline only when checked-exception callbacks are needed; a terminal operation still consumes it. |

<a id="c16-architecture"></a>

## Architecture

```plantuml
@startuml
title Stream adapters and collectors
class "Streams" as N0
class "IntStreams" as N1
class "LangCollectors" as N2
class "Failable" as N3
N0 ..> N3
@enduml
```

Cross-package participants: [Failable](../src/main/java/org/apache/commons/lang3/function/Failable.java#L73-L692).

<a id="c16-public-api"></a>

## Public API

<a id="c16-compare-declared-results-before-choosing-an-overload"></a>

### Compare declared results before choosing an overload

| Source declaration | Result and contract |
|---|---|
| [`public static <E> Stream<E> of(final Collection<E> collection)`](../src/main/java/org/apache/commons/lang3/stream/Streams.java#L675-L677) | `Stream<E>`: `Collection#stream()` or `Stream#empty()` if the collection is null. |
| [`public static <T> FailableStream<T> failableStream(final Collection<T> stream)`](../src/main/java/org/apache/commons/lang3/stream/Streams.java#L521-L523) | `FailableStream<T>`: The `FailableStream`, which has been created by converting the stream. |
| [`public static <E> Stream<E> nonNull(final Collection<E> collection)`](../src/main/java/org/apache/commons/lang3/stream/Streams.java#L626-L628) | `Stream<E>`: A non-null stream that filters out null elements. |

<a id="c16-type-responsibilities-and-complete-overload-reference"></a>

### Type responsibilities and complete overload reference

| Declaring type | Purpose | Reference |
|---|---|---|
| [IntStreams](../src/main/java/org/apache/commons/lang3/stream/IntStreams.java#L29-L72) | Factory for `IntStream`. | [Contracts](api-reference/stream/IntStreams.md) |
| [LangCollectors](../src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L43-L218) | Implementations of `Collector` that implement various reduction operations. | [Contracts](api-reference/stream/LangCollectors.md) |
| [Streams](../src/main/java/org/apache/commons/lang3/stream/Streams.java#L77-L854) | Provides utility functions, and classes for working with the `java.util.stream` package, or more generally, with Java 8 lambdas. | [Contracts](api-reference/stream/Streams.md) |

<a id="c16-dependencies"></a>

## Dependencies

| Direction | Exact production packages |
|---|---|
| Imports from | [org.apache.commons.lang3](#c4), [org.apache.commons.lang3.function](#c12) |
| Imported by | [org.apache.commons.lang3](#c4), [org.apache.commons.lang3.builder](#c6), [org.apache.commons.lang3.function](#c12), [org.apache.commons.lang3.reflect](#c15) |

[Import declarations and their defining packages](api-reference/dependencies.md#org-apache-commons-lang3-stream).

<a id="c16-configuration"></a>

## Configuration

Supply a collection, iterator, iterable, enumeration, array or stream using the appropriate overload. Respect terminal-operation consumption of the wrapped stream. Prefer this package over the deprecated root Streams.

Choose the stream-package API rather than the deprecated root counterpart; a new pipeline is required for another terminal operation.

<a id="c16-usage-examples"></a>

## Usage Examples

<a id="c16-select-null-safe-factories-and-consume-failable-mapping"></a>

### Select null-safe factories and consume failable mapping

[StreamValues.java](examples/StreamValues.java) · [Streams](../src/main/java/org/apache/commons/lang3/stream/Streams.java#L77-L854).

```java
import java.util.Arrays;
import java.util.Collection;
import java.util.List;
import java.util.stream.Collectors;
import org.apache.commons.lang3.stream.Streams;

public class StreamValues {
    public static void main(String[] args) {
        Collection<String> absent = null;
        System.out.println("absent count=" + Streams.of(absent).count());
        List<Integer> numbers = Streams.failableStream(Arrays.asList("1", "2"))
            .map(Integer::valueOf)
            .collect(Collectors.toList());
        System.out.println("numbers=" + numbers);
        System.out.println("non-null="
            + Streams.nonNull(new String[] {"a", null, "b"}).count());
    }
}
```

**Expected observation:** absent count=0; numbers=[1, 2]; non-null=2.

Read edge-case assertions in [IntStreamsTest.java](../src/test/java/org/apache/commons/lang3/stream/IntStreamsTest.java#L1-L54), [LangCollectorsTest.java](../src/test/java/org/apache/commons/lang3/stream/LangCollectorsTest.java#L1-L271).


<a id="c17"></a>

# 17. Legacy text tools

<a id="c17-overview"></a>

## Overview

<a id="c17-maintain-compatibility-while-planning-text-migration"></a>

### Maintain compatibility while planning text migration

`org.apache.commons.lang3.text` — Legacy builders, tokenizers, substitutions and formatting extension points remain for compatibility. Source deprecations direct users to Commons Text replacements.

These retained text tools support existing callers. The source deprecation replacement is the starting point for new integrations.

| Need | Primary types | Selection rule |
|---|---|---|
| Legacy mutable text and tokenization | [StrBuilder](../src/main/java/org/apache/commons/lang3/text/StrBuilder.java#L85-L3086), [StrTokenizer](../src/main/java/org/apache/commons/lang3/text/StrTokenizer.java#L96-L1114), [StrMatcher](../src/main/java/org/apache/commons/lang3/text/StrMatcher.java#L38-L451), [WordUtils](../src/main/java/org/apache/commons/lang3/text/WordUtils.java#L39-L797) | Maintain existing callers; inspect deprecation replacements before adding new uses. |
| Substitution and formatting | [StrSubstitutor](../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L154-L1295), [StrLookup](../src/main/java/org/apache/commons/lang3/text/StrLookup.java#L46-L186), [ExtendedMessageFormat](../src/main/java/org/apache/commons/lang3/text/ExtendedMessageFormat.java#L85-L533), [FormatFactory](../src/main/java/org/apache/commons/lang3/text/FormatFactory.java#L30-L43), [CompositeFormat](../src/main/java/org/apache/commons/lang3/text/CompositeFormat.java#L33-L120), [FormattableUtils](../src/main/java/org/apache/commons/lang3/text/FormattableUtils.java#L41-L155) | Resolvers, delimiters and format factories are explicit customization points. |

<a id="c17-architecture"></a>

## Architecture

```plantuml
@startuml
title Legacy text tools
class "StrBuilder" as N0
class "StrSubstitutor" as N1
class "StrTokenizer" as N2
class "ExtendedMessageFormat" as N3
interface "FormatFactory" as N4
class "StrLookup" as N5
class "StrMatcher" as N6
N1 ..> N5
N1 ..> N6
@enduml
```

<a id="c17-public-api"></a>

## Public API

<a id="c17-compare-declared-results-before-choosing-an-overload"></a>

### Compare declared results before choosing an overload

| Source declaration | Result and contract |
|---|---|
| [`public static <V> String replace(final Object source, final Map<String, V> valueMap)`](../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L203-L205) | `String`: The result of the replace operation. |
| [`public void setVariableResolver(final StrLookup<?> variableResolver)`](../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L1063-L1065) | `void`: no return value. |
| [`@Override public final void applyPattern(final String pattern)`](../src/main/java/org/apache/commons/lang3/text/ExtendedMessageFormat.java#L194-L259) | `void`: no return value. |

<a id="c17-type-responsibilities-and-complete-overload-reference"></a>

### Type responsibilities and complete overload reference

| Declaring type | Purpose | Reference |
|---|---|---|
| [CompositeFormat](../src/main/java/org/apache/commons/lang3/text/CompositeFormat.java#L33-L120) | Formats using one formatter and parses using a different formatter. | [Contracts](api-reference/text/CompositeFormat.md) |
| [ExtendedMessageFormat](../src/main/java/org/apache/commons/lang3/text/ExtendedMessageFormat.java#L85-L533) | Extends `java.text.MessageFormat` to allow pluggable/additional formatting options for embedded format elements. | [Contracts](api-reference/text/ExtendedMessageFormat.md) |
| [FormatFactory](../src/main/java/org/apache/commons/lang3/text/FormatFactory.java#L30-L43) | Format factory. | [Contracts](api-reference/text/FormatFactory.md) |
| [FormattableUtils](../src/main/java/org/apache/commons/lang3/text/FormattableUtils.java#L41-L155) | Provides utilities for working with the `Formattable` interface. | [Contracts](api-reference/text/FormattableUtils.md) |
| [StrBuilder](../src/main/java/org/apache/commons/lang3/text/StrBuilder.java#L85-L3086) | Builds a string from constituent parts providing a more flexible and powerful API than StringBuffer. | [Contracts](api-reference/text/StrBuilder.md) |
| [StrLookup](../src/main/java/org/apache/commons/lang3/text/StrLookup.java#L46-L186) | Lookup a String key to a String value. | [Contracts](api-reference/text/StrLookup.md) |
| [StrMatcher](../src/main/java/org/apache/commons/lang3/text/StrMatcher.java#L38-L451) | A matcher class that can be queried to determine if a character array portion matches. | [Contracts](api-reference/text/StrMatcher.md) |
| [StrSubstitutor](../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L154-L1295) | Substitutes variables within a string by values. | [Contracts](api-reference/text/StrSubstitutor.md) |
| [StrTokenizer](../src/main/java/org/apache/commons/lang3/text/StrTokenizer.java#L96-L1114) | Tokenizes a string based on delimiters (separators) and supporting quoting and ignored character concepts. | [Contracts](api-reference/text/StrTokenizer.md) |
| [WordUtils](../src/main/java/org/apache/commons/lang3/text/WordUtils.java#L39-L797) | Operations on Strings that contain words. | [Contracts](api-reference/text/WordUtils.md) |

<a id="c17-dependencies"></a>

## Dependencies

| Direction | Exact production packages |
|---|---|
| Imports from | [org.apache.commons.lang3](#c4), [org.apache.commons.lang3.builder](#c6) |
| Imported by | [org.apache.commons.lang3](#c4) |

[Import declarations and their defining packages](api-reference/dependencies.md#org-apache-commons-lang3-text).

<a id="c17-configuration"></a>

## Configuration

Configure substitution resolvers, delimiters and escape rules or format factories on the relevant instance. Preserve compatibility deliberately; these deprecated classes are not the preferred starting point for new text-processing code.

<a id="c17-usage-examples"></a>

## Usage Examples

<a id="c17-maintain-a-legacy-map-based-substitution-call"></a>

### Maintain a legacy map-based substitution call

[SubstituteLegacyText.java](examples/SubstituteLegacyText.java) · [StrSubstitutor](../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L154-L1295).

```java
import java.util.HashMap;
import java.util.Map;
import org.apache.commons.lang3.text.StrSubstitutor;

@SuppressWarnings("deprecation")
public class SubstituteLegacyText {
    public static void main(String[] args) {
        Map<String, String> values = new HashMap<>();
        values.put("name", "Lang");
        String template = "Hello ${name}; ${missing:-fallback}";
        String result = StrSubstitutor.replace(template, values);
        System.out.println(result);
        System.out.println("map size=" + values.size());
    }
}
```

**Expected observation:** Hello Lang; fallback; map size=1 (the final item is printed on its own line).

Read edge-case assertions in [ExtendedMessageFormatTest.java](../src/test/java/org/apache/commons/lang3/text/ExtendedMessageFormatTest.java#L1-L596), [StrBuilderTest.java](../src/test/java/org/apache/commons/lang3/text/StrBuilderTest.java#L1-L1856).


<a id="c18"></a>

# 18. Legacy translators

<a id="c18-overview"></a>

## Overview

<a id="c18-choose-translation-consumption-and-composition-rules"></a>

### Choose translation consumption and composition rules

`org.apache.commons.lang3.text.translate` — Character-sequence translators implement lookup, entity and Unicode escaping/unescaping, aggregation and code-point translation. These compatibility APIs carry deprecations.

A translator reports consumed input; its base class controls sequence traversal. Lookup, code-point and aggregate variants specialize that work.

| Need | Primary types | Selection rule |
|---|---|---|
| Translation composition | [CharSequenceTranslator](../src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L38-L149), [AggregateTranslator](../src/main/java/org/apache/commons/lang3/text/translate/AggregateTranslator.java#L33-L63), [CodePointTranslator](../src/main/java/org/apache/commons/lang3/text/translate/CodePointTranslator.java#L31-L62), [LookupTranslator](../src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java#L32-L95) | Compose translators or provide a lookup table; the base abstraction owns sequence traversal. |
| Unicode and entities | [UnicodeEscaper](../src/main/java/org/apache/commons/lang3/text/translate/UnicodeEscaper.java#L32-L148), [UnicodeUnescaper](../src/main/java/org/apache/commons/lang3/text/translate/UnicodeUnescaper.java#L37-L82), [NumericEntityEscaper](../src/main/java/org/apache/commons/lang3/text/translate/NumericEntityEscaper.java#L30-L122), [NumericEntityUnescaper](../src/main/java/org/apache/commons/lang3/text/translate/NumericEntityUnescaper.java#L37-L162) | Choose the matching escape/unescape contract, including code-point and consumption rules. |

<a id="c18-architecture"></a>

## Architecture

```plantuml
@startuml
title Legacy translators
class "CharSequenceTranslator" as N0
class "AggregateTranslator" as N1
class "CodePointTranslator" as N2
class "LookupTranslator" as N3
class "UnicodeEscaper" as N4
N3 --|> N0
N1 --|> N0
N2 --|> N0
@enduml
```

<a id="c18-public-api"></a>

## Public API

<a id="c18-compare-declared-results-before-choosing-an-overload"></a>

### Compare declared results before choosing an overload

| Source declaration | Result and contract |
|---|---|
| [`public final String translate(final CharSequence input)`](../src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L67-L79) | `String`: String output of translation. |
| [`@Override public int translate(final CharSequence input, final int index, final Writer out) throws IOException`](../src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java#L74-L94) | `int` as declared. No local `@return` description; consult the implementation or inherited contract. |
| [`public final CharSequenceTranslator with(final CharSequenceTranslator... translators)`](../src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L143-L147) | `CharSequenceTranslator`: CharSequenceTranslator merging this translator with the others. |

<a id="c18-type-responsibilities-and-complete-overload-reference"></a>

### Type responsibilities and complete overload reference

| Declaring type | Purpose | Reference |
|---|---|---|
| [AggregateTranslator](../src/main/java/org/apache/commons/lang3/text/translate/AggregateTranslator.java#L33-L63) | Executes a sequence of translators one after the other. | [Contracts](api-reference/text/translate/AggregateTranslator.md) |
| [CharSequenceTranslator](../src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L38-L149) | An API for translating text. | [Contracts](api-reference/text/translate/CharSequenceTranslator.md) |
| [CodePointTranslator](../src/main/java/org/apache/commons/lang3/text/translate/CodePointTranslator.java#L31-L62) | Helper subclass to CharSequenceTranslator to allow for translations that will replace up to one character at a time. | [Contracts](api-reference/text/translate/CodePointTranslator.md) |
| [EntityArrays](../src/main/java/org/apache/commons/lang3/text/translate/EntityArrays.java#L29-L482) | Class holding various entity data for HTML and XML - generally for use with the LookupTranslator. | [Contracts](api-reference/text/translate/EntityArrays.md) |
| [JavaUnicodeEscaper](../src/main/java/org/apache/commons/lang3/text/translate/JavaUnicodeEscaper.java#L27-L94) | Translates code points to their Unicode escaped value suitable for Java source. | [Contracts](api-reference/text/translate/JavaUnicodeEscaper.md) |
| [LookupTranslator](../src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java#L32-L95) | Translates a value using a lookup table. | [Contracts](api-reference/text/translate/LookupTranslator.md) |
| [NumericEntityEscaper](../src/main/java/org/apache/commons/lang3/text/translate/NumericEntityEscaper.java#L30-L122) | Translates code points to their XML numeric entity escaped value. | [Contracts](api-reference/text/translate/NumericEntityEscaper.md) |
| [NumericEntityUnescaper](../src/main/java/org/apache/commons/lang3/text/translate/NumericEntityUnescaper.java#L37-L162) | Translate XML numeric entities of the form &#[xX]?\d+;? to the specific code point. | [Contracts](api-reference/text/translate/NumericEntityUnescaper.md) |
| [OctalUnescaper](../src/main/java/org/apache/commons/lang3/text/translate/OctalUnescaper.java#L37-L81) | Translate escaped octal Strings back to their octal values. | [Contracts](api-reference/text/translate/OctalUnescaper.md) |
| [UnicodeEscaper](../src/main/java/org/apache/commons/lang3/text/translate/UnicodeEscaper.java#L32-L148) | Translates code points to their Unicode escaped value. | [Contracts](api-reference/text/translate/UnicodeEscaper.md) |
| [UnicodeUnescaper](../src/main/java/org/apache/commons/lang3/text/translate/UnicodeUnescaper.java#L37-L82) | Translates escaped Unicode values of the form \\u+\d\d\d\d back to Unicode. | [Contracts](api-reference/text/translate/UnicodeUnescaper.md) |
| [UnicodeUnpairedSurrogateRemover](../src/main/java/org/apache/commons/lang3/text/translate/UnicodeUnpairedSurrogateRemover.java#L29-L49) | Helper subclass to CharSequenceTranslator to remove unpaired surrogates. | [Contracts](api-reference/text/translate/UnicodeUnpairedSurrogateRemover.md) |

<a id="c18-dependencies"></a>

## Dependencies

| Direction | Exact production packages |
|---|---|
| Imports from | [org.apache.commons.lang3](#c4) |
| Imported by | [org.apache.commons.lang3](#c4) |

[Import declarations and their defining packages](api-reference/dependencies.md#org-apache-commons-lang3-text-translate).

<a id="c18-configuration"></a>

## Configuration

Supply lookup pairs or translator components explicitly. Translators write through Writer-based methods and also expose whole-string convenience methods. Consult the source deprecation replacement before new integration work.

<a id="c18-usage-examples"></a>

## Usage Examples

<a id="c18-use-a-compatibility-lookup-translator"></a>

### Use a compatibility lookup translator

[TranslateLegacyText.java](examples/TranslateLegacyText.java) · [LookupTranslator](../src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java#L32-L95), [CharSequenceTranslator](../src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L38-L149).

```java
import org.apache.commons.lang3.text.translate.LookupTranslator;

@SuppressWarnings("deprecation")
public class TranslateLegacyText {
    public static void main(String[] args) {
        LookupTranslator translator = new LookupTranslator(
            new String[] {"&", "&amp;"},
            new String[] {"<", "&lt;"});
        String source = "<a&b";
        String translated = translator.translate(source);
        System.out.println("source=" + source);
        System.out.println("translated=" + translated);
        System.out.println("empty=" + translator.translate(""));
    }
}
```

**Expected observation:** source=<a&b; translated=&lt;a&amp;b; empty=.

Read edge-case assertions in [CharSequenceTranslatorTest.java](../src/test/java/org/apache/commons/lang3/text/translate/CharSequenceTranslatorTest.java#L1-L74), [LookupTranslatorTest.java](../src/test/java/org/apache/commons/lang3/text/translate/LookupTranslatorTest.java#L1-L65).


<a id="c19"></a>

# 19. Dates, durations and timing

<a id="c19-overview"></a>

## Overview

<a id="c19-make-time-zone-locale-and-state-choices-visible"></a>

### Make time-zone, locale and state choices visible

`org.apache.commons.lang3.time` — Date/calendar arithmetic, pattern formatting/parsing, duration formatting, time-zone helpers and stopwatch lifecycle utilities form the time package.

Pattern-based date formatting, elapsed-time measurement and calendar arithmetic are separate concerns with different state and defaulting rules.

| Need | Primary types | Selection rule |
|---|---|---|
| Date and calendar values | [DateUtils](../src/main/java/org/apache/commons/lang3/time/DateUtils.java#L65-L2042), [CalendarUtils](../src/main/java/org/apache/commons/lang3/time/CalendarUtils.java#L36-L241), [Instants](../src/main/java/org/apache/commons/lang3/time/Instants.java#L27-L98) | Choose date/calendar operations without assuming all units have a fixed duration. |
| Formatting and zones | [FastDateFormat](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L91-L666), [FastDateParser](../src/main/java/org/apache/commons/lang3/time/FastDateParser.java#L94-L1363), [FastDatePrinter](../src/main/java/org/apache/commons/lang3/time/FastDatePrinter.java#L103-L1729), [DateFormatUtils](../src/main/java/org/apache/commons/lang3/time/DateFormatUtils.java#L45-L427), [FastTimeZone](../src/main/java/org/apache/commons/lang3/time/FastTimeZone.java#L29-L104), [TimeZones](../src/main/java/org/apache/commons/lang3/time/TimeZones.java#L34-L98) | Specify locale/zone for deterministic output and use controlled cache keys. |
| Durations and elapsed time | [DurationUtils](../src/main/java/org/apache/commons/lang3/time/DurationUtils.java#L41-L301), [DurationFormatUtils](../src/main/java/org/apache/commons/lang3/time/DurationFormatUtils.java#L92-L780), [StopWatch](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L74-L842) | Separate formatting elapsed values from managing stopwatch lifecycle. |

<a id="c19-architecture"></a>

## Architecture

```plantuml
@startuml
title Dates, durations and timing
class "FastDateFormat" as N0
class "FastDateParser" as N1
class "FastDatePrinter" as N2
class "DateUtils" as N3
class "DurationUtils" as N4
interface "DateParser" as N5
interface "DatePrinter" as N6
N0 ..|> N5
N0 ..|> N6
N0 ..> N1
N0 ..> N2
@enduml
```

<a id="c19-public-api"></a>

## Public API

<a id="c19-compare-declared-results-before-choosing-an-overload"></a>

### Compare declared results before choosing an overload

| Source declaration | Result and contract |
|---|---|
| [`public static FastDateFormat getInstance()`](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L265-L267) | `FastDateFormat`: A date/time formatter. |
| [`@Override public String format(final Calendar calendar)`](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L436-L439) | `String`: The formatted string. |
| [`public static StopWatch createStarted()`](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L242-L246) | `StopWatch`: StopWatch a started StopWatch. |
| [`public void stop()`](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L760-L768) | `void`: no return value. |

<a id="c19-type-responsibilities-and-complete-overload-reference"></a>

### Type responsibilities and complete overload reference

| Declaring type | Purpose | Reference |
|---|---|---|
| [AbstractFormatCache](../src/main/java/org/apache/commons/lang3/time/AbstractFormatCache.java#L38-L249) | See the source contract and the per-type reference for this declaration. **Package-private implementation.** | [Boundary](api-reference/time/AbstractFormatCache.md) |
| [CalendarUtils](../src/main/java/org/apache/commons/lang3/time/CalendarUtils.java#L36-L241) | Helps use `Calendar`s. | [Contracts](api-reference/time/CalendarUtils.md) |
| [DateFormatUtils](../src/main/java/org/apache/commons/lang3/time/DateFormatUtils.java#L45-L427) | Date and time formatting utilities and constants. | [Contracts](api-reference/time/DateFormatUtils.md) |
| [DateParser](../src/main/java/org/apache/commons/lang3/time/DateParser.java#L37-L125) | DateParser is the "missing" interface for the parsing methods of `java.text.DateFormat`. | [Contracts](api-reference/time/DateParser.md) |
| [DatePrinter](../src/main/java/org/apache/commons/lang3/time/DatePrinter.java#L36-L178) | DatePrinter is the "missing" interface for the format methods of `java.text.DateFormat`. | [Contracts](api-reference/time/DatePrinter.md) |
| [DateUtils](../src/main/java/org/apache/commons/lang3/time/DateUtils.java#L65-L2042) | A suite of utilities surrounding the use of the `java.util.Calendar` and `java.util.Date` object. | [Contracts](api-reference/time/DateUtils.md) |
| [DurationFormatUtils](../src/main/java/org/apache/commons/lang3/time/DurationFormatUtils.java#L92-L780) | Duration formatting utilities and constants. | [Contracts](api-reference/time/DurationFormatUtils.md) |
| [DurationUtils](../src/main/java/org/apache/commons/lang3/time/DurationUtils.java#L41-L301) | Utilities for `Duration`. | [Contracts](api-reference/time/DurationUtils.md) |
| [FastDateFormat](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L91-L666) | FastDateFormat is a fast and thread-safe version of `java.text.SimpleDateFormat`. | [Contracts](api-reference/time/FastDateFormat.md) |
| [FastDateParser](../src/main/java/org/apache/commons/lang3/time/FastDateParser.java#L94-L1363) | FastDateParser is a fast and thread-safe version of `java.text.SimpleDateFormat`. | [Contracts](api-reference/time/FastDateParser.md) |
| [FastDatePrinter](../src/main/java/org/apache/commons/lang3/time/FastDatePrinter.java#L103-L1729) | FastDatePrinter is a fast and thread-safe version of `java.text.SimpleDateFormat`. | [Contracts](api-reference/time/FastDatePrinter.md) |
| [FastTimeZone](../src/main/java/org/apache/commons/lang3/time/FastTimeZone.java#L29-L104) | Faster methods to produce custom time zones. | [Contracts](api-reference/time/FastTimeZone.md) |
| [GmtTimeZone](../src/main/java/org/apache/commons/lang3/time/GmtTimeZone.java#L28-L116) | Custom time zone that contains offset from GMT. **Package-private implementation.** | [Boundary](api-reference/time/GmtTimeZone.md) |
| [ImmutableTimeZone](../src/main/java/org/apache/commons/lang3/time/ImmutableTimeZone.java#L29-L179) | An immutable `TimeZone`. **Package-private implementation.** | [Boundary](api-reference/time/ImmutableTimeZone.md) |
| [Instants](../src/main/java/org/apache/commons/lang3/time/Instants.java#L27-L98) | Works with `Instant`s. | [Contracts](api-reference/time/Instants.md) |
| [StopWatch](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L74-L842) | `StopWatch` provides a convenient API for timings. | [Contracts](api-reference/time/StopWatch.md) |
| [TimeZones](../src/main/java/org/apache/commons/lang3/time/TimeZones.java#L34-L98) | Helps work with `java.util.TimeZone`s. | [Contracts](api-reference/time/TimeZones.md) |

<a id="c19-dependencies"></a>

## Dependencies

| Direction | Exact production packages |
|---|---|
| Imports from | [org.apache.commons.lang3](#c4), [org.apache.commons.lang3.exception](#c11), [org.apache.commons.lang3.function](#c12), [org.apache.commons.lang3.math](#c13), [org.apache.commons.lang3.tuple](#c20) |
| Imported by | [org.apache.commons.lang3](#c4) |

[Import declarations and their defining packages](api-reference/dependencies.md#org-apache-commons-lang3-time).

<a id="c19-configuration"></a>

## Configuration

Pass pattern, locale and time zone explicitly when deterministic output is required. Factory-created FastDateFormat instances are cached; prefer fixed application-defined keys over unrestricted caller-supplied patterns. Stopwatch lifecycle operations have state preconditions documented by their methods.

The [AbstractFormatCache](../src/main/java/org/apache/commons/lang3/time/AbstractFormatCache.java#L38-L249) instance-cache implementation clones the time zone for its key and flushes at an internal threshold before inserting another key. Its clearing helpers are internal, not public cache-management APIs. Implementation: [src/main/java/org/apache/commons/lang3/time/AbstractFormatCache.java:L219-232](../src/main/java/org/apache/commons/lang3/time/AbstractFormatCache.java#L219-L232).

<a id="c19-usage-examples"></a>

## Usage Examples

<a id="c19-make-locale-and-time-zone-explicit-while-timing-work"></a>

### Make locale and time zone explicit while timing work

[FormatDeterministically.java](examples/FormatDeterministically.java) · [FastDateFormat](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L91-L666), [StopWatch](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L74-L842).

```java
import java.util.Date;
import java.util.Locale;
import java.util.TimeZone;
import org.apache.commons.lang3.time.FastDateFormat;
import org.apache.commons.lang3.time.StopWatch;

public class FormatDeterministically {
    public static void main(String[] args) {
        FastDateFormat format = FastDateFormat.getInstance(
            "yyyy-MM-dd", TimeZone.getTimeZone("UTC"), Locale.ROOT);
        StopWatch watch = StopWatch.createStarted();
        String formatted = format.format(new Date(0));
        watch.stop();
        System.out.println("epoch=" + formatted);
        System.out.println("elapsed nonnegative=" + !watch.getDuration().isNegative());
    }
}
```

**Expected observation:** epoch=1970-01-01; elapsed nonnegative=true. The actual elapsed duration is intentionally not asserted.

Read edge-case assertions in [DateUtilsTest.java](../src/test/java/org/apache/commons/lang3/time/DateUtilsTest.java#L1-L1924), [DurationFormatUtilsTest.java](../src/test/java/org/apache/commons/lang3/time/DurationFormatUtilsTest.java#L1-L974).


<a id="c20"></a>

# 20. Pairs and triples

<a id="c20-overview"></a>

## Overview

<a id="c20-choose-container-mutability-independently-of-element-mutability"></a>

### Choose container mutability independently of element mutability

`org.apache.commons.lang3.tuple` — Abstract tuple APIs have mutable and immutable implementations. Pair also implements Map.Entry, with left mapped to key and right mapped to value.

An immutable pair fixes its left/right references; it does not freeze a mutable object held in either position.

| Need | Primary types | Selection rule |
|---|---|---|
| Fixed tuple membership | [Pair](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276), [Triple](../src/main/java/org/apache/commons/lang3/tuple/Triple.java#L43-L208), [ImmutablePair](../src/main/java/org/apache/commons/lang3/tuple/ImmutablePair.java#L39-L203), [ImmutableTriple](../src/main/java/org/apache/commons/lang3/tuple/ImmutableTriple.java#L39-L167) | Use factories/immutable containers for stable left/right or left/middle/right references. |
| Replaceable tuple membership | [MutablePair](../src/main/java/org/apache/commons/lang3/tuple/MutablePair.java#L33-L195), [MutableTriple](../src/main/java/org/apache/commons/lang3/tuple/MutableTriple.java#L33-L172) | Choose mutable containers only when replacing components is intentional. |

<a id="c20-architecture"></a>

## Architecture

```plantuml
@startuml
title Pairs and triples
class "Pair" as N0
class "Triple" as N1
class "ImmutablePair" as N2
class "MutablePair" as N3
class "ImmutableTriple" as N4
class "MutableTriple" as N5
N2 --|> N0
N3 --|> N0
N4 --|> N1
N5 --|> N1
@enduml
```

<a id="c20-public-api"></a>

## Public API

<a id="c20-compare-declared-results-before-choosing-an-overload"></a>

### Compare declared results before choosing an overload

| Source declaration | Result and contract |
|---|---|
| [`public static <L, R> Pair<L, R> of(final L left, final R right)`](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L83-L85) | `Pair<L, R>`: An immutable pair formed from the two parameters, not null. |
| [`public static <L, R> Pair<L, R> ofNonNull(final L left, final R right)`](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L111-L113) | `Pair<L, R>`: An immutable pair formed from the two parameters, not null. |
| [`public abstract L getLeft();`](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L208-L208) | `L`: The left element, may be null. |
| [`public void setRight(final R right)`](../src/main/java/org/apache/commons/lang3/tuple/MutablePair.java#L177-L179) | `void`: no return value. |

<a id="c20-type-responsibilities-and-complete-overload-reference"></a>

### Type responsibilities and complete overload reference

| Declaring type | Purpose | Reference |
|---|---|---|
| [ImmutablePair](../src/main/java/org/apache/commons/lang3/tuple/ImmutablePair.java#L39-L203) | An immutable pair consisting of two `Object` elements. | [Contracts](api-reference/tuple/ImmutablePair.md) |
| [ImmutableTriple](../src/main/java/org/apache/commons/lang3/tuple/ImmutableTriple.java#L39-L167) | An immutable triple consisting of three `Object` elements. | [Contracts](api-reference/tuple/ImmutableTriple.md) |
| [MutablePair](../src/main/java/org/apache/commons/lang3/tuple/MutablePair.java#L33-L195) | A mutable pair consisting of two `Object` elements. | [Contracts](api-reference/tuple/MutablePair.md) |
| [MutableTriple](../src/main/java/org/apache/commons/lang3/tuple/MutableTriple.java#L33-L172) | A mutable triple consisting of three `Object` elements. | [Contracts](api-reference/tuple/MutableTriple.md) |
| [Pair](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276) | A pair consisting of two elements. | [Contracts](api-reference/tuple/Pair.md) |
| [Triple](../src/main/java/org/apache/commons/lang3/tuple/Triple.java#L43-L208) | A triple consisting of three elements. | [Contracts](api-reference/tuple/Triple.md) |

<a id="c20-dependencies"></a>

## Dependencies

| Direction | Exact production packages |
|---|---|
| Imports from | [org.apache.commons.lang3.builder](#c6), [org.apache.commons.lang3.function](#c12) |
| Imported by | [org.apache.commons.lang3.builder](#c6), [org.apache.commons.lang3.exception](#c11), [org.apache.commons.lang3.time](#c19) |

[Import declarations and their defining packages](api-reference/dependencies.md#org-apache-commons-lang3-tuple).

<a id="c20-configuration"></a>

## Configuration

Choose mutable or immutable containers explicitly. Pair.of permits null elements; ofNonNull rejects them. Immutable containers do not make mutable element objects deeply immutable.

<a id="c20-usage-examples"></a>

## Usage Examples

<a id="c20-choose-immutable-or-mutable-tuple-containers"></a>

### Choose immutable or mutable tuple containers

[CarryNamedValues.java](examples/CarryNamedValues.java) · [Pair](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276), [MutablePair](../src/main/java/org/apache/commons/lang3/tuple/MutablePair.java#L33-L195).

```java
import java.util.Map;
import org.apache.commons.lang3.tuple.MutablePair;
import org.apache.commons.lang3.tuple.Pair;

public class CarryNamedValues {
    public static void main(String[] args) {
        Pair<String, Integer> fixed = Pair.of("count", 3);
        Map.Entry<String, Integer> entry = fixed;
        System.out.println(entry.getKey() + "=" + entry.getValue());
        MutablePair<String, Integer> changing = MutablePair.of("count", 3);
        changing.setRight(4);
        System.out.println("changed=" + changing.getRight());
        System.out.println("unchanged=" + fixed.getRight());
    }
}
```

**Expected observation:** count=3; changed=4; unchanged=3.

Read edge-case assertions in [ImmutablePairTest.java](../src/test/java/org/apache/commons/lang3/tuple/ImmutablePairTest.java#L1-L262), [ImmutableTripleTest.java](../src/test/java/org/apache/commons/lang3/tuple/ImmutableTripleTest.java#L1-L206).


<a id="c21"></a>

# 21. Fluent JDK utility wrappers

<a id="c21-overview"></a>

## Overview

<a id="c21-account-for-mutable-bits-and-consumable-tokens"></a>

### Account for mutable bits and consumable tokens

`org.apache.commons.lang3.util` — A fluent BitSet wrapper and an iterable StringTokenizer adapt JDK utility objects for chaining and iteration.

Bit operations change the wrapped state. Tokenizer iteration and conversion consume the same underlying token sequence.

| Need | Primary types | Selection rule |
|---|---|---|
| Fluent bit operations | [FluentBitSet](../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L38-L636) | The wrapper mutates its underlying BitSet; wrapping is not an immutable snapshot. |
| Consumable tokenizer | [IterableStringTokenizer](../src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L35-L114) | Iteration and conversion consume the same tokenizer state. |

<a id="c21-architecture"></a>

## Architecture

```plantuml
@startuml
title Fluent JDK utility wrappers
class "FluentBitSet" as N0
class "IterableStringTokenizer" as N1
note "Package entry points; no relationship implied by placement" as N
@enduml
```

<a id="c21-public-api"></a>

## Public API

<a id="c21-compare-declared-results-before-choosing-an-overload"></a>

### Compare declared results before choosing an overload

| Source declaration | Result and contract |
|---|---|
| [`public FluentBitSet set(final int... bitIndexArray)`](../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L446-L451) | `FluentBitSet`: `this` instance. |
| [`public int cardinality()`](../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L136-L138) | `int`: The number of bits set to `true` in this `BitSet`. |
| [`public List<String> toList()`](../src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L100-L104) | `List<String>`: A new `List`. |

<a id="c21-type-responsibilities-and-complete-overload-reference"></a>

### Type responsibilities and complete overload reference

| Declaring type | Purpose | Reference |
|---|---|---|
| [FluentBitSet](../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L38-L636) | A fluent `BitSet` with additional operations. | [Contracts](api-reference/util/FluentBitSet.md) |
| [IterableStringTokenizer](../src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L35-L114) | A `StringTokenizer` that implements `Iterable``<String>` and conversion methods `#toList()` and `#toStream()`. | [Contracts](api-reference/util/IterableStringTokenizer.md) |

<a id="c21-dependencies"></a>

## Dependencies

| Direction | Exact production packages |
|---|---|
| Imports from | [org.apache.commons.lang3](#c4) |
| Imported by | [org.apache.commons.lang3.exception](#c11) |

[Import declarations and their defining packages](api-reference/dependencies.md#org-apache-commons-lang3-util).

<a id="c21-configuration"></a>

## Configuration

Initialize with constructor arguments. FluentBitSet can wrap an existing BitSet; its mutators change the wrapper's underlying state. No external service or environment configuration is needed.

<a id="c21-usage-examples"></a>

## Usage Examples

<a id="c21-chain-bit-operations-and-consume-tokenizer-state"></a>

### Chain bit operations and consume tokenizer state

[UseFluentUtilities.java](examples/UseFluentUtilities.java) · [FluentBitSet](../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L38-L636), [IterableStringTokenizer](../src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L35-L114).

```java
import org.apache.commons.lang3.util.FluentBitSet;
import org.apache.commons.lang3.util.IterableStringTokenizer;

public class UseFluentUtilities {
    public static void main(String[] args) {
        FluentBitSet flags = new FluentBitSet();
        flags.set(1).set(3).clear(1);
        System.out.println("set bits=" + flags.cardinality());
        System.out.println("bit 3=" + flags.get(3));
        IterableStringTokenizer tokenizer = new IterableStringTokenizer("a,b", ",");
        System.out.println("tokens=" + tokenizer.toList());
        System.out.println("remaining=" + tokenizer.countTokens());
    }
}
```

**Expected observation:** set bits=1; bit 3=true; tokens=[a, b]; remaining=0.

Read edge-case assertions in [FluentBitSetTest.java](../src/test/java/org/apache/commons/lang3/util/FluentBitSetTest.java#L1-L1846), [IterableStringTokenizerTest.java](../src/test/java/org/apache/commons/lang3/util/IterableStringTokenizerTest.java#L1-L173).


<a id="c22"></a>

# 22. Trace state transitions and extension points

<a id="c22-follow-a-memoized-calculation-to-completion"></a>

## Follow a memoized calculation to completion

[Memoizer.compute](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L132-L158) installs a future per key. A winning caller runs the task outside map locks; callers for the same key wait on the selected future. Cancellation removes the entry and repeats the lookup. Execution failure removes the entry only when `recalculate` is enabled, then rethrows the cause for the current call.

```plantuml
@startuml
title Memoizer result and failure lifecycle
start
repeat
  :Get cached future;
  if (Absent?) then (yes)
    :Create task and putIfAbsent;
    if (Own task installed?) then (yes)
      :Run calculation outside map locks;
    endif
  endif
  :Wait for future;
  if (Cancelled?) then (yes)
    :Remove cancelled entry;
  else (no)
    if (Execution failed?) then (yes)
      if (recalculate?) then (yes)
        :Remove failed entry;
      endif
      :Rethrow cause;
      stop
    endif
    :Return value;
    stop
  endif
repeat while (Retry after cancellation?) is (yes)
@enduml
```

The method link covers the refreshed implementation range, including its failure branches. This cache is unbounded, so control instance/key lifetime rather than assuming eviction. Failure retention is described beside the [memoization example](#c8-usage-examples).

<a id="c22-keep-callbacks-inside-the-lock-boundary"></a>

## Keep callbacks inside the lock boundary

The lock visitor selects the configured read/write lock, invokes the callback and unlocks in `finally`. Callback exceptions do not skip the unlock operation. The concrete helpers are [LockingVisitors.LockVisitor.lockAcceptUnlock](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L376-L384) and [LockingVisitors.LockVisitor.lockApplyUnlock](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L398-L406).

```plantuml
@startuml
title Locked callback sequence
actor Caller
participant LockVisitor
participant Lock
participant Callback
Caller -> LockVisitor : applyReadLocked(function)
LockVisitor -> Lock : lock()
LockVisitor -> Callback : apply(guarded object)
Callback --> LockVisitor : result or exception
LockVisitor -> Lock : unlock() in finally
LockVisitor --> Caller : result or exception
@enduml
```

The wrapper does not prevent unsynchronized access to the underlying object through another reference. Use the [lock-scoped example](#c9-usage-examples) as an ownership boundary, not just as a convenient wrapper.

<a id="c22-extend-through-explicit-java-contracts"></a>

## Extend through explicit Java contracts

| Extension point | Behavior supplied by callers |
|---|---|
| [Computable](../src/main/java/org/apache/commons/lang3/concurrent/Computable.java#L37-L49), [Memoizer](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L170) | Per-input computation with documented caching/failure policy |
| [LazyInitializer](../src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L72-L176) | Initialization hook or configured initializer callback |
| [FailableFunction](../src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L31-L111), [FailableSupplier](../src/main/java/org/apache/commons/lang3/function/FailableSupplier.java#L29-L66) | Exception-throwing lambdas, adapted at a chosen boundary |
| [EventListenerSupport](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L68-L364) | Registered listener-interface callbacks |
| [FormatFactory](../src/main/java/org/apache/commons/lang3/text/FormatFactory.java#L30-L43), [ExtendedMessageFormat](../src/main/java/org/apache/commons/lang3/text/ExtendedMessageFormat.java#L85-L533) | Legacy formatting registry entries |
| [CharSequenceTranslator](../src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L38-L149) | Input-consuming translation or composition |
| [Typed](../src/main/java/org/apache/commons/lang3/reflect/Typed.java#L28-L37), [TypeLiteral](../src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java#L77-L124) | Parameterized type metadata |

These are passed or implemented explicitly; they are not an automatic plugin discovery system.

<a id="c22-read-the-in-memory-tuple-model"></a>

## Read the in-memory tuple model

[Pair](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276) implements `Map.Entry`, mapping left to key and right to value; [Triple](../src/main/java/org/apache/commons/lang3/tuple/Triple.java#L43-L208) adds a middle position. Immutable containers do not make mutable element objects deeply immutable.

```plantuml
@startuml
title Tuple value model, not a database schema
interface "Map.Entry" as Entry
entity Pair {
  left : L
  right : R
}
entity Triple {
  left : L
  middle : M
  right : R
}
entity ImmutablePair
entity MutablePair
Pair ..|> Entry
ImmutablePair --|> Pair
MutablePair --|> Pair
@enduml
```


<a id="c23"></a>

# 23. Build, measure and maintain trustworthy documentation

<a id="c23-choose-the-smallest-useful-build-command"></a>

## Choose the smallest useful build command

Use focused goals during development, then the configured default chain when preparing a contribution:

```bash
mvn test
mvn -Dtest=StringUtilsTest test
mvn javadoc:javadoc
mvn
```

The default chain is `clean verify apache-rat:check checkstyle:check japicmp:cmp spotbugs:check pmd:check javadoc:javadoc`. Surefire selects `**/*Test.java` and retains full stack traces. Configured coverage gates and a 3.21.0 compatibility baseline are policy, not evidence that the present working tree passes. See [pom.xml:L158-180](../pom.xml#L158-L180) and [pom.xml:L253-269](../pom.xml#L253-L269).

The CI matrix declares Ubuntu/Windows/macOS with JDKs 8, 11, 17, 21, 25 and 27; JDK 28-ea is experimental on Ubuntu ([.github/workflows/maven.yml:L27-59](../.github/workflows/maven.yml#L27-L59)).

<a id="c23-identify-profile-effects-before-overriding-jvm-arguments"></a>

## Identify profile effects before overriding JVM arguments

| Profile | Build behavior |
|---|---|
| `setup-checkout` | Missing `site-content` activates pre-site SVN checkout/update |
| `java8` | JDK 1.8: alternate SpotBugs filter; no Javadoc in default chain |
| `java9+` | JDK 9+: selected package opens for reflection tests |
| `java15` | JDK 15: a declared test exclusion |
| `java-21-up` | JDK 21+: dynamic agent-loading argument for tests |
| `java-25-up` | JDK 25+: coverage property override |
| `benchmark` | Explicit: JMH compilation/execution; ordinary tests skipped |
| `largeheap` | Explicit: heap override and `test.large.heap=true` |

The definitions are in [pom.xml:L433-611](../pom.xml#L433-L611). Test opens/agent settings are not universal production requirements. Confirm the Java 15 exclusion filename when maintaining the suite.

<a id="c23-measure-performance-without-confusing-cache-lifetime"></a>

## Measure performance without confusing cache lifetime

The benchmark profile selects JMH cases and writes `target/jmh-result.${benchmark}.json`:

```bash
mvn -Pbenchmark -Dbenchmark=org.apache.commons.lang3.StringUtilsJoinBenchmark test
```

Profile implementation: [pom.xml:L555-603](../pom.xml#L555-L603). Stored benchmark output is historical data, not a guarantee for another machine or revision.

For runtime memory behavior, review [Memoizer](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L170) key lifetime and [FastDateFormat](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L91-L666) pattern/zone/locale key diversity. A fast repeated call does not establish a safe retention policy.

<a id="c23-diagnose-failures-by-their-actual-boundary"></a>

## Diagnose failures by their actual boundary

| Symptom | Check first | Source |
|---|---|---|
| Null gives an unexpected result | The exact overload's null/default policy | [StringUtils.isBlank](../src/main/java/org/apache/commons/lang3/StringUtils.java#L3607-L3615), [Validate.notBlank](../src/main/java/org/apache/commons/lang3/Validate.java#L814-L816) |
| The same calculation keeps failing | Cached failure vs. recalculation policy | [Memoizer.compute](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L132-L158) |
| Read callbacks serialize | Whether the supplied lock is exclusive | [LockingVisitors](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L137-L706) |
| Date output changes by environment | Explicit pattern, zone and locale | [FastDateFormat.getInstance](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L265-L267) |
| Reflection is denied | Member access and module openness | [MethodUtils](../src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L70-L1148), [pom.xml:L488-497](../pom.xml#L488-L497) |
| Javadoc fails on Windows | The pinned plugin and compatibility comment | [pom.xml:L111-115](../pom.xml#L111-L115) |
| Javadoc fails under Java 8 | Remote package-list/element-list expectations | [pom.xml:L475-486](../pom.xml#L475-L486) |
| Site generation needs tools/network | SVN profile and online site requirements | [pom.xml:L433-474](../pom.xml#L433-L474), [src/site/xdoc/building.xml:L46-54](../src/site/xdoc/building.xml#L46-L54) |

`mvn site` writes `target/site`; it can require SVN/network access because the checkout profile participates in site generation.

<a id="c23-maintain-examples-and-generated-references-independently"></a>

## Maintain examples and generated references independently

An optional generated helper, [check_documentation_examples.py](tmp/scripts/check_documentation_examples.py), checks local Markdown destinations/anchors, compiles production sources plus examples with the installed `javac`, and compares example stdout with the saved manifest:

```bash
python .opencode/tmp/scripts/check_documentation_examples.py
```

Its output stays under `.opencode/tmp/example_smoke`. This is documentation-maintenance tooling, not an existing Maven CI job and not a substitute for the project tests, static checks or Java-8 compatibility testing. It is supplied for maintainers to run; this generation assignment does not invoke it.

When replacing deprecated APIs, follow the per-type **Deprecation** notes. In particular, root [Streams](../src/main/java/org/apache/commons/lang3/Streams.java#L71-L576) points to [Streams](../src/main/java/org/apache/commons/lang3/stream/Streams.java#L77-L854); legacy text/translation APIs name Commons Text replacements. Do not silently add an unrelated runtime dependency or treat historical package prose as the current build target.
