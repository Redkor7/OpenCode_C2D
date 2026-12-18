# Table of contents

- [1. Choose a workflow before choosing a utility](#chapter-1)
- [2. Install the snapshot and execute a complete example](#chapter-2)
- [3. Map packages to state, extension points and build inputs](#chapter-3)
- [4. Validate and transform everyday Java values](#chapter-4)
  - [Overview](#module-4-1)
    - [Decide when to validate and transform everyday Java values](#module-4-1-task)
  - [Architecture](#module-4-2)
    - [Trace state and responsibility for value checking and transformation](#module-4-2-task)
  - [Public API](#module-4-3)
    - [Select the precise component and overload for value checking and transformation](#module-4-3-task)
  - [Dependencies](#module-4-4)
    - [Trace helper packages and callers involved in value checking and transformation](#module-4-4-task)
  - [Configuration](#module-4-5)
    - [Configure value checking and transformation with explicit arguments and options](#module-4-5-task)
  - [Usage Examples](#module-4-6)
    - [Check observable value checking and transformation results against runnable code](#module-4-6-task)
- [5. Classify the JVM without assuming the host architecture](#chapter-5)
  - [Overview](#module-5-1)
    - [Decide when to classify the JVM without assuming the host architecture](#module-5-1-task)
  - [Architecture](#module-5-2)
    - [Trace state and responsibility for JVM processor lookup](#module-5-2-task)
  - [Public API](#module-5-3)
    - [Select the precise component and overload for JVM processor lookup](#module-5-3-task)
  - [Dependencies](#module-5-4)
    - [Trace helper packages and callers involved in JVM processor lookup](#module-5-4-task)
  - [Configuration](#module-5-5)
    - [Configure JVM processor lookup with explicit arguments and options](#module-5-5-task)
  - [Usage Examples](#module-5-6)
    - [Check observable JVM processor lookup results against runnable code](#module-5-6-task)
- [6. Keep equality, hashing and representation consistent](#chapter-6)
  - [Overview](#module-6-1)
    - [Decide when to keep equality, hashing and representation consistent](#module-6-1-task)
  - [Architecture](#module-6-2)
    - [Trace state and responsibility for object-method field and style selection](#module-6-2-task)
  - [Public API](#module-6-3)
    - [Select the precise component and overload for object-method field and style selection](#module-6-3-task)
  - [Dependencies](#module-6-4)
    - [Trace helper packages and callers involved in object-method field and style selection](#module-6-4-task)
  - [Configuration](#module-6-5)
    - [Configure object-method field and style selection with explicit arguments and options](#module-6-5-task)
  - [Usage Examples](#module-6-6)
    - [Check observable object-method field and style selection results against runnable code](#module-6-6-task)
- [7. Turn comparison results into business predicates](#chapter-7)
  - [Overview](#module-7-1)
    - [Decide when to turn comparison results into business predicates](#module-7-1-task)
  - [Architecture](#module-7-2)
    - [Trace state and responsibility for comparison predicates](#module-7-2-task)
  - [Public API](#module-7-3)
    - [Select the precise component and overload for comparison predicates](#module-7-3-task)
  - [Dependencies](#module-7-4)
    - [Trace helper packages and callers involved in comparison predicates](#module-7-4-task)
  - [Configuration](#module-7-5)
    - [Configure comparison predicates with explicit arguments and options](#module-7-5-task)
  - [Usage Examples](#module-7-6)
    - [Check observable comparison predicates results against runnable code](#module-7-6-task)
- [8. Choose initialization, retry and accounting policies](#chapter-8)
  - [Overview](#module-8-1)
    - [Decide when to choose initialization, retry and accounting policies](#module-8-1-task)
  - [Architecture](#module-8-2)
    - [Trace state and responsibility for shared computations and initialization](#module-8-2-task)
  - [Public API](#module-8-3)
    - [Select the precise component and overload for shared computations and initialization](#module-8-3-task)
  - [Dependencies](#module-8-4)
    - [Trace helper packages and callers involved in shared computations and initialization](#module-8-4-task)
  - [Configuration](#module-8-5)
    - [Configure shared computations and initialization with explicit arguments and options](#module-8-5-task)
  - [Usage Examples](#module-8-6)
    - [Check observable shared computations and initialization results against runnable code](#module-8-6-task)
- [9. Guard read and write callbacks without leaking state](#chapter-9)
  - [Overview](#module-9-1)
    - [Decide when to guard read and write callbacks without leaking state](#module-9-1-task)
  - [Architecture](#module-9-2)
    - [Trace state and responsibility for guarded object callbacks](#module-9-2-task)
  - [Public API](#module-9-3)
    - [Select the precise component and overload for guarded object callbacks](#module-9-3-task)
  - [Dependencies](#module-9-4)
    - [Trace helper packages and callers involved in guarded object callbacks](#module-9-4-task)
  - [Configuration](#module-9-5)
    - [Configure guarded object callbacks with explicit arguments and options](#module-9-5-task)
  - [Usage Examples](#module-9-6)
    - [Check observable guarded object callbacks results against runnable code](#module-9-6-task)
- [10. Dispatch typed events and plan for listener failures](#chapter-10)
  - [Overview](#module-10-1)
    - [Decide when to dispatch typed events and plan for listener failures](#module-10-1-task)
  - [Architecture](#module-10-2)
    - [Trace state and responsibility for listener registration and dispatch](#module-10-2-task)
  - [Public API](#module-10-3)
    - [Select the precise component and overload for listener registration and dispatch](#module-10-3-task)
  - [Dependencies](#module-10-4)
    - [Trace helper packages and callers involved in listener registration and dispatch](#module-10-4-task)
  - [Configuration](#module-10-5)
    - [Configure listener registration and dispatch with explicit arguments and options](#module-10-5-task)
  - [Usage Examples](#module-10-6)
    - [Check observable listener registration and dispatch results against runnable code](#module-10-6-task)
- [11. Preserve failure meaning while adding diagnostic context](#chapter-11)
  - [Overview](#module-11-1)
    - [Decide when to preserve failure meaning while adding diagnostic context](#module-11-1-task)
  - [Architecture](#module-11-2)
    - [Trace state and responsibility for throwable inspection and diagnostic context](#module-11-2-task)
  - [Public API](#module-11-3)
    - [Select the precise component and overload for throwable inspection and diagnostic context](#module-11-3-task)
  - [Dependencies](#module-11-4)
    - [Trace helper packages and callers involved in throwable inspection and diagnostic context](#module-11-4-task)
  - [Configuration](#module-11-5)
    - [Configure throwable inspection and diagnostic context with explicit arguments and options](#module-11-5-task)
  - [Usage Examples](#module-11-6)
    - [Check observable throwable inspection and diagnostic context results against runnable code](#module-11-6-task)
- [12. Adapt checked-exception callbacks deliberately](#chapter-12)
  - [Overview](#module-12-1)
    - [Decide when to adapt checked-exception callbacks deliberately](#module-12-1-task)
  - [Architecture](#module-12-2)
    - [Trace state and responsibility for failable callback adaptation](#module-12-2-task)
  - [Public API](#module-12-3)
    - [Select the precise component and overload for failable callback adaptation](#module-12-3-task)
  - [Dependencies](#module-12-4)
    - [Trace helper packages and callers involved in failable callback adaptation](#module-12-4-task)
  - [Configuration](#module-12-5)
    - [Configure failable callback adaptation with explicit arguments and options](#module-12-5-task)
  - [Usage Examples](#module-12-6)
    - [Check observable failable callback adaptation results against runnable code](#module-12-6-task)
- [13. Choose strict parsing, defaults or rational arithmetic](#chapter-13)
  - [Overview](#module-13-1)
    - [Decide when to choose strict parsing, defaults or rational arithmetic](#module-13-1-task)
  - [Architecture](#module-13-2)
    - [Trace state and responsibility for numeric parsing and rational arithmetic](#module-13-2-task)
  - [Public API](#module-13-3)
    - [Select the precise component and overload for numeric parsing and rational arithmetic](#module-13-3-task)
  - [Dependencies](#module-13-4)
    - [Trace helper packages and callers involved in numeric parsing and rational arithmetic](#module-13-4-task)
  - [Configuration](#module-13-5)
    - [Configure numeric parsing and rational arithmetic with explicit arguments and options](#module-13-5-task)
  - [Usage Examples](#module-13-6)
    - [Check observable numeric parsing and rational arithmetic results against runnable code](#module-13-6-task)
- [14. Change a wrapped value without assuming atomicity](#chapter-14)
  - [Overview](#module-14-1)
    - [Decide when to change a wrapped value without assuming atomicity](#module-14-1-task)
  - [Architecture](#module-14-2)
    - [Trace state and responsibility for mutable wrapper ownership](#module-14-2-task)
  - [Public API](#module-14-3)
    - [Select the precise component and overload for mutable wrapper ownership](#module-14-3-task)
  - [Dependencies](#module-14-4)
    - [Trace helper packages and callers involved in mutable wrapper ownership](#module-14-4-task)
  - [Configuration](#module-14-5)
    - [Configure mutable wrapper ownership with explicit arguments and options](#module-14-5-task)
  - [Usage Examples](#module-14-6)
    - [Check observable mutable wrapper ownership results against runnable code](#module-14-6-task)
- [15. Resolve members and generic types under JVM access rules](#chapter-15)
  - [Overview](#module-15-1)
    - [Decide when to resolve members and generic types under JVM access rules](#module-15-1-task)
  - [Architecture](#module-15-2)
    - [Trace state and responsibility for reflective member and generic type lookup](#module-15-2-task)
  - [Public API](#module-15-3)
    - [Select the precise component and overload for reflective member and generic type lookup](#module-15-3-task)
  - [Dependencies](#module-15-4)
    - [Trace helper packages and callers involved in reflective member and generic type lookup](#module-15-4-task)
  - [Configuration](#module-15-5)
    - [Configure reflective member and generic type lookup with explicit arguments and options](#module-15-5-task)
  - [Usage Examples](#module-15-6)
    - [Check observable reflective member and generic type lookup results against runnable code](#module-15-6-task)
- [16. Collect streams with explicit delimiter and lifecycle choices](#chapter-16)
  - [Overview](#module-16-1)
    - [Decide when to collect streams with explicit delimiter and lifecycle choices](#module-16-1-task)
  - [Architecture](#module-16-2)
    - [Trace state and responsibility for stream sources and collector selection](#module-16-2-task)
  - [Public API](#module-16-3)
    - [Select the precise component and overload for stream sources and collector selection](#module-16-3-task)
  - [Dependencies](#module-16-4)
    - [Trace helper packages and callers involved in stream sources and collector selection](#module-16-4-task)
  - [Configuration](#module-16-5)
    - [Configure stream sources and collector selection with explicit arguments and options](#module-16-5-task)
  - [Usage Examples](#module-16-6)
    - [Check observable stream sources and collector selection results against runnable code](#module-16-6-task)
- [17. Maintain legacy substitution and tokenization safely](#chapter-17)
  - [Overview](#module-17-1)
    - [Decide when to maintain legacy substitution and tokenization safely](#module-17-1-task)
  - [Architecture](#module-17-2)
    - [Trace state and responsibility for legacy substitution and tokenization](#module-17-2-task)
  - [Public API](#module-17-3)
    - [Select the precise component and overload for legacy substitution and tokenization](#module-17-3-task)
  - [Dependencies](#module-17-4)
    - [Trace helper packages and callers involved in legacy substitution and tokenization](#module-17-4-task)
  - [Configuration](#module-17-5)
    - [Configure legacy substitution and tokenization with explicit arguments and options](#module-17-5-task)
  - [Usage Examples](#module-17-6)
    - [Check observable legacy substitution and tokenization results against runnable code](#module-17-6-task)
- [18. Count consumed code points in legacy translation](#chapter-18)
  - [Overview](#module-18-1)
    - [Decide when to count consumed code points in legacy translation](#module-18-1-task)
  - [Architecture](#module-18-2)
    - [Trace state and responsibility for legacy translation consumption](#module-18-2-task)
  - [Public API](#module-18-3)
    - [Select the precise component and overload for legacy translation consumption](#module-18-3-task)
  - [Dependencies](#module-18-4)
    - [Trace helper packages and callers involved in legacy translation consumption](#module-18-4-task)
  - [Configuration](#module-18-5)
    - [Configure legacy translation consumption with explicit arguments and options](#module-18-5-task)
  - [Usage Examples](#module-18-6)
    - [Check observable legacy translation consumption results against runnable code](#module-18-6-task)
- [19. Separate deterministic date formatting from stopwatch state](#chapter-19)
  - [Overview](#module-19-1)
    - [Decide when to separate deterministic date formatting from stopwatch state](#module-19-1-task)
  - [Architecture](#module-19-2)
    - [Trace state and responsibility for date formatting and stopwatch state](#module-19-2-task)
  - [Public API](#module-19-3)
    - [Select the precise component and overload for date formatting and stopwatch state](#module-19-3-task)
  - [Dependencies](#module-19-4)
    - [Trace helper packages and callers involved in date formatting and stopwatch state](#module-19-4-task)
  - [Configuration](#module-19-5)
    - [Configure date formatting and stopwatch state with explicit arguments and options](#module-19-5-task)
  - [Usage Examples](#module-19-6)
    - [Check observable date formatting and stopwatch state results against runnable code](#module-19-6-task)
- [20. Return associated values without hiding element mutability](#chapter-20)
  - [Overview](#module-20-1)
    - [Decide when to return associated values without hiding element mutability](#module-20-1-task)
  - [Architecture](#module-20-2)
    - [Trace state and responsibility for tuple element ownership](#module-20-2-task)
  - [Public API](#module-20-3)
    - [Select the precise component and overload for tuple element ownership](#module-20-3-task)
  - [Dependencies](#module-20-4)
    - [Trace helper packages and callers involved in tuple element ownership](#module-20-4-task)
  - [Configuration](#module-20-5)
    - [Configure tuple element ownership with explicit arguments and options](#module-20-5-task)
  - [Usage Examples](#module-20-6)
    - [Check observable tuple element ownership results against runnable code](#module-20-6-task)
- [21. Handle mutable backing bits and consumed tokenizer state](#chapter-21)
  - [Overview](#module-21-1)
    - [Decide when to handle mutable backing bits and consumed tokenizer state](#module-21-1-task)
  - [Architecture](#module-21-2)
    - [Trace state and responsibility for backing bits and tokenizer consumption](#module-21-2-task)
  - [Public API](#module-21-3)
    - [Select the precise component and overload for backing bits and tokenizer consumption](#module-21-3-task)
  - [Dependencies](#module-21-4)
    - [Trace helper packages and callers involved in backing bits and tokenizer consumption](#module-21-4-task)
  - [Configuration](#module-21-5)
    - [Configure backing bits and tokenizer consumption with explicit arguments and options](#module-21-5-task)
  - [Usage Examples](#module-21-6)
    - [Check observable backing bits and tokenizer consumption results against runnable code](#module-21-6-task)
- [22. Run the right build checks and inspect their configuration](#chapter-22)
  - [Match the Maven invocation to the intended outcome](#task-22-1)
  - [Separate production dependencies from test and publishing tools](#task-22-2)
  - [Find the profile or rule responsible for a build difference](#task-22-3)
  - [Read CI and repository rules without assuming successful jobs](#task-22-4)
- [23. Exercise failure paths before integrating shared state](#chapter-23)
  - [Verify cumulative thresholds, reset and overflow protection](#task-23-1)
  - [Verify that a listener failure can prevent later delivery](#task-23-2)
  - [Reject an invalid stopwatch transition and reset explicitly](#task-23-3)
  - [Observe mutation through an escaped backing BitSet](#task-23-4)
  - [Follow task results, listener calls and tuple references](#task-23-5)
  - [Diagnose compatibility and build failures using exact evidence](#task-23-6)
- [24. Use local evidence and published specifications together](#chapter-24)
  - [Navigate from the task guide to exact declaration contracts](#task-24-1)
  - [Consult authoritative specifications without confusing releases](#task-24-2)
  - [Interpret validation results at their actual scope](#task-24-3)

<a id="chapter-1"></a>
# 1. Choose a workflow before choosing a utility

Apache Commons Lang supplements JDK language and related APIs. This checkout is **3.22.0-SNAPSHOT**, targets **Java 8** and inherits **commons-parent 107**: [pom.xml:L22-44](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L22-L44) and [pom.xml:L122-127](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L122-L127).
It is a Java library, not an HTTP service; public entry points are Java types/methods.

| What you need to do | Read | Decision to make |
|---|---|---|
| Test strings or validate an argument | [Core values](#chapter-4) | A null-tolerant test is not a throwing validation rule |
| Implement object methods consistently | [Builders](#chapter-6) | Explicit fields versus reflection |
| Share a computation or initialize a value | [Concurrency](#chapter-8) | Failure caching, retry and executor ownership |
| Guard callbacks or deliver events | [Locks](#chapter-9), [listeners](#chapter-10) | Mutable state escape and failure propagation |
| Parse numeric input | [Math](#chapter-13) | Strict parse versus explicit default |
| Join stream elements | [Streams](#chapter-16) | Delimiter-free versus delimiter-taking overload |
| Maintain old escaping code | [Legacy translation](#chapter-18) | Input code points consumed versus replacement text |
| Format dates or time work | [Time](#chapter-19) | Explicit locale/zone versus mutable stopwatch state |
| Return multiple values or wrap mutable state | [Tuples](#chapter-20), [util](#chapter-21) | Slot immutability versus referenced/backing-state mutability |

Each package chapter has the same six module headings, but its decision guidance and examples are task-specific.
Complete declarations live in bounded, separately linked references rather than in this guide.
The [official project overview](https://commons.apache.org/proper/commons-lang/) and [published API index](https://commons.apache.org/proper/commons-lang/apidocs/) are useful external navigation; this local snapshot's source is the authority for exact signatures and line ranges.

<a id="chapter-2"></a>
# 2. Install the snapshot and execute a complete example

Use a JDK and Maven for the normal build. The child POM sets the Java target, but does not independently pin Maven itself.
From the repository root:

```bash
mvn package
mvn install
```

Packaging writes under target; installation makes the snapshot available to other local Maven projects. These are instructions, not a claim that Maven ran in this documentation assignment.
See [src/site/xdoc/building.xml:L46-55](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/xdoc/building.xml#L46-L55) and the [authoritative Maven lifecycle guide](https://maven.apache.org/guides/introduction/introduction-to-the-lifecycle.html).

After local installation, a consuming POM can use the checkout's exact coordinates:

```xml
<dependency>
  <groupId>org.apache.commons</groupId>
  <artifactId>commons-lang3</artifactId>
  <version>3.22.0-SNAPSHOT</version>
</dependency>
```

For a remote dependency, choose an available published release instead of assuming this snapshot is published.
Coordinate evidence: [pom.xml:L22-30](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L22-L30).
The JAR advertises automatic module name org.apache.commons.lang3: [pom.xml:L139-145](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L139-L145) and [pom.xml:L282-297](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L282-L297).

All Java fences below are complete runnable classes with expected output. Declaration excerpts in the API references are explicitly non-runnable.
For example, after packaging:

```bash
javac -cp target/commons-lang3-3.22.0-SNAPSHOT.jar -d .opencode/tmp/example-classes .opencode/examples_iteration_3/CoreValuesExample.java
java -cp "target/commons-lang3-3.22.0-SNAPSHOT.jar;.opencode/tmp/example-classes" CoreValuesExample
```

The classpath above uses the Windows semicolon; use a colon on Unix-like systems.
The first example prints true on two separate lines.
Source files and expected output are included beside each task; [verification](#chapter-24) distinguishes direct compiler checks from unrun Maven tests.

**Link convention for both saved locations:** source, example and generated-reference links use absolute file URIs into this checkout, so copying this guide between .opencode and .opencode/tmp does not change their target.
Open those local links in a desktop viewer/editor that permits file links; security-restricted web renderers may require opening the displayed target in the local editor instead. Published project/JDK links use HTTPS.

<a id="chapter-3"></a>
# 3. Map packages to state, extension points and build inputs

One Maven artifact contains eighteen Java package-level logical modules, not Maven submodules.
Root utilities supply many static operations; specialized packages introduce builders, callbacks, listeners, guarded state, containers and lifecycle-sensitive objects.
Private/package-private implementations are not compatibility promises. Protected reference entries are subclass hooks; inherited members are not duplicated.
Evidence: [src/main/java/org/apache/commons/lang3/package-info.java:L19-35](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/package-info.java#L19-L35).

| Location | Responsibility |
|---|---|
| src/main/java/org/apache/commons/lang3 | Production utilities and the modules below |
| src/test/java and src/test/resources | Unit tests, benchmarks, fixtures, policy and recorded data |
| src/conf | PMD, SpotBugs and import-control configuration |
| src/site | Site guides/navigation, Checkstyle and release/upgrade material |
| src/changes and src/assembly | Change/release-note inputs and distribution descriptors |
| src/media | Artwork |
| .github/workflows | Build and security automation |
| pom.xml, .asf.yaml, Git configuration | Build/report/release settings and repository administration |
| LICENSE.txt and NOTICE.txt | License and attribution |
| .opencode | Generated documentation/examples/evidence, not production code |

```plantuml
@startuml
package "Application" as app
package "Root utilities" as core
package "builder" as builder
package "concurrent" as concurrent
package "function" as function
package "stream" as stream
package "JDK" as jdk
app --> core : value operations
app --> builder : object-method calculations
app --> concurrent : state and initialization
concurrent --> function : callbacks
stream --> function : failable callbacks
core --> jdk
builder --> jdk
concurrent --> jdk
@enduml
```

These are API/import relationships, not deployment services or database entities.
The child POM's direct dependencies are test-scoped: [pom.xml:L60-103](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L60-L103).
Module dependency notes use explicit imports; same-package or fully qualified references need not appear as import edges.
Extend documented interfaces/builders/styles or protected hooks instead of depending on private caches.

<a id="chapter-4"></a>
# 4. Validate and transform everyday Java values



<a id="module-4-1"></a>
## Overview

<a id="module-4-1-task"></a>
### Decide when to validate and transform everyday Java values

**Package:** `org.apache.commons.lang3`.

Start with string checks, array operations, object defaults or argument validation; use the range types here when values have inclusive bounds.

**Decision constraint:** Distinguish a null-tolerant test from a validation method that deliberately throws. Choose random-generator security explicitly; do not infer it from the class name.

Package contract: [src/main/java/org/apache/commons/lang3/package-info.java:L18-160](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/package-info.java#L18-L160). [Published package reference](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/package-summary.html).

<a id="module-4-2"></a>
## Architecture

<a id="module-4-2-task"></a>
### Trace state and responsibility for value checking and transformation

Most entry points are static utility calls. Configurable Strings/random objects, ranges and bit fields also have instance contracts; static does not mean every returned value is immutable.

```plantuml
@startuml
package "org.apache.commons.lang3" {
  class "StringUtils" as type0
  class "Range" as type1
}
@enduml
```

Declarations shown: [`StringUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/StringUtils.java#L142-L9467), [`Range`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/Range.java#L41-L675).

<a id="module-4-3"></a>
## Public API

<a id="module-4-3-task"></a>
### Select the precise component and overload for value checking and transformation

| Component | Responsibility and complete declared reference |
|---|---|
| [`AnnotationUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/AnnotationUtils.java#L53-L424) | Helper methods for working with `Annotation` instances. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/AnnotationUtils/index.md) |
| [`AppendableJoiner`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/AppendableJoiner.java#L84-L313) | Joins an array or `Iterable` into an existing `Appendable` like a `StringBuilder`; with the goal for call sites to avoid creating intermediary Strings. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/AppendableJoiner/index.md) |
| [`ArchUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ArchUtils.java#L33-L149) | Provides methods for identifying the architecture of the current JVM based on the `"os.arch"` system property. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/ArchUtils/index.md) |
| [`ArrayFill`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ArrayFill.java#L30-L275) | Fills and returns arrays in the fluent style. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/ArrayFill/index.md) |
| [`ArraySorter`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ArraySorter.java#L29-L171) | Sorts and returns arrays in the fluent style. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/ArraySorter/index.md) |
| [`ArrayUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ArrayUtils.java#L61-L9848) | Operations on arrays, primitive arrays (like `int[]`) and primitive wrapper arrays (like `Integer[]`). [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/ArrayUtils/index.md) |
| [`AutoCloseables`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/AutoCloseables.java#L35-L146) | Static operations on `AutoCloseable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/AutoCloseables/index.md) |
| [`BitField`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/BitField.java#L73-L455) | Supports operations on bit-mapped fields. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/BitField/index.md) |
| [`BooleanUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/BooleanUtils.java#L41-L1258) | Operations on boolean primitives and Boolean objects. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/BooleanUtils/index.md) |
| [`CharEncoding`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/CharEncoding.java#L44-L138) | Character encoding names required of every implementation of the Java platform. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/CharEncoding/index.md) |
| [`CharSequenceUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/CharSequenceUtils.java#L26-L461) | Operations on `CharSequence` that are `null` safe. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/CharSequenceUtils/index.md) |
| [`CharSet`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/CharSet.java#L40-L328) | A set of characters. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/CharSet/index.md) |
| [`CharSetUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/CharSetUtils.java#L37-L257) | Operations on [`CharSet`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/CharSet.java#L40-L328) instances. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/CharSetUtils/index.md) |
| [`CharUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/CharUtils.java#L36-L638) | Operations on char primitives and Character objects. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/CharUtils/index.md) |
| [`ClassLoaderUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ClassLoaderUtils.java#L30-L90) | Helps work with `ClassLoader`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/ClassLoaderUtils/index.md) |
| [`ClassPathUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ClassPathUtils.java#L31-L213) | Builds classpath resource names and paths relative to a class or package. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/ClassPathUtils/index.md) |
| [`ClassUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ClassUtils.java#L52-L1885) | Operates on classes without using reflection. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/ClassUtils/index.md) |
| [`Conversion`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/Conversion.java#L62-L1412) | Static methods to convert a type into another, with endianness and bit ordering awareness. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/Conversion/index.md) |
| [`DoubleRange`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/DoubleRange.java#L29-L112) | Specializes [`NumberRange`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/NumberRange.java#L31-L49) for `Double`s. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/DoubleRange/index.md) |
| [`EnumUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/EnumUtils.java#L42-L516) | Provides methods for Java enums. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/EnumUtils/index.md) |
| [`Functions`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/Functions.java#L75-L684) | This class provides utility functions, and classes for working with the `java.util.function` package, or more generally, with Java 8 lambdas. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/Functions/index.md) |
| [`IntegerRange`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/IntegerRange.java#L31-L121) | Specializes [`NumberRange`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/NumberRange.java#L31-L49) for `Integer`s. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/IntegerRange/index.md) |
| [`JavaVersion`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/JavaVersion.java#L27-L438) | Enumerates all known versions of the Java specification. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/JavaVersion/index.md) |
| [`LocaleUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/LocaleUtils.java#L44-L478) | Operations to assist when working with a `Locale`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/LocaleUtils/index.md) |
| [`LongRange`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/LongRange.java#L31-L122) | Specializes [`NumberRange`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/NumberRange.java#L31-L49) for `Long`s. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/LongRange/index.md) |
| [`NotImplementedException`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/NotImplementedException.java#L45-L138) | Thrown to indicate that a block of code has not been implemented. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/NotImplementedException/index.md) |
| [`NumberRange`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/NumberRange.java#L31-L49) | Specializes `Range` for `Number`s. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/NumberRange/index.md) |
| [`ObjectUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ObjectUtils.java#L62-L1348) | Supplies object defaults, null-aware utilities, comparison, cloning and related object operations. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/ObjectUtils/index.md) |
| [`RandomStringUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/RandomStringUtils.java#L81-L1080) | Generates random `String`s. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/RandomStringUtils/index.md) |
| [`RandomUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/RandomUtils.java#L71-L477) | Supplements the standard `Random` class. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/RandomUtils/index.md) |
| [`Range`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/Range.java#L41-L675) | An immutable range of objects from a minimum to maximum point inclusive. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/Range/index.md) |
| [`RegExUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/RegExUtils.java#L29-L791) | Helpers to process Strings using regular expressions. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/RegExUtils/index.md) |
| [`RuntimeEnvironment`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/RuntimeEnvironment.java#L31-L147) | Helps query the runtime environment. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/RuntimeEnvironment/index.md) |
| [`SerializationException`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/SerializationException.java#L32-L81) | Exception thrown when the Serialization process fails. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/SerializationException/index.md) |
| [`SerializationUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/SerializationUtils.java#L56-L301) | Performs additional functionality for serialization. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/SerializationUtils/index.md) |
| [`Streams`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/Streams.java#L71-L576) | Provides utility functions, and classes for working with the `java.util.stream` package, or more generally, with Java 8 lambdas. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/Streams/index.md) |
| [`StringEscapeUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/StringEscapeUtils.java#L46-L877) | Escapes and unescapes `String`s for Java, Java Script, HTML and XML. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/StringEscapeUtils/index.md) |
| [`StringUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/StringUtils.java#L142-L9467) | Checks, searches, splits, joins and transforms strings and character sequences with method-specific null and empty-input behavior. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/StringUtils/index.md) |
| [`Strings`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/Strings.java#L32-L1478) | String operations where you choose case-sensitive [`#CS`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/Strings.java#L267-L267) vs. case-insensitive [`#CI`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/Strings.java#L262-L262) through a singleton instance. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/Strings/index.md) |
| [`SystemProperties`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/SystemProperties.java#L35-L4282) | Accesses current System Property names and values. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/SystemProperties/index.md) |
| [`SystemUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/SystemUtils.java#L37-L2504) | Helpers for `System`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/SystemUtils/index.md) |
| [`ThreadUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ThreadUtils.java#L42-L543) | Helpers for `Thread` and `ThreadGroup`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/ThreadUtils/index.md) |
| [`Validate`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/Validate.java#L52-L1346) | This class assists in validating arguments. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/Validate/index.md) |

| Highlighted overload | Inputs, result and decision |
|---|---|
| [`StringUtils.isBlank(CharSequence)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/StringUtils.java#L3607-L3615) | Tests if a CharSequence is empty (`"")`, null, or contains only whitespace as defined by `Character#isWhitespace(char)`. **Returns:** `true` if the CharSequence is null, empty or whitespace only. [`StringUtils.isBlank(CharSequence)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/StringUtils/members-2.md#entry-3607) |
| [`Range.of(T, T)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/Range.java#L204-L206) | Creates a range with the specified minimum and maximum values (both inclusive). **Returns:** The range object, not null. [`Range.of(T, T)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/Range/index.md#entry-204) |


<a id="module-4-4"></a>
## Dependencies

<a id="module-4-4-task"></a>
### Trace helper packages and callers involved in value checking and transformation

**External:** Java standard-library APIs. Direct test/build dependencies are explained in [the build workflow](#chapter-22).

**Outgoing explicit Lang imports:** org.apache.commons.lang3.arch — [src/main/java/org/apache/commons/lang3/ArchUtils.java:L1-149](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ArchUtils.java#L1-L149); org.apache.commons.lang3.builder — [src/main/java/org/apache/commons/lang3/Strings.java:L1-1478](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/Strings.java#L1-L1478); org.apache.commons.lang3.exception — [src/main/java/org/apache/commons/lang3/RandomUtils.java:L1-477](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/RandomUtils.java#L1-L477); org.apache.commons.lang3.function — [src/main/java/org/apache/commons/lang3/ThreadUtils.java:L1-543](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ThreadUtils.java#L1-L543); org.apache.commons.lang3.math — [src/main/java/org/apache/commons/lang3/JavaVersion.java:L1-438](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/JavaVersion.java#L1-L438); org.apache.commons.lang3.mutable — [src/main/java/org/apache/commons/lang3/ObjectUtils.java:L1-1348](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ObjectUtils.java#L1-L1348); org.apache.commons.lang3.stream — [src/main/java/org/apache/commons/lang3/StringUtils.java:L1-9467](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/StringUtils.java#L1-L9467); org.apache.commons.lang3.text — [src/main/java/org/apache/commons/lang3/ObjectUtils.java:L1-1348](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ObjectUtils.java#L1-L1348); org.apache.commons.lang3.text.translate — [src/main/java/org/apache/commons/lang3/StringEscapeUtils.java:L1-877](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/StringEscapeUtils.java#L1-L877); org.apache.commons.lang3.time — [src/main/java/org/apache/commons/lang3/ThreadUtils.java:L1-543](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ThreadUtils.java#L1-L543)

**Incoming explicit Lang imports:** org.apache.commons.lang3.builder, org.apache.commons.lang3.compare, org.apache.commons.lang3.concurrent, org.apache.commons.lang3.event, org.apache.commons.lang3.exception, org.apache.commons.lang3.math, org.apache.commons.lang3.mutable, org.apache.commons.lang3.reflect, org.apache.commons.lang3.stream, org.apache.commons.lang3.text, org.apache.commons.lang3.text.translate, org.apache.commons.lang3.time, org.apache.commons.lang3.util.

<a id="module-4-5"></a>
## Configuration

<a id="module-4-5-task"></a>
### Configure value checking and transformation with explicit arguments and options

Supply operation arguments. System/environment helpers observe the named JVM properties; no application-wide Lang configuration file is required.

<a id="module-4-6"></a>
## Usage Examples

<a id="module-4-6-task"></a>
### Check observable value checking and transformation results against runnable code

[CoreValuesExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples_iteration_3/CoreValuesExample.java); repository type evidence: [`StringUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/StringUtils.java#L142-L9467), [`Range`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/Range.java#L41-L675).

```java
public class CoreValuesExample {
    public static void main(String[] args) throws Exception {
        System.out.println(org.apache.commons.lang3.StringUtils.isBlank("  "));
        System.out.println(org.apache.commons.lang3.Range.of(1, 5).contains(3));
    }
}
```

Expected standard output:

```text
true
true
```


<a id="chapter-5"></a>
# 5. Classify the JVM without assuming the host architecture



<a id="module-5-1"></a>
## Overview

<a id="module-5-1-task"></a>
### Decide when to classify the JVM without assuming the host architecture

**Package:** `org.apache.commons.lang3.arch`.

Use Processor to reason about bit width and processor family, and ArchUtils in the parent package to resolve an os.arch-style value.

**Decision constraint:** Keep the unsupported-value check. Pass an explicit architecture string when machine-independent test behavior matters.

Package contract: [src/main/java/org/apache/commons/lang3/arch/package-info.java:L18-23](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/arch/package-info.java#L18-L23). [Published package reference](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/arch/package-summary.html).

<a id="module-5-2"></a>
## Architecture

<a id="module-5-2-task"></a>
### Trace state and responsibility for JVM processor lookup

A Processor holds separate architecture and family enums. Architecture lookup may return null for an unsupported value; JVM architecture is not necessarily host operating-system architecture.

```plantuml
@startuml
package "org.apache.commons.lang3.arch" {
  class "Processor" as type0
}
@enduml
```

Declarations shown: [`Processor`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253).

<a id="module-5-3"></a>
## Public API

<a id="module-5-3-task"></a>
### Select the precise component and overload for JVM processor lookup

| Component | Responsibility and complete declared reference |
|---|---|
| [`Processor`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253) | Represents a microprocessor and defines some properties like architecture and type. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/arch/Processor/index.md) |

| Highlighted overload | Inputs, result and decision |
|---|---|
| [`Processor.is64Bit()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/arch/Processor.java#L195-L197) | Tests if [`Processor`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253) is 64 bit. **Returns:** `true`, if [`Processor`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253) is [`Arch#BIT_64`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/arch/Processor.java#L47-L47), else `false`. [`Processor.is64Bit()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/arch/Processor/index.md#entry-195) |


<a id="module-5-4"></a>
## Dependencies

<a id="module-5-4-task"></a>
### Trace helper packages and callers involved in JVM processor lookup

**External:** Java standard-library APIs. Direct test/build dependencies are explained in [the build workflow](#chapter-22).

**Outgoing explicit Lang imports:** none from another Lang package.

**Incoming explicit Lang imports:** org.apache.commons.lang3.

<a id="module-5-5"></a>
## Configuration

<a id="module-5-5-task"></a>
### Configure JVM processor lookup with explicit arguments and options

The no-argument architecture lookup reads os.arch; the explicit-value overload avoids reading it.

<a id="module-5-6"></a>
## Usage Examples

<a id="module-5-6-task"></a>
### Check observable JVM processor lookup results against runnable code

[ProcessorExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples_iteration_3/ProcessorExample.java); repository type evidence: [`Processor`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253), [`ArchUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ArchUtils.java#L33-L149).

```java
public class ProcessorExample {
    public static void main(String[] args) throws Exception {
        org.apache.commons.lang3.arch.Processor model = org.apache.commons.lang3.ArchUtils.getProcessor("amd64");
        System.out.println(model != null && model.is64Bit());
    }
}
```

Expected standard output:

```text
true
```


<a id="chapter-6"></a>
# 6. Keep equality, hashing and representation consistent



<a id="module-6-1"></a>
## Overview

<a id="module-6-1-task"></a>
### Decide when to keep equality, hashing and representation consistent

**Package:** `org.apache.commons.lang3.builder`.

Build object methods and differences from explicit field selections or reflection-discovered fields.

**Decision constraint:** Use compatible field choices for equality and hashes. Builders are not thread-safe; use a separate builder for each calculation rather than a shared accumulator.

Package contract: [src/main/java/org/apache/commons/lang3/builder/package-info.java:L18-35](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/package-info.java#L18-L35). [Published package reference](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/builder/package-summary.html).

<a id="module-6-2"></a>
## Architecture

<a id="module-6-2-task"></a>
### Trace state and responsibility for object-method field and style selection

Builders accumulate state as fields are appended. String styles separate formatting policy from field collection. Reflection variants discover fields but remain subject to JVM access restrictions.

```plantuml
@startuml
package "org.apache.commons.lang3.builder" {
  class "EqualsBuilder" as type0
}
@enduml
```

Declarations shown: [`EqualsBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L110-L1172).

<a id="module-6-3"></a>
## Public API

<a id="module-6-3-task"></a>
### Select the precise component and overload for object-method field and style selection

| Component | Responsibility and complete declared reference |
|---|---|
| [`AbstractReflection`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/AbstractReflection.java#L38-L217) | Abstracts reflection access for reflection-based classes in this package. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/AbstractReflection/index.md) |
| [`AbstractSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/AbstractSupplier.java#L30-L55) | Abstracts supplying an instance of `T`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/AbstractSupplier/index.md) |
| [`Builder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/Builder.java#L75-L85) | The Builder interface is designed to designate a class as a builder object in the Builder design pattern. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/Builder/index.md) |
| [`CompareToBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java#L118-L1030) | Assists in implementing `Comparable#compareTo(Object)` methods. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/CompareToBuilder/index.md) |
| [`Diff`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/Diff.java#L36-L108) | A [`Diff`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/Diff.java#L36-L108) contains the differences between two [`Diffable`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/Diffable.java#L44-L56) class fields. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/Diff/index.md) |
| [`DiffBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/DiffBuilder.java#L75-L630) | Assists in implementing `Diffable#diff(Object)` methods. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/DiffBuilder/index.md) |
| [`DiffExclude`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/DiffExclude.java#L30-L34) | Excludes a field from being used by the [`ReflectionDiffBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ReflectionDiffBuilder.java#L82-L345). [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/DiffExclude/index.md) |
| [`DiffResult`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/DiffResult.java#L39-L195) | A [`DiffResult`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/DiffResult.java#L39-L195) contains a collection of the differences between two [`Diffable`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/Diffable.java#L44-L56) objects. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/DiffResult/index.md) |
| [`Diffable`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/Diffable.java#L44-L56) | [`Diffable`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/Diffable.java#L44-L56) classes can be compared with other objects for differences. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/Diffable/index.md) |
| [`EqualsBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L110-L1172) | Assists in implementing `Object#equals(Object)` methods. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/EqualsBuilder/index.md) |
| [`EqualsExclude`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/EqualsExclude.java#L30-L34) | Excludes a field from being used by the various `reflectionEquals` methods defined on [`EqualsBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L110-L1172). [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/EqualsExclude/index.md) |
| [`HashCodeBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/HashCodeBuilder.java#L110-L1012) | Assists in implementing `Object#hashCode()` methods. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/HashCodeBuilder/index.md) |
| [`HashCodeExclude`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/HashCodeExclude.java#L30-L34) | Exclude a field from being used by the various `reflectionHashcode` methods defined on [`HashCodeBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/HashCodeBuilder.java#L110-L1012). [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/HashCodeExclude/index.md) |
| [`MultilineRecursiveToStringStyle`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/MultilineRecursiveToStringStyle.java#L67-L217) | Works with `ToStringBuilder` to create a "deep" `toString`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/MultilineRecursiveToStringStyle/index.md) |
| [`RecursiveToStringStyle`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/RecursiveToStringStyle.java#L64-L230) | Works with `ToStringBuilder` to create a "deep" `toString`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/RecursiveToStringStyle/index.md) |
| [`ReflectionDiffBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ReflectionDiffBuilder.java#L82-L345) | Assists in implementing `Diffable#diff(Object)` methods. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/ReflectionDiffBuilder/index.md) |
| [`ReflectionToStringBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ReflectionToStringBuilder.java#L100-L853) | Assists in implementing `Object#toString()` methods using reflection. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/ReflectionToStringBuilder/index.md) |
| [`StandardToStringStyle`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/StandardToStringStyle.java#L36-L560) | Works with `ToStringBuilder` to create a `toString`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/StandardToStringStyle/index.md) |
| [`ToStringBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java#L110-L1180) | Assists in implementing `Object#toString()` methods. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/ToStringBuilder/index.md) |
| [`ToStringExclude`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ToStringExclude.java#L30-L34) | Excludes a field from being used by the [`ReflectionToStringBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ReflectionToStringBuilder.java#L100-L853). [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/ToStringExclude/index.md) |
| [`ToStringStyle`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ToStringStyle.java#L75-L2614) | Controls `String` formatting for `ToStringBuilder`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/ToStringStyle/index.md) |
| [`ToStringSummary`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ToStringSummary.java#L36-L40) | Use this annotation on the fields to get the summary instead of the detailed information when using [`ReflectionToStringBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ReflectionToStringBuilder.java#L100-L853). [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/ToStringSummary/index.md) |

| Highlighted overload | Inputs, result and decision |
|---|---|
| [`EqualsBuilder.append(int, int)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L681-L686) | Test if two `int`s are equal. **Returns:** `this` instance. [`EqualsBuilder.append(int, int)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/EqualsBuilder/index.md#entry-681) |
| [`EqualsBuilder.isEquals()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L947-L949) | Tests whether all fields checked so far are equal. **Returns:** boolean [`EqualsBuilder.isEquals()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/builder/EqualsBuilder/index.md#entry-947) |


<a id="module-6-4"></a>
## Dependencies

<a id="module-6-4-task"></a>
### Trace helper packages and callers involved in object-method field and style selection

**External:** Java standard-library APIs. Direct test/build dependencies are explained in [the build workflow](#chapter-22).

**Outgoing explicit Lang imports:** org.apache.commons.lang3 — [src/main/java/org/apache/commons/lang3/builder/ToStringStyle.java:L1-2614](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ToStringStyle.java#L1-L2614); org.apache.commons.lang3.function — [src/main/java/org/apache/commons/lang3/builder/AbstractSupplier.java:L1-55](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/AbstractSupplier.java#L1-L55); org.apache.commons.lang3.mutable — [src/main/java/org/apache/commons/lang3/builder/RecursiveToStringStyle.java:L1-230](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/RecursiveToStringStyle.java#L1-L230); org.apache.commons.lang3.reflect — [src/main/java/org/apache/commons/lang3/builder/ReflectionDiffBuilder.java:L1-345](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ReflectionDiffBuilder.java#L1-L345); org.apache.commons.lang3.stream — [src/main/java/org/apache/commons/lang3/builder/ReflectionToStringBuilder.java:L1-853](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ReflectionToStringBuilder.java#L1-L853); org.apache.commons.lang3.tuple — [src/main/java/org/apache/commons/lang3/builder/ReflectionDiffBuilder.java:L1-345](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ReflectionDiffBuilder.java#L1-L345)

**Incoming explicit Lang imports:** org.apache.commons.lang3, org.apache.commons.lang3.concurrent, org.apache.commons.lang3.concurrent.locks, org.apache.commons.lang3.reflect, org.apache.commons.lang3.text, org.apache.commons.lang3.tuple.

<a id="module-6-5"></a>
## Configuration

<a id="module-6-5-task"></a>
### Configure object-method field and style selection with explicit arguments and options

Constructors/builders select fields, styles, excluded fields and force-accessibility options. Avoid forcing accessibility when explicit field access is enough.

<a id="module-6-6"></a>
## Usage Examples

<a id="module-6-6-task"></a>
### Check observable object-method field and style selection results against runnable code

[EqualityExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples_iteration_3/EqualityExample.java); repository type evidence: [`EqualsBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L110-L1172).

```java
public class EqualityExample {
    public static void main(String[] args) throws Exception {
        boolean equal = new org.apache.commons.lang3.builder.EqualsBuilder()
            .append(10, 10).append("a", "a").isEquals();
        System.out.println(equal);
    }
}
```

Expected standard output:

```text
true
```


<a id="chapter-7"></a>
# 7. Turn comparison results into business predicates



<a id="module-7-1"></a>
## Overview

<a id="module-7-1-task"></a>
### Decide when to turn comparison results into business predicates

**Package:** `org.apache.commons.lang3.compare`.

Express Comparable checks fluently, construct ordering predicates or compare objects by their textual representation.

**Decision constraint:** Choose string ordering only when rendered text really is the intended key; otherwise retain a domain comparison.

Package contract: [src/main/java/org/apache/commons/lang3/compare/package-info.java:L18-23](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/compare/package-info.java#L18-L23). [Published package reference](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/compare/package-summary.html).

<a id="module-7-2"></a>
## Architecture

<a id="module-7-2-task"></a>
### Trace state and responsibility for comparison predicates

The check wrapper delegates to the value's comparison semantics. The string comparator is stateless and orders rendered text rather than business identifiers.

```plantuml
@startuml
package "org.apache.commons.lang3.compare" {
  class "ComparableUtils" as type0
}
@enduml
```

Declarations shown: [`ComparableUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L36-L250).

<a id="module-7-3"></a>
## Public API

<a id="module-7-3-task"></a>
### Select the precise component and overload for comparison predicates

| Component | Responsibility and complete declared reference |
|---|---|
| [`ComparableUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L36-L250) | Helper translating `Comparable#compareTo` results to booleans. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/compare/ComparableUtils/index.md) |
| [`ObjectToStringComparator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/compare/ObjectToStringComparator.java#L30-L79) | Compares Object's `Object#toString()` values. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/compare/ObjectToStringComparator/index.md) |

| Highlighted overload | Inputs, result and decision |
|---|---|
| [`ComparableUtils.is(A)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L186-L188) | Creates a new [`ComparableCheckBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L43-L130). **Returns:** A builder object with further methods [`ComparableUtils.is(A)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/compare/ComparableUtils/index.md#entry-186) |
| [`ComparableUtils.ComparableCheckBuilder.lessThan(A)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L117-L119) | Tests if the object passed to `#is` is less than `b` **Returns:** true if the value returned by `Comparable#compareTo` is less than `0` [`ComparableUtils.ComparableCheckBuilder.lessThan(A)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/compare/ComparableUtils/index.md#entry-117) |


<a id="module-7-4"></a>
## Dependencies

<a id="module-7-4-task"></a>
### Trace helper packages and callers involved in comparison predicates

**External:** Java standard-library APIs. Direct test/build dependencies are explained in [the build workflow](#chapter-22).

**Outgoing explicit Lang imports:** org.apache.commons.lang3 — [src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java:L1-250](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L1-L250)

**Incoming explicit Lang imports:** none from another production package..

<a id="module-7-5"></a>
## Configuration

<a id="module-7-5-task"></a>
### Configure comparison predicates with explicit arguments and options

Pass the checked value and comparison bounds. There is no separate runtime setup for the comparison helpers.

<a id="module-7-6"></a>
## Usage Examples

<a id="module-7-6-task"></a>
### Check observable comparison predicates results against runnable code

[ComparisonExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples_iteration_3/ComparisonExample.java); repository type evidence: [`ComparableUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L36-L250).

```java
public class ComparisonExample {
    public static void main(String[] args) throws Exception {
        System.out.println(org.apache.commons.lang3.compare.ComparableUtils.is(3).lessThan(5));
    }
}
```

Expected standard output:

```text
true
```


<a id="chapter-8"></a>
# 8. Choose initialization, retry and accounting policies



<a id="module-8-1"></a>
## Overview

<a id="module-8-1-task"></a>
### Decide when to choose initialization, retry and accounting policies

**Package:** `org.apache.commons.lang3.concurrent`.

Choose lazy/background initialization, memoization, future adaptation, thread factories, timed limits or circuit-breaker state.

**Decision constraint:** The default Memoizer caches failed computations for that key. recalculate=true removes a failed entry before rethrowing so a later call can retry; it is not an immediate retry loop for the failing call. There is no size/eviction policy.

Package contract: [src/main/java/org/apache/commons/lang3/concurrent/package-info.java:L18-526](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/package-info.java#L18-L526). [Published package reference](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/concurrent/package-summary.html).

<a id="module-8-2"></a>
## Architecture

<a id="module-8-2-task"></a>
### Trace state and responsibility for shared computations and initialization

Initializers manage one supplied value. Memoizer instead maps input keys to Future results in an unbounded ConcurrentMap; its class implements Computable. Losing callers for a key wait on the installed task, which runs outside map locks.

```plantuml
@startuml
package "org.apache.commons.lang3.concurrent" {
  class "Memoizer" as type0
  class "LazyInitializer" as type1
  class "ThresholdCircuitBreaker" as type2
}
@enduml
```

Declarations shown: [`Memoizer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L170), [`LazyInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L72-L176), [`ThresholdCircuitBreaker`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/ThresholdCircuitBreaker.java#L55-L147).

[src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java:L50-158](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L158) shows the future-map implementation and recalculate removal branch. Contrast a lazy initializer's successful-value cache with per-key task memoization. The [JDK Future contract](https://docs.oracle.com/javase/8/docs/api/java/util/concurrent/Future.html) explains blocking result retrieval.

**Cumulative breaker:** non-negative increments update a protective total. Exactly reaching an ordinary threshold does not open it; exceeding it does. Reaching Long.MAX_VALUE (including saturation on overflow) opens it. A zero threshold opens on incrementAndCheckState, and close resets the counter; the constructor itself initially leaves it closed. Negative increments throw IllegalArgumentException. Evidence: [src/main/java/org/apache/commons/lang3/concurrent/ThresholdCircuitBreaker.java:L77-145](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/ThresholdCircuitBreaker.java#L77-L145).

<a id="module-8-3"></a>
## Public API

<a id="module-8-3-task"></a>
### Select the precise component and overload for shared computations and initialization

| Component | Responsibility and complete declared reference |
|---|---|
| [`AbstractCircuitBreaker`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/AbstractCircuitBreaker.java#L29-L175) | Base class for circuit breakers. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/AbstractCircuitBreaker/index.md) |
| [`AbstractConcurrentInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/AbstractConcurrentInitializer.java#L34-L204) | Abstracts and defines operations for `ConcurrentInitializer` implementations. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/AbstractConcurrentInitializer/index.md) |
| [`AbstractFutureProxy`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/AbstractFutureProxy.java#L31-L78) | Proxies to a [`Future`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/UncheckedFuture.java#L38-L100) for subclassing. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/AbstractFutureProxy/index.md) |
| [`AtomicInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/AtomicInitializer.java#L68-L171) | A specialized implementation of the `ConcurrentInitializer` interface based on an `AtomicReference` variable. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/AtomicInitializer/index.md) |
| [`AtomicSafeInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/AtomicSafeInitializer.java#L59-L173) | A specialized `ConcurrentInitializer` implementation which is similar to [`AtomicInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/AtomicInitializer.java#L68-L171), but ensures that the `#initialize()` method is called only once. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/AtomicSafeInitializer/index.md) |
| [`BackgroundInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/BackgroundInitializer.java#L88-L411) | A class that allows complex initialization operations in a background task. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/BackgroundInitializer/index.md) |
| [`BasicThreadFactory`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/BasicThreadFactory.java#L90-L402) | An implementation of the [`ThreadFactory`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/BasicThreadFactory.java#L90-L402) interface that provides some configuration options for the threads it creates. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/BasicThreadFactory/index.md) |
| [`CallableBackgroundInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/CallableBackgroundInitializer.java#L67-L127) | A specialized `BackgroundInitializer` implementation that wraps a `Callable` object. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/CallableBackgroundInitializer/index.md) |
| [`CircuitBreaker`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/CircuitBreaker.java#L41-L94) | An interface describing a Circuit Breaker component. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/CircuitBreaker/index.md) |
| [`CircuitBreakingException`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/CircuitBreakingException.java#L25-L66) | An exception class used for reporting runtime error conditions related to circuit breakers. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/CircuitBreakingException/index.md) |
| [`Computable`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/Computable.java#L37-L49) | Definition of an interface for a wrapper around a calculation that takes a single parameter and returns a result. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/Computable/index.md) |
| [`ConcurrentException`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/ConcurrentException.java#L32-L78) | An exception class used for reporting error conditions related to accessing data of background tasks. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/ConcurrentException/index.md) |
| [`ConcurrentInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/ConcurrentInitializer.java#L43-L45) | Defines the thread-safe initialization of objects. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/ConcurrentInitializer/index.md) |
| [`ConcurrentRuntimeException`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/ConcurrentRuntimeException.java#L34-L70) | An exception class used for reporting runtime error conditions related to accessing data of background tasks. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/ConcurrentRuntimeException/index.md) |
| [`ConcurrentUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/ConcurrentUtils.java#L33-L358) | A utility class providing functionality related to the `` package. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/ConcurrentUtils/index.md) |
| [`ConstantInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/ConstantInitializer.java#L39-L135) | A very simple implementation of the `ConcurrentInitializer` interface which always returns the same object. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/ConstantInitializer/index.md) |
| [`EventCountCircuitBreaker`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/EventCountCircuitBreaker.java#L139-L596) | A simple implementation of the Circuit Breaker pattern that counts specific events. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/EventCountCircuitBreaker/index.md) |
| [`FutureTasks`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/FutureTasks.java#L27-L45) | Consists of utility methods that work with `FutureTask`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/FutureTasks/index.md) |
| [`LazyInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L72-L176) | This class provides a generic implementation of the lazy initialization pattern. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/LazyInitializer/index.md) |
| [`Memoizer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L170) | Caches Computable calculations in an unbounded concurrent map of futures; this is a concrete class, not an interface. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/Memoizer/index.md) |
| [`MultiBackgroundInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/MultiBackgroundInitializer.java#L96-L362) | A specialized `BackgroundInitializer` implementation that can deal with multiple background initialization tasks. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/MultiBackgroundInitializer/index.md) |
| [`ThresholdCircuitBreaker`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/ThresholdCircuitBreaker.java#L55-L147) | A cumulative protective counter opens when total usage exceeds its threshold or reaches Long.MAX_VALUE; zero threshold opens on an increment check. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/ThresholdCircuitBreaker/index.md) |
| [`TimedSemaphore`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/TimedSemaphore.java#L115-L543) | A specialized semaphore implementation that provides a number of permits in a given time frame. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/TimedSemaphore/index.md) |
| [`UncheckedExecutionException`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/UncheckedExecutionException.java#L28-L42) | Unchecked [`ExecutionException`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/UncheckedExecutionException.java#L28-L42). [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/UncheckedExecutionException/index.md) |
| [`UncheckedFuture`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/UncheckedFuture.java#L38-L100) | An [`Future`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/UncheckedFuture.java#L38-L100) that throws unchecked instead checked exceptions. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/UncheckedFuture/index.md) |
| [`UncheckedTimeoutException`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/UncheckedTimeoutException.java#L28-L42) | Unchecked [`TimeoutException`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/UncheckedTimeoutException.java#L28-L42). [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/UncheckedTimeoutException/index.md) |

| Highlighted overload | Inputs, result and decision |
|---|---|
| [`Memoizer.compute(I)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L132-L158) | This method will return the result of the calculation and cache it, if it has not previously been calculated. **Returns:** The result of the calculation [`Memoizer.compute(I)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/Memoizer/index.md#entry-132) |
| [`LazyInitializer.get()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L141-L155) | Gets the object wrapped by this instance. **Returns:** The object initialized by this [`LazyInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L72-L176). [`LazyInitializer.get()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/LazyInitializer/index.md#entry-141) |
| [`ThresholdCircuitBreaker.incrementAndCheckState(Long)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/ThresholdCircuitBreaker.java#L127-L145) | Uses the inherited contract; see its declared return type and linked implementation. **Returns:** `boolean` according to the declaration; no standalone @return text is present. [`ThresholdCircuitBreaker.incrementAndCheckState(Long)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/ThresholdCircuitBreaker/index.md#entry-127) |


<a id="module-8-4"></a>
## Dependencies

<a id="module-8-4-task"></a>
### Trace helper packages and callers involved in shared computations and initialization

**External:** Java standard-library APIs. Direct test/build dependencies are explained in [the build workflow](#chapter-22).

**Outgoing explicit Lang imports:** org.apache.commons.lang3 — [src/main/java/org/apache/commons/lang3/concurrent/TimedSemaphore.java:L1-543](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/TimedSemaphore.java#L1-L543); org.apache.commons.lang3.builder — [src/main/java/org/apache/commons/lang3/concurrent/AbstractConcurrentInitializer.java:L1-204](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/AbstractConcurrentInitializer.java#L1-L204); org.apache.commons.lang3.exception — [src/main/java/org/apache/commons/lang3/concurrent/UncheckedTimeoutException.java:L1-42](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/UncheckedTimeoutException.java#L1-L42); org.apache.commons.lang3.function — [src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java:L1-176](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L1-L176)

**Incoming explicit Lang imports:** none from another production package..

<a id="module-8-5"></a>
## Configuration

<a id="module-8-5-task"></a>
### Configure shared computations and initialization with explicit arguments and options

Configure suppliers/closers, executor ownership, thresholds and time limits through constructors/builders. Pick the failure policy before putting non-repeatable side effects in a computation.

<a id="module-8-6"></a>
## Usage Examples

<a id="module-8-6-task"></a>
### Check observable shared computations and initialization results against runnable code

[MemoizerRetryExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples_iteration_3/MemoizerRetryExample.java); repository type evidence: [`Computable`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/Computable.java#L37-L49), [`Memoizer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L170).

```java
public class MemoizerRetryExample {
    private static int attempts(boolean retry) throws InterruptedException {
        java.util.concurrent.atomic.AtomicInteger calls = new java.util.concurrent.atomic.AtomicInteger();
        org.apache.commons.lang3.concurrent.Computable<String, String> work = key -> {
            calls.incrementAndGet();
            throw new IllegalStateException("temporary");
        };
        org.apache.commons.lang3.concurrent.Memoizer<String, String> memo =
            new org.apache.commons.lang3.concurrent.Memoizer<>(work, retry);
        for (int i = 0; i < 2; i++) {
            try { memo.compute("same-key"); } catch (IllegalStateException expected) { }
        }
        return calls.get();
    }
    public static void main(String[] args) throws Exception {
        System.out.println(attempts(false));
        System.out.println(attempts(true));
    }
}
```

Expected standard output:

```text
1
2
```


<a id="chapter-9"></a>
# 9. Guard read and write callbacks without leaking state



<a id="module-9-1"></a>
## Overview

<a id="module-9-1-task"></a>
### Decide when to guard read and write callbacks without leaking state

**Package:** `org.apache.commons.lang3.concurrent.locks`.

Wrap an object with a JDK lock and invoke operations while the appropriate lock is held.

**Decision constraint:** All access must follow the guarding policy. Another reference to the original object, or a mutable object returned by a callback, can escape the intended protection.

Package contract: [src/main/java/org/apache/commons/lang3/concurrent/locks/package-info.java:L18-24](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/locks/package-info.java#L18-L24). [Published package reference](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/concurrent/locks/package-summary.html).

<a id="module-9-2"></a>
## Architecture

<a id="module-9-2-task"></a>
### Trace state and responsibility for guarded object callbacks

Locking visitors acquire, invoke and release around a callback. Read/write, reentrant and stamped-lock variants expose their own lock contracts.

```plantuml
@startuml
package "org.apache.commons.lang3.concurrent.locks" {
  class "LockingVisitors" as type0
}
@enduml
```

Declarations shown: [`LockingVisitors`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L137-L706).

<a id="module-9-3"></a>
## Public API

<a id="module-9-3-task"></a>
### Select the precise component and overload for guarded object callbacks

| Component | Responsibility and complete declared reference |
|---|---|
| [`LockingVisitors`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L137-L706) | Combines the monitor and visitor pattern to work with `Lock`s as an alternative to synchronization. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/locks/LockingVisitors/index.md) |

| Highlighted overload | Inputs, result and decision |
|---|---|
| [`LockingVisitors.LockVisitor.acceptWriteLocked(FailableConsumer<O, ?>)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L314-L316) | Invokes the consumer while holding the lock supplied for write operations. **Returns:** `void`: no return value; failure behavior is documented separately. [`LockingVisitors.LockVisitor.acceptWriteLocked(FailableConsumer<O, ?>)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/locks/LockingVisitors/index.md#entry-314) |
| [`LockingVisitors.LockVisitor.applyReadLocked(FailableFunction<O, T, ?>)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L330-L332) | Applies the function while holding the lock supplied for read operations. **Returns:** The function result. [`LockingVisitors.LockVisitor.applyReadLocked(FailableFunction<O, T, ?>)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/concurrent/locks/LockingVisitors/index.md#entry-330) |


<a id="module-9-4"></a>
## Dependencies

<a id="module-9-4-task"></a>
### Trace helper packages and callers involved in guarded object callbacks

**External:** Java standard-library APIs. Direct test/build dependencies are explained in [the build workflow](#chapter-22).

**Outgoing explicit Lang imports:** org.apache.commons.lang3.builder — [src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java:L1-706](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L1-L706); org.apache.commons.lang3.function — [src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java:L1-706](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L1-L706)

**Incoming explicit Lang imports:** none from another production package..

<a id="module-9-5"></a>
## Configuration

<a id="module-9-5-task"></a>
### Configure guarded object callbacks with explicit arguments and options

Pass the protected object and an explicit lock, or select a lock-creating factory; select read/write callbacks deliberately.

<a id="module-9-6"></a>
## Usage Examples

<a id="module-9-6-task"></a>
### Check observable guarded object callbacks results against runnable code

[LockingExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples_iteration_3/LockingExample.java); repository type evidence: [`LockingVisitors`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L137-L706).

```java
public class LockingExample {
    public static void main(String[] args) throws Exception {
        org.apache.commons.lang3.concurrent.locks.LockingVisitors.ReadWriteLockVisitor<StringBuilder> guarded =
            org.apache.commons.lang3.concurrent.locks.LockingVisitors.reentrantReadWriteLockVisitor(new StringBuilder());
        guarded.acceptWriteLocked(value -> value.append("ok"));
        int length = guarded.applyReadLocked(StringBuilder::length);
        System.out.println(length);
    }
}
```

Expected standard output:

```text
2
```


<a id="chapter-10"></a>
# 10. Dispatch typed events and plan for listener failures



<a id="module-10-1"></a>
## Overview

<a id="module-10-1-task"></a>
### Decide when to dispatch typed events and plan for listener failures

**Package:** `org.apache.commons.lang3.event`.

Register typed listeners, dispatch calls or bind source events to target methods.

**Decision constraint:** The default throwable handler rethrows a listener failure, which can stop delivery to later listeners. Serialization drops listeners that cannot be serialized.

Package contract: [src/main/java/org/apache/commons/lang3/event/package-info.java:L18-23](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/package-info.java#L18-L23). [Published package reference](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/event/package-summary.html).

<a id="module-10-2"></a>
## Architecture

<a id="module-10-2-task"></a>
### Trace state and responsibility for listener registration and dispatch

EventListenerSupport returns a dynamic proxy. Calling a listener method on that proxy traverses a copy-on-write listener list in registration order.

```plantuml
@startuml
package "org.apache.commons.lang3.event" {
  class "EventListenerSupport" as type0
}
@enduml
```

Declarations shown: [`EventListenerSupport`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L68-L364).

<a id="module-10-3"></a>
## Public API

<a id="module-10-3-task"></a>
### Select the precise component and overload for listener registration and dispatch

| Component | Responsibility and complete declared reference |
|---|---|
| [`EventListenerSupport`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L68-L364) | Manages a list of event listeners of a given generic type. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/event/EventListenerSupport/index.md) |
| [`EventUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventUtils.java#L35-L149) | Provides some useful event-based utility methods. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/event/EventUtils/index.md) |

| Highlighted overload | Inputs, result and decision |
|---|---|
| [`EventListenerSupport.create(Class<T>)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L154-L156) | Creates an EventListenerSupport object which supports the specified listener type. **Returns:** An EventListenerSupport object which supports the specified listener type. [`EventListenerSupport.create(Class<T>)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/event/EventListenerSupport/index.md#entry-154) |
| [`EventListenerSupport.fire()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L278-L280) | Returns a proxy object which can be used to call listener methods on all of the registered event listeners. **Returns:** A proxy object which can be used to call listener methods on all of the registered event listeners [`EventListenerSupport.fire()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/event/EventListenerSupport/index.md#entry-278) |


<a id="module-10-4"></a>
## Dependencies

<a id="module-10-4-task"></a>
### Trace helper packages and callers involved in listener registration and dispatch

**External:** Java standard-library APIs. Direct test/build dependencies are explained in [the build workflow](#chapter-22).

**Outgoing explicit Lang imports:** org.apache.commons.lang3 — [src/main/java/org/apache/commons/lang3/event/EventUtils.java:L1-149](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventUtils.java#L1-L149); org.apache.commons.lang3.exception — [src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java:L1-364](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L1-L364); org.apache.commons.lang3.function — [src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java:L1-364](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L1-L364); org.apache.commons.lang3.reflect — [src/main/java/org/apache/commons/lang3/event/EventUtils.java:L1-149](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventUtils.java#L1-L149)

**Incoming explicit Lang imports:** none from another production package..

<a id="module-10-5"></a>
## Configuration

<a id="module-10-5-task"></a>
### Configure listener registration and dispatch with explicit arguments and options

Supply a listener interface and class loader as required. Registration overloads control duplicates; protected invocation-handler hooks allow specialization.

<a id="module-10-6"></a>
## Usage Examples

<a id="module-10-6-task"></a>
### Check observable listener registration and dispatch results against runnable code

[ListenerExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples_iteration_3/ListenerExample.java); repository type evidence: [`EventListenerSupport`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L68-L364).

```java
public class ListenerExample {
    public static void main(String[] args) throws Exception {
        org.apache.commons.lang3.event.EventListenerSupport<Runnable> listeners =
            org.apache.commons.lang3.event.EventListenerSupport.create(Runnable.class);
        listeners.addListener(() -> System.out.println("notified"));
        listeners.fire().run();
    }
}
```

Expected standard output:

```text
notified
```


<a id="chapter-11"></a>
# 11. Preserve failure meaning while adding diagnostic context



<a id="module-11-1"></a>
## Overview

<a id="module-11-1-task"></a>
### Decide when to preserve failure meaning while adding diagnostic context

**Package:** `org.apache.commons.lang3.exception`.

Inspect cause chains and traces, summarize root causes, attach labeled context or adapt failure propagation.

**Decision constraint:** A short root-cause message is not a stack trace. Keep checked/unchecked policy visible rather than selecting a helper merely because it suppresses a compiler error.

Package contract: [src/main/java/org/apache/commons/lang3/exception/package-info.java:L18-31](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/package-info.java#L18-L31). [Published package reference](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/exception/package-summary.html).

<a id="module-11-2"></a>
## Architecture

<a id="module-11-2-task"></a>
### Trace state and responsibility for throwable inspection and diagnostic context

Context is state attached to a throwable, not a persistence model. Inspection, wrapping and rethrowing are separate operations with different contracts.

```plantuml
@startuml
package "org.apache.commons.lang3.exception" {
  class "ExceptionUtils" as type0
  class "ContextedException" as type1
}
@enduml
```

Declarations shown: [`ExceptionUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java#L45-L1127), [`ContextedException`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L88-L256).

<a id="module-11-3"></a>
## Public API

<a id="module-11-3-task"></a>
### Select the precise component and overload for throwable inspection and diagnostic context

| Component | Responsibility and complete declared reference |
|---|---|
| [`CloneFailedException`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/CloneFailedException.java#L25-L56) | Exception thrown when a clone cannot be created. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/exception/CloneFailedException/index.md) |
| [`ContextedException`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L88-L256) | An exception that provides an easy and safe way to add contextual information. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/exception/ContextedException/index.md) |
| [`ContextedRuntimeException`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ContextedRuntimeException.java#L88-L257) | A runtime exception that provides an easy and safe way to add contextual information. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/exception/ContextedRuntimeException/index.md) |
| [`DefaultExceptionContext`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/DefaultExceptionContext.java#L42-L150) | Default implementation of the context storing the label-value pairs for contexted exceptions. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/exception/DefaultExceptionContext/index.md) |
| [`ExceptionContext`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ExceptionContext.java#L36-L103) | Allows the storage and retrieval of contextual information based on label-value pairs for exceptions. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/exception/ExceptionContext/index.md) |
| [`ExceptionUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java#L45-L1127) | Provides utilities for manipulating and examining `Throwable` objects. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/exception/ExceptionUtils/index.md) |
| [`UncheckedException`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/UncheckedException.java#L27-L41) | Abstracts the concept of wrapping a checked exception as unchecked. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/exception/UncheckedException/index.md) |
| [`UncheckedIllegalAccessException`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/UncheckedIllegalAccessException.java#L25-L39) | Unchecked [`IllegalAccessException`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/UncheckedIllegalAccessException.java#L25-L39). [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/exception/UncheckedIllegalAccessException/index.md) |
| [`UncheckedInterruptedException`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/UncheckedInterruptedException.java#L24-L38) | Unchecked [`InterruptedException`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/UncheckedInterruptedException.java#L24-L38). [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/exception/UncheckedInterruptedException/index.md) |
| [`UncheckedReflectiveOperationException`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/UncheckedReflectiveOperationException.java#L24-L38) | Unchecked [`ReflectiveOperationException`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/UncheckedReflectiveOperationException.java#L24-L38). [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/exception/UncheckedReflectiveOperationException/index.md) |

| Highlighted overload | Inputs, result and decision |
|---|---|
| [`ExceptionUtils.getRootCauseMessage(Throwable)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java#L342-L345) | Gets a short message summarizing the root cause exception. **Returns:** The message, non-null. [`ExceptionUtils.getRootCauseMessage(Throwable)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/exception/ExceptionUtils/index.md#entry-342) |
| [`ContextedException.addContextValue(String, Object)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L170-L174) | Adds information helpful to a developer in diagnosing and correcting the problem. **Returns:** `this`, for method chaining, not `null` [`ContextedException.addContextValue(String, Object)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/exception/ContextedException/index.md#entry-170) |


<a id="module-11-4"></a>
## Dependencies

<a id="module-11-4-task"></a>
### Trace helper packages and callers involved in throwable inspection and diagnostic context

**External:** Java standard-library APIs. Direct test/build dependencies are explained in [the build workflow](#chapter-22).

**Outgoing explicit Lang imports:** org.apache.commons.lang3 — [src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java:L1-1127](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java#L1-L1127); org.apache.commons.lang3.reflect — [src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java:L1-1127](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java#L1-L1127); org.apache.commons.lang3.tuple — [src/main/java/org/apache/commons/lang3/exception/ExceptionContext.java:L1-103](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ExceptionContext.java#L1-L103); org.apache.commons.lang3.util — [src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java:L1-1127](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java#L1-L1127)

**Incoming explicit Lang imports:** org.apache.commons.lang3, org.apache.commons.lang3.concurrent, org.apache.commons.lang3.event, org.apache.commons.lang3.function, org.apache.commons.lang3.time.

<a id="module-11-5"></a>
## Configuration

<a id="module-11-5-task"></a>
### Configure throwable inspection and diagnostic context with explicit arguments and options

Pass the throwable or add labeled values through ExceptionContext. No deployment variable is required.

<a id="module-11-6"></a>
## Usage Examples

<a id="module-11-6-task"></a>
### Check observable throwable inspection and diagnostic context results against runnable code

[FailureMessageExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples_iteration_3/FailureMessageExample.java); repository type evidence: [`ExceptionUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java#L45-L1127).

```java
public class FailureMessageExample {
    public static void main(String[] args) throws Exception {
        System.out.println(org.apache.commons.lang3.exception.ExceptionUtils
            .getRootCauseMessage(new IllegalArgumentException("bad input")));
    }
}
```

Expected standard output:

```text
IllegalArgumentException: bad input
```


<a id="chapter-12"></a>
# 12. Adapt checked-exception callbacks deliberately



<a id="module-12-1"></a>
## Overview

<a id="module-12-1-task"></a>
### Decide when to adapt checked-exception callbacks deliberately

**Package:** `org.apache.commons.lang3.function`.

Use extra functional interfaces and primitive specializations, including callbacks that declare a checked-exception type.

**Decision constraint:** Adapting a callback does not make failures disappear. Choose the interface's argument, result and exception types for the actual operation.

Package contract: [src/main/java/org/apache/commons/lang3/function/package-info.java:L18-30](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/package-info.java#L18-L30). [Published package reference](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/function/package-summary.html).

<a id="module-12-2"></a>
## Architecture

<a id="module-12-2-task"></a>
### Trace state and responsibility for failable callback adaptation

Failable adapters bridge these callbacks to JDK functional interfaces. The adapter's conversion/rethrow policy remains relevant after the resulting interface no longer declares a checked exception.

```plantuml
@startuml
package "org.apache.commons.lang3.function" {
  class "Failable" as type0
  interface "FailableSupplier" as type1
}
@enduml
```

Declarations shown: [`Failable`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/Failable.java#L73-L692), [`FailableSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableSupplier.java#L29-L66).

<a id="module-12-3"></a>
## Public API

<a id="module-12-3-task"></a>
### Select the precise component and overload for failable callback adaptation

| Component | Responsibility and complete declared reference |
|---|---|
| [`BooleanConsumer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/BooleanConsumer.java#L29-L68) | A functional interface like `IntConsumer` but for `boolean`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/BooleanConsumer/index.md) |
| [`ByteConsumer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/ByteConsumer.java#L29-L68) | A functional interface like `IntConsumer` but for `byte`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/ByteConsumer/index.md) |
| [`ByteSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/ByteSupplier.java#L27-L36) | A functional interface like [`IntSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntSupplier.java#L28-L38), but for a byte. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/ByteSupplier/index.md) |
| [`Consumers`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/Consumers.java#L28-L62) | Provides `Consumer` instances. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/Consumers/index.md) |
| [`Failable`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/Failable.java#L73-L692) | This class provides utility functions, and classes for working with the `java.util.function` package, or more generally, with Java 8 lambdas. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/Failable/index.md) |
| [`FailableBiConsumer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableBiConsumer.java#L31-L74) | A functional interface like [`BiConsumer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableBiConsumer.java#L31-L74) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableBiConsumer/index.md) |
| [`FailableBiFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableBiFunction.java#L33-L76) | A functional interface like `BiFunction` that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableBiFunction/index.md) |
| [`FailableBiPredicate`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableBiPredicate.java#L31-L110) | A functional interface like [`BiPredicate`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableBiPredicate.java#L31-L110) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableBiPredicate/index.md) |
| [`FailableBooleanSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableBooleanSupplier.java#L28-L38) | A functional interface like [`BooleanSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableBooleanSupplier.java#L28-L38) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableBooleanSupplier/index.md) |
| [`FailableByteConsumer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableByteConsumer.java#L29-L70) | A functional interface like `ByteConsumer` that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableByteConsumer/index.md) |
| [`FailableByteSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableByteSupplier.java#L28-L38) | A functional interface like [`IntSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntSupplier.java#L28-L38), but for a byte, that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableByteSupplier/index.md) |
| [`FailableCallable`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableCallable.java#L27-L37) | A functional interface like `java.util.concurrent.Callable` that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableCallable/index.md) |
| [`FailableConsumer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableConsumer.java#L35-L92) | A functional interface like `Consumer` that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableConsumer/index.md) |
| [`FailableDoubleBinaryOperator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableDoubleBinaryOperator.java#L28-L40) | A functional interface like [`DoubleBinaryOperator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableDoubleBinaryOperator.java#L28-L40) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableDoubleBinaryOperator/index.md) |
| [`FailableDoubleConsumer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableDoubleConsumer.java#L29-L69) | A functional interface like `DoubleConsumer` that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableDoubleConsumer/index.md) |
| [`FailableDoubleFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableDoubleFunction.java#L29-L56) | A functional interface like `DoubleFunction` that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableDoubleFunction/index.md) |
| [`FailableDoublePredicate`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableDoublePredicate.java#L29-L103) | A functional interface like [`DoublePredicate`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableDoublePredicate.java#L29-L103) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableDoublePredicate/index.md) |
| [`FailableDoubleSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableDoubleSupplier.java#L28-L38) | A functional interface like [`DoubleSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableDoubleSupplier.java#L28-L38) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableDoubleSupplier/index.md) |
| [`FailableDoubleToIntFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableDoubleToIntFunction.java#L28-L54) | A functional interface like [`DoubleToIntFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableDoubleToIntFunction.java#L28-L54) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableDoubleToIntFunction/index.md) |
| [`FailableDoubleToLongFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableDoubleToLongFunction.java#L28-L54) | A functional interface like [`DoubleToLongFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableDoubleToLongFunction.java#L28-L54) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableDoubleToLongFunction/index.md) |
| [`FailableDoubleUnaryOperator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableDoubleUnaryOperator.java#L29-L94) | A functional interface like [`DoubleUnaryOperator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableDoubleUnaryOperator.java#L29-L94) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableDoubleUnaryOperator/index.md) |
| [`FailableFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L31-L111) | A functional interface like `Function` that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableFunction/index.md) |
| [`FailableIntBinaryOperator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntBinaryOperator.java#L28-L40) | A functional interface like [`IntBinaryOperator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntBinaryOperator.java#L28-L40) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableIntBinaryOperator/index.md) |
| [`FailableIntConsumer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntConsumer.java#L29-L70) | A functional interface like `IntConsumer` that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableIntConsumer/index.md) |
| [`FailableIntFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntFunction.java#L29-L56) | A functional interface like `IntFunction` that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableIntFunction/index.md) |
| [`FailableIntPredicate`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntPredicate.java#L29-L103) | A functional interface like [`IntPredicate`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntPredicate.java#L29-L103) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableIntPredicate/index.md) |
| [`FailableIntSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntSupplier.java#L28-L38) | A functional interface like [`IntSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntSupplier.java#L28-L38) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableIntSupplier/index.md) |
| [`FailableIntToDoubleFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntToDoubleFunction.java#L28-L54) | A functional interface like [`IntToDoubleFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntToDoubleFunction.java#L28-L54) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableIntToDoubleFunction/index.md) |
| [`FailableIntToFloatFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntToFloatFunction.java#L28-L54) | A functional interface like [`IntToDoubleFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntToDoubleFunction.java#L28-L54) but for `float` that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableIntToFloatFunction/index.md) |
| [`FailableIntToLongFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntToLongFunction.java#L28-L54) | A functional interface like [`IntToLongFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntToLongFunction.java#L28-L54) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableIntToLongFunction/index.md) |
| [`FailableIntUnaryOperator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntUnaryOperator.java#L29-L90) | A functional interface like [`IntUnaryOperator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntUnaryOperator.java#L29-L90) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableIntUnaryOperator/index.md) |
| [`FailableLongBinaryOperator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableLongBinaryOperator.java#L28-L40) | A functional interface like [`LongBinaryOperator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableLongBinaryOperator.java#L28-L40) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableLongBinaryOperator/index.md) |
| [`FailableLongConsumer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableLongConsumer.java#L29-L69) | A functional interface like `LongConsumer` that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableLongConsumer/index.md) |
| [`FailableLongFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableLongFunction.java#L29-L56) | A functional interface like `LongFunction` that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableLongFunction/index.md) |
| [`FailableLongPredicate`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableLongPredicate.java#L29-L103) | A functional interface like [`LongPredicate`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableLongPredicate.java#L29-L103) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableLongPredicate/index.md) |
| [`FailableLongSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableLongSupplier.java#L28-L38) | A functional interface like [`LongSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableLongSupplier.java#L28-L38) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableLongSupplier/index.md) |
| [`FailableLongToDoubleFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableLongToDoubleFunction.java#L28-L54) | A functional interface like [`LongToDoubleFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableLongToDoubleFunction.java#L28-L54) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableLongToDoubleFunction/index.md) |
| [`FailableLongToIntFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableLongToIntFunction.java#L28-L54) | A functional interface like [`LongToIntFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableLongToIntFunction.java#L28-L54) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableLongToIntFunction/index.md) |
| [`FailableLongUnaryOperator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableLongUnaryOperator.java#L29-L90) | A functional interface like [`LongUnaryOperator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableLongUnaryOperator.java#L29-L90) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableLongUnaryOperator/index.md) |
| [`FailableObjDoubleConsumer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableObjDoubleConsumer.java#L29-L56) | A functional interface like [`ObjDoubleConsumer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableObjDoubleConsumer.java#L29-L56) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableObjDoubleConsumer/index.md) |
| [`FailableObjIntConsumer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableObjIntConsumer.java#L29-L56) | A functional interface like [`ObjIntConsumer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableObjIntConsumer.java#L29-L56) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableObjIntConsumer/index.md) |
| [`FailableObjLongConsumer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableObjLongConsumer.java#L29-L56) | A functional interface like [`ObjLongConsumer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableObjLongConsumer.java#L29-L56) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableObjLongConsumer/index.md) |
| [`FailablePredicate`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailablePredicate.java#L30-L106) | A functional interface like `Predicate` that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailablePredicate/index.md) |
| [`FailableRunnable`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableRunnable.java#L26-L35) | A functional interface like [`Runnable`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableRunnable.java#L26-L35) that declares a kind of `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableRunnable/index.md) |
| [`FailableShortSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableShortSupplier.java#L28-L38) | A functional interface like [`IntSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableIntSupplier.java#L28-L38) but for `short` that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableShortSupplier/index.md) |
| [`FailableSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableSupplier.java#L29-L66) | A functional interface like `Supplier` that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableSupplier/index.md) |
| [`FailableToBooleanFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableToBooleanFunction.java#L27-L54) | A functional interface like a `ToBooleanFunction` that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableToBooleanFunction/index.md) |
| [`FailableToDoubleBiFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableToDoubleBiFunction.java#L30-L59) | A functional interface like [`ToDoubleBiFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableToDoubleBiFunction.java#L30-L59) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableToDoubleBiFunction/index.md) |
| [`FailableToDoubleFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableToDoubleFunction.java#L29-L56) | A functional interface like `ToDoubleFunction` that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableToDoubleFunction/index.md) |
| [`FailableToIntBiFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableToIntBiFunction.java#L30-L59) | A functional interface like [`ToIntBiFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableToIntBiFunction.java#L30-L59) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableToIntBiFunction/index.md) |
| [`FailableToIntFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableToIntFunction.java#L29-L56) | A functional interface like `ToIntFunction` that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableToIntFunction/index.md) |
| [`FailableToLongBiFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableToLongBiFunction.java#L30-L59) | A functional interface like [`ToLongBiFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableToLongBiFunction.java#L30-L59) that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableToLongBiFunction/index.md) |
| [`FailableToLongFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableToLongFunction.java#L29-L56) | A functional interface like `ToLongFunction` that declares a `Throwable`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableToLongFunction/index.md) |
| [`Functions`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/Functions.java#L29-L151) | Factory for `Function`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/Functions/index.md) |
| [`IntToCharFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/IntToCharFunction.java#L33-L43) | Represents a function that accepts an int-valued argument and produces a char-valued result. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/IntToCharFunction/index.md) |
| [`MethodInvokers`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/MethodInvokers.java#L71-L259) | Converts `Method` objects to lambdas. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/MethodInvokers/index.md) |
| [`Predicates`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/Predicates.java#L27-L62) | Factory for `Predicate`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/Predicates/index.md) |
| [`Suppliers`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/Suppliers.java#L27-L73) | Helps use `Supplier`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/Suppliers/index.md) |
| [`ToBooleanBiFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/ToBooleanBiFunction.java#L31-L42) | A function that accepts two arguments and produces a boolean result. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/ToBooleanBiFunction/index.md) |
| [`TriConsumer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/TriConsumer.java#L40-L70) | Represents an operation that accepts three input arguments and returns no result. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/TriConsumer/index.md) |
| [`TriFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/TriFunction.java#L38-L65) | Represents a function that accepts three arguments and produces a result. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/TriFunction/index.md) |

| Highlighted overload | Inputs, result and decision |
|---|---|
| [`Failable.asSupplier(FailableSupplier<T, ?>)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/Failable.java#L384-L386) | Converts the given [`FailableSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableSupplier.java#L29-L66) into a standard `Supplier`. **Returns:** A standard `Supplier` [`Failable.asSupplier(FailableSupplier<T, ?>)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/Failable/index.md#entry-384) |
| [`FailableSupplier.get()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableSupplier.java#L65-L65) | Supplies an object **Returns:** A result [`FailableSupplier.get()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/function/FailableSupplier/index.md#entry-65) |


<a id="module-12-4"></a>
## Dependencies

<a id="module-12-4-task"></a>
### Trace helper packages and callers involved in failable callback adaptation

**External:** Java standard-library APIs. Direct test/build dependencies are explained in [the build workflow](#chapter-22).

**Outgoing explicit Lang imports:** org.apache.commons.lang3.exception — [src/main/java/org/apache/commons/lang3/function/MethodInvokers.java:L1-259](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/MethodInvokers.java#L1-L259); org.apache.commons.lang3.stream — [src/main/java/org/apache/commons/lang3/function/Failable.java:L1-692](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/Failable.java#L1-L692)

**Incoming explicit Lang imports:** org.apache.commons.lang3, org.apache.commons.lang3.builder, org.apache.commons.lang3.concurrent, org.apache.commons.lang3.concurrent.locks, org.apache.commons.lang3.event, org.apache.commons.lang3.stream, org.apache.commons.lang3.time, org.apache.commons.lang3.tuple.

<a id="module-12-5"></a>
## Configuration

<a id="module-12-5-task"></a>
### Configure failable callback adaptation with explicit arguments and options

Provide callbacks and generic types directly. Concurrent and stream helpers consume these interfaces; there is no separate service configuration.

<a id="module-12-6"></a>
## Usage Examples

<a id="module-12-6-task"></a>
### Check observable failable callback adaptation results against runnable code

[FailableCallbackExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples_iteration_3/FailableCallbackExample.java); repository type evidence: [`FailableSupplier`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableSupplier.java#L29-L66), [`Failable`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/Failable.java#L73-L692).

```java
public class FailableCallbackExample {
    public static void main(String[] args) throws Exception {
        org.apache.commons.lang3.function.FailableSupplier<Integer, java.io.IOException> read = () -> {
            try (java.io.StringReader reader = new java.io.StringReader("x")) {
                return reader.read();
            }
        };
        System.out.println(org.apache.commons.lang3.function.Failable.asSupplier(read).get());
    }
}
```

Expected standard output:

```text
120
```


<a id="chapter-13"></a>
# 13. Choose strict parsing, defaults or rational arithmetic



<a id="module-13-1"></a>
## Overview

<a id="module-13-1-task"></a>
### Decide when to choose strict parsing, defaults or rational arithmetic

**Package:** `org.apache.commons.lang3.math`.

Use NumberUtils for numeric parsing/conversion, Fraction for rational arithmetic and IEEE754rUtils for floating-point min/max behavior.

**Decision constraint:** Numeric range types live in the parent org.apache.commons.lang3 package, not this package. This is business-oriented math, not a scientific-computation framework.

Package contract: [src/main/java/org/apache/commons/lang3/math/package-info.java:L18-38](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/package-info.java#L18-L38). [Published package reference](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/math/package-summary.html).

<a id="module-13-2"></a>
## Architecture

<a id="module-13-2-task"></a>
### Trace state and responsibility for numeric parsing and rational arithmetic

Fractions are immutable. Numeric factories may choose different Number subclasses according to input; defaulting conversions deliberately behave differently from strict factories.

```plantuml
@startuml
package "org.apache.commons.lang3.math" {
  class "NumberUtils" as type0
  class "Fraction" as type1
}
@enduml
```

Declarations shown: [`NumberUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L34-L1700), [`Fraction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/Fraction.java#L38-L971).

<a id="module-13-3"></a>
## Public API

<a id="module-13-3-task"></a>
### Select the precise component and overload for numeric parsing and rational arithmetic

| Component | Responsibility and complete declared reference |
|---|---|
| [`Fraction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/Fraction.java#L38-L971) | [`Fraction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/Fraction.java#L38-L971) is a `Number` implementation that stores fractions accurately. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/math/Fraction/index.md) |
| [`IEEE754rUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/IEEE754rUtils.java#L32-L279) | Provides IEEE-754r variants of NumberUtils methods. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/math/IEEE754rUtils/index.md) |
| [`NumberUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L34-L1700) | Provides extra functionality for Java Number classes. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/math/NumberUtils/index.md) |

| Highlighted overload | Inputs, result and decision |
|---|---|
| [`NumberUtils.toInt(String, int)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L1441-L1447) | Converts a `String` to an `int`, returning a default value if the conversion fails. **Returns:** The int represented by the string, or the default if conversion fails. [`NumberUtils.toInt(String, int)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/math/NumberUtils/members-2.md#entry-1441) |
| [`NumberUtils.createNumber(String)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L355-L527) | Creates a `Number` from a `String`. **Returns:** Number created from the string (or null if the input is null). [`NumberUtils.createNumber(String)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/math/NumberUtils/members-1.md#entry-355) |
| [`Fraction.getFraction(int, int)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/Fraction.java#L195-L205) | Gets a [`Fraction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/Fraction.java#L38-L971) instance with the 2 parts of a fraction Y/Z. **Returns:** A new fraction instance [`Fraction.getFraction(int, int)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/math/Fraction/index.md#entry-195) |

Range classes belong to [core values](#chapter-4): [`Range`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/Range.java#L41-L675), [`IntegerRange`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/IntegerRange.java#L31-L121), [`LongRange`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/LongRange.java#L31-L122), [`DoubleRange`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/DoubleRange.java#L29-L112).

<a id="module-13-4"></a>
## Dependencies

<a id="module-13-4-task"></a>
### Trace helper packages and callers involved in numeric parsing and rational arithmetic

**External:** Java standard-library APIs. Direct test/build dependencies are explained in [the build workflow](#chapter-22).

**Outgoing explicit Lang imports:** org.apache.commons.lang3 — [src/main/java/org/apache/commons/lang3/math/NumberUtils.java:L1-1700](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L1-L1700)

**Incoming explicit Lang imports:** org.apache.commons.lang3, org.apache.commons.lang3.time.

<a id="module-13-5"></a>
## Configuration

<a id="module-13-5-task"></a>
### Configure numeric parsing and rational arithmetic with explicit arguments and options

Pass text/defaults or numerator/denominator values. Check denominator and overflow contracts before performing fraction arithmetic.

<a id="module-13-6"></a>
## Usage Examples

<a id="module-13-6-task"></a>
### Check observable numeric parsing and rational arithmetic results against runnable code

[NumberParsingExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples_iteration_3/NumberParsingExample.java); repository type evidence: [`NumberUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L34-L1700), [`Fraction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/Fraction.java#L38-L971).

```java
public class NumberParsingExample {
    public static void main(String[] args) throws Exception {
        System.out.println(org.apache.commons.lang3.math.NumberUtils.toInt("bad", 7));
        System.out.println(org.apache.commons.lang3.math.Fraction.getFraction(1, 2));
    }
}
```

Expected standard output:

```text
7
1/2
```


<a id="chapter-14"></a>
# 14. Change a wrapped value without assuming atomicity



<a id="module-14-1"></a>
## Overview

<a id="module-14-1-task"></a>
### Decide when to change a wrapped value without assuming atomicity

**Package:** `org.apache.commons.lang3.mutable`.

Keep stable wrapper identity while changing a primitive or object value.

**Decision constraint:** These wrappers are not thread-safe atomic counters. Keep ownership local or coordinate access externally.

Package contract: [src/main/java/org/apache/commons/lang3/mutable/package-info.java:L18-25](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/package-info.java#L18-L25). [Published package reference](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/mutable/package-summary.html).

<a id="module-14-2"></a>
## Architecture

<a id="module-14-2-task"></a>
### Trace state and responsibility for mutable wrapper ownership

Wrappers maintain per-instance mutable state and expose assignment, conversion and type-specific arithmetic.

```plantuml
@startuml
package "org.apache.commons.lang3.mutable" {
  class "MutableInt" as type0
}
@enduml
```

Declarations shown: [`MutableInt`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L34-L373).

<a id="module-14-3"></a>
## Public API

<a id="module-14-3-task"></a>
### Select the precise component and overload for mutable wrapper ownership

| Component | Responsibility and complete declared reference |
|---|---|
| [`Mutable`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/Mutable.java#L36-L66) | Provides mutable access to a value. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/mutable/Mutable/index.md) |
| [`MutableBoolean`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableBoolean.java#L38-L212) | A mutable `boolean` wrapper. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/mutable/MutableBoolean/index.md) |
| [`MutableByte`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableByte.java#L34-L383) | A mutable `byte` wrapper. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/mutable/MutableByte/index.md) |
| [`MutableDouble`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableDouble.java#L36-L409) | A mutable `double` wrapper. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/mutable/MutableDouble/index.md) |
| [`MutableFloat`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableFloat.java#L36-L412) | A mutable `float` wrapper. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/mutable/MutableFloat/index.md) |
| [`MutableInt`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L34-L373) | A mutable `int` wrapper. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/mutable/MutableInt/index.md) |
| [`MutableLong`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableLong.java#L34-L373) | A mutable `long` wrapper. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/mutable/MutableLong/index.md) |
| [`MutableObject`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableObject.java#L34-L128) | A mutable [`Object`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableObject.java#L34-L128) wrapper. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/mutable/MutableObject/index.md) |
| [`MutableShort`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableShort.java#L34-L383) | A mutable `short` wrapper. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/mutable/MutableShort/index.md) |

| Highlighted overload | Inputs, result and decision |
|---|---|
| [`MutableInt.increment()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L276-L278) | Increments the value. **Returns:** `void`: no return value; failure behavior is documented separately. [`MutableInt.increment()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/mutable/MutableInt/index.md#entry-276) |
| [`MutableInt.intValue()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L298-L301) | Returns the value of this MutableInt as an int. **Returns:** The numeric value represented by this object after conversion to type int. [`MutableInt.intValue()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/mutable/MutableInt/index.md#entry-298) |


<a id="module-14-4"></a>
## Dependencies

<a id="module-14-4-task"></a>
### Trace helper packages and callers involved in mutable wrapper ownership

**External:** Java standard-library APIs. Direct test/build dependencies are explained in [the build workflow](#chapter-22).

**Outgoing explicit Lang imports:** org.apache.commons.lang3 — [src/main/java/org/apache/commons/lang3/mutable/MutableBoolean.java:L1-212](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableBoolean.java#L1-L212)

**Incoming explicit Lang imports:** org.apache.commons.lang3, org.apache.commons.lang3.builder.

<a id="module-14-5"></a>
## Configuration

<a id="module-14-5-task"></a>
### Configure mutable wrapper ownership with explicit arguments and options

Construct with the desired initial value. No module-level environment setting is required.

<a id="module-14-6"></a>
## Usage Examples

<a id="module-14-6-task"></a>
### Check observable mutable wrapper ownership results against runnable code

[MutableCounterExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples_iteration_3/MutableCounterExample.java); repository type evidence: [`MutableInt`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L34-L373).

```java
public class MutableCounterExample {
    public static void main(String[] args) throws Exception {
        org.apache.commons.lang3.mutable.MutableInt counter = new org.apache.commons.lang3.mutable.MutableInt(1);
        counter.increment();
        System.out.println(counter.intValue());
    }
}
```

Expected standard output:

```text
2
```


<a id="chapter-15"></a>
# 15. Resolve members and generic types under JVM access rules



<a id="module-15-1"></a>
## Overview

<a id="module-15-1-task"></a>
### Decide when to resolve members and generic types under JVM access rules

**Package:** `org.apache.commons.lang3.reflect`.

Use high-level field, constructor, method, inheritance and reflective Type operations.

**Decision constraint:** Pick parameter types explicitly when overload selection would be ambiguous. Test-only add-opens flags from this POM do not automatically apply to consuming applications.

Package contract: [src/main/java/org/apache/commons/lang3/reflect/package-info.java:L18-26](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/package-info.java#L18-L26). [Published package reference](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/reflect/package-summary.html).

<a id="module-15-2"></a>
## Architecture

<a id="module-15-2-task"></a>
### Trace state and responsibility for reflective member and generic type lookup

Member discovery and invocation are distinct operations. Type literals/wrappers retain reflective type information; forcing accessibility may fail under JVM module/security restrictions.

```plantuml
@startuml
package "org.apache.commons.lang3.reflect" {
  class "TypeUtils" as type0
  class "MethodUtils" as type1
}
@enduml
```

Declarations shown: [`TypeUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/TypeUtils.java#L51-L2024), [`MethodUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L70-L1148).

<a id="module-15-3"></a>
## Public API

<a id="module-15-3-task"></a>
### Select the precise component and overload for reflective member and generic type lookup

| Component | Responsibility and complete declared reference |
|---|---|
| [`ConstructorUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/ConstructorUtils.java#L42-L343) | Utility reflection methods focused on constructors, modeled after [`MethodUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L70-L1148). [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/reflect/ConstructorUtils/index.md) |
| [`FieldUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/FieldUtils.java#L46-L929) | Utilities for working with `Field`s by reflection. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/reflect/FieldUtils/index.md) |
| [`InheritanceUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/InheritanceUtils.java#L26-L69) | Utility methods focusing on inheritance. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/reflect/InheritanceUtils/index.md) |
| [`MethodUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L70-L1148) | Utility reflection methods focused on `Method`s, originally from Commons BeanUtils. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/reflect/MethodUtils/index.md) |
| [`TypeLiteral`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java#L77-L124) | Type literal comparable to `javax.enterprise.util.TypeLiteral`, made generally available outside the JEE context. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/reflect/TypeLiteral/index.md) |
| [`TypeUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/TypeUtils.java#L51-L2024) | Utility methods focusing on type inspection, particularly with regard to generics. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/reflect/TypeUtils/index.md) |
| [`Typed`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/Typed.java#L28-L37) | Generalization of "has a type." [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/reflect/Typed/index.md) |

| Highlighted overload | Inputs, result and decision |
|---|---|
| [`TypeUtils.isAssignable(Type, Type)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/TypeUtils.java#L1204-L1206) | Tests if the subject type may be implicitly cast to the target type following the Java generics rules. **Returns:** `true` if `type` is assignable to `toType`. [`TypeUtils.isAssignable(Type, Type)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/reflect/TypeUtils/index.md#entry-1204) |
| [`MethodUtils.invokeMethod(Object, String, Object...)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L931-L935) | Invokes a named method whose parameter type matches the object type. **Returns:** The value returned by the invoked method. [`MethodUtils.invokeMethod(Object, String, Object...)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/reflect/MethodUtils/index.md#entry-931) |


<a id="module-15-4"></a>
## Dependencies

<a id="module-15-4-task"></a>
### Trace helper packages and callers involved in reflective member and generic type lookup

**External:** Java standard-library APIs. Direct test/build dependencies are explained in [the build workflow](#chapter-22).

**Outgoing explicit Lang imports:** org.apache.commons.lang3 — [src/main/java/org/apache/commons/lang3/reflect/TypeUtils.java:L1-2024](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/TypeUtils.java#L1-L2024); org.apache.commons.lang3.builder — [src/main/java/org/apache/commons/lang3/reflect/TypeUtils.java:L1-2024](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/TypeUtils.java#L1-L2024); org.apache.commons.lang3.stream — [src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java:L1-1148](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L1-L1148)

**Incoming explicit Lang imports:** org.apache.commons.lang3.builder, org.apache.commons.lang3.event, org.apache.commons.lang3.exception.

<a id="module-15-5"></a>
## Configuration

<a id="module-15-5-task"></a>
### Configure reflective member and generic type lookup with explicit arguments and options

Supply classes, names, targets, parameter types and access options required by the overload.

<a id="module-15-6"></a>
## Usage Examples

<a id="module-15-6-task"></a>
### Check observable reflective member and generic type lookup results against runnable code

[TypeAssignmentExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples_iteration_3/TypeAssignmentExample.java); repository type evidence: [`TypeUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/TypeUtils.java#L51-L2024).

```java
public class TypeAssignmentExample {
    public static void main(String[] args) throws Exception {
        System.out.println(org.apache.commons.lang3.reflect.TypeUtils.isAssignable(String.class, Object.class));
    }
}
```

Expected standard output:

```text
true
```


<a id="chapter-16"></a>
# 16. Collect streams with explicit delimiter and lifecycle choices



<a id="module-16-1"></a>
## Overview

<a id="module-16-1-task"></a>
### Decide when to collect streams with explicit delimiter and lifecycle choices

**Package:** `org.apache.commons.lang3.stream`.

Adapt collection-like sources, use primitive stream helpers or collect object elements into strings and other results.

**Decision constraint:** LangCollectors.joining() concatenates without a delimiter. joining(CharSequence) inserts the supplied delimiter. Consume a pipeline once; do not reuse a terminated stream.

Package contract: [src/main/java/org/apache/commons/lang3/stream/package-info.java:L18-29](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/package-info.java#L18-L29). [Published package reference](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/stream/package-summary.html).

<a id="module-16-2"></a>
## Architecture

<a id="module-16-2-task"></a>
### Trace state and responsibility for stream sources and collector selection

Adapters normalize collections, enumerations, iterables and iterators. Failable wrappers integrate function callbacks, without removing ordinary stream consumption/lifecycle rules.

```plantuml
@startuml
package "org.apache.commons.lang3.stream" {
  class "LangCollectors" as type0
  class "IntStreams" as type1
}
@enduml
```

Declarations shown: [`LangCollectors`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L43-L218), [`IntStreams`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/IntStreams.java#L29-L72).

<a id="module-16-3"></a>
## Public API

<a id="module-16-3-task"></a>
### Select the precise component and overload for stream sources and collector selection

| Component | Responsibility and complete declared reference |
|---|---|
| [`IntStreams`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/IntStreams.java#L29-L72) | Factory for `IntStream`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/stream/IntStreams/index.md) |
| [`LangCollectors`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L43-L218) | Implementations of [`Collector`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/Streams.java#L84-L124) that implement various reduction operations. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/stream/LangCollectors/index.md) |
| [`Streams`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/Streams.java#L77-L854) | Provides utility functions, and classes for working with the `java.util.stream` package, or more generally, with Java 8 lambdas. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/stream/Streams/index.md) |

| Highlighted overload | Inputs, result and decision |
|---|---|
| [`LangCollectors.joining()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L132-L134) | Concatenates object elements in encounter order without a delimiter. **Returns:** A Collector&lt;Object, ?, String&gt; producing delimiter-free concatenation in encounter order. [`LangCollectors.joining()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/stream/LangCollectors/index.md#entry-132) |
| [`LangCollectors.joining(CharSequence)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L154-L156) | Returns a `Collector` that concatenates the input elements, separated by the specified delimiter, in encounter order. **Returns:** A `Collector` which concatenates Object elements, separated by the specified delimiter, in encounter order. [`LangCollectors.joining(CharSequence)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/stream/LangCollectors/index.md#entry-154) |
| [`IntStreams.of(int...)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/IntStreams.java#L38-L41) | Null-safe version of `IntStream#of(int[])`. **Returns:** The new stream on `values` or `IntStream#empty()`. [`IntStreams.of(int...)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/stream/IntStreams/index.md#entry-38) |


<a id="module-16-4"></a>
## Dependencies

<a id="module-16-4-task"></a>
### Trace helper packages and callers involved in stream sources and collector selection

**External:** Java standard-library APIs. See the [JDK stream lifecycle reference](https://docs.oracle.com/javase/8/docs/api/java/util/stream/package-summary.html). Direct test/build dependencies are explained in [the build workflow](#chapter-22).

**Outgoing explicit Lang imports:** org.apache.commons.lang3 — [src/main/java/org/apache/commons/lang3/stream/Streams.java:L1-854](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/Streams.java#L1-L854); org.apache.commons.lang3.function — [src/main/java/org/apache/commons/lang3/stream/Streams.java:L1-854](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/Streams.java#L1-L854)

**Incoming explicit Lang imports:** org.apache.commons.lang3, org.apache.commons.lang3.builder, org.apache.commons.lang3.function, org.apache.commons.lang3.reflect.

<a id="module-16-5"></a>
## Configuration

<a id="module-16-5-task"></a>
### Configure stream sources and collector selection with explicit arguments and options

Choose source, callbacks and collector overload in code. No stream service or runtime configuration file is introduced.

<a id="module-16-6"></a>
## Usage Examples

<a id="module-16-6-task"></a>
### Check observable stream sources and collector selection results against runnable code

[JoinCollectorsExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples_iteration_3/JoinCollectorsExample.java); repository type evidence: [`LangCollectors`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L43-L218).

```java
public class JoinCollectorsExample {
    public static void main(String[] args) throws Exception {
        System.out.println(java.util.stream.Stream.of("a", "b")
            .collect(org.apache.commons.lang3.stream.LangCollectors.joining()));
        System.out.println(java.util.stream.Stream.of("a", "b")
            .collect(org.apache.commons.lang3.stream.LangCollectors.joining(",")));
    }
}
```

Expected standard output:

```text
ab
a,b
```


<a id="chapter-17"></a>
# 17. Maintain legacy substitution and tokenization safely



<a id="module-17-1"></a>
## Overview

<a id="module-17-1-task"></a>
### Decide when to maintain legacy substitution and tokenization safely

**Package:** `org.apache.commons.lang3.text`.

Maintain existing builders, substitution, tokenization, formatting, matching and word operations.

**Decision constraint:** Use the replacement named by each deprecation contract for new code. The example illustrates compatibility behavior, not a recommendation to introduce new legacy usages.

Package contract: [src/main/java/org/apache/commons/lang3/text/package-info.java:L18-35](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/package-info.java#L18-L35). [Published package reference](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/text/package-summary.html).

<a id="module-17-2"></a>
## Architecture

<a id="module-17-2-task"></a>
### Trace state and responsibility for legacy substitution and tokenization

This package is deprecated in favor of Apache Commons Text. Substitution resolves names through a map, system properties or a custom lookup; matchers/lookups are customization boundaries.

```plantuml
@startuml
package "org.apache.commons.lang3.text" {
  class "StrSubstitutor" as type0
}
@enduml
```

Declarations shown: [`StrSubstitutor`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L154-L1295).

<a id="module-17-3"></a>
## Public API

<a id="module-17-3-task"></a>
### Select the precise component and overload for legacy substitution and tokenization

| Component | Responsibility and complete declared reference |
|---|---|
| [`CompositeFormat`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/CompositeFormat.java#L33-L120) | Formats using one formatter and parses using a different formatter. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/CompositeFormat/index.md) |
| [`ExtendedMessageFormat`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/ExtendedMessageFormat.java#L85-L533) | Extends `java.text.MessageFormat` to allow pluggable/additional formatting options for embedded format elements. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/ExtendedMessageFormat/index.md) |
| [`FormatFactory`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/FormatFactory.java#L30-L43) | Format factory. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/FormatFactory/index.md) |
| [`FormattableUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/FormattableUtils.java#L41-L155) | Provides utilities for working with the `Formattable` interface. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/FormattableUtils/index.md) |
| [`StrBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/StrBuilder.java#L85-L3086) | Builds a string from constituent parts providing a more flexible and powerful API than StringBuffer. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/StrBuilder/index.md) |
| [`StrLookup`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/StrLookup.java#L46-L186) | Lookup a String key to a String value. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/StrLookup/index.md) |
| [`StrMatcher`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/StrMatcher.java#L38-L451) | A matcher class that can be queried to determine if a character array portion matches. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/StrMatcher/index.md) |
| [`StrSubstitutor`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L154-L1295) | Substitutes variables within a string by values. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/StrSubstitutor/index.md) |
| [`StrTokenizer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/StrTokenizer.java#L96-L1114) | Tokenizes a string based on delimiters (separators) and supporting quoting and ignored character concepts. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/StrTokenizer/index.md) |
| [`WordUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/WordUtils.java#L39-L797) | Operations on Strings that contain words. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/WordUtils/index.md) |

| Highlighted overload | Inputs, result and decision |
|---|---|
| [`StrSubstitutor.replace(Object, Map<String, V>)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L203-L205) | Replaces all the occurrences of variables in the given source object with their matching values from the map. **Returns:** The result of the replace operation. [`StrSubstitutor.replace(Object, Map<String, V>)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/StrSubstitutor/members-1.md#entry-203) |


<a id="module-17-4"></a>
## Dependencies

<a id="module-17-4-task"></a>
### Trace helper packages and callers involved in legacy substitution and tokenization

**External:** Java standard-library APIs. Direct test/build dependencies are explained in [the build workflow](#chapter-22).

**Outgoing explicit Lang imports:** org.apache.commons.lang3 — [src/main/java/org/apache/commons/lang3/text/WordUtils.java:L1-797](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/WordUtils.java#L1-L797); org.apache.commons.lang3.builder — [src/main/java/org/apache/commons/lang3/text/StrBuilder.java:L1-3086](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/StrBuilder.java#L1-L3086)

**Incoming explicit Lang imports:** org.apache.commons.lang3.

<a id="module-17-5"></a>
## Configuration

<a id="module-17-5-task"></a>
### Configure legacy substitution and tokenization with explicit arguments and options

Constructors/setters select prefixes, suffixes, resolution, delimiters, quoting and ignored characters.

<a id="module-17-6"></a>
## Usage Examples

<a id="module-17-6-task"></a>
### Check observable legacy substitution and tokenization results against runnable code

[LegacySubstitutionExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples_iteration_3/LegacySubstitutionExample.java); repository type evidence: [`StrSubstitutor`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L154-L1295).

```java
public class LegacySubstitutionExample {
    public static void main(String[] args) throws Exception {
        java.util.Map<String, String> values = java.util.Collections.singletonMap("name", "Ada");
        System.out.println(org.apache.commons.lang3.text.StrSubstitutor.replace("Hello ${name}", values));
    }
}
```

Expected standard output:

```text
Hello Ada
```


<a id="chapter-18"></a>
# 18. Count consumed code points in legacy translation



<a id="module-18-1"></a>
## Overview

<a id="module-18-1-task"></a>
### Decide when to count consumed code points in legacy translation

**Package:** `org.apache.commons.lang3.text.translate`.

Maintain lookup, character-sequence and code-point translators for existing escape/unescape pipelines.

**Decision constraint:** The three-argument translate returns int consumed input code points, not void or output length; zero means no match. These classes are deprecated in favor of Commons Text.

Package contract: [src/main/java/org/apache/commons/lang3/text/translate/package-info.java:L18-31](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/package-info.java#L18-L31). [Published package reference](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/text/translate/package-summary.html).

<a id="module-18-2"></a>
## Architecture

<a id="module-18-2-task"></a>
### Trace state and responsibility for legacy translation consumption

Aggregate translation tries translators in order until one consumes input. LookupTranslator attempts the longest table match at the supplied index.

```plantuml
@startuml
package "org.apache.commons.lang3.text.translate" {
  class "LookupTranslator" as type0
  class "CharSequenceTranslator" as type1
}
@enduml
```

Declarations shown: [`LookupTranslator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java#L32-L95), [`CharSequenceTranslator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L38-L149).

<a id="module-18-3"></a>
## Public API

<a id="module-18-3-task"></a>
### Select the precise component and overload for legacy translation consumption

| Component | Responsibility and complete declared reference |
|---|---|
| [`AggregateTranslator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/AggregateTranslator.java#L33-L63) | Executes a sequence of translators one after the other. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/translate/AggregateTranslator/index.md) |
| [`CharSequenceTranslator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L38-L149) | An API for translating text. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/translate/CharSequenceTranslator/index.md) |
| [`CodePointTranslator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/CodePointTranslator.java#L31-L62) | Helper subclass to CharSequenceTranslator to allow for translations that will replace up to one character at a time. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/translate/CodePointTranslator/index.md) |
| [`EntityArrays`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/EntityArrays.java#L29-L482) | Class holding various entity data for HTML and XML - generally for use with the LookupTranslator. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/translate/EntityArrays/index.md) |
| [`JavaUnicodeEscaper`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/JavaUnicodeEscaper.java#L27-L94) | Translates code points to their Unicode escaped value suitable for Java source. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/translate/JavaUnicodeEscaper/index.md) |
| [`LookupTranslator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java#L32-L95) | Translates a value using a lookup table. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/translate/LookupTranslator/index.md) |
| [`NumericEntityEscaper`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/NumericEntityEscaper.java#L30-L122) | Translates code points to their XML numeric entity escaped value. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/translate/NumericEntityEscaper/index.md) |
| [`NumericEntityUnescaper`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/NumericEntityUnescaper.java#L37-L162) | Translate XML numeric entities of the form &#[xX]?\d+;? to the specific code point. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/translate/NumericEntityUnescaper/index.md) |
| [`OctalUnescaper`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/OctalUnescaper.java#L37-L81) | Translate escaped octal Strings back to their octal values. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/translate/OctalUnescaper/index.md) |
| [`UnicodeEscaper`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/UnicodeEscaper.java#L32-L148) | Translates code points to their Unicode escaped value. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/translate/UnicodeEscaper/index.md) |
| [`UnicodeUnescaper`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/UnicodeUnescaper.java#L37-L82) | Translates escaped Unicode values of the form \\u+\d\d\d\d back to Unicode. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/translate/UnicodeUnescaper/index.md) |
| [`UnicodeUnpairedSurrogateRemover`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/UnicodeUnpairedSurrogateRemover.java#L29-L49) | Helper subclass to CharSequenceTranslator to remove unpaired surrogates. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/translate/UnicodeUnpairedSurrogateRemover/index.md) |

| Highlighted overload | Inputs, result and decision |
|---|---|
| [`LookupTranslator.translate(CharSequence, int, Writer)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java#L74-L94) | Writes the longest matching replacement at the supplied index and returns the int number of input code points consumed, or zero when no match exists. **Returns:** `int`: consumed input code points; `0` for no match. Replacement text is written to the Writer. [`LookupTranslator.translate(CharSequence, int, Writer)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/translate/LookupTranslator/index.md#entry-74) |
| [`CharSequenceTranslator.translate(CharSequence)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L67-L79) | Helper for non-Writer usage. **Returns:** String output of translation. [`CharSequenceTranslator.translate(CharSequence)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/text/translate/CharSequenceTranslator/index.md#entry-67) |


<a id="module-18-4"></a>
## Dependencies

<a id="module-18-4-task"></a>
### Trace helper packages and callers involved in legacy translation consumption

**External:** Java standard-library APIs. Direct test/build dependencies are explained in [the build workflow](#chapter-22).

**Outgoing explicit Lang imports:** org.apache.commons.lang3 — [src/main/java/org/apache/commons/lang3/text/translate/UnicodeUnescaper.java:L1-82](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/UnicodeUnescaper.java#L1-L82)

**Incoming explicit Lang imports:** org.apache.commons.lang3.

<a id="module-18-5"></a>
## Configuration

<a id="module-18-5-task"></a>
### Configure legacy translation consumption with explicit arguments and options

Pass lookup tables/ranges and translator order. Supply input, index and Writer to the consumption-reporting overload.

<a id="module-18-6"></a>
## Usage Examples

<a id="module-18-6-task"></a>
### Check observable legacy translation consumption results against runnable code

[LookupConsumptionExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples_iteration_3/LookupConsumptionExample.java); repository type evidence: [`LookupTranslator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java#L32-L95).

```java
public class LookupConsumptionExample {
    public static void main(String[] args) throws Exception {
        org.apache.commons.lang3.text.translate.LookupTranslator translator =
            new org.apache.commons.lang3.text.translate.LookupTranslator(new String[][] {{"ab", "X"}});
        java.io.StringWriter writer = new java.io.StringWriter();
        int consumed = translator.translate("ab", 0, writer);
        System.out.println(consumed);
        System.out.println(writer.toString());
        System.out.println(translator.translate("z", 0, writer));
    }
}
```

Expected standard output:

```text
2
X
0
```


<a id="chapter-19"></a>
# 19. Separate deterministic date formatting from stopwatch state



<a id="module-19-1"></a>
## Overview

<a id="module-19-1-task"></a>
### Decide when to separate deterministic date formatting from stopwatch state

**Package:** `org.apache.commons.lang3.time`.

Manipulate dates/calendars, parse/print values, format durations, work with time zones/instants or measure elapsed work.

**Decision constraint:** Choose explicit locale/time zone for reproducible formatting. Follow start/stop/reset and suspend/resume transitions; a stopwatch is not a shared thread-safe timer.

Package contract: [src/main/java/org/apache/commons/lang3/time/package-info.java:L18-29](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/package-info.java#L18-L29). [Published package reference](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/time/package-summary.html).

<a id="module-19-2"></a>
## Architecture

<a id="module-19-2-task"></a>
### Trace state and responsibility for date formatting and stopwatch state

FastDateFormat delegates printing/parsing and caches instances keyed by pattern/time zone/locale. StopWatch instead maintains a mutable measurement lifecycle.

```plantuml
@startuml
package "org.apache.commons.lang3.time" {
  class "FastDateFormat" as type0
  class "StopWatch" as type1
}
@enduml
```

Declarations shown: [`FastDateFormat`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L91-L666), [`StopWatch`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/StopWatch.java#L74-L842).

<a id="module-19-3"></a>
## Public API

<a id="module-19-3-task"></a>
### Select the precise component and overload for date formatting and stopwatch state

| Component | Responsibility and complete declared reference |
|---|---|
| [`CalendarUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/CalendarUtils.java#L36-L241) | Helps use `Calendar`s. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/time/CalendarUtils/index.md) |
| [`DateFormatUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/DateFormatUtils.java#L45-L427) | Date and time formatting utilities and constants. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/time/DateFormatUtils/index.md) |
| [`DateParser`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/DateParser.java#L37-L125) | DateParser is the "missing" interface for the parsing methods of `java.text.DateFormat`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/time/DateParser/index.md) |
| [`DatePrinter`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/DatePrinter.java#L36-L178) | DatePrinter is the "missing" interface for the format methods of `java.text.DateFormat`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/time/DatePrinter/index.md) |
| [`DateUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/DateUtils.java#L65-L2042) | A suite of utilities surrounding the use of the `java.util.Calendar` and `java.util.Date` object. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/time/DateUtils/index.md) |
| [`DurationFormatUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/DurationFormatUtils.java#L92-L780) | Duration formatting utilities and constants. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/time/DurationFormatUtils/index.md) |
| [`DurationUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/DurationUtils.java#L41-L301) | Utilities for `Duration`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/time/DurationUtils/index.md) |
| [`FastDateFormat`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L91-L666) | FastDateFormat is a fast and thread-safe version of `java.text.SimpleDateFormat`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/time/FastDateFormat/index.md) |
| [`FastDateParser`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastDateParser.java#L94-L1363) | FastDateParser is a fast and thread-safe version of `java.text.SimpleDateFormat`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/time/FastDateParser/index.md) |
| [`FastDatePrinter`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastDatePrinter.java#L103-L1729) | FastDatePrinter is a fast and thread-safe version of `java.text.SimpleDateFormat`. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/time/FastDatePrinter/index.md) |
| [`FastTimeZone`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastTimeZone.java#L29-L104) | Faster methods to produce custom time zones. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/time/FastTimeZone/index.md) |
| [`Instants`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/Instants.java#L27-L98) | Works with `Instant`s. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/time/Instants/index.md) |
| [`StopWatch`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/StopWatch.java#L74-L842) | [`StopWatch`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/StopWatch.java#L74-L842) provides a convenient API for timings. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/time/StopWatch/index.md) |
| [`TimeZones`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/TimeZones.java#L34-L98) | Helps work with `java.util.TimeZone`s. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/time/TimeZones/index.md) |

| Highlighted overload | Inputs, result and decision |
|---|---|
| [`FastDateFormat.getInstance(String, TimeZone, Locale)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L313-L315) | Gets a formatter instance using the specified pattern, time zone and locale. **Returns:** A pattern based date/time formatter. [`FastDateFormat.getInstance(String, TimeZone, Locale)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/time/FastDateFormat/index.md#entry-313) |
| [`FastDateFormat.format(long)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L513-L516) | Formats a millisecond `long` value. **Returns:** The formatted string. [`FastDateFormat.format(long)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/time/FastDateFormat/index.md#entry-513) |
| [`StopWatch.start()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/StopWatch.java#L727-L738) | Starts this StopWatch. **Returns:** `void`: no return value; failure behavior is documented separately. [`StopWatch.start()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/time/StopWatch/index.md#entry-727) |


<a id="module-19-4"></a>
## Dependencies

<a id="module-19-4-task"></a>
### Trace helper packages and callers involved in date formatting and stopwatch state

**External:** Java standard-library APIs. Direct test/build dependencies are explained in [the build workflow](#chapter-22).

**Outgoing explicit Lang imports:** org.apache.commons.lang3 — [src/main/java/org/apache/commons/lang3/time/TimeZones.java:L1-98](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/TimeZones.java#L1-L98); org.apache.commons.lang3.exception — [src/main/java/org/apache/commons/lang3/time/FastDatePrinter.java:L1-1729](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastDatePrinter.java#L1-L1729); org.apache.commons.lang3.function — [src/main/java/org/apache/commons/lang3/time/StopWatch.java:L1-842](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/StopWatch.java#L1-L842); org.apache.commons.lang3.math — [src/main/java/org/apache/commons/lang3/time/DurationUtils.java:L1-301](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/DurationUtils.java#L1-L301); org.apache.commons.lang3.tuple — [src/main/java/org/apache/commons/lang3/time/StopWatch.java:L1-842](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/StopWatch.java#L1-L842)

**Incoming explicit Lang imports:** org.apache.commons.lang3.

<a id="module-19-5"></a>
## Configuration

<a id="module-19-5-task"></a>
### Configure date formatting and stopwatch state with explicit arguments and options

Factories accept pattern, locale and zone. Duration formatting has its own token language, not an arbitrary date-format pattern.

<a id="module-19-6"></a>
## Usage Examples

<a id="module-19-6-task"></a>
### Check observable date formatting and stopwatch state results against runnable code

[UtcDateExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples_iteration_3/UtcDateExample.java); repository type evidence: [`FastDateFormat`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L91-L666).

```java
public class UtcDateExample {
    public static void main(String[] args) throws Exception {
        org.apache.commons.lang3.time.FastDateFormat format =
            org.apache.commons.lang3.time.FastDateFormat.getInstance("yyyy-MM-dd",
                java.util.TimeZone.getTimeZone("UTC"), java.util.Locale.ROOT);
        System.out.println(format.format(0L));
    }
}
```

Expected standard output:

```text
1970-01-01
```


<a id="chapter-20"></a>
# 20. Return associated values without hiding element mutability



<a id="module-20-1"></a>
## Overview

<a id="module-20-1-task"></a>
### Decide when to return associated values without hiding element mutability

**Package:** `org.apache.commons.lang3.tuple`.

Keep two or three typed element references together using mutable or immutable pairs/triples.

**Decision constraint:** Immutable tuple slots do not make referenced values immutable or thread-safe. Choose the element ownership policy as well as the tuple implementation.

Package contract: [src/main/java/org/apache/commons/lang3/tuple/package-info.java:L18-23](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/package-info.java#L18-L23). [Published package reference](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/tuple/package-summary.html).

<a id="module-20-2"></a>
## Architecture

<a id="module-20-2-task"></a>
### Trace state and responsibility for tuple element ownership

Pair implements Map.Entry: left is key and right is value. Tuple comparisons are element-wise according to each type's contract.

```plantuml
@startuml
package "org.apache.commons.lang3.tuple" {
  class "Pair" as type0
}
@enduml
```

Declarations shown: [`Pair`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276).

<a id="module-20-3"></a>
## Public API

<a id="module-20-3-task"></a>
### Select the precise component and overload for tuple element ownership

| Component | Responsibility and complete declared reference |
|---|---|
| [`ImmutablePair`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/ImmutablePair.java#L39-L203) | An immutable pair consisting of two `Object` elements. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/tuple/ImmutablePair/index.md) |
| [`ImmutableTriple`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/ImmutableTriple.java#L39-L167) | An immutable triple consisting of three `Object` elements. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/tuple/ImmutableTriple/index.md) |
| [`MutablePair`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/MutablePair.java#L33-L195) | A mutable pair consisting of two `Object` elements. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/tuple/MutablePair/index.md) |
| [`MutableTriple`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/MutableTriple.java#L33-L172) | A mutable triple consisting of three `Object` elements. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/tuple/MutableTriple/index.md) |
| [`Pair`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276) | A pair consisting of two elements. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/tuple/Pair/index.md) |
| [`Triple`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Triple.java#L43-L208) | A triple consisting of three elements. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/tuple/Triple/index.md) |

| Highlighted overload | Inputs, result and decision |
|---|---|
| [`Pair.of(L, R)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L83-L85) | Creates an immutable pair of two objects inferring the generic types. **Returns:** An immutable pair formed from the two parameters, not null. [`Pair.of(L, R)`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/tuple/Pair/index.md#entry-83) |
| [`Pair.getRight()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L219-L219) | Gets the right element from this pair. **Returns:** The right element, may be null. [`Pair.getRight()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/tuple/Pair/index.md#entry-219) |


<a id="module-20-4"></a>
## Dependencies

<a id="module-20-4-task"></a>
### Trace helper packages and callers involved in tuple element ownership

**External:** Java standard-library APIs. Pair's map-entry behavior complements the [JDK Map.Entry contract](https://docs.oracle.com/javase/8/docs/api/java/util/Map.Entry.html). Direct test/build dependencies are explained in [the build workflow](#chapter-22).

**Outgoing explicit Lang imports:** org.apache.commons.lang3.builder — [src/main/java/org/apache/commons/lang3/tuple/Triple.java:L1-209](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Triple.java#L1-L209); org.apache.commons.lang3.function — [src/main/java/org/apache/commons/lang3/tuple/Pair.java:L1-276](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L1-L276)

**Incoming explicit Lang imports:** org.apache.commons.lang3.builder, org.apache.commons.lang3.exception, org.apache.commons.lang3.time.

<a id="module-20-5"></a>
## Configuration

<a id="module-20-5-task"></a>
### Configure tuple element ownership with explicit arguments and options

Pass elements to a constructor/factory and choose mutable versus immutable slots.

<a id="module-20-6"></a>
## Usage Examples

<a id="module-20-6-task"></a>
### Check observable tuple element ownership results against runnable code

[TupleExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples_iteration_3/TupleExample.java); repository type evidence: [`Pair`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276).

```java
public class TupleExample {
    public static void main(String[] args) throws Exception {
        org.apache.commons.lang3.tuple.Pair<String, Integer> item =
            org.apache.commons.lang3.tuple.Pair.of("answer", 42);
        System.out.println(item.getRight());
    }
}
```

Expected standard output:

```text
42
```


<a id="chapter-21"></a>
# 21. Handle mutable backing bits and consumed tokenizer state



<a id="module-21-1"></a>
## Overview

<a id="module-21-1-task"></a>
### Decide when to handle mutable backing bits and consumed tokenizer state

**Package:** `org.apache.commons.lang3.util`.

Use a fluent BitSet wrapper or iterate and convert tokens from a StringTokenizer.

**Decision constraint:** Calling bitSet() exposes the backing BitSet. A toList() conversion consumes tokens; a later traversal need not return the same sequence.

Package contract: [src/main/java/org/apache/commons/lang3/util/package-info.java:L18-23](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/package-info.java#L18-L23). [Published package reference](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/util/package-summary.html).

<a id="module-21-2"></a>
## Architecture

<a id="module-21-2-task"></a>
### Trace state and responsibility for backing bits and tokenizer consumption

The bit-set wrapper delegates to mutable backing state. Tokenizer iteration/conversion consumes tokenizer state rather than replaying an immutable token sequence.

```plantuml
@startuml
package "org.apache.commons.lang3.util" {
  class "FluentBitSet" as type0
  class "IterableStringTokenizer" as type1
}
@enduml
```

Declarations shown: [`FluentBitSet`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L38-L636), [`IterableStringTokenizer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L35-L114).

<a id="module-21-3"></a>
## Public API

<a id="module-21-3-task"></a>
### Select the precise component and overload for backing bits and tokenizer consumption

| Component | Responsibility and complete declared reference |
|---|---|
| [`FluentBitSet`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L38-L636) | A fluent [`BitSet`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L38-L636) with additional operations. [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/util/FluentBitSet/index.md) |
| [`IterableStringTokenizer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L35-L114) | A [`StringTokenizer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L35-L114) that implements `Iterable``&lt;String&gt;` and conversion methods [`#toList()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L100-L104) and [`#toStream()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L111-L113). [Declared API](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/util/IterableStringTokenizer/index.md) |

| Highlighted overload | Inputs, result and decision |
|---|---|
| [`FluentBitSet.bitSet()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L127-L129) | Gets the wrapped bit set. **Returns:** The wrapped bit set. [`FluentBitSet.bitSet()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/util/FluentBitSet/index.md#entry-127) |
| [`IterableStringTokenizer.toList()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L100-L104) | Returns a new `List` containing the tokenizer elements. **Returns:** A new `List`. [`IterableStringTokenizer.toList()`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference_iteration_3/util/IterableStringTokenizer/index.md#entry-100) |


<a id="module-21-4"></a>
## Dependencies

<a id="module-21-4-task"></a>
### Trace helper packages and callers involved in backing bits and tokenizer consumption

**External:** Java standard-library APIs. Direct test/build dependencies are explained in [the build workflow](#chapter-22).

**Outgoing explicit Lang imports:** org.apache.commons.lang3 — [src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java:L1-114](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L1-L114)

**Incoming explicit Lang imports:** org.apache.commons.lang3.exception.

<a id="module-21-5"></a>
## Configuration

<a id="module-21-5-task"></a>
### Configure backing bits and tokenizer consumption with explicit arguments and options

Supply indexes/ranges, input text and delimiter options. Coordinate sharing of the mutable backing object yourself.

<a id="module-21-6"></a>
## Usage Examples

<a id="module-21-6-task"></a>
### Check observable backing bits and tokenizer consumption results against runnable code

[JdkCompanionsExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples_iteration_3/JdkCompanionsExample.java); repository type evidence: [`FluentBitSet`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L38-L636), [`IterableStringTokenizer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L35-L114).

```java
public class JdkCompanionsExample {
    public static void main(String[] args) throws Exception {
        org.apache.commons.lang3.util.FluentBitSet bits = new org.apache.commons.lang3.util.FluentBitSet();
        bits.set(2).set(5);
        System.out.println(bits.cardinality());
        System.out.println(new org.apache.commons.lang3.util.IterableStringTokenizer("a b").toList());
    }
}
```

Expected standard output:

```text
2
[a, b]
```


<a id="chapter-22"></a>
# 22. Run the right build checks and inspect their configuration

<a id="task-22-1"></a>
## Match the Maven invocation to the intended outcome

Plain mvn invokes the configured default goal: clean/verify plus RAT, Checkstyle, japicmp, SpotBugs, PMD and Javadoc.
The Java-8 profile omits the explicit Javadoc goal for remote-link compatibility.
Evidence: [pom.xml:L179-193](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L179-L193) and [pom.xml:L475-512](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L475-L512).

```bash
mvn test
mvn -Dtest=StringUtilsTest test
mvn clean verify
mvn javadoc:javadoc
mvn -Pbenchmark -Dbenchmark=org.apache.commons.lang3.StringUtilsJoinBenchmark test
```

Use the [Maven lifecycle reference](https://maven.apache.org/guides/introduction/introduction-to-the-lifecycle.html) to distinguish a lifecycle phase from an explicit plugin goal.
Test selection includes **/*Test.java: [pom.xml:L253-270](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L253-L270).
The JMH profile sets skipTests and writes target/jmh-result.${benchmark}.json; it does not replace unit-test validation: [pom.xml:L555-603](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L555-L603).

<a id="task-22-2"></a>
## Separate production dependencies from test and publishing tools

| Dependency/tool | Role and declared version policy |
|---|---|
| JUnit Jupiter / Pioneer | Tests/extensions; managed versions |
| EasyMock | Test mocks, explicit 5.6.0 |
| Mockito inline | Test instrumentation, managed version |
| Commons Text | Test/Javadoc linkage, property 1.15.0; not a direct production dependency |
| JMH core / annotation processor | Benchmarks, property/parent-resolved versions |
| Commons IO | Additional Javadoc dependency, property 2.22.0 |
| RAT / Checkstyle / japicmp | License, style and compatibility gates |
| SpotBugs / PMD / JaCoCo | Static analysis and configured coverage gates |
| Assembly / JAR / Javadoc / SCM publish | Distributions, module metadata and site/API publication |

Evidence: [pom.xml:L60-103](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L60-L103), [pom.xml:L165-177](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L165-L177), [pom.xml:L212-323](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L212-L323).
Configured coverage thresholds are not measured results. Parent-managed versions are not guessed.

<a id="task-22-3"></a>
## Find the profile or rule responsible for a build difference

Source encoding is ISO-8859-1; reporting uses UTF-8. heapSize/extraArgs/systemProperties/agentArgs compose argLine with a default -Xmx1G heap: [pom.xml:L117-127](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L117-L127).

| Profile | Effect |
|---|---|
| java8 | Alternate SpotBugs filter and default-goal adjustment |
| java9+ | Test-only opens for selected java.base reflection targets |
| java15 | Declares a parser-test exclusion; verify the current filename |
| java-21-up | Dynamic agent loading for Mockito tests |
| java-25-up | Coverage-property override |
| benchmark | JMH compilation/execution |
| largeheap | -Xmx1024m and test.large.heap=true |
| setup-checkout | Missing site-content triggers pre-site SVN checkout/update |

Profile evidence: [pom.xml:L433-611](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L433-L611). Site preparation requires network/SVN and writes checkout content; do not invoke it blindly.
Inspect the actual rules: [src/conf/pmd-ruleset.xml:L1-27](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/conf/pmd-ruleset.xml#L1-L27), [src/conf/pmd-exclude.properties:L1-25](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/conf/pmd-exclude.properties#L1-L25), [src/conf/spotbugs-exclude-filter.xml:L1-246](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/conf/spotbugs-exclude-filter.xml#L1-L246), [src/conf/spotbugs-exclude-filter-java8-sb-4.8.6.xml:L1-247](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/conf/spotbugs-exclude-filter-java8-sb-4.8.6.xml#L1-L247), [src/site/resources/checkstyle/checkstyle.xml:L1-97](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/resources/checkstyle/checkstyle.xml#L1-L97), [src/site/resources/checkstyle/checkstyle-suppressions.xml:L1-29](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/resources/checkstyle/checkstyle-suppressions.xml#L1-L29).
The import rule disallows java.sql and javax.sql imports, not runtime database connections: [src/conf/checkstyle/import-control.xml:L21-24](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/conf/checkstyle/import-control.xml#L21-L24).
Distribution/site definitions: [src/assembly/bin.xml:L1-49](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/assembly/bin.xml#L1-L49), [src/assembly/src.xml:L1-46](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/assembly/src.xml#L1-L46), [src/site/site.xml:L1-50](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/site.xml#L1-L50).

<a id="task-22-4"></a>
## Read CI and repository rules without assuming successful jobs

The checked-in matrix spans Ubuntu/Windows/macOS and Java 8, 11, 17, 21, 25 and 27, with experimental Ubuntu 28-ea: [.github/workflows/maven.yml:L27-59](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.github/workflows/maven.yml#L27-L59).
This is configured behavior, not proof the jobs pass.
Repository administration: [.asf.yaml:L16-53](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.asf.yaml#L16-L53), [.gitattributes:L18-24](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.gitattributes#L18-L24), [.gitignore:L1-29](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.gitignore#L1-L29).
Security workflows: [.github/workflows/codeql-analysis.yml:L16-86](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.github/workflows/codeql-analysis.yml#L16-L86), [.github/workflows/dependency-review.yml:L18-31](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.github/workflows/dependency-review.yml#L18-L31), [.github/workflows/scorecards-analysis.yml:L16-69](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.github/workflows/scorecards-analysis.yml#L16-L69).

<a id="chapter-23"></a>
# 23. Exercise failure paths before integrating shared state

<a id="task-23-1"></a>
## Verify cumulative thresholds, reset and overflow protection

The breaker checks accumulated usage, not each increment in isolation. This example tests ordinary equality, exceeding the threshold, reset, zero threshold, saturation and negative rejection.
Implementation: [src/main/java/org/apache/commons/lang3/concurrent/ThresholdCircuitBreaker.java:L77-145](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/ThresholdCircuitBreaker.java#L77-L145).

[CumulativeBreakerExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples_iteration_3/CumulativeBreakerExample.java); repository type evidence: [`ThresholdCircuitBreaker`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/ThresholdCircuitBreaker.java#L55-L147).

```java
public class CumulativeBreakerExample {
    public static void main(String[] args) throws Exception {
        org.apache.commons.lang3.concurrent.ThresholdCircuitBreaker breaker =
            new org.apache.commons.lang3.concurrent.ThresholdCircuitBreaker(10);
        System.out.println(breaker.incrementAndCheckState(4L));
        System.out.println(breaker.incrementAndCheckState(6L));
        System.out.println(breaker.incrementAndCheckState(1L));
        breaker.close();
        System.out.println(breaker.checkState());
        System.out.println(new org.apache.commons.lang3.concurrent.ThresholdCircuitBreaker(0).incrementAndCheckState(0L));
        System.out.println(new org.apache.commons.lang3.concurrent.ThresholdCircuitBreaker(Long.MAX_VALUE)
            .incrementAndCheckState(Long.MAX_VALUE));
        try { breaker.incrementAndCheckState(-1L); }
        catch (IllegalArgumentException expected) { System.out.println("negative rejected"); }
    }
}
```

Expected standard output:

```text
true
true
false
true
false
false
negative rejected
```


<a id="task-23-2"></a>
## Verify that a listener failure can prevent later delivery

This example checks delivery count without assuming the proxy exposes the original exception type directly.
The default handler rethrows listener failures: [src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java:L70-132](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L70-L132).

[ListenerFailureExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples_iteration_3/ListenerFailureExample.java); repository type evidence: [`EventListenerSupport`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L68-L364).

```java
public class ListenerFailureExample {
    public static void main(String[] args) throws Exception {
        java.util.concurrent.atomic.AtomicInteger later = new java.util.concurrent.atomic.AtomicInteger();
        org.apache.commons.lang3.event.EventListenerSupport<Runnable> listeners =
            org.apache.commons.lang3.event.EventListenerSupport.create(Runnable.class);
        listeners.addListener(() -> { throw new IllegalStateException("listener failed"); });
        listeners.addListener(() -> later.incrementAndGet());
        try { listeners.fire().run(); }
        catch (RuntimeException expected) { System.out.println("dispatch stopped"); }
        System.out.println(later.get());
    }
}
```

Expected standard output:

```text
dispatch stopped
0
```


<a id="task-23-3"></a>
## Reject an invalid stopwatch transition and reset explicitly

A running watch cannot be started again; after stop/reset it is no longer started. This demonstrates lifecycle checks, not a benchmark.
Declaration and implementation: [src/main/java/org/apache/commons/lang3/time/StopWatch.java:L74-842](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/StopWatch.java#L74-L842).

[StopWatchStateExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples_iteration_3/StopWatchStateExample.java); repository type evidence: [`StopWatch`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/StopWatch.java#L74-L842).

```java
public class StopWatchStateExample {
    public static void main(String[] args) throws Exception {
        org.apache.commons.lang3.time.StopWatch watch = org.apache.commons.lang3.time.StopWatch.createStarted();
        try { watch.start(); }
        catch (IllegalStateException expected) { System.out.println("already started"); }
        watch.stop();
        watch.reset();
        System.out.println(watch.isStarted());
    }
}
```

Expected standard output:

```text
already started
false
```


<a id="task-23-4"></a>
## Observe mutation through an escaped backing BitSet

The wrapper does not own an immutable copy returned by bitSet(); changing that object changes visible state.
Evidence: [src/main/java/org/apache/commons/lang3/util/FluentBitSet.java:L127-129](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L127-L129).

[BackingStateExample.java](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples_iteration_3/BackingStateExample.java); repository type evidence: [`FluentBitSet`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L38-L636).

```java
public class BackingStateExample {
    public static void main(String[] args) throws Exception {
        org.apache.commons.lang3.util.FluentBitSet wrapper = new org.apache.commons.lang3.util.FluentBitSet();
        wrapper.bitSet().set(9);
        System.out.println(wrapper.get(9));
    }
}
```

Expected standard output:

```text
true
```


<a id="task-23-5"></a>
## Follow task results, listener calls and tuple references

[src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java:L132-158](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L132-L158) installs a task before running it outside the map's internal locks:

```plantuml
@startuml
actor Caller
participant Memoizer
participant "ConcurrentMap<I, Future<O>>" as Cache
Caller -> Memoizer : compute(key)
Memoizer -> Cache : get(key)
alt no cached future
  Memoizer -> Cache : putIfAbsent(key, task)
  alt this caller installs task
    Memoizer -> Memoizer : task.run() outside map locks
  end
end
Memoizer -> Memoizer : future.get()
alt successful task
  Memoizer --> Caller : value
else task failed
  opt recalculate is true
    Memoizer -> Cache : remove(key, future)
  end
  Memoizer --> Caller : propagate failure
end
@enduml
```

The listener flow below follows [src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java:L122-132](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L122-L132):

```plantuml
@startuml
start
:Call listener method on proxy;
while (another registered listener?) is (yes)
  :Invoke listener in order;
  if (listener throws?) then (yes)
    :Apply throwable handler;
    if (handler rethrows?) then (yes)
      :Propagate failure;
      stop
    endif
  endif
endwhile (no)
:Return null from invocation handler;
stop
@enduml
```

Tuple slots retain references, not persisted entities: [src/main/java/org/apache/commons/lang3/tuple/Pair.java:L46-276](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276) and [src/main/java/org/apache/commons/lang3/tuple/Triple.java:L43-208](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Triple.java#L43-L208).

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
entity "Referenced Java value" as Value
Pair }o--o{ Value : element references
Triple }o--o{ Value : element references
@enduml
```

<a id="task-23-6"></a>
## Diagnose compatibility and build failures using exact evidence

| Symptom | First check |
|---|---|
| Snapshot dependency cannot resolve | Build/install this checkout or choose a published release |
| Newer-JDK reflective access fails | java9+ opens are test-only, not automatically applied to consumers: [pom.xml:L489-512](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L489-L512) |
| Mockito agent-loading warnings | Inspect java-21-up and the composed argLine: [pom.xml:L534-543](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L534-L543) |
| Windows/Java-8 Javadoc trouble | Inspect the Javadoc 3.11.2 override and Java-8 goal adjustment: [pom.xml:L111-115](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L111-L115) |
| Replacing indexed array add changes null handling | Follow the exact [char-array insert overload](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ArrayUtils.java#L3276-L3295), not the first insert method |
| Failure seems permanently cached | Inspect Memoizer's default failure policy before expecting retry |
| Benchmarks skip normal tests | The benchmark profile sets skipTests; run normal unit tests separately |

For optimization, use representative workloads and the existing JMH profile. No throughput guarantee or universal reflection-versus-explicit-fields ranking is established by these examples.

<a id="chapter-24"></a>
# 24. Use local evidence and published specifications together

<a id="task-24-1"></a>
## Navigate from the task guide to exact declaration contracts

Each component table links its local source and bounded declared-member reference.
Signatures retain actual return types; missing or inherited @return text is not interpreted as void.
Overloaded source links are matched by file, owner and parameter types. Private internals and inherited APIs are not duplicated as public promises.
Incomplete source sketches are not advertised as runnable Java.

The local source/reference/example links are absolute file URIs. Their targets remain the same from both the verification copy at .opencode/tmp/generated_document_iteration_3.md and the final guide at .opencode/generated_document.md.
These paths are checkout-local, not portable to another machine; use an editor permitting local-file links. Published API references below use normal HTTPS.

<a id="task-24-2"></a>
## Consult authoritative specifications without confusing releases

- [Apache Commons Lang overview](https://commons.apache.org/proper/commons-lang/) and [published API index](https://commons.apache.org/proper/commons-lang/apidocs/): external project navigation. They may describe a published release rather than this exact snapshot.
- [Maven lifecycle documentation](https://maven.apache.org/guides/introduction/introduction-to-the-lifecycle.html): phase/goal concepts behind the repository commands.
- [Java 8 Future specification](https://docs.oracle.com/javase/8/docs/api/java/util/concurrent/Future.html): result retrieval and failure/cancellation concepts used by task-based helpers.
- [Java 8 streams reference](https://docs.oracle.com/javase/8/docs/api/java/util/stream/package-summary.html): stream lifecycle and collector context.
- [Java 8 Map.Entry specification](https://docs.oracle.com/javase/8/docs/api/java/util/Map.Entry.html): tuple map-entry semantics.
- [Commons Text API](https://commons.apache.org/proper/commons-text/apidocs/index.html): replacement-library navigation for deprecated text code. Follow each source deprecation for the precise replacement.

<a id="task-24-3"></a>
## Interpret validation results at their actual scope

All 22 complete examples passed compilation with javac 21.0.6 and exact stdout checks in this iteration.
Production Java was directly compiled with Java-8 release target and ISO-8859-1 source encoding when recording those checks.
This is not Maven/CI validation: Maven tests, benchmarks and PlantUML rendering were not run.
Both saved document locations are checked independently for link targets and source-line bounds; external HTTP availability is checked only where the validation record says so.

Detailed evidence remains outside the reader workflow: [review-driven analysis](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/analysis_iteration_3.md), [documentation plan](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/documentation_structure.json), [repository inventory](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/tmp/repository_structure.json).
