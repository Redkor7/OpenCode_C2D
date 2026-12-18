# Table of contents

- [1. Start here: build and run](#chapter-1) — [Reproduce the recorded run](#chapter-1-section-1) · [Run one compiled example](#chapter-1-section-2) · [Use Maven in a consumer](#chapter-1-section-3)
- [2. Choose a package by task](#chapter-2)
- [3. Navigate source and evidence](#chapter-3) — [Find implementation boundaries](#chapter-3-section-1) · [Follow internal data flow](#chapter-3-section-2) · [Understand link provenance](#chapter-3-section-3)
- [4. Core utilities](#chapter-4) — [Overview](#chapter-4-section-1) · [Architecture](#chapter-4-section-2) · [API](#chapter-4-section-3) · [Dependencies](#chapter-4-section-4) · [Setup](#chapter-4-section-5) · [Examples](#chapter-4-section-6)
- [5. Processor architecture](#chapter-5) — [Overview](#chapter-5-section-1) · [Architecture](#chapter-5-section-2) · [API](#chapter-5-section-3) · [Dependencies](#chapter-5-section-4) · [Setup](#chapter-5-section-5) · [Examples](#chapter-5-section-6)
- [6. Object-method builders](#chapter-6) — [Overview](#chapter-6-section-1) · [Architecture](#chapter-6-section-2) · [API](#chapter-6-section-3) · [Dependencies](#chapter-6-section-4) · [Setup](#chapter-6-section-5) · [Examples](#chapter-6-section-6)
- [7. Comparable helpers](#chapter-7) — [Overview](#chapter-7-section-1) · [Architecture](#chapter-7-section-2) · [API](#chapter-7-section-3) · [Dependencies](#chapter-7-section-4) · [Setup](#chapter-7-section-5) · [Examples](#chapter-7-section-6)
- [8. Concurrent controls](#chapter-8) — [Overview](#chapter-8-section-1) · [Architecture](#chapter-8-section-2) · [API](#chapter-8-section-3) · [Dependencies](#chapter-8-section-4) · [Setup](#chapter-8-section-5) · [Examples](#chapter-8-section-6)
- [9. Locking visitors](#chapter-9) — [Overview](#chapter-9-section-1) · [Architecture](#chapter-9-section-2) · [API](#chapter-9-section-3) · [Dependencies](#chapter-9-section-4) · [Setup](#chapter-9-section-5) · [Examples](#chapter-9-section-6)
- [10. Listener dispatch](#chapter-10) — [Overview](#chapter-10-section-1) · [Architecture](#chapter-10-section-2) · [API](#chapter-10-section-3) · [Dependencies](#chapter-10-section-4) · [Setup](#chapter-10-section-5) · [Examples](#chapter-10-section-6)
- [11. Exception handling](#chapter-11) — [Overview](#chapter-11-section-1) · [Architecture](#chapter-11-section-2) · [API](#chapter-11-section-3) · [Dependencies](#chapter-11-section-4) · [Setup](#chapter-11-section-5) · [Examples](#chapter-11-section-6)
- [12. Functional adapters](#chapter-12) — [Overview](#chapter-12-section-1) · [Architecture](#chapter-12-section-2) · [API](#chapter-12-section-3) · [Dependencies](#chapter-12-section-4) · [Setup](#chapter-12-section-5) · [Examples](#chapter-12-section-6)
- [13. Numbers and fractions](#chapter-13) — [Overview](#chapter-13-section-1) · [Architecture](#chapter-13-section-2) · [API](#chapter-13-section-3) · [Dependencies](#chapter-13-section-4) · [Setup](#chapter-13-section-5) · [Examples](#chapter-13-section-6)
- [14. Mutable wrappers](#chapter-14) — [Overview](#chapter-14-section-1) · [Architecture](#chapter-14-section-2) · [API](#chapter-14-section-3) · [Dependencies](#chapter-14-section-4) · [Setup](#chapter-14-section-5) · [Examples](#chapter-14-section-6)
- [15. Reflection utilities](#chapter-15) — [Overview](#chapter-15-section-1) · [Architecture](#chapter-15-section-2) · [API](#chapter-15-section-3) · [Dependencies](#chapter-15-section-4) · [Setup](#chapter-15-section-5) · [Examples](#chapter-15-section-6)
- [16. Streams and collectors](#chapter-16) — [Overview](#chapter-16-section-1) · [Architecture](#chapter-16-section-2) · [API](#chapter-16-section-3) · [Dependencies](#chapter-16-section-4) · [Setup](#chapter-16-section-5) · [Examples](#chapter-16-section-6)
- [17. Legacy text](#chapter-17) — [Overview](#chapter-17-section-1) · [Architecture](#chapter-17-section-2) · [API](#chapter-17-section-3) · [Dependencies](#chapter-17-section-4) · [Setup](#chapter-17-section-5) · [Examples](#chapter-17-section-6)
- [18. Legacy translators](#chapter-18) — [Overview](#chapter-18-section-1) · [Architecture](#chapter-18-section-2) · [API](#chapter-18-section-3) · [Dependencies](#chapter-18-section-4) · [Setup](#chapter-18-section-5) · [Examples](#chapter-18-section-6)
- [19. Dates and timing](#chapter-19) — [Overview](#chapter-19-section-1) · [Architecture](#chapter-19-section-2) · [API](#chapter-19-section-3) · [Dependencies](#chapter-19-section-4) · [Setup](#chapter-19-section-5) · [Examples](#chapter-19-section-6)
- [20. Pairs and triples](#chapter-20) — [Overview](#chapter-20-section-1) · [Architecture](#chapter-20-section-2) · [API](#chapter-20-section-3) · [Dependencies](#chapter-20-section-4) · [Setup](#chapter-20-section-5) · [Examples](#chapter-20-section-6)
- [21. java.util extensions](#chapter-21) — [Overview](#chapter-21-section-1) · [Architecture](#chapter-21-section-2) · [API](#chapter-21-section-3) · [Dependencies](#chapter-21-section-4) · [Setup](#chapter-21-section-5) · [Examples](#chapter-21-section-6)
- [22. Configure builds and development tools](#chapter-22) — [Separate runtime and test dependencies](#chapter-22-section-1) · [Preserve build and profile settings](#chapter-22-section-2) · [Select focused benchmark work](#chapter-22-section-3)
- [23. Manage state and extension contracts](#chapter-23) — [Distinguish value and container state](#chapter-23-section-1) · [Attach useful failure context](#chapter-23-section-2) · [Extend through Java interfaces](#chapter-23-section-3) · [Trace the blank-input decision](#chapter-23-section-4)
- [24. Troubleshoot surprising behavior](#chapter-24) — [Recheck overload and state boundaries](#chapter-24-section-1) · [Choose cache retry behavior](#chapter-24-section-2) · [Diagnose JVM and date differences](#chapter-24-section-3) · [Plan dependency and API migration](#chapter-24-section-4)
- [25. Reference, results, and provenance](#chapter-25) — [Inspect the recorded results](#chapter-25-section-1) · [Locate the full contract reference](#chapter-25-section-2) · [Inspect generation artifacts](#chapter-25-section-3)

---

<a id="chapter-1"></a>
# 1. Start here: build and run

Apache Commons Lang is a Java utility library. Use it for text, arrays, values, object methods, reflection, dates, and concurrent helpers. This guide follows tasks, while the separate [API reference](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/index.md) preserves declared signatures, parameters, returns, errors, and extension hooks.

The supplied POM declares `org.apache.commons:commons-lang3:3.22.0-SNAPSHOT`, parent 107, and Java 8 source/target. A snapshot coordinate describes this checkout; it does not guarantee availability from your consumer project's repositories. Evidence: [pom.xml:L22-44](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/pom.xml.html#L22-L44); [pom.xml:L122-145](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/pom.xml.html#L122-L145).

<a id="chapter-1-section-1"></a>
## Reproduce the recorded run

All 18 complete examples were compiled and executed for this iteration. The environment was Oracle JDK 21.0.6 on Windows. The library and examples were compiled with javac --release 8. Each program ran with assertions enabled and exited with code 0. Maven, the project test suite, benchmarks, and PlantUML rendering were not run.

Use the artifact-only runner below from the repository root. It regenerates the source-identity record, compiles the library, compiles all examples, and executes each class. Its output directories and logs remain under .opencode. Python and curl are needed by this convenience runner; the library itself does not depend on them.

```powershell
python .opencode/tmp/scripts/prepare_v3.py
```

The recorded commands and stdout/stderr are in [execution results](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/execution_results_iteration_3.json). The [library compilation log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/library_compile_iteration_3.log) contains Java 8 target-obsolescence warnings and deprecation/unchecked notes, not a clean-warning claim. The [example compilation log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/examples_compile_iteration_3.log) records the actual javac invocation.

<a id="chapter-1-section-2"></a>
## Run one compiled example

After compilation, run the normalization example from the repository root. The quoted classpath uses the Windows semicolon separator. On Unix-like shells, use a colon. Assertions are enabled with -ea; omitting it skips assertions and is not equivalent to the recorded run.

```powershell
java -ea -cp ".opencode/tmp/example_classes_iteration_3;.opencode/tmp/classes_iteration_3" NormalizeInputExample
```

It prints `Ada`. See [Core utilities](#chapter-4) for the complete class and its invalid-input check. Other chapters name their runnable class and link to its individual log. These are example executions, not a claim about full test coverage or performance.

<a id="chapter-1-section-3"></a>
## Use Maven in a consumer

To consume this exact source version, use the coordinate below with a repository or local build that provides it. If you need a published release instead, choose one appropriate for your project. Runtime code has no third-party dependency declared in this POM; the dependency list is test-scoped.

```xml
<dependency>
  <groupId>org.apache.commons</groupId>
  <artifactId>commons-lang3</artifactId>
  <version>3.22.0-SNAPSHOT</version>
</dependency>
```

For the normal project build, [the checked-in building guide](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/site/xdoc/building.xml#L46-L59) uses `mvn package`. This is distinct from the artifact-only javac run recorded here. Official background: [Commons Lang](https://commons.apache.org/proper/commons-lang/), [Maven](https://maven.apache.org/), and [Maven lifecycle](https://maven.apache.org/guides/introduction/introduction-to-the-lifecycle.html).

<a id="chapter-2"></a>
# 2. Choose a package by task

Each row points to one package chapter in this single JAR. Start with the task you need; use its API inventory for unfamiliar types. Beginners can start with strings, fractions, and pairs before moving to reflection or concurrency.

| Task | Chapter |
|---|---|
| Normalize input, choose case rules, validate | [Core utilities](#chapter-4) |
| Describe processor architecture | [Processor architecture](#chapter-5) |
| Implement equality, hashing, comparison, rendering | [Object-method builders](#chapter-6) |
| Express value comparison predicates | [Comparable helpers](#chapter-7) |
| Initialize or memoize shared work | [Concurrent controls](#chapter-8) |
| Access an object under locks | [Locking visitors](#chapter-9) |
| Notify an interface's listeners | [Listener dispatch](#chapter-10) |
| Inspect causes and attach context | [Exception handling](#chapter-11) |
| Adapt checked-exception lambdas | [Functional adapters](#chapter-12) |
| Parse numbers and compute fractions | [Numbers and fractions](#chapter-13) |
| Update a local mutable value | [Mutable wrappers](#chapter-14) |
| Inspect generic types or invoke members | [Reflection utilities](#chapter-15) |
| Stream sources and collect results | [Streams and collectors](#chapter-16) |
| Maintain deprecated text operations | [Legacy text](#chapter-17) |
| Maintain deprecated escape pipelines | [Legacy translators](#chapter-18) |
| Format dates and measure elapsed time | [Dates and timing](#chapter-19) |
| Return two or three values | [Pairs and triples](#chapter-20) |
| Use fluent bits and token iteration | [java.util extensions](#chapter-21) |

Static utilities normally transform arguments or return information. Builders, mutable wrappers, listeners, memoizers, and StopWatch hold state. Their threading rules differ. Read the selected overload rather than inferring a global null or mutation policy from the Utils suffix.

Evidence: [src/main/java/org/apache/commons/lang3/package-info.java:L1-160](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/package-info.java.html#L1-L160); [src/main/java/org/apache/commons/lang3/mutable/package-info.java:L1-25](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/mutable/package-info.java#L1-L25).

<a id="chapter-3"></a>
# 3. Navigate source and evidence

<a id="chapter-3-section-1"></a>
## Find implementation boundaries

Main code is under src/main/java; tests, fixtures, and benchmarks are under src/test/java. Test resources contain input data and reflection fixtures. Distribution descriptors live in src/assembly. The site, user/developer guides, Checkstyle resources, release notes, and images are in src/site; src/changes holds change records and a release-note template.

The POM configures build plugins and JVM profiles. PMD, SpotBugs, and import controls are under src/conf. GitHub workflows cover Maven CI, CodeQL, dependency review, and scorecards. The repository also contains ASF metadata, Git attributes/ignore rules, logo assets, LICENSE.txt, and NOTICE.txt. See the complete [repository inventory](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/repository_structure.json) and [pom.xml:L179-324](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/pom.xml.html#L179-L324).

<a id="chapter-3-section-2"></a>
## Follow internal data flow

Calls execute in the caller's JVM. Values enter a utility or instance method, which returns a value or propagates a failure. The following arrows show representative direct imports. They are not a service topology or a strict acyclic layering rule.

```plantuml
@startuml
component "tuple.Pair" as pair
component "builder.CompareToBuilder" as builder
component "stream.Streams" as stream
component "function.Failable" as function
component "concurrent.Memoizer" as memo
component "exception.ExceptionUtils" as exceptions
pair --> builder : comparison
stream --> function : callback adapters
function --> stream : stream adapters
memo --> exceptions : failures
@enduml
```

Evidence: [`Pair`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276); [`Streams`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/stream/Streams.java.html#L77-L854); [`Failable`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/function/Failable.java.html#L73-L692); [`Memoizer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L170). Package diagrams later show all resolved cross-package imports, including dependencies on root-package utilities.

<a id="chapter-3-section-3"></a>
## Understand link provenance

This checkout has no independent upstream Git history. Its enclosing repository is OpenCode_C2D. I did not label that repository's HEAD as an Apache revision. The exact supplied files are archived under local source-snapshot commit `2de9ee419f14136db5dd95153abd39fa55787231`.

Upstream source links use Apache commit `30975d5750c33b38b6bf19d7c2d129360416fff5` only for files whose Git blob identity matches the checkout, allowing line-preserving CRLF normalization. Other files use absolute file URIs into the numbered local snapshot. Artifact links are also absolute file URIs. Thus copying this document between .opencode and .opencode/tmp does not change their base. Local file links require this workspace and may need a viewer that permits file URIs.

Matching records are in [the upstream file map](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/execution_results_iteration_3.json); archival details are in [source provenance](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/source_provenance.json). An upstream commit link for one matching file is not a claim that the entire checkout equals that revision. Official [published Javadoc](https://commons.apache.org/proper/commons-lang/apidocs/) is useful background, not line-coordinate evidence for unmatched source.

<a id="chapter-4"></a>
# 4. Core utilities

<a id="chapter-4-section-1"></a>
## Overview

**Normalize names and reject blanks.** The root package supplies string, array, object, class, enum, validation, serialization, random, system-property, range, conversion, resource-closing, and thread utilities. Static operations are the primary entry points; instance-based case policies, ranges, and joiners are also present. The direct package boundary is `org.apache.commons.lang3`. [src/main/java/org/apache/commons/lang3/package-info.java:L1-160](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/package-info.java.html#L1-L160).

<a id="chapter-4-section-2"></a>
## Architecture

Static helpers cover strings, arrays, enums, classes, validation, serialization, system properties, random values, and resources. Strings selects case-sensitive or case-insensitive behavior with explicit policies. Array helpers include primitive overloads. Ranges, joiners, and character sets are instance APIs; they should not be mistaken for stateless global functions.

```plantuml
@startuml
component "org.apache.commons.lang3" as current
component "Java platform" as jdk
current --> jdk : platform APIs
component "org.apache.commons.lang3.arch" as p0
current --> p0 : imports Processor
component "org.apache.commons.lang3.builder" as p1
current --> p1 : imports AbstractReflection, AbstractSupplier, EqualsBuilder, HashCodeBuilder, ToStringBuilder, ToStringStyle
component "org.apache.commons.lang3.exception" as p2
current --> p2 : imports CloneFailedException, ExceptionUtils, UncheckedException
component "org.apache.commons.lang3.function" as p3
current --> p3 : imports Consumers, Failable, FailableBiConsumer, FailableBooleanSupplier, FailableConsumer, FailableFunction, FailableIntFunction, Predicates, Suppliers, ToBooleanBiFunction
component "org.apache.commons.lang3.math" as p4
current --> p4 : imports NumberUtils
component "org.apache.commons.lang3.mutable" as p5
current --> p5 : imports MutableInt
component "org.apache.commons.lang3.stream" as p6
current --> p6 : imports IntStreams, LangCollectors, Streams
component "org.apache.commons.lang3.text" as p7
current --> p7 : imports StrBuilder
component "org.apache.commons.lang3.text.translate" as p8
current --> p8 : imports AggregateTranslator, CharSequenceTranslator, EntityArrays, JavaUnicodeEscaper, LookupTranslator, NumericEntityEscaper, NumericEntityUnescaper, OctalUnescaper, UnicodeUnescaper, UnicodeUnpairedSurrogateRemover
component "org.apache.commons.lang3.time" as p9
current --> p9 : imports DurationUtils
@enduml
```

<a id="chapter-4-section-3"></a>
## API

Use the type inventory to find a contract page. It includes declared public/protected signatures, parameter and result semantics, errors, and deprecations. Inherited platform methods and anonymous/local implementation methods are not presented as outer-class API.

| Type | Responsibility | Complete contract |
|---|---|---|
| [`AnnotationUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/AnnotationUtils.java.html#L53-L424) | Helper methods for working with Annotation instances. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/AnnotationUtils.md) |
| [`AppendableJoiner`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/AppendableJoiner.java#L84-L313) | Joins an array or Iterable into an existing Appendable like a StringBuilder; with the goal for call sites to avoid creating intermediary Strings. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/AppendableJoiner.md) |
| [`AppendableJoiner.Builder`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/AppendableJoiner.java#L91-L164) | Builds instances of AppendableJoiner. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/AppendableJoiner.md) |
| [`ArchUtils`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/ArchUtils.java#L33-L149) | Provides methods for identifying the architecture of the current JVM based on the "os.arch" system property. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/ArchUtils.md) |
| [`ArrayFill`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/ArrayFill.java#L30-L275) | Fills and returns arrays in the fluent style. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/ArrayFill.md) |
| [`ArraySorter`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/ArraySorter.java#L29-L171) | Sorts and returns arrays in the fluent style. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/ArraySorter.md) |
| [`ArrayUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ArrayUtils.java.html#L61-L9848) | Operations on arrays, primitive arrays (like int[]) and primitive wrapper arrays (like Integer[]). | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/ArrayUtils.md) |
| [`AutoCloseables`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/AutoCloseables.java#L35-L146) | Static operations on AutoCloseable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/AutoCloseables.md) |
| [`BitField`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/BitField.java#L73-L455) | Supports operations on bit-mapped fields. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/BitField.md) |
| [`BooleanUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/BooleanUtils.java.html#L41-L1258) | Operations on boolean primitives and Boolean objects. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/BooleanUtils.md) |
| [`CharEncoding`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/CharEncoding.java#L44-L138) | Character encoding names required of every implementation of the Java platform. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/CharEncoding.md) |
| [`CharSequenceUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/CharSequenceUtils.java.html#L26-L461) | Operations on CharSequence that are null safe. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/CharSequenceUtils.md) |
| [`CharSet`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/CharSet.java.html#L40-L328) | A set of characters. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/CharSet.md) |
| [`CharSetUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/CharSetUtils.java.html#L37-L257) | Operations on CharSet instances. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/CharSetUtils.md) |
| [`CharUtils`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/CharUtils.java#L36-L638) | Operations on char primitives and Character objects. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/CharUtils.md) |
| [`ClassLoaderUtils`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/ClassLoaderUtils.java#L30-L90) | Helps work with ClassLoader. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/ClassLoaderUtils.md) |
| [`ClassPathUtils`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/ClassPathUtils.java#L31-L213) | Operations regarding the classpath. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/ClassPathUtils.md) |
| [`ClassUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ClassUtils.java.html#L52-L1885) | Operates on classes without using reflection. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/ClassUtils.md) |
| [`ClassUtils.Interfaces`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ClassUtils.java.html#L59-L66) | Enumerates inclusivity literals for #hierarchy(Class, Interfaces). | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/ClassUtils.md) |
| [`Conversion`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Conversion.java.html#L62-L1412) | Static methods to convert a type into another, with endianness and bit ordering awareness. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/Conversion.md) |
| [`DoubleRange`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/DoubleRange.java#L29-L112) | Specializes NumberRange for Doubles. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/DoubleRange.md) |
| [`EnumUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/EnumUtils.java.html#L42-L516) | Provides methods for Java enums. #ThreadSafe# | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/EnumUtils.md) |
| [`Functions`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Functions.java.html#L75-L684) | This class provides utility functions, and classes for working with the java.util.function package, or more generally, with Java 8 lambdas. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/Functions.md) |
| [`Functions.FailableBiConsumer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Functions.java.html#L90-L102) | A functional interface like BiConsumer that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/Functions.md) |
| [`Functions.FailableBiFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Functions.java.html#L117-L130) | A functional interface like BiFunction that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/Functions.md) |
| [`Functions.FailableBiPredicate`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Functions.java.html#L144-L157) | A functional interface like BiPredicate that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/Functions.md) |
| [`Functions.FailableCallable`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Functions.java.html#L170-L181) | A functional interface like java.util.concurrent.Callable that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/Functions.md) |
| [`Functions.FailableConsumer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Functions.java.html#L194-L205) | A functional interface like Consumer that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/Functions.md) |
| [`Functions.FailableFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Functions.java.html#L219-L231) | A functional interface like Function that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/Functions.md) |
| [`Functions.FailablePredicate`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Functions.java.html#L244-L256) | A functional interface like Predicate that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/Functions.md) |
| [`Functions.FailableRunnable`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Functions.java.html#L268-L278) | A functional interface like Runnable that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/Functions.md) |
| [`Functions.FailableSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Functions.java.html#L291-L302) | A functional interface like Supplier that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/Functions.md) |
| [`IntegerRange`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/IntegerRange.java#L31-L121) | Specializes NumberRange for Integers. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/IntegerRange.md) |
| [`JavaVersion`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/JavaVersion.java#L27-L438) | Enumerates all known versions of the Java specification. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/JavaVersion.md) |
| [`LocaleUtils`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/LocaleUtils.java#L44-L478) | Operations to assist when working with a Locale. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/LocaleUtils.md) |
| [`LongRange`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/LongRange.java#L31-L122) | Specializes NumberRange for Longs. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/LongRange.md) |
| [`NotImplementedException`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/NotImplementedException.java#L45-L138) | Thrown to indicate that a block of code has not been implemented. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/NotImplementedException.md) |
| [`NumberRange`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/NumberRange.java#L31-L49) | Specializes Range for Numbers. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/NumberRange.md) |
| [`ObjectUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ObjectUtils.java.html#L62-L1348) | Operations on Object. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/ObjectUtils.md) |
| [`ObjectUtils.Null`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ObjectUtils.java.html#L78-L101) | Class used as a null placeholder where null has another meaning. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/ObjectUtils.md) |
| [`RandomStringUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/RandomStringUtils.java.html#L81-L1080) | Generates random Strings. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/RandomStringUtils.md) |
| [`RandomUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/RandomUtils.java.html#L71-L477) | Supplements the standard Random class. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/RandomUtils.md) |
| [`Range`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/Range.java#L41-L675) | An immutable range of objects from a minimum to maximum point inclusive. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/Range.md) |
| [`RegExUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/RegExUtils.java.html#L29-L791) | Helpers to process Strings using regular expressions. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/RegExUtils.md) |
| [`RuntimeEnvironment`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/RuntimeEnvironment.java#L31-L147) | Helps query the runtime environment. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/RuntimeEnvironment.md) |
| [`SerializationException`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/SerializationException.java#L32-L81) | Exception thrown when the Serialization process fails. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/SerializationException.md) |
| [`SerializationUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/SerializationUtils.java.html#L56-L301) | Performs additional functionality for serialization. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/SerializationUtils.md) |
| [`Streams`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Streams.java.html#L71-L576) | Provides utility functions, and classes for working with the java.util.stream package, or more generally, with Java 8 lambdas. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/Streams.md) |
| [`Streams.ArrayCollector`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Streams.java.html#L80-L121) | A Collector type for arrays. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/Streams.md) |
| [`Streams.FailableStream`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Streams.java.html#L130-L461) | A reduced, and simplified version of a Stream with failable method signatures. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/Streams.md) |
| [`StringEscapeUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/StringEscapeUtils.java.html#L46-L877) | Escapes and unescapes Strings for Java, Java Script, HTML and XML. #ThreadSafe# | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/StringEscapeUtils.md) |
| [`Strings`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Strings.java.html#L32-L1478) | String operations where you choose case-sensitive #CS vs. case-insensitive #CI through a singleton instance. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/Strings.md) |
| [`Strings.Builder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Strings.java.html#L37-L86) | Builds Strings instances. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/Strings.md) |
| [`StringUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/StringUtils.java.html#L142-L9467) | Operations on String that are null safe. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/StringUtils.md) |
| [`SystemProperties`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/SystemProperties.java#L35-L4282) | Accesses current System Property names and values. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/SystemProperties.md) |
| [`SystemUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/SystemUtils.java.html#L37-L2504) | Helpers for System. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/SystemUtils.md) |
| [`ThreadUtils`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/ThreadUtils.java#L42-L543) | Helpers for Thread and ThreadGroup. #ThreadSafe# | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/ThreadUtils.md) |
| [`ThreadUtils.NamePredicate`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/ThreadUtils.java#L74-L99) | Used internally, consider private. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/ThreadUtils.md) |
| [`ThreadUtils.ThreadGroupPredicate`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/ThreadUtils.java#L106-L118) | A predicate for selecting thread groups. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/ThreadUtils.md) |
| [`ThreadUtils.ThreadIdPredicate`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/ThreadUtils.java#L125-L147) | A predicate implementation which matches a thread id. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/ThreadUtils.md) |
| [`ThreadUtils.ThreadPredicate`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/ThreadUtils.java#L154-L166) | A predicate for selecting threads. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/ThreadUtils.md) |
| [`Validate`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Validate.java.html#L52-L1346) | This class assists in validating arguments. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/Validate.md) |

Example operations: [`StringUtils#trimToEmpty`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/StringUtils.java.html#L8991-L8993); [`StringUtils#isBlank`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/StringUtils.java.html#L3607-L3615); [`Strings#equals`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Strings.java.html#L32-L1478); [`Validate#notBlank`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Validate.java.html#L52-L1346). Ambiguous overload-family links lead to the declaring type, not a guessed overload.

<a id="chapter-4-section-4"></a>
## Dependencies

Direct cross-package imports:

- `org.apache.commons.lang3.arch`: [`Processor`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253).
- `org.apache.commons.lang3.builder`: [`AbstractReflection`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/AbstractReflection.java.html#L38-L217), [`AbstractSupplier`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/AbstractSupplier.java#L30-L55), [`EqualsBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java.html#L110-L1172), [`HashCodeBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/HashCodeBuilder.java.html#L110-L1012), [`ToStringBuilder`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java#L110-L1180), [`ToStringStyle`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/ToStringStyle.java.html#L75-L2614).
- `org.apache.commons.lang3.exception`: [`CloneFailedException`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/exception/CloneFailedException.java#L25-L56), [`ExceptionUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java.html#L45-L1127), [`UncheckedException`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/exception/UncheckedException.java#L27-L41).
- `org.apache.commons.lang3.function`: [`Consumers`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/Consumers.java#L28-L62), [`Failable`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/function/Failable.java.html#L73-L692), [`FailableBiConsumer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableBiConsumer.java#L31-L74), [`FailableBooleanSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/function/FailableBooleanSupplier.java.html#L28-L38), [`FailableConsumer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableConsumer.java#L35-L92), [`FailableFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L31-L111), [`FailableIntFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableIntFunction.java#L29-L56), [`Predicates`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/Predicates.java#L27-L62), [`Suppliers`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/Suppliers.java#L27-L73), [`ToBooleanBiFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/ToBooleanBiFunction.java#L31-L42).
- `org.apache.commons.lang3.math`: [`NumberUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/math/NumberUtils.java.html#L34-L1700).
- `org.apache.commons.lang3.mutable`: [`MutableInt`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/mutable/MutableInt.java.html#L34-L373).
- `org.apache.commons.lang3.stream`: [`IntStreams`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/stream/IntStreams.java#L29-L72), [`LangCollectors`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L43-L218), [`Streams`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/stream/Streams.java.html#L77-L854).
- `org.apache.commons.lang3.text`: [`StrBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/StrBuilder.java.html#L85-L3086).
- `org.apache.commons.lang3.text.translate`: [`AggregateTranslator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/AggregateTranslator.java.html#L33-L63), [`CharSequenceTranslator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java.html#L38-L149), [`EntityArrays`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/EntityArrays.java.html#L29-L482), [`JavaUnicodeEscaper`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/JavaUnicodeEscaper.java.html#L27-L94), [`LookupTranslator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java.html#L32-L95), [`NumericEntityEscaper`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/NumericEntityEscaper.java.html#L30-L122), [`NumericEntityUnescaper`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/NumericEntityUnescaper.java.html#L37-L162), [`OctalUnescaper`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/OctalUnescaper.java.html#L37-L81), [`UnicodeUnescaper`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/UnicodeUnescaper.java.html#L37-L82), [`UnicodeUnpairedSurrogateRemover`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/UnicodeUnpairedSurrogateRemover.java.html#L29-L49).
- `org.apache.commons.lang3.time`: [`DurationUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/time/DurationUtils.java.html#L41-L301).

Incoming direct imports: `org.apache.commons.lang3.builder`, `org.apache.commons.lang3.compare`, `org.apache.commons.lang3.concurrent`, `org.apache.commons.lang3.event`, `org.apache.commons.lang3.exception`, `org.apache.commons.lang3.math`, `org.apache.commons.lang3.mutable`, `org.apache.commons.lang3.reflect`, `org.apache.commons.lang3.stream`, `org.apache.commons.lang3.text`, `org.apache.commons.lang3.text.translate`, `org.apache.commons.lang3.time`, `org.apache.commons.lang3.util`. This import-only map excludes fully qualified references without imports.

<a id="chapter-4-section-5"></a>
## Setup

Use method-specific null contracts: validation is deliberately stricter than many string helpers. System-property utilities inspect JVM state; random utilities expose different generator choices. Serialization is an object-graph operation, not a persistence service.

<a id="chapter-4-section-6"></a>
## Examples

**Normalize names and reject blanks.** The example also rejects a whitespace-only name. trimToEmpty handles control-character trimming; it is not the same operation as stripping all Unicode whitespace.

[NormalizeInputExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/NormalizeInputExample.java) is the complete executed program:

```java
import org.apache.commons.lang3.StringUtils;
import org.apache.commons.lang3.Strings;
import org.apache.commons.lang3.Validate;

public final class NormalizeInputExample {
    public static void main(String[] args) throws Exception {
        String normalized = StringUtils.trimToEmpty("  Ada  ");
        Validate.notBlank(normalized, "name is required");
        assert "Ada".equals(normalized);
        assert StringUtils.isBlank(null);
        assert Strings.CI.equals("ada", "ADA");
        boolean rejected = false;
        try {
            Validate.notBlank(" ", "name is required");
        } catch (IllegalArgumentException expected) {
            rejected = true;
        }
        assert rejected;
        System.out.println(normalized);
    }
}
```

Run the class after the compilation in chapter 1:

```powershell
java -ea -cp ".opencode/tmp/example_classes_iteration_3;.opencode/tmp/classes_iteration_3" NormalizeInputExample
```

Recorded result: exit `0`, stdout `Ada`. See [the execution log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_NormalizeInputExample_iteration_3.log). Assertions checked the additional cases described above; this is not a benchmark.

<a id="chapter-5"></a>
# 5. Processor architecture

<a id="chapter-5-section-1"></a>
## Overview

**Describe a processor model.** Models processor architecture and type for JVM architecture identification. The core ArchUtils utility consumes this model; this package contains the Processor model and its enums. The direct package boundary is `org.apache.commons.lang3.arch`. [src/main/java/org/apache/commons/lang3/arch/package-info.java:L1-23](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/arch/package-info.java#L1-L23).

<a id="chapter-5-section-2"></a>
## Architecture

Processor stores architecture and processor type, with nested enum choices and predicate methods. ArchUtils in the root package consumes this model to identify the JVM architecture. Constructing a Processor describes a supplied architecture; it does not inspect the operating system by itself.

```plantuml
@startuml
component "org.apache.commons.lang3.arch" as current
component "Java platform" as jdk
current --> jdk : platform APIs
@enduml
```

<a id="chapter-5-section-3"></a>
## API

Use the type inventory to find a contract page. It includes declared public/protected signatures, parameter and result semantics, errors, and deprecations. Inherited platform methods and anonymous/local implementation methods are not presented as outer-class API.

| Type | Responsibility | Complete contract |
|---|---|---|
| [`Processor`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253) | Represents a microprocessor and defines some properties like architecture and type. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/arch-Processor.md) |
| [`Processor.Arch`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/arch/Processor.java#L37-L71) | Enumerates the architecture of a microprocessor. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/arch-Processor.md) |
| [`Processor.Type`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/arch/Processor.java#L87-L142) | Enumerates types of a microprocessor. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/arch-Processor.md) |

Example operations: [`arch.Processor#Processor`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/arch/Processor.java#L154-L157); [`arch.Processor#is64Bit`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/arch/Processor.java#L195-L197); [`arch.Processor#getArch`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/arch/Processor.java#L166-L168); [`arch.Processor#getType`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/arch/Processor.java#L177-L179). Ambiguous overload-family links lead to the declaring type, not a guessed overload.

<a id="chapter-5-section-4"></a>
## Dependencies

No direct cross-package Commons Lang imports occur in these files. The Java platform remains the implementation dependency.

Incoming direct imports: `org.apache.commons.lang3`. This import-only map excludes fully qualified references without imports.

<a id="chapter-5-section-5"></a>
## Setup

Processor takes architecture and type explicitly. The os.arch system property is relevant to architecture lookup in the core package; there is no package-specific environment variable.

<a id="chapter-5-section-6"></a>
## Examples

**Describe a processor model.** The example constructs a supplied model. It does not claim that a 64-bit x86 model was detected on the running host.

[ProcessorExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/ProcessorExample.java) is the complete executed program:

```java
import org.apache.commons.lang3.arch.Processor;

public final class ProcessorExample {
    public static void main(String[] args) throws Exception {
        Processor processor = new Processor(Processor.Arch.BIT_64, Processor.Type.X86);
        assert processor.is64Bit();
        assert processor.getArch() == Processor.Arch.BIT_64;
        assert processor.getType() == Processor.Type.X86;
        System.out.println(processor.is64Bit());
    }
}
```

Run the class after the compilation in chapter 1:

```powershell
java -ea -cp ".opencode/tmp/example_classes_iteration_3;.opencode/tmp/classes_iteration_3" ProcessorExample
```

Recorded result: exit `0`, stdout `true`. See [the execution log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_ProcessorExample_iteration_3.log). Assertions checked the additional cases described above; this is not a benchmark.

<a id="chapter-6"></a>
# 6. Object-method builders

<a id="chapter-6-section-1"></a>
## Overview

**Render a field without reflection.** Provides append-oriented implementations for equality, hashing, comparison, string rendering, and differences. Reflection variants inspect fields, while exclusion annotations and ToStringStyle policies control participation and output. The direct package boundary is `org.apache.commons.lang3.builder`. [src/main/java/org/apache/commons/lang3/builder/package-info.java:L1-35](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/package-info.java#L1-L35).

<a id="chapter-6-section-2"></a>
## Architecture

Append-oriented builders accumulate results for equality, hashing, comparison, string rendering, and differences. Reflection variants inspect fields. Exclusion annotations control field participation, and ToStringStyle changes presentation. The Builder interface in this package is distinct from nested Builder classes in individual APIs.

```plantuml
@startuml
component "org.apache.commons.lang3.builder" as current
component "Java platform" as jdk
current --> jdk : platform APIs
component "org.apache.commons.lang3" as p0
current --> p0 : imports ArraySorter, ArrayUtils, ClassUtils, ObjectUtils, StringEscapeUtils, StringUtils, Strings, SystemProperties, Validate
component "org.apache.commons.lang3.function" as p1
current --> p1 : imports FailableSupplier
component "org.apache.commons.lang3.mutable" as p2
current --> p2 : imports MutableBoolean
component "org.apache.commons.lang3.reflect" as p3
current --> p3 : imports FieldUtils, TypeUtils
component "org.apache.commons.lang3.stream" as p4
current --> p4 : imports Streams
component "org.apache.commons.lang3.tuple" as p5
current --> p5 : imports Pair
@enduml
```

<a id="chapter-6-section-3"></a>
## API

Use the type inventory to find a contract page. It includes declared public/protected signatures, parameter and result semantics, errors, and deprecations. Inherited platform methods and anonymous/local implementation methods are not presented as outer-class API.

| Type | Responsibility | Complete contract |
|---|---|---|
| [`AbstractReflection`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/AbstractReflection.java.html#L38-L217) | Abstracts reflection access for reflection-based classes in this package. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-AbstractReflection.md) |
| [`AbstractReflection.AbstractBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/AbstractReflection.java.html#L45-L97) | Builds an instance of a subclass of AbstractReflection. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-AbstractReflection.md) |
| [`AbstractSupplier`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/AbstractSupplier.java#L30-L55) | Abstracts supplying an instance of T. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-AbstractSupplier.md) |
| [`Builder`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/Builder.java#L75-L85) | The Builder interface is designed to designate a class as a builder object in the Builder design pattern. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-Builder.md) |
| [`CompareToBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java.html#L118-L1030) | Assists in implementing Comparable#compareTo(Object) methods. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-CompareToBuilder.md) |
| [`CompareToBuilder.Builder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java.html#L123-L137) | Builds instances of CompareToBuilder. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-CompareToBuilder.md) |
| [`Diff`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/Diff.java#L36-L108) | A Diff contains the differences between two Diffable class fields. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-Diff.md) |
| [`Diffable`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/Diffable.java#L44-L56) | Diffable classes can be compared with other objects for differences. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-Diffable.md) |
| [`DiffBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/DiffBuilder.java.html#L75-L630) | Assists in implementing Diffable#diff(Object) methods. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-DiffBuilder.md) |
| [`DiffBuilder.Builder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/DiffBuilder.java.html#L83-L165) | Constructs a new instance. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-DiffBuilder.md) |
| [`DiffExclude`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/DiffExclude.java#L30-L34) | Excludes a field from being used by the ReflectionDiffBuilder. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-DiffExclude.md) |
| [`DiffResult`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/DiffResult.java#L39-L195) | A DiffResult contains a collection of the differences between two Diffable objects. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-DiffResult.md) |
| [`EqualsBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java.html#L110-L1172) | Assists in implementing Object#equals(Object) methods. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-EqualsBuilder.md) |
| [`EqualsBuilder.Builder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java.html#L115-L129) | Builds instances of EqualsBuilder; get() returns new EqualsBuilder(this). | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-EqualsBuilder.md) |
| [`EqualsExclude`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/EqualsExclude.java#L30-L34) | Excludes a field from being used by the various reflectionEquals methods defined on EqualsBuilder. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-EqualsExclude.md) |
| [`HashCodeBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/HashCodeBuilder.java.html#L110-L1012) | Assists in implementing Object#hashCode() methods. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-HashCodeBuilder.md) |
| [`HashCodeBuilder.Builder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/HashCodeBuilder.java.html#L115-L156) | Builds instances of HashCodeBuilder; get() returns new HashCodeBuilder(this). | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-HashCodeBuilder.md) |
| [`HashCodeExclude`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/HashCodeExclude.java#L30-L34) | Exclude a field from being used by the various reflectionHashcode methods defined on HashCodeBuilder. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-HashCodeExclude.md) |
| [`MultilineRecursiveToStringStyle`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/MultilineRecursiveToStringStyle.java.html#L67-L217) | Works with ToStringBuilder to create a "deep" toString. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-MultilineRecursiveToStringStyle.md) |
| [`RecursiveToStringStyle`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/RecursiveToStringStyle.java.html#L64-L230) | Works with ToStringBuilder to create a "deep" toString. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-RecursiveToStringStyle.md) |
| [`RecursiveToStringStyle.Builder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/RecursiveToStringStyle.java.html#L69-L94) | Builder for RecursiveToStringStyle instances. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-RecursiveToStringStyle.md) |
| [`ReflectionDiffBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/ReflectionDiffBuilder.java.html#L82-L345) | Assists in implementing Diffable#diff(Object) methods. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-ReflectionDiffBuilder.md) |
| [`ReflectionDiffBuilder.Builder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/ReflectionDiffBuilder.java.html#L90-L138) | Constructs a new instance. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-ReflectionDiffBuilder.md) |
| [`ReflectionToStringBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/ReflectionToStringBuilder.java.html#L100-L853) | Assists in implementing Object#toString() methods using reflection. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-ReflectionToStringBuilder.md) |
| [`StandardToStringStyle`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/StandardToStringStyle.java#L36-L560) | Works with ToStringBuilder to create a toString. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-StandardToStringStyle.md) |
| [`ToStringBuilder`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java#L110-L1180) | Assists in implementing Object#toString() methods. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-ToStringBuilder.md) |
| [`ToStringBuilder.Builder`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java#L117-L167) | Builds instances of ToStringBuilder; get() returns new ToStringBuilder(this). | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-ToStringBuilder.md) |
| [`ToStringExclude`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/ToStringExclude.java#L30-L34) | Excludes a field from being used by the ReflectionToStringBuilder. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-ToStringExclude.md) |
| [`ToStringStyle`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/ToStringStyle.java.html#L75-L2614) | Controls String formatting for ToStringBuilder. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-ToStringStyle.md) |
| [`ToStringSummary`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/ToStringSummary.java#L36-L40) | Use this annotation on the fields to get the summary instead of the detailed information when using ReflectionToStringBuilder. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/builder-ToStringSummary.md) |

Example operations: [`builder.ToStringBuilder#ToStringBuilder`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java#L110-L1180); [`builder.ToStringBuilder#append`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java#L110-L1180); [`builder.ToStringBuilder#toString`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java#L1166-L1179). Ambiguous overload-family links lead to the declaring type, not a guessed overload.

<a id="chapter-6-section-4"></a>
## Dependencies

Direct cross-package imports:

- `org.apache.commons.lang3`: [`ArraySorter`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/ArraySorter.java#L29-L171), [`ArrayUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ArrayUtils.java.html#L61-L9848), [`ClassUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ClassUtils.java.html#L52-L1885), [`ObjectUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ObjectUtils.java.html#L62-L1348), [`StringEscapeUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/StringEscapeUtils.java.html#L46-L877), [`StringUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/StringUtils.java.html#L142-L9467), [`Strings`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Strings.java.html#L32-L1478), [`SystemProperties`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/SystemProperties.java#L35-L4282), [`Validate`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Validate.java.html#L52-L1346).
- `org.apache.commons.lang3.function`: [`FailableSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/function/FailableSupplier.java.html#L29-L66).
- `org.apache.commons.lang3.mutable`: [`MutableBoolean`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/mutable/MutableBoolean.java#L38-L212).
- `org.apache.commons.lang3.reflect`: [`FieldUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/reflect/FieldUtils.java.html#L46-L929), [`TypeUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/reflect/TypeUtils.java.html#L51-L2024).
- `org.apache.commons.lang3.stream`: [`Streams`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/stream/Streams.java.html#L77-L854).
- `org.apache.commons.lang3.tuple`: [`Pair`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276).

Incoming direct imports: `org.apache.commons.lang3`, `org.apache.commons.lang3.concurrent`, `org.apache.commons.lang3.concurrent.locks`, `org.apache.commons.lang3.reflect`, `org.apache.commons.lang3.text`, `org.apache.commons.lang3.tuple`. This import-only map excludes fully qualified references without imports.

<a id="chapter-6-section-5"></a>
## Setup

Builders hold mutable per-operation state and are not thread-safe. Configure style and field selection through constructors, fluent methods, and annotations, rather than a global application configuration file.

<a id="chapter-6-section-6"></a>
## Examples

**Render a field without reflection.** The three nested builders construct their own corresponding types: EqualsBuilder.Builder returns EqualsBuilder, HashCodeBuilder.Builder returns HashCodeBuilder, and ToStringBuilder.Builder returns ToStringBuilder. Their opening source comments incorrectly name CompareToBuilder; get() bodies are authoritative.

Implementation evidence: [src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java:L110-129](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java.html#L110-L129); [src/main/java/org/apache/commons/lang3/builder/HashCodeBuilder.java:L110-131](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/HashCodeBuilder.java.html#L110-L131); [src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java:L110-133](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java#L110-L133).

[RenderObjectExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/RenderObjectExample.java) is the complete executed program:

```java
import org.apache.commons.lang3.builder.ToStringBuilder;
import org.apache.commons.lang3.builder.ToStringStyle;

public final class RenderObjectExample {
    public static void main(String[] args) throws Exception {
        Object record = new Object();
        String description = new ToStringBuilder(record, ToStringStyle.SHORT_PREFIX_STYLE)
            .append("count", 3)
            .toString();
        assert description.contains("count=3");
        System.out.println(description.contains("count=3"));
    }
}
```

Run the class after the compilation in chapter 1:

```powershell
java -ea -cp ".opencode/tmp/example_classes_iteration_3;.opencode/tmp/classes_iteration_3" RenderObjectExample
```

Recorded result: exit `0`, stdout `true`. See [the execution log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_RenderObjectExample_iteration_3.log). Assertions checked the additional cases described above; this is not a benchmark.

<a id="chapter-7"></a>
# 7. Comparable helpers

<a id="chapter-7-section-1"></a>
## Overview

**Check inclusive and exclusive bounds.** Provides fluent comparison predicates through ComparableUtils and object-to-string ordering through ObjectToStringComparator. This is separate from builder-based implementation of an object's compareTo method. The direct package boundary is `org.apache.commons.lang3.compare`. [src/main/java/org/apache/commons/lang3/compare/package-info.java:L1-23](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/compare/package-info.java#L1-L23).

<a id="chapter-7-section-2"></a>
## Architecture

ComparableUtils produces a typed comparison builder from a base value. Its predicates use compareTo rather than Object.equals. ObjectToStringComparator orders objects by their string representations. Root ObjectUtils is a real imported dependency and is included in the diagram.

```plantuml
@startuml
component "org.apache.commons.lang3.compare" as current
component "Java platform" as jdk
current --> jdk : platform APIs
component "org.apache.commons.lang3" as p0
current --> p0 : imports ObjectUtils
@enduml
```

<a id="chapter-7-section-3"></a>
## API

Use the type inventory to find a contract page. It includes declared public/protected signatures, parameter and result semantics, errors, and deprecations. Inherited platform methods and anonymous/local implementation methods are not presented as outer-class API.

| Type | Responsibility | Complete contract |
|---|---|---|
| [`ComparableUtils`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L36-L250) | Helper translating Comparable#compareTo results to booleans. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/compare-ComparableUtils.md) |
| [`ComparableUtils.ComparableCheckBuilder`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L43-L130) | Compares objects of a given generic type A. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/compare-ComparableUtils.md) |
| [`ObjectToStringComparator`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/compare/ObjectToStringComparator.java#L30-L79) | Compares Object's Object#toString() values. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/compare-ObjectToStringComparator.md) |

Example operations: [`compare.ComparableUtils#is`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L186-L188); [`compare.ComparableUtils.ComparableCheckBuilder#greaterThan`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L97-L99); [`compare.ComparableUtils.ComparableCheckBuilder#between`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L58-L60); [`compare.ComparableUtils.ComparableCheckBuilder#betweenExclusive`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L69-L71). Ambiguous overload-family links lead to the declaring type, not a guessed overload.

<a id="chapter-7-section-4"></a>
## Dependencies

Direct cross-package imports:

- `org.apache.commons.lang3`: [`ObjectUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ObjectUtils.java.html#L62-L1348).

<a id="chapter-7-section-5"></a>
## Setup

Supply Comparable values or a comparator as required by the selected API. Null behavior is specified per operation; no environment configuration is required.

<a id="chapter-7-section-6"></a>
## Examples

**Check inclusive and exclusive bounds.** The example distinguishes inclusive between from betweenExclusive at a boundary. The predicates compare values with compareTo, not Object.equals.

[CompareValuesExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/CompareValuesExample.java) is the complete executed program:

```java
import org.apache.commons.lang3.compare.ComparableUtils;

public final class CompareValuesExample {
    public static void main(String[] args) throws Exception {
        boolean above = ComparableUtils.is(5).greaterThan(3);
        boolean inside = ComparableUtils.is(5).between(3, 7);
        boolean outside = ComparableUtils.is(5).betweenExclusive(5, 7);
        assert above;
        assert inside;
        assert !outside;
        System.out.println(above && inside && !outside);
    }
}
```

Run the class after the compilation in chapter 1:

```powershell
java -ea -cp ".opencode/tmp/example_classes_iteration_3;.opencode/tmp/classes_iteration_3" CompareValuesExample
```

Recorded result: exit `0`, stdout `true`. See [the execution log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_CompareValuesExample_iteration_3.log). Assertions checked the additional cases described above; this is not a benchmark.

<a id="chapter-8"></a>
# 8. Concurrent controls

<a id="chapter-8-section-1"></a>
## Overview

**Reuse one computed result.** Extends java.util.concurrent with initializer strategies, background initialization, memoization, thread factories, circuit breakers, time-bounded permit control, and unchecked future adapters. The direct package boundary is `org.apache.commons.lang3.concurrent`. [src/main/java/org/apache/commons/lang3/concurrent/package-info.java:L1-526](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/package-info.java.html#L1-L526).

<a id="chapter-8-section-2"></a>
## Architecture

ConcurrentInitializer exposes thread-safe access through get. Constant, lazy, atomic, and background initializers implement different strategies. BasicThreadFactory configures thread creation. Circuit breakers and TimedSemaphore apply control policies. Memoizer stores one Future per argument and is separate from those initialization and rate-control facilities.

```plantuml
@startuml
component "org.apache.commons.lang3.concurrent" as current
component "Java platform" as jdk
current --> jdk : platform APIs
component "org.apache.commons.lang3" as p0
current --> p0 : imports Validate
component "org.apache.commons.lang3.builder" as p1
current --> p1 : imports AbstractSupplier
component "org.apache.commons.lang3.exception" as p2
current --> p2 : imports ExceptionUtils, UncheckedException, UncheckedInterruptedException
component "org.apache.commons.lang3.function" as p3
current --> p3 : imports FailableConsumer, FailableFunction, FailableSupplier
@enduml
```

```plantuml
@startuml
actor Caller
participant Memoizer
participant ConcurrentMap as Cache
participant FutureTask
Caller -> Memoizer : compute(arg)
Memoizer -> Cache : get / putIfAbsent
alt this caller installed the task
  Memoizer -> FutureTask : run outside map locks
end
Memoizer -> FutureTask : get
FutureTask --> Memoizer : result or failure
Memoizer --> Caller : return or propagate
@enduml
```

<a id="chapter-8-section-3"></a>
## API

Use the type inventory to find a contract page. It includes declared public/protected signatures, parameter and result semantics, errors, and deprecations. Inherited platform methods and anonymous/local implementation methods are not presented as outer-class API.

| Type | Responsibility | Complete contract |
|---|---|---|
| [`AbstractCircuitBreaker`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/AbstractCircuitBreaker.java#L29-L175) | Base class for circuit breakers. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-AbstractCircuitBreaker.md) |
| [`AbstractCircuitBreaker.State`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/AbstractCircuitBreaker.java#L35-L68) | Enumerates the different states of a circuit breaker. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-AbstractCircuitBreaker.md) |
| [`AbstractConcurrentInitializer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/AbstractConcurrentInitializer.java#L34-L204) | Abstracts and defines operations for ConcurrentInitializer implementations. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-AbstractConcurrentInitializer.md) |
| [`AbstractConcurrentInitializer.AbstractBuilder`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/AbstractConcurrentInitializer.java#L44-L104) | Builds a new instance for subclasses. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-AbstractConcurrentInitializer.md) |
| [`AbstractFutureProxy`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/AbstractFutureProxy.java#L31-L78) | Proxies to a Future for subclassing. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-AbstractFutureProxy.md) |
| [`AtomicInitializer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/AtomicInitializer.java#L68-L171) | A specialized implementation of the ConcurrentInitializer interface based on an AtomicReference variable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-AtomicInitializer.md) |
| [`AtomicInitializer.Builder`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/AtomicInitializer.java#L77-L92) | Builds a new instance. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-AtomicInitializer.md) |
| [`AtomicSafeInitializer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/AtomicSafeInitializer.java#L59-L173) | A specialized ConcurrentInitializer implementation which is similar to AtomicInitializer, but ensures that the #initialize() method is called only once. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-AtomicSafeInitializer.md) |
| [`AtomicSafeInitializer.Builder`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/AtomicSafeInitializer.java#L68-L83) | Builds a new instance. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-AtomicSafeInitializer.md) |
| [`BackgroundInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/BackgroundInitializer.java.html#L88-L411) | A class that allows complex initialization operations in a background task. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-BackgroundInitializer.md) |
| [`BackgroundInitializer.Builder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/BackgroundInitializer.java.html#L97-L129) | Builds a new instance. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-BackgroundInitializer.md) |
| [`BasicThreadFactory`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/BasicThreadFactory.java#L90-L402) | An implementation of the ThreadFactory interface that provides some configuration options for the threads it creates. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-BasicThreadFactory.md) |
| [`BasicThreadFactory.Builder`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/BasicThreadFactory.java#L103-L243) | A builder class for creating instances of BasicThreadFactory. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-BasicThreadFactory.md) |
| [`CallableBackgroundInitializer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/CallableBackgroundInitializer.java#L67-L127) | A specialized BackgroundInitializer implementation that wraps a Callable object. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-CallableBackgroundInitializer.md) |
| [`CircuitBreaker`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/CircuitBreaker.java#L41-L94) | An interface describing a Circuit Breaker component. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-CircuitBreaker.md) |
| [`CircuitBreakingException`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/CircuitBreakingException.java#L25-L66) | An exception class used for reporting runtime error conditions related to circuit breakers. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-CircuitBreakingException.md) |
| [`Computable`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/Computable.java#L37-L49) | Definition of an interface for a wrapper around a calculation that takes a single parameter and returns a result. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-Computable.md) |
| [`ConcurrentException`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/ConcurrentException.java.html#L32-L78) | An exception class used for reporting error conditions related to accessing data of background tasks. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-ConcurrentException.md) |
| [`ConcurrentInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/ConcurrentInitializer.java.html#L43-L45) | Defines the thread-safe initialization of objects. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-ConcurrentInitializer.md) |
| [`ConcurrentRuntimeException`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/ConcurrentRuntimeException.java#L34-L70) | An exception class used for reporting runtime error conditions related to accessing data of background tasks. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-ConcurrentRuntimeException.md) |
| [`ConcurrentUtils`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/ConcurrentUtils.java#L33-L358) | A utility class providing functionality related to the java.util.concurrent package. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-ConcurrentUtils.md) |
| [`ConstantInitializer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/ConstantInitializer.java#L39-L135) | A very simple implementation of the ConcurrentInitializer interface which always returns the same object. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-ConstantInitializer.md) |
| [`EventCountCircuitBreaker`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/EventCountCircuitBreaker.java.html#L139-L596) | A simple implementation of the Circuit Breaker pattern that counts specific events. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-EventCountCircuitBreaker.md) |
| [`FutureTasks`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/FutureTasks.java#L27-L45) | Consists of utility methods that work with FutureTask. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-FutureTasks.md) |
| [`LazyInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java.html#L72-L176) | This class provides a generic implementation of the lazy initialization pattern. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-LazyInitializer.md) |
| [`LazyInitializer.Builder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java.html#L81-L96) | Builds a new instance. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-LazyInitializer.md) |
| [`Memoizer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L170) | A memoization class implementing Computable that wraps a single-argument calculation and caches its future result. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-Memoizer.md) |
| [`MultiBackgroundInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/MultiBackgroundInitializer.java.html#L96-L362) | A specialized BackgroundInitializer implementation that can deal with multiple background initialization tasks. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-MultiBackgroundInitializer.md) |
| [`MultiBackgroundInitializer.MultiBackgroundInitializerResults`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/MultiBackgroundInitializer.java.html#L108-L223) | A data class for storing the results of the background initialization performed by MultiBackgroundInitializer. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-MultiBackgroundInitializer.md) |
| [`ThresholdCircuitBreaker`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/ThresholdCircuitBreaker.java.html#L55-L147) | A simple implementation of the Circuit Breaker pattern that opens if the requested increment amount is greater than a given threshold. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-ThresholdCircuitBreaker.md) |
| [`TimedSemaphore`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/TimedSemaphore.java.html#L115-L543) | A specialized semaphore implementation that provides a number of permits in a given time frame. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-TimedSemaphore.md) |
| [`TimedSemaphore.Builder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/TimedSemaphore.java.html#L122-L203) | Builds new TimedSemaphore. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-TimedSemaphore.md) |
| [`UncheckedExecutionException`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/UncheckedExecutionException.java#L28-L42) | Unchecked ExecutionException. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-UncheckedExecutionException.md) |
| [`UncheckedFuture`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/UncheckedFuture.java#L38-L100) | An Future that throws unchecked instead checked exceptions. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-UncheckedFuture.md) |
| [`UncheckedTimeoutException`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/UncheckedTimeoutException.java#L28-L42) | Unchecked TimeoutException. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-UncheckedTimeoutException.md) |

Example operations: [`concurrent.Memoizer#Memoizer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L170); [`concurrent.Memoizer#compute`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L132-L158). Ambiguous overload-family links lead to the declaring type, not a guessed overload.

<a id="chapter-8-section-4"></a>
## Dependencies

Direct cross-package imports:

- `org.apache.commons.lang3`: [`Validate`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Validate.java.html#L52-L1346).
- `org.apache.commons.lang3.builder`: [`AbstractSupplier`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/AbstractSupplier.java#L30-L55).
- `org.apache.commons.lang3.exception`: [`ExceptionUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java.html#L45-L1127), [`UncheckedException`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/exception/UncheckedException.java#L27-L41), [`UncheckedInterruptedException`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/exception/UncheckedInterruptedException.java#L24-L38).
- `org.apache.commons.lang3.function`: [`FailableConsumer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableConsumer.java#L35-L92), [`FailableFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L31-L111), [`FailableSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/function/FailableSupplier.java.html#L29-L66).

<a id="chapter-8-section-5"></a>
## Setup

Configure executors, thresholds, time units, suppliers, and thread-factory policies through the relevant constructors/builders. Memoizer is unbounded; recalculate defaults to false and retains failed computations. It is not an eviction cache.

<a id="chapter-8-section-6"></a>
## Examples

**Reuse one computed result.** The example tests cached reuse, a failed calculation followed by retry, and two executor callers for one shared key. It shuts the executor down. It does not expose a public cancellation API on Memoizer or prove a scheduling/performance guarantee.

Implementation evidence: [src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java:L29-55](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L29-L55); [src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java:L132-169](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L132-L169).

[MemoizeResultExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/MemoizeResultExample.java) is the complete executed program:

```java
import org.apache.commons.lang3.concurrent.Memoizer;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.function.Function;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;

public final class MemoizeResultExample {
    public static void main(String[] args) throws Exception {
        AtomicInteger calls = new AtomicInteger();
        Function<String, Integer> length = text -> {
            calls.incrementAndGet();
            return text.length();
        };
        Memoizer<String, Integer> memoizer = new Memoizer<>(length, true);
        assert memoizer.compute("value") == 5;
        assert memoizer.compute("value") == 5;
        assert calls.get() == 1;
        System.out.println(calls.get());

        AtomicInteger attempts = new AtomicInteger();
        Function<String, Integer> transientWork = value -> {
            if (attempts.incrementAndGet() == 1) {
                throw new IllegalArgumentException("transient");
            }
            return value.length();
        };
        Memoizer<String, Integer> retrying = new Memoizer<>(transientWork, true);
        boolean failed = false;
        try {
            retrying.compute("retry");
        } catch (IllegalArgumentException expected) {
            failed = true;
        }
        assert failed;
        assert retrying.compute("retry") == 5;
        assert attempts.get() == 2;
        ExecutorService executor = Executors.newFixedThreadPool(2);
        try {
            Future<Integer> first = executor.submit(() -> memoizer.compute("shared"));
            Future<Integer> second = executor.submit(() -> memoizer.compute("shared"));
            assert first.get() == 6;
            assert second.get() == 6;
            assert calls.get() == 2; // one calculation for each distinct key
        } finally {
            executor.shutdownNow();
        }
    }
}
```

Run the class after the compilation in chapter 1:

```powershell
java -ea -cp ".opencode/tmp/example_classes_iteration_3;.opencode/tmp/classes_iteration_3" MemoizeResultExample
```

Recorded result: exit `0`, stdout `1`. See [the execution log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_MemoizeResultExample_iteration_3.log). Assertions checked the additional cases described above; this is not a benchmark.

<a id="chapter-9"></a>
# 9. Locking visitors

<a id="chapter-9-section-1"></a>
## Overview

**Read and update a protected object.** Combines lock-based access and visitor callbacks around a managed object. The nested visitor types provide lock-specific factories and callback operations, with failable-function integration. The direct package boundary is `org.apache.commons.lang3.concurrent.locks`. [src/main/java/org/apache/commons/lang3/concurrent/locks/package-info.java:L1-24](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/locks/package-info.java#L1-L24).

<a id="chapter-9-section-2"></a>
## Architecture

A LockVisitor holds an object and lock accessors. accept methods run consumers under a lock; apply methods also return a result. A ReentrantLockVisitor uses an exclusive lock for both read and write calls. ReadWriteLockVisitor can allow shared reads; shared-read behavior must not be generalized to every visitor.

```plantuml
@startuml
component "org.apache.commons.lang3.concurrent.locks" as current
component "Java platform" as jdk
current --> jdk : platform APIs
component "org.apache.commons.lang3.builder" as p0
current --> p0 : imports AbstractSupplier
component "org.apache.commons.lang3.function" as p1
current --> p1 : imports Failable, FailableConsumer, FailableFunction, Suppliers
@enduml
```

<a id="chapter-9-section-3"></a>
## API

Use the type inventory to find a contract page. It includes declared public/protected signatures, parameter and result semantics, errors, and deprecations. Inherited platform methods and anonymous/local implementation methods are not presented as outer-class API.

| Type | Responsibility | Complete contract |
|---|---|---|
| [`LockingVisitors`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java.html#L137-L706) | Combines the monitor and visitor pattern to work with Locks as an alternative to synchronization. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-locks-LockingVisitors.md) |
| [`LockingVisitors.LockVisitor`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java.html#L146-L408) | Wraps a domain object and a lock for access by lambdas. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-locks-LockingVisitors.md) |
| [`LockingVisitors.LockVisitor.LVBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java.html#L156-L243) | Builds LockVisitor instances. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-locks-LockingVisitors.md) |
| [`LockingVisitors.ReadWriteLockVisitor`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java.html#L419-L480) | Wraps a ReadWriteLock and object to protect. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-locks-LockingVisitors.md) |
| [`LockingVisitors.ReadWriteLockVisitor.Builder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java.html#L427-L447) | Builds LockVisitor instances. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-locks-LockingVisitors.md) |
| [`LockingVisitors.ReentrantLockVisitor`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java.html#L492-L557) | Wraps a ReentrantLock and object to protect. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-locks-LockingVisitors.md) |
| [`LockingVisitors.ReentrantLockVisitor.Builder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java.html#L500-L521) | Builds LockVisitor instances. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-locks-LockingVisitors.md) |
| [`LockingVisitors.StampedLockVisitor`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java.html#L568-L629) | Wraps a StampedLock and object to protect. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-locks-LockingVisitors.md) |
| [`LockingVisitors.StampedLockVisitor.Builder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java.html#L576-L597) | Builds LockVisitor instances. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/concurrent-locks-LockingVisitors.md) |

Example operations: [`concurrent.locks.LockingVisitors#reentrantLockVisitor`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java.html#L668-L670); [`concurrent.locks.LockingVisitors.LockVisitor#acceptWriteLocked`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java.html#L314-L316); [`concurrent.locks.LockingVisitors.LockVisitor#applyReadLocked`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java.html#L330-L332). Ambiguous overload-family links lead to the declaring type, not a guessed overload.

<a id="chapter-9-section-4"></a>
## Dependencies

Direct cross-package imports:

- `org.apache.commons.lang3.builder`: [`AbstractSupplier`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/AbstractSupplier.java#L30-L55).
- `org.apache.commons.lang3.function`: [`Failable`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/function/Failable.java.html#L73-L692), [`FailableConsumer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableConsumer.java#L35-L92), [`FailableFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L31-L111), [`Suppliers`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/Suppliers.java#L27-L73).

<a id="chapter-9-section-5"></a>
## Setup

Choose the appropriate lock and visitor factory from the API below. Callback execution is protected by the visitor's lock; exposing and accessing the underlying object separately bypasses that discipline.

<a id="chapter-9-section-6"></a>
## Examples

**Read and update a protected object.** A ReentrantLockVisitor uses an exclusive lock for both read and write operations. Shared-read behavior belongs to lock implementations that support it, not to every visitor.

[LockObjectExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/LockObjectExample.java) is the complete executed program:

```java
import org.apache.commons.lang3.concurrent.locks.LockingVisitors;

public final class LockObjectExample {
    public static void main(String[] args) throws Exception {
        LockingVisitors.ReentrantLockVisitor<StringBuilder> visitor =
            LockingVisitors.reentrantLockVisitor(new StringBuilder());
        visitor.acceptWriteLocked(value -> value.append("entry"));
        String result = visitor.applyReadLocked(StringBuilder::toString);
        assert "entry".equals(result);
        System.out.println(result);
    }
}
```

Run the class after the compilation in chapter 1:

```powershell
java -ea -cp ".opencode/tmp/example_classes_iteration_3;.opencode/tmp/classes_iteration_3" LockObjectExample
```

Recorded result: exit `0`, stdout `entry`. See [the execution log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_LockObjectExample_iteration_3.log). Assertions checked the additional cases described above; this is not a benchmark.

<a id="chapter-10"></a>
# 10. Listener dispatch

<a id="chapter-10-section-1"></a>
## Overview

**Notify registered listeners.** Manages interface-based event listeners and binds listener methods to target methods. EventListenerSupport uses a JDK dynamic proxy and a copy-on-write listener list; it is not an asynchronous message broker. The direct package boundary is `org.apache.commons.lang3.event`. [src/main/java/org/apache/commons/lang3/event/package-info.java:L1-23](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/event/package-info.java#L1-L23).

<a id="chapter-10-section-2"></a>
## Architecture

EventListenerSupport creates a JDK dynamic proxy for a listener interface. A copy-on-write list stores listeners. Calling a method on fire's proxy walks the listeners in registration order. EventUtils offers method-binding helpers. Handler creation is a protected customization hook, not a remote event bus.

```plantuml
@startuml
component "org.apache.commons.lang3.event" as current
component "Java platform" as jdk
current --> jdk : platform APIs
component "org.apache.commons.lang3" as p0
current --> p0 : imports ArrayUtils, ObjectUtils, SerializationUtils, Validate
component "org.apache.commons.lang3.exception" as p1
current --> p1 : imports ExceptionUtils
component "org.apache.commons.lang3.function" as p2
current --> p2 : imports FailableConsumer
component "org.apache.commons.lang3.reflect" as p3
current --> p3 : imports MethodUtils
@enduml
```

<a id="chapter-10-section-3"></a>
## API

Use the type inventory to find a contract page. It includes declared public/protected signatures, parameter and result semantics, errors, and deprecations. Inherited platform methods and anonymous/local implementation methods are not presented as outer-class API.

| Type | Responsibility | Complete contract |
|---|---|---|
| [`EventListenerSupport`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java.html#L68-L364) | Manages a list of event listeners of a given generic type. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/event-EventListenerSupport.md) |
| [`EventListenerSupport.ProxyInvocationHandler`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java.html#L73-L133) | Invokes listeners through #invoke(Object, Method, Object[]) in the order added to the underlying List. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/event-EventListenerSupport.md) |
| [`EventUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/event/EventUtils.java.html#L35-L149) | Provides some useful event-based utility methods. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/event-EventUtils.md) |

Example operations: [`event.EventListenerSupport#create`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java.html#L154-L156); [`event.EventListenerSupport#addListener`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java.html#L68-L364); [`event.EventListenerSupport#fire`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java.html#L278-L280). Ambiguous overload-family links lead to the declaring type, not a guessed overload.

<a id="chapter-10-section-4"></a>
## Dependencies

Direct cross-package imports:

- `org.apache.commons.lang3`: [`ArrayUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ArrayUtils.java.html#L61-L9848), [`ObjectUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ObjectUtils.java.html#L62-L1348), [`SerializationUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/SerializationUtils.java.html#L56-L301), [`Validate`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Validate.java.html#L52-L1346).
- `org.apache.commons.lang3.exception`: [`ExceptionUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java.html#L45-L1127).
- `org.apache.commons.lang3.function`: [`FailableConsumer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableConsumer.java#L35-L92).
- `org.apache.commons.lang3.reflect`: [`MethodUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java.html#L70-L1148).

<a id="chapter-10-section-5"></a>
## Setup

Supply an actual listener interface and a suitable class loader. Listeners execute synchronously in registration order. The default invocation handler rethrows listener failures; subclasses can customize handler creation.

<a id="chapter-10-section-6"></a>
## Examples

**Notify registered listeners.** The example also registers a failing listener. The default reflection/proxy path exposes an UndeclaredThrowableException for that Runnable interface. It does not silently swallow the listener failure or queue an asynchronous task.

[DispatchEventExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/DispatchEventExample.java) is the complete executed program:

```java
import org.apache.commons.lang3.event.EventListenerSupport;
import java.util.concurrent.atomic.AtomicInteger;
import java.lang.reflect.UndeclaredThrowableException;

public final class DispatchEventExample {
    public static void main(String[] args) throws Exception {
        AtomicInteger received = new AtomicInteger();
        EventListenerSupport<Runnable> events = EventListenerSupport.create(Runnable.class);
        events.addListener(() -> received.incrementAndGet());
        events.addListener(() -> received.incrementAndGet());
        events.fire().run();
        assert received.get() == 2;
        System.out.println(received.get());

        EventListenerSupport<Runnable> failingEvents = EventListenerSupport.create(Runnable.class);
        failingEvents.addListener(() -> { throw new IllegalStateException("listener failed"); });
        boolean failed = false;
        try {
            failingEvents.fire().run();
        } catch (UndeclaredThrowableException expected) {
            failed = true; // reflection wraps a listener's failure in InvocationTargetException
        }
        assert failed;
    }
}
```

Run the class after the compilation in chapter 1:

```powershell
java -ea -cp ".opencode/tmp/example_classes_iteration_3;.opencode/tmp/classes_iteration_3" DispatchEventExample
```

Recorded result: exit `0`, stdout `2`. See [the execution log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_DispatchEventExample_iteration_3.log). Assertions checked the additional cases described above; this is not a benchmark.

<a id="chapter-11"></a>
# 11. Exception handling

<a id="chapter-11-section-1"></a>
## Overview

**Find the original failure.** Provides cause-chain inspection, stack-trace operations, checked-to-unchecked wrappers, and contextual exceptions with label-value entries. Context is attached to exception instances, not stored in a remote diagnostic service. The direct package boundary is `org.apache.commons.lang3.exception`. [src/main/java/org/apache/commons/lang3/exception/package-info.java:L1-31](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/exception/package-info.java.html#L1-L31).

<a id="chapter-11-section-2"></a>
## Architecture

ExceptionUtils inspects Throwable chains and stack traces. Contexted exceptions delegate label-value storage to an ExceptionContext implementation. DefaultExceptionContext retains a list of entries, so repeated labels do not imply unique-map semantics. Unchecked wrapper classes are separate adapters around checked failures.

```plantuml
@startuml
component "org.apache.commons.lang3.exception" as current
component "Java platform" as jdk
current --> jdk : platform APIs
component "org.apache.commons.lang3" as p0
current --> p0 : imports ArrayUtils, ClassUtils, StringUtils, Strings
component "org.apache.commons.lang3.reflect" as p1
current --> p1 : imports MethodUtils
component "org.apache.commons.lang3.tuple" as p2
current --> p2 : imports ImmutablePair, Pair
component "org.apache.commons.lang3.util" as p3
current --> p3 : imports IterableStringTokenizer
@enduml
```

<a id="chapter-11-section-3"></a>
## API

Use the type inventory to find a contract page. It includes declared public/protected signatures, parameter and result semantics, errors, and deprecations. Inherited platform methods and anonymous/local implementation methods are not presented as outer-class API.

| Type | Responsibility | Complete contract |
|---|---|---|
| [`CloneFailedException`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/exception/CloneFailedException.java#L25-L56) | Exception thrown when a clone cannot be created. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/exception-CloneFailedException.md) |
| [`ContextedException`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L88-L256) | An exception that provides an easy and safe way to add contextual information. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/exception-ContextedException.md) |
| [`ContextedRuntimeException`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/exception/ContextedRuntimeException.java#L88-L257) | A runtime exception that provides an easy and safe way to add contextual information. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/exception-ContextedRuntimeException.md) |
| [`DefaultExceptionContext`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/exception/DefaultExceptionContext.java#L42-L150) | Default implementation of the context storing the label-value pairs for contexted exceptions. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/exception-DefaultExceptionContext.md) |
| [`ExceptionContext`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/exception/ExceptionContext.java#L36-L103) | Allows the storage and retrieval of contextual information based on label-value pairs for exceptions. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/exception-ExceptionContext.md) |
| [`ExceptionUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java.html#L45-L1127) | Provides utilities for manipulating and examining Throwable objects. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/exception-ExceptionUtils.md) |
| [`UncheckedException`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/exception/UncheckedException.java#L27-L41) | Abstracts the concept of wrapping a checked exception as unchecked. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/exception-UncheckedException.md) |
| [`UncheckedIllegalAccessException`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/exception/UncheckedIllegalAccessException.java#L25-L39) | Unchecked IllegalAccessException. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/exception-UncheckedIllegalAccessException.md) |
| [`UncheckedInterruptedException`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/exception/UncheckedInterruptedException.java#L24-L38) | Unchecked InterruptedException. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/exception-UncheckedInterruptedException.md) |
| [`UncheckedReflectiveOperationException`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/exception/UncheckedReflectiveOperationException.java#L24-L38) | Unchecked ReflectiveOperationException. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/exception-UncheckedReflectiveOperationException.md) |

Example operations: [`exception.ExceptionUtils#getRootCause`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java.html#L326-L329). Ambiguous overload-family links lead to the declaring type, not a guessed overload.

<a id="chapter-11-section-4"></a>
## Dependencies

Direct cross-package imports:

- `org.apache.commons.lang3`: [`ArrayUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ArrayUtils.java.html#L61-L9848), [`ClassUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ClassUtils.java.html#L52-L1885), [`StringUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/StringUtils.java.html#L142-L9467), [`Strings`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Strings.java.html#L32-L1478).
- `org.apache.commons.lang3.reflect`: [`MethodUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java.html#L70-L1148).
- `org.apache.commons.lang3.tuple`: [`ImmutablePair`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/tuple/ImmutablePair.java#L39-L203), [`Pair`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276).
- `org.apache.commons.lang3.util`: [`IterableStringTokenizer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java.html#L35-L114).

Incoming direct imports: `org.apache.commons.lang3`, `org.apache.commons.lang3.concurrent`, `org.apache.commons.lang3.event`, `org.apache.commons.lang3.function`, `org.apache.commons.lang3.time`. This import-only map excludes fully qualified references without imports.

<a id="chapter-11-section-5"></a>
## Setup

Context labels and values are supplied through the exception/context APIs. Context serialization depends on serializability of the stored values. Root-cause inspection handles loops in cause chains.

<a id="chapter-11-section-6"></a>
## Examples

**Find the original failure.** The cause example checks null input as well as a wrapped exception. Contexted exceptions additionally hold label-value entries; repeated labels do not imply a unique-key map.

[InspectCauseExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/InspectCauseExample.java) is the complete executed program:

```java
import org.apache.commons.lang3.exception.ExceptionUtils;

public final class InspectCauseExample {
    public static void main(String[] args) throws Exception {
        Throwable cause = new IllegalArgumentException("bad value");
        Throwable failure = new IllegalStateException("operation failed", cause);
        assert ExceptionUtils.getRootCause(failure) == cause;
        assert ExceptionUtils.getRootCause(null) == null;
        System.out.println(ExceptionUtils.getRootCause(failure).getMessage());
    }
}
```

Run the class after the compilation in chapter 1:

```powershell
java -ea -cp ".opencode/tmp/example_classes_iteration_3;.opencode/tmp/classes_iteration_3" InspectCauseExample
```

Recorded result: exit `0`, stdout `bad value`. See [the execution log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_InspectCauseExample_iteration_3.log). Assertions checked the additional cases described above; this is not a benchmark.

<a id="chapter-12"></a>
# 12. Functional adapters

<a id="chapter-12-section-1"></a>
## Overview

**Adapt a checked lookup lambda.** Complements JDK functional interfaces with failable variants, primitive specializations, three-argument functions/consumers, factories, suppliers, predicates, and method-invocation adapters. The direct package boundary is `org.apache.commons.lang3.function`. [src/main/java/org/apache/commons/lang3/function/package-info.java:L1-30](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/package-info.java#L1-L30).

<a id="chapter-12-section-2"></a>
## Architecture

Failable interfaces encode a Throwable type parameter in addition to input and output types. Failable converts them to JDK functional interfaces. Primitive and three-argument interfaces fill other API gaps. Root Functions nested interfaces are legacy types and must not link to similarly named types in this package.

```plantuml
@startuml
component "org.apache.commons.lang3.function" as current
component "Java platform" as jdk
current --> jdk : platform APIs
component "org.apache.commons.lang3.exception" as p0
current --> p0 : imports ExceptionUtils, UncheckedIllegalAccessException
component "org.apache.commons.lang3.stream" as p1
current --> p1 : imports FailableStream, Streams
@enduml
```

<a id="chapter-12-section-3"></a>
## API

Use the type inventory to find a contract page. It includes declared public/protected signatures, parameter and result semantics, errors, and deprecations. Inherited platform methods and anonymous/local implementation methods are not presented as outer-class API.

| Type | Responsibility | Complete contract |
|---|---|---|
| [`BooleanConsumer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/BooleanConsumer.java#L29-L68) | A functional interface like IntConsumer but for boolean. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-BooleanConsumer.md) |
| [`ByteConsumer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/ByteConsumer.java#L29-L68) | A functional interface like IntConsumer but for byte. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-ByteConsumer.md) |
| [`ByteSupplier`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/ByteSupplier.java#L27-L36) | A functional interface like IntSupplier, but for a byte. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-ByteSupplier.md) |
| [`Consumers`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/Consumers.java#L28-L62) | Provides Consumer instances. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-Consumers.md) |
| [`Failable`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/function/Failable.java.html#L73-L692) | This class provides utility functions, and classes for working with the java.util.function package, or more generally, with Java 8 lambdas. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-Failable.md) |
| [`FailableBiConsumer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableBiConsumer.java#L31-L74) | A functional interface like BiConsumer that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableBiConsumer.md) |
| [`FailableBiFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableBiFunction.java#L33-L76) | A functional interface like BiFunction that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableBiFunction.md) |
| [`FailableBiPredicate`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableBiPredicate.java#L31-L110) | A functional interface like BiPredicate that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableBiPredicate.md) |
| [`FailableBooleanSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/function/FailableBooleanSupplier.java.html#L28-L38) | A functional interface like BooleanSupplier that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableBooleanSupplier.md) |
| [`FailableByteConsumer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableByteConsumer.java#L29-L70) | A functional interface like ByteConsumer that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableByteConsumer.md) |
| [`FailableByteSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/function/FailableByteSupplier.java.html#L28-L38) | A functional interface like IntSupplier, but for a byte, that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableByteSupplier.md) |
| [`FailableCallable`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableCallable.java#L27-L37) | A functional interface like java.util.concurrent.Callable that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableCallable.md) |
| [`FailableConsumer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableConsumer.java#L35-L92) | A functional interface like Consumer that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableConsumer.md) |
| [`FailableDoubleBinaryOperator`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableDoubleBinaryOperator.java#L28-L40) | A functional interface like DoubleBinaryOperator that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableDoubleBinaryOperator.md) |
| [`FailableDoubleConsumer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableDoubleConsumer.java#L29-L69) | A functional interface like DoubleConsumer that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableDoubleConsumer.md) |
| [`FailableDoubleFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableDoubleFunction.java#L29-L56) | A functional interface like DoubleFunction that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableDoubleFunction.md) |
| [`FailableDoublePredicate`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableDoublePredicate.java#L29-L103) | A functional interface like DoublePredicate that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableDoublePredicate.md) |
| [`FailableDoubleSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/function/FailableDoubleSupplier.java.html#L28-L38) | A functional interface like DoubleSupplier that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableDoubleSupplier.md) |
| [`FailableDoubleToIntFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableDoubleToIntFunction.java#L28-L54) | A functional interface like DoubleToIntFunction that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableDoubleToIntFunction.md) |
| [`FailableDoubleToLongFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableDoubleToLongFunction.java#L28-L54) | A functional interface like DoubleToLongFunction that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableDoubleToLongFunction.md) |
| [`FailableDoubleUnaryOperator`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableDoubleUnaryOperator.java#L29-L94) | A functional interface like DoubleUnaryOperator that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableDoubleUnaryOperator.md) |
| [`FailableFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L31-L111) | A functional interface like Function that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableFunction.md) |
| [`FailableIntBinaryOperator`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableIntBinaryOperator.java#L28-L40) | A functional interface like IntBinaryOperator that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableIntBinaryOperator.md) |
| [`FailableIntConsumer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableIntConsumer.java#L29-L70) | A functional interface like IntConsumer that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableIntConsumer.md) |
| [`FailableIntFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableIntFunction.java#L29-L56) | A functional interface like IntFunction that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableIntFunction.md) |
| [`FailableIntPredicate`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableIntPredicate.java#L29-L103) | A functional interface like IntPredicate that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableIntPredicate.md) |
| [`FailableIntSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/function/FailableIntSupplier.java.html#L28-L38) | A functional interface like IntSupplier that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableIntSupplier.md) |
| [`FailableIntToDoubleFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableIntToDoubleFunction.java#L28-L54) | A functional interface like IntToDoubleFunction that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableIntToDoubleFunction.md) |
| [`FailableIntToFloatFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableIntToFloatFunction.java#L28-L54) | A functional interface like IntToDoubleFunction but for float that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableIntToFloatFunction.md) |
| [`FailableIntToLongFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableIntToLongFunction.java#L28-L54) | A functional interface like IntToLongFunction that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableIntToLongFunction.md) |
| [`FailableIntUnaryOperator`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableIntUnaryOperator.java#L29-L90) | A functional interface like IntUnaryOperator that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableIntUnaryOperator.md) |
| [`FailableLongBinaryOperator`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableLongBinaryOperator.java#L28-L40) | A functional interface like LongBinaryOperator that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableLongBinaryOperator.md) |
| [`FailableLongConsumer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableLongConsumer.java#L29-L69) | A functional interface like LongConsumer that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableLongConsumer.md) |
| [`FailableLongFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableLongFunction.java#L29-L56) | A functional interface like LongFunction that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableLongFunction.md) |
| [`FailableLongPredicate`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableLongPredicate.java#L29-L103) | A functional interface like LongPredicate that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableLongPredicate.md) |
| [`FailableLongSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/function/FailableLongSupplier.java.html#L28-L38) | A functional interface like LongSupplier that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableLongSupplier.md) |
| [`FailableLongToDoubleFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableLongToDoubleFunction.java#L28-L54) | A functional interface like LongToDoubleFunction that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableLongToDoubleFunction.md) |
| [`FailableLongToIntFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableLongToIntFunction.java#L28-L54) | A functional interface like LongToIntFunction that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableLongToIntFunction.md) |
| [`FailableLongUnaryOperator`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableLongUnaryOperator.java#L29-L90) | A functional interface like LongUnaryOperator that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableLongUnaryOperator.md) |
| [`FailableObjDoubleConsumer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableObjDoubleConsumer.java#L29-L56) | A functional interface like ObjDoubleConsumer that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableObjDoubleConsumer.md) |
| [`FailableObjIntConsumer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableObjIntConsumer.java#L29-L56) | A functional interface like ObjIntConsumer that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableObjIntConsumer.md) |
| [`FailableObjLongConsumer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableObjLongConsumer.java#L29-L56) | A functional interface like ObjLongConsumer that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableObjLongConsumer.md) |
| [`FailablePredicate`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailablePredicate.java#L30-L106) | A functional interface like Predicate that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailablePredicate.md) |
| [`FailableRunnable`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableRunnable.java#L26-L35) | A functional interface like Runnable that declares a kind of Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableRunnable.md) |
| [`FailableShortSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/function/FailableShortSupplier.java.html#L28-L38) | A functional interface like IntSupplier but for short that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableShortSupplier.md) |
| [`FailableSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/function/FailableSupplier.java.html#L29-L66) | A functional interface like Supplier that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableSupplier.md) |
| [`FailableToBooleanFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableToBooleanFunction.java#L27-L54) | A functional interface like a ToBooleanFunction that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableToBooleanFunction.md) |
| [`FailableToDoubleBiFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableToDoubleBiFunction.java#L30-L59) | A functional interface like ToDoubleBiFunction that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableToDoubleBiFunction.md) |
| [`FailableToDoubleFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableToDoubleFunction.java#L29-L56) | A functional interface like ToDoubleFunction that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableToDoubleFunction.md) |
| [`FailableToIntBiFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableToIntBiFunction.java#L30-L59) | A functional interface like ToIntBiFunction that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableToIntBiFunction.md) |
| [`FailableToIntFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableToIntFunction.java#L29-L56) | A functional interface like ToIntFunction that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableToIntFunction.md) |
| [`FailableToLongBiFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableToLongBiFunction.java#L30-L59) | A functional interface like ToLongBiFunction that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableToLongBiFunction.md) |
| [`FailableToLongFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableToLongFunction.java#L29-L56) | A functional interface like ToLongFunction that declares a Throwable. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-FailableToLongFunction.md) |
| [`Functions`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/Functions.java#L29-L151) | Factory for Function. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-Functions.md) |
| [`IntToCharFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/IntToCharFunction.java#L33-L43) | Represents a function that accepts an int-valued argument and produces a char-valued result. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-IntToCharFunction.md) |
| [`MethodInvokers`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/MethodInvokers.java#L71-L259) | Converts Method objects to lambdas. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-MethodInvokers.md) |
| [`Predicates`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/Predicates.java#L27-L62) | Factory for Predicate. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-Predicates.md) |
| [`Suppliers`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/Suppliers.java#L27-L73) | Helps use Supplier. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-Suppliers.md) |
| [`ToBooleanBiFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/ToBooleanBiFunction.java#L31-L42) | A function that accepts two arguments and produces a boolean result. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-ToBooleanBiFunction.md) |
| [`TriConsumer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/TriConsumer.java#L40-L70) | Represents an operation that accepts three input arguments and returns no result. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-TriConsumer.md) |
| [`TriFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/TriFunction.java#L38-L65) | Represents a function that accepts three arguments and produces a result. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/function-TriFunction.md) |

Example operations: [`function.Failable#asFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/function/Failable.java.html#L352-L354). Ambiguous overload-family links lead to the declaring type, not a guessed overload.

<a id="chapter-12-section-4"></a>
## Dependencies

Direct cross-package imports:

- `org.apache.commons.lang3.exception`: [`ExceptionUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java.html#L45-L1127), [`UncheckedIllegalAccessException`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/exception/UncheckedIllegalAccessException.java#L25-L39).
- `org.apache.commons.lang3.stream`: [`Streams`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/stream/Streams.java.html#L77-L854), [`Streams.FailableStream`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/stream/Streams.java.html#L172-L479).

Incoming direct imports: `org.apache.commons.lang3`, `org.apache.commons.lang3.builder`, `org.apache.commons.lang3.concurrent`, `org.apache.commons.lang3.concurrent.locks`, `org.apache.commons.lang3.event`, `org.apache.commons.lang3.stream`, `org.apache.commons.lang3.time`, `org.apache.commons.lang3.tuple`. This import-only map excludes fully qualified references without imports.

<a id="chapter-12-section-5"></a>
## Setup

Failable interfaces carry a Throwable type parameter. Adapters define how checked failures cross ordinary JDK functional interfaces; inspect the relevant throws and exception-conversion contracts rather than assuming failures are swallowed.

<a id="chapter-12-section-6"></a>
## Examples

**Adapt a checked lookup lambda.** The example also throws a checked IOException in a failable callback and checks the UncheckedIOException produced by the adapter. Checked failures are converted, not ignored.

[AdaptCheckedFunctionExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/AdaptCheckedFunctionExample.java) is the complete executed program:

```java
import org.apache.commons.lang3.function.Failable;
import java.util.function.Function;
import java.io.UncheckedIOException;
import java.io.IOException;

public final class AdaptCheckedFunctionExample {
    public static void main(String[] args) throws Exception {
        Function<String, Class<?>> loader =
            Failable.asFunction((String name) -> Class.forName(name));
        Class<?> loaded = loader.apply("java.lang.String");
        assert loaded == String.class;
        assert loader.apply("java.lang.Integer") == Integer.class;
        System.out.println(loaded.getName());

        Function<String, String> failing = Failable.asFunction(value -> {
            throw new IOException("unavailable");
        });
        boolean wrapped = false;
        try {
            failing.apply("input");
        } catch (UncheckedIOException expected) {
            wrapped = expected.getCause().getMessage().equals("unavailable");
        }
        assert wrapped;
    }
}
```

Run the class after the compilation in chapter 1:

```powershell
java -ea -cp ".opencode/tmp/example_classes_iteration_3;.opencode/tmp/classes_iteration_3" AdaptCheckedFunctionExample
```

Recorded result: exit `0`, stdout `java.lang.String`. See [the execution log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_AdaptCheckedFunctionExample_iteration_3.log). Assertions checked the additional cases described above; this is not a benchmark.

<a id="chapter-13"></a>
# 13. Numbers and fractions

<a id="chapter-13-section-1"></a>
## Overview

**Add exact rational values.** Provides business-oriented number utilities, fraction arithmetic, and IEEE-754r variants of min/max operations. This is not a scientific numerical framework. The direct package boundary is `org.apache.commons.lang3.math`. [src/main/java/org/apache/commons/lang3/math/package-info.java:L1-38](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/math/package-info.java#L1-L38).

<a id="chapter-13-section-2"></a>
## Architecture

Fraction represents numerator/denominator arithmetic. NumberUtils parses strings, applies defaults, and provides numeric helpers. IEEE754rUtils supplies variants of min/max behavior. NumberUtils imports StringUtils and Validate from the core package; those dependencies are not third-party libraries.

```plantuml
@startuml
component "org.apache.commons.lang3.math" as current
component "Java platform" as jdk
current --> jdk : platform APIs
component "org.apache.commons.lang3" as p0
current --> p0 : imports StringUtils, Validate
@enduml
```

<a id="chapter-13-section-3"></a>
## API

Use the type inventory to find a contract page. It includes declared public/protected signatures, parameter and result semantics, errors, and deprecations. Inherited platform methods and anonymous/local implementation methods are not presented as outer-class API.

| Type | Responsibility | Complete contract |
|---|---|---|
| [`Fraction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/math/Fraction.java.html#L38-L971) | Fraction is a Number implementation that stores fractions accurately. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/math-Fraction.md) |
| [`IEEE754rUtils`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/math/IEEE754rUtils.java#L32-L279) | Provides IEEE-754r variants of NumberUtils methods. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/math-IEEE754rUtils.md) |
| [`NumberUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/math/NumberUtils.java.html#L34-L1700) | Provides extra functionality for Java Number classes. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/math-NumberUtils.md) |

Example operations: [`math.Fraction#getFraction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/math/Fraction.java.html#L38-L971); [`math.Fraction#add`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/math/Fraction.java.html#L534-L536); [`math.Fraction#getNumerator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/math/Fraction.java.html#L698-L700); [`math.Fraction#getDenominator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/math/Fraction.java.html#L686-L688). Ambiguous overload-family links lead to the declaring type, not a guessed overload.

<a id="chapter-13-section-4"></a>
## Dependencies

Direct cross-package imports:

- `org.apache.commons.lang3`: [`StringUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/StringUtils.java.html#L142-L9467), [`Validate`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Validate.java.html#L52-L1346).

Incoming direct imports: `org.apache.commons.lang3`, `org.apache.commons.lang3.time`. This import-only map excludes fully qualified references without imports.

<a id="chapter-13-section-5"></a>
## Setup

Specify numeric inputs and parsing defaults in method arguments. Fraction operations can reject invalid denominators or overflow; these are API errors, not configuration failures.

<a id="chapter-13-section-6"></a>
## Examples

**Add exact rational values.** The example checks a zero denominator and addition overflow as ArithmeticException cases, as well as adding two halves.

[AddFractionsExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/AddFractionsExample.java) is the complete executed program:

```java
import org.apache.commons.lang3.math.Fraction;

public final class AddFractionsExample {
    public static void main(String[] args) throws Exception {
        Fraction half = Fraction.getFraction(1, 2);
        Fraction result = half.add(half);
        assert result.equals(Fraction.ONE);
        assert result.getNumerator() == 1;
        assert result.getDenominator() == 1;
        System.out.println(result.toString());

        boolean invalid = false;
        try {
            Fraction.getFraction(1, 0);
        } catch (ArithmeticException expected) {
            invalid = true;
        }
        assert invalid;
        boolean overflow = false;
        try {
            Fraction.getFraction(Integer.MAX_VALUE, 1).add(Fraction.ONE);
        } catch (ArithmeticException expected) {
            overflow = true;
        }
        assert overflow;
    }
}
```

Run the class after the compilation in chapter 1:

```powershell
java -ea -cp ".opencode/tmp/example_classes_iteration_3;.opencode/tmp/classes_iteration_3" AddFractionsExample
```

Recorded result: exit `0`, stdout `1/1`. See [the execution log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_AddFractionsExample_iteration_3.log). Assertions checked the additional cases described above; this is not a benchmark.

<a id="chapter-14"></a>
# 14. Mutable wrappers

<a id="chapter-14-section-1"></a>
## Overview

**Update a local counter.** Provides mutable wrappers for primitives and Object through the Mutable contract. These wrappers support changing values without replacing the containing wrapper. The direct package boundary is `org.apache.commons.lang3.mutable`. [src/main/java/org/apache/commons/lang3/mutable/package-info.java:L1-25](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/mutable/package-info.java#L1-L25).

<a id="chapter-14-section-2"></a>
## Architecture

Each wrapper keeps a replaceable value; numeric wrappers also provide arithmetic helpers. Mutable supplies a common value contract. These classes are not atomic variables. MutableBoolean imports the root BooleanUtils helper, which is an actual interpackage edge in the diagram.

```plantuml
@startuml
component "org.apache.commons.lang3.mutable" as current
component "Java platform" as jdk
current --> jdk : platform APIs
component "org.apache.commons.lang3" as p0
current --> p0 : imports BooleanUtils
@enduml
```

<a id="chapter-14-section-3"></a>
## API

Use the type inventory to find a contract page. It includes declared public/protected signatures, parameter and result semantics, errors, and deprecations. Inherited platform methods and anonymous/local implementation methods are not presented as outer-class API.

| Type | Responsibility | Complete contract |
|---|---|---|
| [`Mutable`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/mutable/Mutable.java#L36-L66) | Provides mutable access to a value. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/mutable-Mutable.md) |
| [`MutableBoolean`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/mutable/MutableBoolean.java#L38-L212) | A mutable boolean wrapper. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/mutable-MutableBoolean.md) |
| [`MutableByte`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/mutable/MutableByte.java#L34-L383) | A mutable byte wrapper. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/mutable-MutableByte.md) |
| [`MutableDouble`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/mutable/MutableDouble.java#L36-L409) | A mutable double wrapper. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/mutable-MutableDouble.md) |
| [`MutableFloat`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/mutable/MutableFloat.java#L36-L412) | A mutable float wrapper. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/mutable-MutableFloat.md) |
| [`MutableInt`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/mutable/MutableInt.java.html#L34-L373) | A mutable int wrapper. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/mutable-MutableInt.md) |
| [`MutableLong`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/mutable/MutableLong.java#L34-L373) | A mutable long wrapper. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/mutable-MutableLong.md) |
| [`MutableObject`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/mutable/MutableObject.java#L34-L128) | A mutable Object wrapper. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/mutable-MutableObject.md) |
| [`MutableShort`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/mutable/MutableShort.java#L34-L383) | A mutable short wrapper. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/mutable-MutableShort.md) |

Example operations: [`mutable.MutableInt#MutableInt`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/mutable/MutableInt.java.html#L34-L373); [`mutable.MutableInt#incrementAndGet`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/mutable/MutableInt.java.html#L287-L290); [`mutable.MutableInt#add`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/mutable/MutableInt.java.html#L34-L373). Ambiguous overload-family links lead to the declaring type, not a guessed overload.

<a id="chapter-14-section-4"></a>
## Dependencies

Direct cross-package imports:

- `org.apache.commons.lang3`: [`BooleanUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/BooleanUtils.java.html#L41-L1258).

Incoming direct imports: `org.apache.commons.lang3`, `org.apache.commons.lang3.builder`. This import-only map excludes fully qualified references without imports.

<a id="chapter-14-section-5"></a>
## Setup

Choose the wrapper type and initial value in a constructor. These classes are not thread-safe and do not replace atomic concurrency primitives.

<a id="chapter-14-section-6"></a>
## Examples

**Update a local counter.** The counter operations in this example are local. MutableInt is not a replacement for atomic variables or external synchronization.

[UpdateCounterExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/UpdateCounterExample.java) is the complete executed program:

```java
import org.apache.commons.lang3.mutable.MutableInt;

public final class UpdateCounterExample {
    public static void main(String[] args) throws Exception {
        MutableInt count = new MutableInt();
        assert count.intValue() == 0;
        int updated = count.incrementAndGet();
        assert updated == 1;
        count.add(4);
        assert count.intValue() == 5;
        System.out.println(count.intValue());
    }
}
```

Run the class after the compilation in chapter 1:

```powershell
java -ea -cp ".opencode/tmp/example_classes_iteration_3;.opencode/tmp/classes_iteration_3" UpdateCounterExample
```

Recorded result: exit `0`, stdout `5`. See [the execution log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_UpdateCounterExample_iteration_3.log). Assertions checked the additional cases described above; this is not a benchmark.

<a id="chapter-15"></a>
# 15. Reflection utilities

<a id="chapter-15-section-1"></a>
## Overview

**Invoke a named public method.** Provides constructor, field, method, inheritance, and generic-type operations. TypeLiteral and Typed represent captured types. MemberUtils and AccessibleObjects are package-private implementation helpers, not exported entry points. The direct package boundary is `org.apache.commons.lang3.reflect`. [src/main/java/org/apache/commons/lang3/reflect/package-info.java:L1-26](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/reflect/package-info.java#L1-L26).

<a id="chapter-15-section-2"></a>
## Architecture

ConstructorUtils, FieldUtils, and MethodUtils wrap different reflective members. TypeUtils inspects generic types, and TypeLiteral captures a generic type through subclassing. Typed generalizes a value with a type. java.lang.reflect.Type is a JDK interface, not Processor.Type; reference resolution honors that import.

```plantuml
@startuml
component "org.apache.commons.lang3.reflect" as current
component "Java platform" as jdk
current --> jdk : platform APIs
component "org.apache.commons.lang3" as p0
current --> p0 : imports AppendableJoiner, ArrayUtils, BooleanUtils, ClassUtils, Interfaces, JavaVersion, ObjectUtils, StringUtils, SystemUtils, Validate
component "org.apache.commons.lang3.builder" as p1
current --> p1 : imports Builder
component "org.apache.commons.lang3.stream" as p2
current --> p2 : imports LangCollectors, Streams
@enduml
```

<a id="chapter-15-section-3"></a>
## API

Use the type inventory to find a contract page. It includes declared public/protected signatures, parameter and result semantics, errors, and deprecations. Inherited platform methods and anonymous/local implementation methods are not presented as outer-class API.

| Type | Responsibility | Complete contract |
|---|---|---|
| [`ConstructorUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/reflect/ConstructorUtils.java.html#L42-L343) | Utility reflection methods focused on constructors, modeled after MethodUtils. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/reflect-ConstructorUtils.md) |
| [`FieldUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/reflect/FieldUtils.java.html#L46-L929) | Utilities for working with Fields by reflection. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/reflect-FieldUtils.md) |
| [`InheritanceUtils`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/reflect/InheritanceUtils.java#L26-L69) | Utility methods focusing on inheritance. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/reflect-InheritanceUtils.md) |
| [`MethodUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java.html#L70-L1148) | Utility reflection methods focused on Methods, originally from Commons BeanUtils. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/reflect-MethodUtils.md) |
| [`Typed`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/reflect/Typed.java#L28-L37) | Generalization of "has a type." | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/reflect-Typed.md) |
| [`TypeLiteral`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java.html#L77-L124) | Type literal comparable to javax.enterprise.util.TypeLiteral, made generally available outside the JEE context. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/reflect-TypeLiteral.md) |
| [`TypeUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/reflect/TypeUtils.java.html#L51-L2024) | Utility methods focusing on type inspection, particularly with regard to generics. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/reflect-TypeUtils.md) |
| [`TypeUtils.WildcardTypeBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/reflect/TypeUtils.java.html#L178-L218) | WildcardType builder. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/reflect-TypeUtils.md) |

Example operations: [`reflect.MethodUtils#invokeMethod`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java.html#L70-L1148). Ambiguous overload-family links lead to the declaring type, not a guessed overload.

<a id="chapter-15-section-4"></a>
## Dependencies

Direct cross-package imports:

- `org.apache.commons.lang3`: [`AppendableJoiner`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/AppendableJoiner.java#L84-L313), [`ArrayUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ArrayUtils.java.html#L61-L9848), [`BooleanUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/BooleanUtils.java.html#L41-L1258), [`ClassUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ClassUtils.java.html#L52-L1885), [`ClassUtils.Interfaces`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ClassUtils.java.html#L59-L66), [`JavaVersion`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/JavaVersion.java#L27-L438), [`ObjectUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ObjectUtils.java.html#L62-L1348), [`StringUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/StringUtils.java.html#L142-L9467), [`SystemUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/SystemUtils.java.html#L37-L2504), [`Validate`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Validate.java.html#L52-L1346).
- `org.apache.commons.lang3.builder`: [`Builder`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/Builder.java#L75-L85).
- `org.apache.commons.lang3.stream`: [`LangCollectors`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L43-L218), [`Streams`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/stream/Streams.java.html#L77-L854).

Incoming direct imports: `org.apache.commons.lang3.builder`, `org.apache.commons.lang3.event`, `org.apache.commons.lang3.exception`. This import-only map excludes fully qualified references without imports.

<a id="chapter-15-section-5"></a>
## Setup

Pass force-access options only when required. JVM access restrictions still matter; the Maven java9+ profile opens selected java.base packages for tests, not as a blanket runtime requirement for all consumers.

<a id="chapter-15-section-6"></a>
## Examples

**Invoke a named public method.** The example invokes substring and catches NoSuchMethodException for a missing method. It does not bypass JVM module access restrictions.

[InvokeMethodExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/InvokeMethodExample.java) is the complete executed program:

```java
import org.apache.commons.lang3.reflect.MethodUtils;

public final class InvokeMethodExample {
    public static void main(String[] args) throws Exception {
        Object suffix = MethodUtils.invokeMethod("hello", "substring", 1);
        assert "ello".equals(suffix);
        boolean missing = false;
        try {
            MethodUtils.invokeMethod("hello", "missingMethod");
        } catch (NoSuchMethodException expected) {
            missing = true;
        }
        assert missing;
        System.out.println(suffix);
    }
}
```

Run the class after the compilation in chapter 1:

```powershell
java -ea -cp ".opencode/tmp/example_classes_iteration_3;.opencode/tmp/classes_iteration_3" InvokeMethodExample
```

Recorded result: exit `0`, stdout `ello`. See [the execution log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_InvokeMethodExample_iteration_3.log). Assertions checked the additional cases described above; this is not a benchmark.

<a id="chapter-16"></a>
# 16. Streams and collectors

<a id="chapter-16-section-1"></a>
## Overview

**Stream a nullable collection.** Adds stream factories, integer-stream helpers, collectors, and FailableStream. This package integrates checked-exception-capable callbacks with JDK stream processing. The direct package boundary is `org.apache.commons.lang3.stream`. [src/main/java/org/apache/commons/lang3/stream/package-info.java:L1-29](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/stream/package-info.java#L1-L29).

<a id="chapter-16-section-2"></a>
## Architecture

Streams creates streams from supported sources and contains FailableStream. LangCollectors adds collector implementations, and IntStreams supplies integer stream helpers. Failable callback adapters cross the function package boundary. A terminal operation consumes a stream; a wrapper is not a reusable materialized collection.

```plantuml
@startuml
component "org.apache.commons.lang3.stream" as current
component "Java platform" as jdk
current --> jdk : platform APIs
component "org.apache.commons.lang3" as p0
current --> p0 : imports ArrayUtils, StringUtils
component "org.apache.commons.lang3.function" as p1
current --> p1 : imports Failable, FailableConsumer, FailableFunction, FailablePredicate
@enduml
```

<a id="chapter-16-section-3"></a>
## API

Use the type inventory to find a contract page. It includes declared public/protected signatures, parameter and result semantics, errors, and deprecations. Inherited platform methods and anonymous/local implementation methods are not presented as outer-class API.

| Type | Responsibility | Complete contract |
|---|---|---|
| [`IntStreams`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/stream/IntStreams.java#L29-L72) | Factory for IntStream. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/stream-IntStreams.md) |
| [`LangCollectors`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L43-L218) | Implementations of Collector that implement various reduction operations. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/stream-LangCollectors.md) |
| [`Streams`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/stream/Streams.java.html#L77-L854) | Provides utility functions, and classes for working with the java.util.stream package, or more generally, with Java 8 lambdas. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/stream-Streams.md) |
| [`Streams.ArrayCollector`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/stream/Streams.java.html#L84-L124) | A Collector type for arrays. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/stream-Streams.md) |
| [`Streams.FailableStream`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/stream/Streams.java.html#L172-L479) | A reduced, and simplified version of a Stream with failable method signatures. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/stream-Streams.md) |

Example operations: [`stream.Streams#of`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/stream/Streams.java.html#L77-L854). Ambiguous overload-family links lead to the declaring type, not a guessed overload.

<a id="chapter-16-section-4"></a>
## Dependencies

Direct cross-package imports:

- `org.apache.commons.lang3`: [`ArrayUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ArrayUtils.java.html#L61-L9848), [`StringUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/StringUtils.java.html#L142-L9467).
- `org.apache.commons.lang3.function`: [`Failable`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/function/Failable.java.html#L73-L692), [`FailableConsumer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableConsumer.java#L35-L92), [`FailableFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L31-L111), [`FailablePredicate`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailablePredicate.java#L30-L106).

Incoming direct imports: `org.apache.commons.lang3`, `org.apache.commons.lang3.builder`, `org.apache.commons.lang3.function`, `org.apache.commons.lang3.reflect`. This import-only map excludes fully qualified references without imports.

<a id="chapter-16-section-5"></a>
## Setup

Configure sources, callbacks, and collectors as API arguments. Stream consumption remains stateful and follows each wrapper's terminal-operation constraints. Prefer this package over the deprecated root Streams facade.

<a id="chapter-16-section-6"></a>
## Examples

**Stream a nullable collection.** The example verifies both a non-null collection and a null collection. Each count terminal operation uses a new stream.

[StreamCollectionExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/StreamCollectionExample.java) is the complete executed program:

```java
import org.apache.commons.lang3.stream.Streams;
import java.util.Arrays;
import java.util.Collection;

public final class StreamCollectionExample {
    public static void main(String[] args) throws Exception {
        long count = Streams.of(Arrays.asList("a", "b")).count();
        assert count == 2;
        Collection<String> absent = null;
        long empty = Streams.of(absent).count();
        assert empty == 0;
        System.out.println(count + ":" + empty);
    }
}
```

Run the class after the compilation in chapter 1:

```powershell
java -ea -cp ".opencode/tmp/example_classes_iteration_3;.opencode/tmp/classes_iteration_3" StreamCollectionExample
```

Recorded result: exit `0`, stdout `2:0`. See [the execution log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_StreamCollectionExample_iteration_3.log). Assertions checked the additional cases described above; this is not a benchmark.

<a id="chapter-17"></a>
# 17. Legacy text

<a id="chapter-17-section-1"></a>
## Overview

**Substitute a supplied value map.** Contains deprecated string builders, matchers, lookups, tokenization, substitution, and formatting extensions. Retain this chapter for existing applications; package documentation directs new work toward Apache Commons Text. The direct package boundary is `org.apache.commons.lang3.text`. [src/main/java/org/apache/commons/lang3/text/package-info.java:L1-35](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/package-info.java.html#L1-L35).

<a id="chapter-17-section-2"></a>
## Architecture

The package contains instantiated builders, tokenizers, matchers, lookups, substitution, and formatting extensions. FormatFactory is an extension point for legacy formatting. Package documentation deprecates this area in favor of Commons Text. Compatibility coverage does not make these APIs the preferred choice for new code.

```plantuml
@startuml
component "org.apache.commons.lang3.text" as current
component "Java platform" as jdk
current --> jdk : platform APIs
component "org.apache.commons.lang3" as p0
current --> p0 : imports ArrayFill, ArraySorter, ArrayUtils, LocaleUtils, ObjectUtils, StringUtils, Strings, SystemProperties, Validate
component "org.apache.commons.lang3.builder" as p1
current --> p1 : imports Builder
@enduml
```

<a id="chapter-17-section-3"></a>
## API

Use the type inventory to find a contract page. It includes declared public/protected signatures, parameter and result semantics, errors, and deprecations. Inherited platform methods and anonymous/local implementation methods are not presented as outer-class API.

| Type | Responsibility | Complete contract |
|---|---|---|
| [`CompositeFormat`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/CompositeFormat.java.html#L33-L120) | Formats using one formatter and parses using a different formatter. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-CompositeFormat.md) |
| [`ExtendedMessageFormat`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/ExtendedMessageFormat.java.html#L85-L533) | Extends java.text.MessageFormat to allow pluggable/additional formatting options for embedded format elements. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-ExtendedMessageFormat.md) |
| [`FormatFactory`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/FormatFactory.java.html#L30-L43) | Format factory. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-FormatFactory.md) |
| [`FormattableUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/FormattableUtils.java.html#L41-L155) | Provides utilities for working with the Formattable interface. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-FormattableUtils.md) |
| [`StrBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/StrBuilder.java.html#L85-L3086) | Builds a string from constituent parts providing a more flexible and powerful API than StringBuffer. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-StrBuilder.md) |
| [`StrLookup`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/StrLookup.java.html#L46-L186) | Lookup a String key to a String value. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-StrLookup.md) |
| [`StrMatcher`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/StrMatcher.java.html#L38-L451) | A matcher class that can be queried to determine if a character array portion matches. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-StrMatcher.md) |
| [`StrSubstitutor`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java.html#L154-L1295) | Substitutes variables within a string by values. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-StrSubstitutor.md) |
| [`StrTokenizer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/StrTokenizer.java.html#L96-L1114) | Tokenizes a string based on delimiters (separators) and supporting quoting and ignored character concepts. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-StrTokenizer.md) |
| [`WordUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/WordUtils.java.html#L39-L797) | Operations on Strings that contain words. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-WordUtils.md) |

Example operations: [`text.StrSubstitutor#replace`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java.html#L154-L1295). Ambiguous overload-family links lead to the declaring type, not a guessed overload.

<a id="chapter-17-section-4"></a>
## Dependencies

Direct cross-package imports:

- `org.apache.commons.lang3`: [`ArrayFill`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/ArrayFill.java#L30-L275), [`ArraySorter`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/ArraySorter.java#L29-L171), [`ArrayUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ArrayUtils.java.html#L61-L9848), [`LocaleUtils`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/LocaleUtils.java#L44-L478), [`ObjectUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ObjectUtils.java.html#L62-L1348), [`StringUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/StringUtils.java.html#L142-L9467), [`Strings`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Strings.java.html#L32-L1478), [`SystemProperties`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/SystemProperties.java#L35-L4282), [`Validate`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Validate.java.html#L52-L1346).
- `org.apache.commons.lang3.builder`: [`Builder`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/builder/Builder.java#L75-L85).

Incoming direct imports: `org.apache.commons.lang3`. This import-only map excludes fully qualified references without imports.

<a id="chapter-17-section-5"></a>
## Setup

Lookup maps, variable delimiters, matching rules, and format factories are configured through the APIs. The example uses an explicit map; it does not imply environment, network, or filesystem variable resolution.

<a id="chapter-17-section-6"></a>
## Examples

**Substitute a supplied value map.** The substitution map is supplied explicitly. This example does not imply environment, network, or filesystem variable lookup. The package is deprecated in favor of Commons Text.

[SubstituteMapExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/SubstituteMapExample.java) is the complete executed program:

```java
import org.apache.commons.lang3.text.StrSubstitutor;
import java.util.Collections;

public final class SubstituteMapExample {
    public static void main(String[] args) throws Exception {
        String source = "Hello ${name}";
        String rendered = StrSubstitutor.replace(source,
            Collections.singletonMap("name", "Ada"));
        assert "Hello Ada".equals(rendered);
        assert "Hello ${name}".equals(source);
        System.out.println(rendered);
    }
}
```

Run the class after the compilation in chapter 1:

```powershell
java -ea -cp ".opencode/tmp/example_classes_iteration_3;.opencode/tmp/classes_iteration_3" SubstituteMapExample
```

Recorded result: exit `0`, stdout `Hello Ada`. See [the execution log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_SubstituteMapExample_iteration_3.log). Assertions checked the additional cases described above; this is not a benchmark.

<a id="chapter-18"></a>
# 18. Legacy translators

<a id="chapter-18-section-1"></a>
## Overview

**Translate explicit lookup pairs.** Deprecated translation building blocks handle lookup replacements, code points, numeric entities, Unicode, and octal escapes. AggregateTranslator applies translators in order and stops when the first consumes input. The direct package boundary is `org.apache.commons.lang3.text.translate`. [src/main/java/org/apache/commons/lang3/text/translate/package-info.java:L1-31](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/package-info.java.html#L1-L31).

<a id="chapter-18-section-2"></a>
## Architecture

CharSequenceTranslator defines translation and composes translators. AggregateTranslator tries delegates in order and stops when one consumes input. Lookup, code-point, Unicode, numeric-entity, and octal translators provide distinct rules. Core array, character, and string helpers are actual dependencies, not omitted JDK-only relationships.

```plantuml
@startuml
component "org.apache.commons.lang3.text.translate" as current
component "Java platform" as jdk
current --> jdk : platform APIs
component "org.apache.commons.lang3" as p0
current --> p0 : imports ArrayUtils, CharUtils, StringUtils
@enduml
```

<a id="chapter-18-section-3"></a>
## API

Use the type inventory to find a contract page. It includes declared public/protected signatures, parameter and result semantics, errors, and deprecations. Inherited platform methods and anonymous/local implementation methods are not presented as outer-class API.

| Type | Responsibility | Complete contract |
|---|---|---|
| [`AggregateTranslator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/AggregateTranslator.java.html#L33-L63) | Executes a sequence of translators one after the other. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-translate-AggregateTranslator.md) |
| [`CharSequenceTranslator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java.html#L38-L149) | An API for translating text. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-translate-CharSequenceTranslator.md) |
| [`CodePointTranslator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/CodePointTranslator.java.html#L31-L62) | Helper subclass to CharSequenceTranslator to allow for translations that will replace up to one character at a time. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-translate-CodePointTranslator.md) |
| [`EntityArrays`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/EntityArrays.java.html#L29-L482) | Class holding various entity data for HTML and XML - generally for use with the LookupTranslator. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-translate-EntityArrays.md) |
| [`JavaUnicodeEscaper`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/JavaUnicodeEscaper.java.html#L27-L94) | Translates code points to their Unicode escaped value suitable for Java source. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-translate-JavaUnicodeEscaper.md) |
| [`LookupTranslator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java.html#L32-L95) | Translates a value using a lookup table. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-translate-LookupTranslator.md) |
| [`NumericEntityEscaper`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/NumericEntityEscaper.java.html#L30-L122) | Translates code points to their XML numeric entity escaped value. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-translate-NumericEntityEscaper.md) |
| [`NumericEntityUnescaper`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/NumericEntityUnescaper.java.html#L37-L162) | Translate XML numeric entities of the form &#[xX]?\d+;? to the specific code point. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-translate-NumericEntityUnescaper.md) |
| [`NumericEntityUnescaper.OPTION`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/NumericEntityUnescaper.java.html#L47-L64) | Enumerates NumericEntityUnescaper options for unescaping. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-translate-NumericEntityUnescaper.md) |
| [`OctalUnescaper`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/OctalUnescaper.java.html#L37-L81) | Translate escaped octal Strings back to their octal values. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-translate-OctalUnescaper.md) |
| [`UnicodeEscaper`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/UnicodeEscaper.java.html#L32-L148) | Translates code points to their Unicode escaped value. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-translate-UnicodeEscaper.md) |
| [`UnicodeUnescaper`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/UnicodeUnescaper.java.html#L37-L82) | Translates escaped Unicode values of the form \\u+\d\d\d\d back to Unicode. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-translate-UnicodeUnescaper.md) |
| [`UnicodeUnpairedSurrogateRemover`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/UnicodeUnpairedSurrogateRemover.java.html#L29-L49) | Helper subclass to CharSequenceTranslator to remove unpaired surrogates. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/text-translate-UnicodeUnpairedSurrogateRemover.md) |

Example operations: [`text.translate.LookupTranslator#LookupTranslator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java.html#L49-L69); [`text.translate.CharSequenceTranslator#translate`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java.html#L38-L149). Ambiguous overload-family links lead to the declaring type, not a guessed overload.

<a id="chapter-18-section-4"></a>
## Dependencies

Direct cross-package imports:

- `org.apache.commons.lang3`: [`ArrayUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ArrayUtils.java.html#L61-L9848), [`CharUtils`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/CharUtils.java#L36-L638), [`StringUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/StringUtils.java.html#L142-L9467).

Incoming direct imports: `org.apache.commons.lang3`. This import-only map excludes fully qualified references without imports.

<a id="chapter-18-section-5"></a>
## Setup

Supply lookup pairs and translator composition explicitly. Translation semantics are context-specific; escaping is not a general-purpose security policy. Package documentation recommends Commons Text replacements.

<a id="chapter-18-section-6"></a>
## Examples

**Translate explicit lookup pairs.** The example checks a replaced value and an unmapped value. Escaping is context-specific, and these APIs are deprecated in favor of Commons Text.

[TranslateLookupExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/TranslateLookupExample.java) is the complete executed program:

```java
import org.apache.commons.lang3.text.translate.LookupTranslator;

public final class TranslateLookupExample {
    public static void main(String[] args) throws Exception {
        LookupTranslator translator =
            new LookupTranslator(new String[][] {{"a", "b"}});
        String translated = translator.translate("a");
        assert "b".equals(translated);
        assert "z".equals(translator.translate("z"));
        System.out.println(translated);
    }
}
```

Run the class after the compilation in chapter 1:

```powershell
java -ea -cp ".opencode/tmp/example_classes_iteration_3;.opencode/tmp/classes_iteration_3" TranslateLookupExample
```

Recorded result: exit `0`, stdout `b`. See [the execution log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_TranslateLookupExample_iteration_3.log). Assertions checked the additional cases described above; this is not a benchmark.

<a id="chapter-19"></a>
# 19. Dates and timing

<a id="chapter-19-section-1"></a>
## Overview

**Format the epoch in UTC.** Provides date/calendar manipulation, date parsing and printing, duration formatting, time-zone helpers, and elapsed-time measurement. FastDateFormat composes parser and printer implementations; StopWatch maintains timing state. The direct package boundary is `org.apache.commons.lang3.time`. [src/main/java/org/apache/commons/lang3/time/package-info.java:L1-29](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/time/package-info.java#L1-L29).

<a id="chapter-19-section-2"></a>
## Architecture

FastDateFormat delegates formatting and parsing to FastDatePrinter and FastDateParser. Caches reuse format instances, with pattern, locale, and zone affecting behavior. DateUtils manipulates dates and calendars; Duration utilities handle elapsed values. StopWatch has explicit running/suspended/stopped state and is not an immutable formatter.

```plantuml
@startuml
component "org.apache.commons.lang3.time" as current
component "Java platform" as jdk
current --> jdk : platform APIs
component "org.apache.commons.lang3" as p0
current --> p0 : imports ArraySorter, ArrayUtils, CharUtils, ClassUtils, JavaVersion, LocaleUtils, LongRange, ObjectUtils, SerializationUtils, StringUtils, Strings, SystemProperties, SystemUtils, Validate
component "org.apache.commons.lang3.exception" as p1
current --> p1 : imports ExceptionUtils
component "org.apache.commons.lang3.function" as p2
current --> p2 : imports FailableBiConsumer, FailableConsumer, FailableRunnable, FailableSupplier
component "org.apache.commons.lang3.math" as p3
current --> p3 : imports NumberUtils
component "org.apache.commons.lang3.tuple" as p4
current --> p4 : imports ImmutablePair
@enduml
```

<a id="chapter-19-section-3"></a>
## API

Use the type inventory to find a contract page. It includes declared public/protected signatures, parameter and result semantics, errors, and deprecations. Inherited platform methods and anonymous/local implementation methods are not presented as outer-class API.

| Type | Responsibility | Complete contract |
|---|---|---|
| [`CalendarUtils`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/time/CalendarUtils.java#L36-L241) | Helps use Calendars. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/time-CalendarUtils.md) |
| [`DateFormatUtils`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/time/DateFormatUtils.java#L45-L427) | Date and time formatting utilities and constants. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/time-DateFormatUtils.md) |
| [`DateParser`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/time/DateParser.java.html#L37-L125) | DateParser is the "missing" interface for the parsing methods of java.text.DateFormat. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/time-DateParser.md) |
| [`DatePrinter`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/time/DatePrinter.java#L36-L178) | DatePrinter is the "missing" interface for the format methods of java.text.DateFormat. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/time-DatePrinter.md) |
| [`DateUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/time/DateUtils.java.html#L65-L2042) | A suite of utilities surrounding the use of the java.util.Calendar and java.util.Date object. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/time-DateUtils.md) |
| [`DurationFormatUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/time/DurationFormatUtils.java.html#L92-L780) | Duration formatting utilities and constants. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/time-DurationFormatUtils.md) |
| [`DurationUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/time/DurationUtils.java.html#L41-L301) | Utilities for Duration. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/time-DurationUtils.md) |
| [`FastDateFormat`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/time/FastDateFormat.java.html#L91-L666) | FastDateFormat is a fast and thread-safe version of java.text.SimpleDateFormat. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/time-FastDateFormat.md) |
| [`FastDateParser`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/time/FastDateParser.java.html#L94-L1363) | FastDateParser is a fast and thread-safe version of java.text.SimpleDateFormat. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/time-FastDateParser.md) |
| [`FastDatePrinter`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/time/FastDatePrinter.java.html#L103-L1729) | FastDatePrinter is a fast and thread-safe version of java.text.SimpleDateFormat. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/time-FastDatePrinter.md) |
| [`FastTimeZone`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/time/FastTimeZone.java.html#L29-L104) | Faster methods to produce custom time zones. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/time-FastTimeZone.md) |
| [`Instants`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/time/Instants.java#L27-L98) | Works with Instants. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/time-Instants.md) |
| [`StopWatch`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/time/StopWatch.java.html#L74-L842) | StopWatch provides a convenient API for timings. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/time-StopWatch.md) |
| [`StopWatch.Split`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/time/StopWatch.java.html#L81-L120) | Stores a split as a label and duration. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/time-StopWatch.md) |
| [`TimeZones`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/time/TimeZones.java#L34-L98) | Helps work with java.util.TimeZones. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/time-TimeZones.md) |

Example operations: [`time.FastDateFormat#getInstance`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/time/FastDateFormat.java.html#L91-L666); [`time.FastDateFormat#format`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/time/FastDateFormat.java.html#L91-L666); [`time.FastDateFormat#getTimeZone`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/time/FastDateFormat.java.html#L602-L605). Ambiguous overload-family links lead to the declaring type, not a guessed overload.

<a id="chapter-19-section-4"></a>
## Dependencies

Direct cross-package imports:

- `org.apache.commons.lang3`: [`ArraySorter`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/ArraySorter.java#L29-L171), [`ArrayUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ArrayUtils.java.html#L61-L9848), [`CharUtils`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/CharUtils.java#L36-L638), [`ClassUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ClassUtils.java.html#L52-L1885), [`JavaVersion`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/JavaVersion.java#L27-L438), [`LocaleUtils`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/LocaleUtils.java#L44-L478), [`LongRange`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/LongRange.java#L31-L122), [`ObjectUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ObjectUtils.java.html#L62-L1348), [`SerializationUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/SerializationUtils.java.html#L56-L301), [`StringUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/StringUtils.java.html#L142-L9467), [`Strings`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Strings.java.html#L32-L1478), [`SystemProperties`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/SystemProperties.java#L35-L4282), [`SystemUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/SystemUtils.java.html#L37-L2504), [`Validate`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/Validate.java.html#L52-L1346).
- `org.apache.commons.lang3.exception`: [`ExceptionUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java.html#L45-L1127).
- `org.apache.commons.lang3.function`: [`FailableBiConsumer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableBiConsumer.java#L31-L74), [`FailableConsumer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableConsumer.java#L35-L92), [`FailableRunnable`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableRunnable.java#L26-L35), [`FailableSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/function/FailableSupplier.java.html#L29-L66).
- `org.apache.commons.lang3.math`: [`NumberUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/math/NumberUtils.java.html#L34-L1700).
- `org.apache.commons.lang3.tuple`: [`ImmutablePair`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/tuple/ImmutablePair.java#L39-L203).

Incoming direct imports: `org.apache.commons.lang3`. This import-only map excludes fully qualified references without imports.

<a id="chapter-19-section-5"></a>
## Setup

Specify pattern, Locale, and TimeZone for reproducible date behavior. Defaults otherwise depend on the JVM. StopWatch is mutable; invalid start/stop/suspend transitions raise IllegalStateException.

<a id="chapter-19-section-6"></a>
## Examples

**Format the epoch in UTC.** The example supplies UTC and Locale.ROOT, rejects an unparseable string, rejects stopping an unstarted StopWatch, and measures a valid start/stop interval.

[FormatUtcExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/FormatUtcExample.java) is the complete executed program:

```java
import org.apache.commons.lang3.time.FastDateFormat;
import java.util.Date;
import java.util.Locale;
import java.util.TimeZone;
import org.apache.commons.lang3.time.StopWatch;
import java.text.ParseException;

public final class FormatUtcExample {
    public static void main(String[] args) throws Exception {
        FastDateFormat format = FastDateFormat.getInstance("yyyy-MM-dd",
            TimeZone.getTimeZone("UTC"), Locale.ROOT);
        String rendered = format.format(new Date(0));
        assert "1970-01-01".equals(rendered);
        assert format.getTimeZone().getID().equals("UTC");
        System.out.println(rendered);

        boolean invalidDate = false;
        try {
            format.parse("not-a-date");
        } catch (ParseException expected) {
            invalidDate = true;
        }
        assert invalidDate;
        StopWatch watch = new StopWatch();
        boolean invalidState = false;
        try {
            watch.stop();
        } catch (IllegalStateException expected) {
            invalidState = true;
        }
        assert invalidState;
        watch.start();
        watch.stop();
        assert !watch.getDuration().isNegative();
    }
}
```

Run the class after the compilation in chapter 1:

```powershell
java -ea -cp ".opencode/tmp/example_classes_iteration_3;.opencode/tmp/classes_iteration_3" FormatUtcExample
```

Recorded result: exit `0`, stdout `1970-01-01`. See [the execution log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_FormatUtcExample_iteration_3.log). Assertions checked the additional cases described above; this is not a benchmark.

<a id="chapter-20"></a>
# 20. Pairs and triples

<a id="chapter-20-section-1"></a>
## Overview

**Return a named pair of values.** Defines Pair and Triple abstractions with immutable and mutable variants. Pair also implements Map.Entry; tuple element names are left/right and left/middle/right. The direct package boundary is `org.apache.commons.lang3.tuple`. [src/main/java/org/apache/commons/lang3/tuple/package-info.java:L1-23](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/tuple/package-info.java#L1-L23).

<a id="chapter-20-section-2"></a>
## Architecture

Pair provides left/right access and implements Map.Entry. Triple exposes left/middle/right. Mutable and immutable implementations supply storage semantics. Comparison uses builder support; failable callbacks are additional integration points. Tuple types do not define database entities or persistence relations.

```plantuml
@startuml
component "org.apache.commons.lang3.tuple" as current
component "Java platform" as jdk
current --> jdk : platform APIs
component "org.apache.commons.lang3.builder" as p0
current --> p0 : imports CompareToBuilder
component "org.apache.commons.lang3.function" as p1
current --> p1 : imports FailableBiConsumer, FailableBiFunction
@enduml
```

```plantuml
@startuml
interface "Map.Entry<L,R>" as Entry
abstract class Pair
class ImmutablePair
class MutablePair
abstract class Triple
class ImmutableTriple
class MutableTriple
Entry <|.. Pair
Pair <|-- ImmutablePair
Pair <|-- MutablePair
Triple <|-- ImmutableTriple
Triple <|-- MutableTriple
@enduml
```

<a id="chapter-20-section-3"></a>
## API

Use the type inventory to find a contract page. It includes declared public/protected signatures, parameter and result semantics, errors, and deprecations. Inherited platform methods and anonymous/local implementation methods are not presented as outer-class API.

| Type | Responsibility | Complete contract |
|---|---|---|
| [`ImmutablePair`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/tuple/ImmutablePair.java#L39-L203) | An immutable pair consisting of two Object elements. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/tuple-ImmutablePair.md) |
| [`ImmutableTriple`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/tuple/ImmutableTriple.java#L39-L167) | An immutable triple consisting of three Object elements. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/tuple-ImmutableTriple.md) |
| [`MutablePair`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/tuple/MutablePair.java#L33-L195) | A mutable pair consisting of two Object elements. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/tuple-MutablePair.md) |
| [`MutableTriple`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/tuple/MutableTriple.java#L33-L172) | A mutable triple consisting of three Object elements. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/tuple-MutableTriple.md) |
| [`Pair`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276) | A pair consisting of two elements. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/tuple-Pair.md) |
| [`Triple`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/tuple/Triple.java#L43-L208) | A triple consisting of three elements. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/tuple-Triple.md) |

Example operations: [`tuple.Pair#of`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276); [`tuple.Pair#getLeft`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L208-L208); [`tuple.Pair#getRight`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L219-L219); [`tuple.Pair#getKey`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L194-L197); [`tuple.Pair#getValue`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L231-L234). Ambiguous overload-family links lead to the declaring type, not a guessed overload.

<a id="chapter-20-section-4"></a>
## Dependencies

Direct cross-package imports:

- `org.apache.commons.lang3.builder`: [`CompareToBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java.html#L118-L1030).
- `org.apache.commons.lang3.function`: [`FailableBiConsumer`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableBiConsumer.java#L31-L74), [`FailableBiFunction`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/function/FailableBiFunction.java#L33-L76).

Incoming direct imports: `org.apache.commons.lang3.builder`, `org.apache.commons.lang3.exception`, `org.apache.commons.lang3.time`. This import-only map excludes fully qualified references without imports.

<a id="chapter-20-section-5"></a>
## Setup

Supply elements through factories or constructors. Immutable containers do not make referenced mutable elements immutable. Choose mutable variants deliberately when updates are required.

<a id="chapter-20-section-6"></a>
## Examples

**Return a named pair of values.** Pair.of returns an immutable container; it does not make referenced mutable values immutable. Pair also provides Map.Entry key/value access.

[CreatePairExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/CreatePairExample.java) is the complete executed program:

```java
import org.apache.commons.lang3.tuple.Pair;

public final class CreatePairExample {
    public static void main(String[] args) throws Exception {
        Pair<String, Integer> item = Pair.of("count", 3);
        assert "count".equals(item.getLeft());
        assert item.getRight() == 3;
        assert "count".equals(item.getKey());
        assert item.getValue() == 3;
        System.out.println(item.getLeft() + "=" + item.getRight());
    }
}
```

Run the class after the compilation in chapter 1:

```powershell
java -ea -cp ".opencode/tmp/example_classes_iteration_3;.opencode/tmp/classes_iteration_3" CreatePairExample
```

Recorded result: exit `0`, stdout `count=3`. See [the execution log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_CreatePairExample_iteration_3.log). Assertions checked the additional cases described above; this is not a benchmark.

<a id="chapter-21"></a>
# 21. java.util extensions

<a id="chapter-21-section-1"></a>
## Overview

**Distinguish ranges from index lists.** Contains a fluent BitSet wrapper and an iterable StringTokenizer extension. The classes adapt JDK utilities rather than introducing a collection storage engine. The direct package boundary is `org.apache.commons.lang3.util`. [src/main/java/org/apache/commons/lang3/util/package-info.java:L1-23](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/util/package-info.java#L1-L23).

<a id="chapter-21-section-2"></a>
## Architecture

FluentBitSet wraps BitSet with fluent operations. IterableStringTokenizer adds iteration to a tokenizer. FluentBitSet imports root ArrayUtils and SerializationUtils, so this package depends on the core package as well as the JDK. Overloaded set methods distinguish an index list from a half-open range.

```plantuml
@startuml
component "org.apache.commons.lang3.util" as current
component "Java platform" as jdk
current --> jdk : platform APIs
component "org.apache.commons.lang3" as p0
current --> p0 : imports ArrayUtils, SerializationUtils
@enduml
```

<a id="chapter-21-section-3"></a>
## API

Use the type inventory to find a contract page. It includes declared public/protected signatures, parameter and result semantics, errors, and deprecations. Inherited platform methods and anonymous/local implementation methods are not presented as outer-class API.

| Type | Responsibility | Complete contract |
|---|---|---|
| [`FluentBitSet`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L38-L636) | A fluent BitSet with additional operations. | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/util-FluentBitSet.md) |
| [`IterableStringTokenizer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java.html#L35-L114) | A StringTokenizer that implements Iterable and conversion methods #toList() and #toStream(). | [Signatures and contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/util-IterableStringTokenizer.md) |

Example operations: [`util.FluentBitSet#set`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L38-L636); [`util.FluentBitSet#get`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L38-L636). Ambiguous overload-family links lead to the declaring type, not a guessed overload.

<a id="chapter-21-section-4"></a>
## Dependencies

Direct cross-package imports:

- `org.apache.commons.lang3`: [`ArrayUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/ArrayUtils.java.html#L61-L9848), [`SerializationUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/SerializationUtils.java.html#L56-L301).

Incoming direct imports: `org.apache.commons.lang3.exception`. This import-only map excludes fully qualified references without imports.

<a id="chapter-21-section-5"></a>
## Setup

Configure bit indexes and tokenizer delimiters through method arguments or constructors. Negative bit indexes are rejected by the bit-set API.

<a id="chapter-21-section-6"></a>
## Examples

**Distinguish ranges from index lists.** set(1, 3) selects the half-open range [1,3), so get(3) is false. Passing an explicit int array selects indexes 1 and 3. Both cases are asserted in the example.

Implementation evidence: [src/main/java/org/apache/commons/lang3/util/FluentBitSet.java:L446-489](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L446-L489).

[SetBitRangeExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/SetBitRangeExample.java) is the complete executed program:

```java
import org.apache.commons.lang3.util.FluentBitSet;

public final class SetBitRangeExample {
    public static void main(String[] args) throws Exception {
        FluentBitSet range = new FluentBitSet().set(1, 3);
        assert range.get(1);
        assert range.get(2);
        assert !range.get(3); // upper bound is exclusive
        FluentBitSet indexes = new FluentBitSet().set(new int[] {1, 3});
        assert indexes.get(1);
        assert !indexes.get(2);
        assert indexes.get(3);
        System.out.println(range.get(3) + ":" + indexes.get(3));
    }
}
```

Run the class after the compilation in chapter 1:

```powershell
java -ea -cp ".opencode/tmp/example_classes_iteration_3;.opencode/tmp/classes_iteration_3" SetBitRangeExample
```

Recorded result: exit `0`, stdout `false:true`. See [the execution log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_SetBitRangeExample_iteration_3.log). Assertions checked the additional cases described above; this is not a benchmark.

<a id="chapter-22"></a>
# 22. Configure builds and development tools

<a id="chapter-22-section-1"></a>
## Separate runtime and test dependencies

All third-party declarations in the POM dependency list have test scope. JUnit Jupiter and Pioneer support tests; EasyMock 5.6.0 and Mockito Inline support mocks. Commons Text 1.15.0 provides test/Javadoc links. JMH core and its annotation processor support benchmarks. Commons IO 2.22.0 appears as an additional Javadoc dependency, not as a production requirement.

Versions omitted locally are inherited from commons-parent. Do not invent resolved versions from the local declarations. Evidence: [pom.xml:L60-103](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/pom.xml.html#L60-L103); [pom.xml:L175-177](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/pom.xml.html#L175-L177); [pom.xml:L229-240](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/pom.xml.html#L229-L240). The manifest Automatic-Module-Name is org.apache.commons.lang3: [pom.xml:L281-298](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/pom.xml.html#L281-L298).

<a id="chapter-22-section-2"></a>
## Preserve build and profile settings

Maven without a goal invokes the configured clean/verify, RAT, Checkstyle, binary comparison, SpotBugs, PMD, and Javadoc chain. Explicit goals select narrower tasks. Source encoding is ISO-8859-1; reporting uses UTF-8. PMD and SpotBugs rules live under src/conf; Checkstyle resources and suppression rules are under src/site/resources/checkstyle. Assembly descriptors define source and binary distributions.

Evidence: [pom.xml:L117-127](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/pom.xml.html#L117-L127); [pom.xml:L179-324](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/pom.xml.html#L179-L324). The java8 profile changes the SpotBugs filter and omits Javadoc from its default goal. java9+ opens selected java.base packages for reflective tests. java15 excludes one parser test; java-21-up enables dynamic agent loading; java-25-up changes coverage configuration. These are build/test settings, not blanket runtime requirements for consumers.

The argLine composition joins heapSize, extraArgs, systemProperties, and agentArgs. Preserve it when customizing tests. largeheap sets a heap value and test.large.heap. setup-checkout invokes SVN at pre-site if site-content is missing. See [pom.xml:L433-611](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/pom.xml.html#L433-L611).

<a id="chapter-22-section-3"></a>
## Select focused benchmark work

The benchmark profile compiles benchmark sources, skips ordinary tests, and runs JMH during the test phase. The selector chooses benchmark classes, and results go under target/jmh-result.${benchmark}.json. This command is a usage instruction; no JMH run was performed here.

```bash
mvn -Pbenchmark test -Dbenchmark=org.apache.commons.lang3.StringUtilsJoinBenchmark
```

Sources: [pom.xml:L555-603](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/pom.xml.html#L555-L603); [src/test/java/org/apache/commons/lang3/StringUtilsJoinBenchmark.java:L1-645](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/test/java/org/apache/commons/lang3/StringUtilsJoinBenchmark.java#L1-L645). The checked-in CI matrix covers Ubuntu, Windows, macOS, and several JDK versions, with Java 28-ea experimental on Ubuntu. Read [.github/workflows/maven.yml:L27-59](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/.github/workflows/maven.yml.html#L27-L59) for exact entries rather than treating this example run as CI equivalence.

<a id="chapter-23"></a>
# 23. Manage state and extension contracts

<a id="chapter-23-section-1"></a>
## Distinguish value and container state

Pair and Triple name element positions. Range stores inclusive bounds and a comparison policy. Fraction represents numerator/denominator arithmetic. Container immutability does not make a referenced object immutable. Builders, mutable wrappers, listeners, memoizers, and StopWatch have different per-instance state and threading rules.

Evidence: [`Pair`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276); [`Triple`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/tuple/Triple.java#L43-L208); [`Range`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/Range.java#L41-L675); [`Fraction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/math/Fraction.java.html#L38-L971); [`StopWatch`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/time/StopWatch.java.html#L74-L842).

<a id="chapter-23-section-2"></a>
## Attach useful failure context

Contexted exceptions delegate diagnostic entries to an ExceptionContext. DefaultExceptionContext stores label-value entries in list-like form, allowing repeated labels. Context serialization depends on serializable values. The entity-style diagram below describes Java containment only, not a database schema.

```plantuml
@startuml
entity ContextedException as failure
entity DefaultExceptionContext as context
entity "Label/value entry" as entry
failure --> context : context operations
context ||--o{ entry : contains
@enduml
```

Sources: [`ContextedException`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L88-L256); [`DefaultExceptionContext`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/exception/DefaultExceptionContext.java#L42-L150); [`ExceptionContext`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/exception/ExceptionContext.java#L36-L103).

<a id="chapter-23-section-3"></a>
## Extend through Java interfaces

Implement ConcurrentInitializer for a custom initializer or Computable for a calculation. Choose ToStringStyle for rendering policies, use failable callbacks for checked failures, or override the listener handler-creation hook. FormatFactory is a legacy formatting extension point. These are interfaces, callbacks, and subclass hooks, not a plugin gateway.

Sources: [`ConcurrentInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/concurrent/ConcurrentInitializer.java.html#L43-L45); [`Computable`](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/Computable.java#L37-L49); [`ToStringStyle`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/builder/ToStringStyle.java.html#L75-L2614); [`event.EventListenerSupport#createInvocationHandler`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java.html#L256-L258); [`FormatFactory`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/FormatFactory.java.html#L30-L43). Protected members are included in contract pages; methods inside anonymous implementations are excluded from the outer API.

<a id="chapter-23-section-4"></a>
## Trace the blank-input decision

StringUtils.isBlank returns true for zero length, then scans nonempty input with Character.isWhitespace. It returns false at the first non-whitespace character. This explains the null/empty/whitespace cases in the normalization example; it is not a universal null policy for every utility.

```plantuml
@startuml
start
if (input length is zero?) then (yes)
  :return true;
  stop
else (no)
  while (characters remain?) is (yes)
    if (character is not whitespace?) then (yes)
      :return false;
      stop
    endif
  endwhile (no)
  :return true;
  stop
endif
@enduml
```

Source: [src/main/java/org/apache/commons/lang3/StringUtils.java:L3607-3615](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/StringUtils.java.html#L3607-L3615). Prefer the selected method's documented preconditions over assumptions based on another helper's name.

<a id="chapter-24"></a>
# 24. Troubleshoot surprising behavior

<a id="chapter-24-section-1"></a>
## Recheck overload and state boundaries

For FluentBitSet, two int arguments select a half-open range; an explicit int array selects indexes. For StopWatch, invalid transitions raise IllegalStateException. MutableInt operations are not atomic. The executed examples cover each of these boundaries, but cannot establish a general concurrency guarantee.

Sources: [src/main/java/org/apache/commons/lang3/util/FluentBitSet.java:L446-489](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L446-L489); [src/main/java/org/apache/commons/lang3/time/StopWatch.java:L752-768](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/time/StopWatch.java.html#L752-L768); [src/main/java/org/apache/commons/lang3/mutable/MutableInt.java:L277-290](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/mutable/MutableInt.java.html#L277-L290).

<a id="chapter-24-section-2"></a>
## Choose cache retry behavior

Memoizer is a class implementing Computable, not an interface declaration. It stores futures per argument and has no bound or eviction interface. By default, failed computations remain cached. Enabling recalculate removes a failed entry before propagating its failure, allowing a later call to retry. The example verifies a transient failure followed by a successful retry.

Source: [src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java:L29-55](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L29-L55); [src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java:L132-169](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L132-L169). Do not use unrestricted key spaces without considering retained memory. Benchmark actual work before claiming an optimization.

<a id="chapter-24-section-3"></a>
## Diagnose JVM and date differences

For reflective-test access failures, inspect java9+ extraArgs and argLine. For agent loading, inspect java-21-up agentArgs. Missing methods are a different problem from access control. Date output should use explicit Locale and TimeZone when reproducibility matters.

Evidence: [pom.xml:L489-543](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/pom.xml.html#L489-L543); [`FastDateFormat`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/time/FastDateFormat.java.html#L91-L666). Official background: [JDK 21 reflection](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/reflect/package-summary.html) and [SecureRandom](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/security/SecureRandom.html). RandomUtils distinguishes secure, secureStrong, and insecure generator choices; its strong generator follows the securerandom.strongAlgorithms Security property. See [src/main/java/org/apache/commons/lang3/RandomUtils.java:L28-54](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/RandomUtils.java.html#L28-L54).

<a id="chapter-24-section-4"></a>
## Plan dependency and API migration

If a snapshot cannot resolve, distinguish the source coordinate from available published artifacts. For Javadoc failures, note the Windows compatibility comment and Java-8 default-goal exception. Site generation may need SVN/network access. These build concerns are separate from application runtime configuration.

Sources: [pom.xml:L111-127](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/pom.xml.html#L111-L127); [pom.xml:L433-487](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/pom.xml.html#L433-L487); [src/site/xdoc/building.xml:L46-59](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/src/site/xdoc/building.xml#L46-L59). Deprecated text and translation packages direct new work to [Commons Text](https://commons.apache.org/proper/commons-text/). Review replacement signatures rather than substituting names blindly: [src/main/java/org/apache/commons/lang3/text/package-info.java:L1-35](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/package-info.java.html#L1-L35); [src/main/java/org/apache/commons/lang3/text/translate/package-info.java:L1-31](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/main/java/org/apache/commons/lang3/text/translate/package-info.java.html#L1-L31). Historical compatibility notes remain in [src/site/xdoc/upgradeto3_0.xml:L1-174](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/source/2de9ee419f14136db5dd95153abd39fa55787231/src/site/xdoc/upgradeto3_0.xml.html#L1-L174).

<a id="chapter-25"></a>
# 25. Reference, results, and provenance

<a id="chapter-25-section-1"></a>
## Inspect the recorded results

The library compilation and example compilation both completed with exit code 0. The table records the 18 Java processes launched with assertions enabled. JDK 21.0.6 executed bytecode compiled with --release 8; this does not demonstrate execution on a Java 8 runtime. The runner did not invoke Maven or the project test suite.

| Example class | Exit | Recorded stdout | Evidence |
|---|---:|---|---|
| AdaptCheckedFunctionExample | 0 | `java.lang.String` | [Log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_AdaptCheckedFunctionExample_iteration_3.log) |
| AddFractionsExample | 0 | `1/1` | [Log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_AddFractionsExample_iteration_3.log) |
| CompareValuesExample | 0 | `true` | [Log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_CompareValuesExample_iteration_3.log) |
| CreatePairExample | 0 | `count=3` | [Log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_CreatePairExample_iteration_3.log) |
| DispatchEventExample | 0 | `2` | [Log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_DispatchEventExample_iteration_3.log) |
| FormatUtcExample | 0 | `1970-01-01` | [Log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_FormatUtcExample_iteration_3.log) |
| InspectCauseExample | 0 | `bad value` | [Log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_InspectCauseExample_iteration_3.log) |
| InvokeMethodExample | 0 | `ello` | [Log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_InvokeMethodExample_iteration_3.log) |
| LockObjectExample | 0 | `entry` | [Log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_LockObjectExample_iteration_3.log) |
| MemoizeResultExample | 0 | `1` | [Log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_MemoizeResultExample_iteration_3.log) |
| NormalizeInputExample | 0 | `Ada` | [Log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_NormalizeInputExample_iteration_3.log) |
| ProcessorExample | 0 | `true` | [Log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_ProcessorExample_iteration_3.log) |
| RenderObjectExample | 0 | `true` | [Log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_RenderObjectExample_iteration_3.log) |
| SetBitRangeExample | 0 | `false:true` | [Log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_SetBitRangeExample_iteration_3.log) |
| StreamCollectionExample | 0 | `2:0` | [Log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_StreamCollectionExample_iteration_3.log) |
| SubstituteMapExample | 0 | `Hello Ada` | [Log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_SubstituteMapExample_iteration_3.log) |
| TranslateLookupExample | 0 | `b` | [Log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_TranslateLookupExample_iteration_3.log) |
| UpdateCounterExample | 0 | `5` | [Log](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/example_UpdateCounterExample_iteration_3.log) |

The complete command/stdout/stderr record is [execution_results_iteration_3.json](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/execution_results_iteration_3.json). The fixture programs check selected success and failure cases only. No test-coverage percentage, quality score, performance number, or PlantUML rendering claim is derived from these runs.

<a id="chapter-25-section-2"></a>
## Locate the full contract reference

The [reference index](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/index.md) covers every analyzed main Java file. Exported types link to extracted contract pages. Private helpers and package documentation link directly to source. Signatures are contract notation, not standalone programs; preserved illustrative Javadoc expressions remain text rather than claimed runnable Java.

The three nested Builder descriptions and the Memoizer classification are corrected using declarations and method bodies. Comment text is not treated as stronger evidence than implementation. Name resolution uses lexical scope, fully qualified types, and imports; unresolved external names are not linked to unrelated local types.

<a id="chapter-25-section-3"></a>
## Inspect generation artifacts

The [documentation plan](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/documentation_structure.json) maps chapters and reference pages to source files. [Java insights](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/code_insights.json) retains declaration-only AST evidence and coordinates. [repository structure](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/repository_structure.json) retains the supplied utility's depth-5 result and file inventory.

The architectural package array stays in [code_blocks.json](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/code_blocks.json); the separate document-fence index is [document_code_blocks_iteration_3.json](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/document_code_blocks_iteration_3.json). This avoids the earlier collision between incompatible JSON schemas. License and notices remain authoritative: [LICENSE.txt:L1-202](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/LICENSE.txt#L1-L202); [NOTICE.txt:L1-5](https://github.com/apache/commons-lang/blob/30975d5750c33b38b6bf19d7c2d129360416fff5/NOTICE.txt#L1-L5).
