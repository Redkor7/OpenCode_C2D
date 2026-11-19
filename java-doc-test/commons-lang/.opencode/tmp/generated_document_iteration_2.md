# Apache Commons Lang Developer Guide

## Table of contents

- [1. Project overview](#1-project-overview)
- [2. Getting started](#2-getting-started)
- [3. Repository and architecture](#3-repository-and-architecture)
- [4. Core utilities](#4-core-utilities)
- [5. Processor architecture](#5-processor-architecture)
- [6. Object builders](#6-object-builders)
- [7. Comparison](#7-comparison)
- [8. Concurrency](#8-concurrency)
- [9. Lock visitors](#9-lock-visitors)
- [10. Events](#10-events)
- [11. Exceptions](#11-exceptions)
- [12. Functional interfaces](#12-functional-interfaces)
- [13. Mathematics](#13-mathematics)
- [14. Mutable wrappers](#14-mutable-wrappers)
- [15. Reflection and generic types](#15-reflection-and-generic-types)
- [16. Streams](#16-streams)
- [17. Legacy text](#17-legacy-text)
- [18. Legacy translation](#18-legacy-translation)
- [19. Dates and durations](#19-dates-and-durations)
- [20. Tuples](#20-tuples)
- [21. Java util extensions](#21-java-util-extensions)
- [22. Build, tests and quality](#22-build-tests-and-quality)
- [23. Extension, troubleshooting and reference](#23-extension-troubleshooting-and-reference)

# 1. Project overview

Apache Commons Lang is a Java utility library for common language and runtime tasks. It supplies text and array operations, object-contract builders, concurrent initialization, reflection helpers, date tools and small value types. The checkout identifies itself as `org.apache.commons:commons-lang3:3.22.0-SNAPSHOT` and inherits `commons-parent:107`; these values describe this source tree, not the latest public release. See [pom.xml:L22-L44](../../pom.xml#L22-L44).

Use this guide to select a package and understand its contracts before opening the full source reference. Each production-package chapter explains its purpose, public entry points, dependencies, setup and a practical example. The [official project site](https://commons.apache.org/proper/commons-lang/) supplies broader project material; its address is recorded in [pom.xml:L45-L45](../../pom.xml#L45-L45).

Lang is an in-process library, not an HTTP server. Its root package largely exposes static utility methods, while subpackages also expose interfaces, builders and stateful objects. Do not infer universal thread-safety from the library's utility role; [the package contract:L18-L37](../../src/main/java/org/apache/commons/lang3/package-info.java#L18-L37) distinguishes these shapes.

# 2. Getting started

Use a JDK that can compile the Java 8 source level and a working Maven installation. This POM sets source and target to `1.8`; it does not state a separate minimum Maven version locally. Parent-managed plugins may impose additional build requirements, so inspect Maven's effective configuration if your toolchain fails. Evidence: [parent declaration:L22-L26](../../pom.xml#L22-L26) and [compiler properties:L122-L127](../../pom.xml#L122-L127).

Install this checkout before consuming its development version. Run the following command from the repository root; it builds the artifact and installs it into the local Maven repository.

```bash
mvn clean install
```

Add the checkout's coordinates to the consuming project. A local installation avoids assuming that this exact snapshot is available in a remote release repository; the artifact and version are declared in [pom.xml:L22-L30](../../pom.xml#L22-L30).

```xml
<dependency>
  <groupId>org.apache.commons</groupId>
  <artifactId>commons-lang3</artifactId>
  <version>3.22.0-SNAPSHOT</version>
</dependency>
```

Start with null-safe text handling. The example uses [StringUtils.isBlank:L3607-L3615](../../src/main/java/org/apache/commons/lang3/StringUtils.java#L3607-L3615) to recognize whitespace and [trimToEmpty:L8991-L8993](../../src/main/java/org/apache/commons/lang3/StringUtils.java#L8991-L8993) to normalize null input.

```java
import org.apache.commons.lang3.StringUtils;

class QuickStart {
    public static void main(String[] args) {
        boolean blank = StringUtils.isBlank("  ");
        String normalized = StringUtils.trimToEmpty(null);
        System.out.println(blank + ":" + normalized.length());
    }
}
```

The expected output is `true:0`. All direct dependencies listed in this project's POM have test scope, so the test frameworks are not runtime requirements of a consuming application; [dependencies:L60-L103](../../pom.xml#L60-L103).

# 3. Repository and architecture

The build produces one Maven library organized into Java packages. Package chapters are logical boundaries, not separately deployed services or Maven submodules. Read the [core package contract:L18-L37](../../src/main/java/org/apache/commons/lang3/package-info.java#L18-L37) together with [artifact metadata:L22-L30](../../pom.xml#L22-L30) for that boundary.

| Area | Purpose and evidence |
|---|---|
| `src/main/java` | Production Java types, organized under `org.apache.commons.lang3` |
| `src/test/java` | Unit tests and benchmark sources compiled by the test build |
| `src/test/resources` | Input data and other test fixtures |
| `src/conf` | PMD rules and static-analysis exclusions; [POM:L183-L193](../../pom.xml#L183-L193) |
| `src/assembly` | Source/binary distribution definitions; [POM:L271-L278](../../pom.xml#L271-L278) |
| `src/site/resources/checkstyle` | Style rules referenced by the build; [POM:L309-L314](../../pom.xml#L309-L314) |
| `.github/workflows` | Maven CI and security-analysis automation |
| `pom.xml` | Dependencies, build tools, release metadata and JDK profiles |

The public API consists of public Java types and their documented members. Package-private helpers and private fields are implementation details; callers should not depend on those internal layouts. Some public APIs deliberately wrap JDK contracts rather than replacing them, including pairs as map entries and failable adapters as standard functional interfaces.

The following diagram captures selected real dependencies. The architecture lookup returns the processor model, while callback-oriented streams and lock visitors use the functional package; see [ArchUtils:L33-L149](../../src/main/java/org/apache/commons/lang3/ArchUtils.java#L33-L149), [Streams:L77-L854](../../src/main/java/org/apache/commons/lang3/stream/Streams.java#L77-L854) and [LockingVisitors:L376-L405](../../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L376-L405).

```plantuml
@startuml
package org.apache.commons.lang3 {
  class ArchUtils
}
package org.apache.commons.lang3.arch {
  class Processor
}
package org.apache.commons.lang3.function {
  class Failable
  interface FailableFunction
}
package org.apache.commons.lang3.stream {
  class Streams
}
package org.apache.commons.lang3.concurrent.locks {
  class LockingVisitors
}
ArchUtils --> Processor
Streams --> FailableFunction
LockingVisitors --> Failable
Failable --> FailableFunction
@enduml
```

Data normally flows from a caller's value through a utility method back to the caller. Builders accumulate operation-local state, mutable wrappers change their stored values, and concurrent helpers manage shared work. Those differences determine ownership and lifecycle; there is no common application container or central Lang configuration file for the workflows in this guide.

# 4. Core utilities

## Overview

`org.apache.commons.lang3` is the general-purpose entry package. Use [StringUtils:L142-L9467](../../src/main/java/org/apache/commons/lang3/StringUtils.java#L142-L9467) for text operations, [Strings:L32-L1478](../../src/main/java/org/apache/commons/lang3/Strings.java#L32-L1478) for explicit case strategies, and [ArrayUtils:L61-L9848](../../src/main/java/org/apache/commons/lang3/ArrayUtils.java#L61-L9848) for primitive and object arrays. These classes cover common value transformations without requiring a framework.

The package also includes object/default helpers, validation, booleans, enums, character sets, array fill/sort operations, ranges and numeric-range specializations. [ObjectUtils:L62-L1348](../../src/main/java/org/apache/commons/lang3/ObjectUtils.java#L62-L1348), [Validate:L52-L1346](../../src/main/java/org/apache/commons/lang3/Validate.java#L52-L1346), [Range:L41-L675](../../src/main/java/org/apache/commons/lang3/Range.java#L41-L675), [Conversion:L62-L1412](../../src/main/java/org/apache/commons/lang3/Conversion.java#L62-L1412) and [BitField:L73-L455](../../src/main/java/org/apache/commons/lang3/BitField.java#L73-L455) are useful reference starting points.

Runtime, system-property, locale, thread, classloader and classpath helpers expose information about the executing JVM. Serialization and closeable helpers support object/resource workflows; [SerializationUtils:L56-L301](../../src/main/java/org/apache/commons/lang3/SerializationUtils.java#L56-L301) and [AutoCloseables:L35-L146](../../src/main/java/org/apache/commons/lang3/AutoCloseables.java#L35-L146) define those contracts. Root-level legacy functions, streams and escaping types remain visible for compatibility.

## Architecture

Most root utilities expose static entry points. Some modern APIs instead use strategy instances; the case strategies in [Strings:L32-L1478](../../src/main/java/org/apache/commons/lang3/Strings.java#L32-L1478) are one example, so do not assume every method is static.

```plantuml
@startuml
class StringUtils
abstract class Strings
class ArrayUtils
class ObjectUtils
class Validate
note bottom : Utilities and strategy instances are called directly.
@enduml
```

## API

| Signature | Inputs and return contract |
|---|---|
| `boolean StringUtils.isBlank(CharSequence cs)` | Null, empty or whitespace returns true; [L3607-L3615](../../src/main/java/org/apache/commons/lang3/StringUtils.java#L3607-L3615) |
| `String StringUtils.trimToEmpty(String str)` | Null becomes an empty string; other input is trimmed; [L8991-L8993](../../src/main/java/org/apache/commons/lang3/StringUtils.java#L8991-L8993) |
| `int[] ArrayUtils.add(int[] array, int element)` | Returns a newly allocated array with the element appended; [L561-L565](../../src/main/java/org/apache/commons/lang3/ArrayUtils.java#L561-L565) |
| `boolean Strings.equals(CharSequence cs1, CharSequence cs2)` | Instance equality contract implemented by case strategies; [L700-L700](../../src/main/java/org/apache/commons/lang3/Strings.java#L700-L700) |

## Dependencies

Root utilities combine JDK APIs with other Lang packages where needed. For example, architecture lookup uses the processor model and legacy escaping uses translation components; see [ArchUtils:L33-L149](../../src/main/java/org/apache/commons/lang3/ArchUtils.java#L33-L149) and [StringEscapeUtils:L46-L877](../../src/main/java/org/apache/commons/lang3/StringEscapeUtils.java#L46-L877).

## Setup

Pass configuration through the chosen method or strategy instance. In particular, select random-generation security explicitly: [RandomStringUtils.insecure:L105-L120](../../src/main/java/org/apache/commons/lang3/RandomStringUtils.java#L105-L120) uses a non-cryptographic generator, while secure variants are separate APIs. Runtime-property helpers inspect the executing process rather than a Lang-specific configuration file.

## Examples

Build an extended array while preserving the original reference's contents. This example also shows how text normalization can remove a null check from the consuming code; the relevant contracts are linked in the API table.

```java
import java.util.Arrays;
import org.apache.commons.lang3.ArrayUtils;
import org.apache.commons.lang3.StringUtils;

int[] original = {1, 2};
int[] extended = ArrayUtils.add(original, 3);
String label = StringUtils.trimToEmpty(null);
System.out.println(Arrays.toString(extended) + label);
```

# 5. Processor architecture

## Overview

`org.apache.commons.lang3.arch` models architecture metadata through [Processor:L24-L253](../../src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253). Use it to interpret `os.arch` names, not to execute processor instructions. The package purpose is stated in [package-info.java:L18-L23](../../src/main/java/org/apache/commons/lang3/arch/package-info.java#L18-L23).

## Architecture

The root-package lookup maps architecture strings to processor objects. Nested enums describe the architecture and processor family; [ArchUtils:L33-L149](../../src/main/java/org/apache/commons/lang3/ArchUtils.java#L33-L149) owns the lookup rather than the model package.

```plantuml
@startuml
class ArchUtils
class Processor
ArchUtils --> Processor : returns mapped model
@enduml
```

## API

`Processor ArchUtils.getProcessor()` reads the current architecture; the string overload accepts an explicit name. [Lookup:L76-L89](../../src/main/java/org/apache/commons/lang3/ArchUtils.java#L76-L89) returns the mapped value, which can be null for an unknown name. [Processor.getArch:L166-L168](../../src/main/java/org/apache/commons/lang3/arch/Processor.java#L166-L168) returns the architecture enum and [is64Bit:L195-L197](../../src/main/java/org/apache/commons/lang3/arch/Processor.java#L195-L197) returns a boolean.

## Dependencies

The model uses JDK types, and the lookup uses JVM property support. Callers enter through the root helper and receive the public processor model; there is no native-library installation step.

## Setup

Use the no-argument lookup for the running JVM's `os.arch`. Pass an explicit string for a deterministic lookup and check for null before querying the result.

## Examples

Inspect a named architecture without assuming every name has a mapping. The conditional protects the boolean query from an unknown-architecture result.

```java
import org.apache.commons.lang3.ArchUtils;
import org.apache.commons.lang3.arch.Processor;

Processor processor = ArchUtils.getProcessor("x86_64");
boolean known64Bit = processor != null && processor.is64Bit();
System.out.println(known64Bit);
```

# 6. Object builders

## Overview

`org.apache.commons.lang3.builder` supports equality, hashing, ordering, string rendering and difference reporting. [EqualsBuilder:L110-L1172](../../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L110-L1172), [HashCodeBuilder:L110-L1012](../../src/main/java/org/apache/commons/lang3/builder/HashCodeBuilder.java#L110-L1012), [CompareToBuilder:L118-L1030](../../src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java#L118-L1030) and [ToStringBuilder:L110-L1180](../../src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java#L110-L1180) reduce repetitive object-contract code. Choose the fields deliberately so the contract matches the owning class's semantics.

Diff builders and results describe differences between objects, while reflection builders inspect fields. Rendering styles control output shape; recursive styles support nested rendering. Exclusion annotations such as [EqualsExclude:L30-L34](../../src/main/java/org/apache/commons/lang3/builder/EqualsExclude.java#L30-L34) let fields opt out of reflective contracts.

## Architecture

The builders accumulate a result and expose a terminal operation. [DiffBuilder:L75-L630](../../src/main/java/org/apache/commons/lang3/builder/DiffBuilder.java#L75-L630) produces [DiffResult:L39-L195](../../src/main/java/org/apache/commons/lang3/builder/DiffResult.java#L39-L195), while [Diff:L36-L108](../../src/main/java/org/apache/commons/lang3/builder/Diff.java#L36-L108) uses the pair abstraction for two compared values.

```plantuml
@startuml
interface Builder
class EqualsBuilder
class CompareToBuilder
class DiffBuilder
class DiffResult
Builder <|.. EqualsBuilder
Builder <|.. CompareToBuilder
DiffBuilder --> DiffResult : build
@enduml
```

## API

`EqualsBuilder append(int lhs, int rhs)` accumulates equality; `boolean isEquals()` returns the result. These contracts are in [append:L681-L686](../../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L681-L686) and [isEquals:L947-L949](../../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L947-L949). Ordering uses [CompareToBuilder.append:L685-L691](../../src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java#L685-L691) and [toComparison:L1027-L1029](../../src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java#L1027-L1029), returning a comparison integer.

## Dependencies

Builders use JDK reflection and Lang value helpers. [AbstractReflection:L38-L217](../../src/main/java/org/apache/commons/lang3/builder/AbstractReflection.java#L38-L217) shares reflective configuration, while [ToStringStyle:L75-L2614](../../src/main/java/org/apache/commons/lang3/builder/ToStringStyle.java#L75-L2614) defines rendering policy.

## Setup

Create builders per operation rather than sharing mutable builder state. The package explicitly says its classes are not thread-safe; [package-info.java:L18-L31](../../src/main/java/org/apache/commons/lang3/builder/package-info.java#L18-L31) also explains why these helpers exist.

## Examples

Compare two values through independent builders. A terminal method returns the scalar result rather than exposing the accumulated builder as the result itself.

```java
import org.apache.commons.lang3.builder.CompareToBuilder;
import org.apache.commons.lang3.builder.EqualsBuilder;

boolean same = new EqualsBuilder().append(10, 10).isEquals();
int order = new CompareToBuilder().append(10, 20).toComparison();
System.out.println(same + ":" + order);
```

# 7. Comparison

## Overview

`org.apache.commons.lang3.compare` adds fluent comparisons and reusable predicates to JDK ordering contracts. [ComparableUtils:L36-L250](../../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L36-L250) wraps comparable values, while [ObjectToStringComparator:L30-L79](../../src/main/java/org/apache/commons/lang3/compare/ObjectToStringComparator.java#L30-L79) compares objects through their string forms. Use a value's natural ordering when building these predicates.

## Architecture

The static helper creates predicates or a nested fluent check object. It does not maintain an external comparison registry; each bound is part of the returned operation.

```plantuml
@startuml
class ComparableUtils
class ComparableCheckBuilder
ComparableUtils --> ComparableCheckBuilder : is(value)
@enduml
```

## API

`<A extends Comparable<A>> Predicate<A> gt(A b)` creates a greater-than predicate; [factory:L175-L177](../../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L175-L177). `ComparableCheckBuilder<A> is(A a)` starts a fluent check; [factory:L186-L188](../../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L186-L188). Related factories provide other bounds and range checks.

## Dependencies

The helpers build on `Comparable`, `Comparator` and JDK predicates. Their input checks and bound behavior are implemented in [ComparableUtils:L36-L250](../../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L36-L250).

## Setup

Supply mutually comparable values and choose the bound explicitly. No environment setting changes the chosen predicate after it has been created.

## Examples

Reuse a bound across two inputs. This is useful when one comparison condition appears repeatedly in filtering or validation code.

```java
import java.util.function.Predicate;
import org.apache.commons.lang3.compare.ComparableUtils;

Predicate<Integer> aboveLimit = ComparableUtils.gt(10);
boolean accepted = aboveLimit.test(12);
boolean rejected = aboveLimit.test(8);
System.out.println(accepted + ":" + rejected);
```

# 8. Concurrency

## Overview

`org.apache.commons.lang3.concurrent` extends the JDK concurrency APIs with object initialization, computation caching, thread factories, futures, circuit breakers and timed permits. [ConcurrentInitializer:L43-L45](../../src/main/java/org/apache/commons/lang3/concurrent/ConcurrentInitializer.java#L43-L45) inherits the failable-supplier contract. [LazyInitializer:L72-L176](../../src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L72-L176), [AtomicInitializer:L68-L171](../../src/main/java/org/apache/commons/lang3/concurrent/AtomicInitializer.java#L68-L171) and [AtomicSafeInitializer:L59-L173](../../src/main/java/org/apache/commons/lang3/concurrent/AtomicSafeInitializer.java#L59-L173) defer value creation under different concurrency guarantees.

[BackgroundInitializer:L88-L411](../../src/main/java/org/apache/commons/lang3/concurrent/BackgroundInitializer.java#L88-L411), callable initializers and [MultiBackgroundInitializer:L96-L362](../../src/main/java/org/apache/commons/lang3/concurrent/MultiBackgroundInitializer.java#L96-L362) run initialization through executors. [Memoizer:L50-L170](../../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L170) caches computations; [BasicThreadFactory:L90-L402](../../src/main/java/org/apache/commons/lang3/concurrent/BasicThreadFactory.java#L90-L402) configures threads. [TimedSemaphore:L115-L543](../../src/main/java/org/apache/commons/lang3/concurrent/TimedSemaphore.java#L115-L543) limits permits per time period, while [CircuitBreaker:L41-L94](../../src/main/java/org/apache/commons/lang3/concurrent/CircuitBreaker.java#L41-L94), event-count and threshold implementations gate operations. Future proxies, unchecked wrappers and exception utilities support task-result handling.

## Architecture

Initializers share a contract but differ in when and how they create values. The background family adds executor ownership and start/wait behavior; [the package guide:L18-L310](../../src/main/java/org/apache/commons/lang3/concurrent/package-info.java#L18-L310) describes these tradeoffs.

```plantuml
@startuml
interface ConcurrentInitializer
class AbstractConcurrentInitializer
class LazyInitializer
class BackgroundInitializer
class MultiBackgroundInitializer
ConcurrentInitializer <|.. AbstractConcurrentInitializer
AbstractConcurrentInitializer <|-- LazyInitializer
AbstractConcurrentInitializer <|-- BackgroundInitializer
BackgroundInitializer <|-- MultiBackgroundInitializer
@enduml
```

## API

`T LazyInitializer.get() throws ConcurrentException` returns the initialized value; [implementation:L141-L155](../../src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L141-L155). Subclasses supply the protected initialization hook. Background initialization adds start/get lifecycle operations, and named aggregation returns a result object for inspecting child outcomes; see [MultiBackgroundInitializer:L96-L362](../../src/main/java/org/apache/commons/lang3/concurrent/MultiBackgroundInitializer.java#L96-L362).

## Dependencies

These classes build on JDK executors, futures, atomics and synchronization. Internal relationships include failable suppliers and concurrent exception translation; the public abstraction is still a Java object, not a background service process.

## Setup

Choose the initialization guarantee before tuning performance. The atomic initializer can call its initialization hook more than once, whereas the safe and lazy variants address single initialization. Configure externally owned executors explicitly and shut down a timed semaphore when finished; [package guidance:L100-L210](../../src/main/java/org/apache/commons/lang3/concurrent/package-info.java#L100-L210) and [TimedSemaphore:L115-L543](../../src/main/java/org/apache/commons/lang3/concurrent/TimedSemaphore.java#L115-L543) explain the relevant contracts.

## Examples

Defer an inexpensive stand-in value until first access. Place this fragment in a method that handles or declares the linked concurrent exception; the same pattern can wrap a costly application-specific initialization.

```java
import org.apache.commons.lang3.concurrent.LazyInitializer;

LazyInitializer<String> initializer = new LazyInitializer<String>() {
    @Override
    protected String initialize() {
        return "ready";
    }
};
String value = initializer.get();
System.out.println(value);
```

# 9. Lock visitors

## Overview

`org.apache.commons.lang3.concurrent.locks` supplies callback-based access to a guarded object. [LockingVisitors:L137-L706](../../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L137-L706) contains nested visitors for read/write, reentrant and stamped locks. Use a visitor to keep lock acquisition and release around the operation rather than duplicating that lifecycle in every caller.

## Architecture

The visitor acquires a supplied lock, invokes the callback and releases the lock in `finally`. This order is visible in [lockAcceptUnlock and lockApplyUnlock:L376-L405](../../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L376-L405); callback failure does not skip unlocking.

```plantuml
@startuml
actor Caller
participant LockVisitor
participant Lock
participant Callback
Caller -> LockVisitor : applyReadLocked(function)
LockVisitor -> Lock : lock()
LockVisitor -> Callback : apply(object)
Callback --> LockVisitor : result or failure
LockVisitor -> Lock : unlock() in finally
LockVisitor --> Caller : result or propagated failure
@enduml
```

## API

`reentrantReadWriteLockVisitor(O object)` returns a typed read/write visitor; [factory:L680-L682](../../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L680-L682). `applyReadLocked(FailableFunction<O,T,?>)` returns a computed value, while `acceptWriteLocked(FailableConsumer<O,?>)` returns void; [callback contracts:L302-L346](../../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L302-L346).

## Dependencies

The package uses JDK lock contracts and the Lang functional adapters. Exceptions therefore follow [Failable.rethrow:L516-L523](../../src/main/java/org/apache/commons/lang3/function/Failable.java#L516-L523), not a separate visitor exception policy.

## Setup

Supply the guarded object and select a lock factory or explicit lock. Avoid bypassing the visitor through the raw object reference; [getObject:L363-L365](../../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L363-L365) returns that reference without protecting future operations on it.

## Examples

Keep both the mutation and the read inside callbacks on the same visitor. This prevents the example from accidentally using an unguarded reference between operations.

```java
import org.apache.commons.lang3.concurrent.locks.LockingVisitors;

LockingVisitors.ReadWriteLockVisitor<StringBuilder> visitor =
    LockingVisitors.reentrantReadWriteLockVisitor(new StringBuilder());
visitor.acceptWriteLocked(buffer -> buffer.append("ready"));
String snapshot = visitor.applyReadLocked(StringBuilder::toString);
System.out.println(snapshot);
```

# 10. Events

## Overview

`org.apache.commons.lang3.event` provides event listener management and reflective event binding. [EventListenerSupport:L68-L364](../../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L68-L364) registers listeners behind a dispatch proxy, while [EventUtils:L35-L149](../../src/main/java/org/apache/commons/lang3/event/EventUtils.java#L35-L149) binds listener methods to target operations. These are explicit object-level integrations rather than an event broker.

## Architecture

The proxy implements the chosen listener interface and forwards listener calls. Registration and dispatch are separate operations, so obtaining the proxy alone does not register a receiver.

```plantuml
@startuml
class EventListenerSupport
interface Listener
EventListenerSupport --> Listener : fire() dispatch proxy
@enduml
```

## API

`static <T> EventListenerSupport<T> create(Class<T> listenerInterface)` creates the support object; [factory:L154-L156](../../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L154-L156). `addListener(L listener)` registers a receiver and `L fire()` returns the dispatch proxy; [registration:L227-L248](../../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L227-L248), [proxy access:L278-L280](../../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L278-L280).

## Dependencies

Listener dispatch uses JDK dynamic proxies and listener storage. Reflective binding uses Lang method helpers; see [EventUtils:L18-L149](../../src/main/java/org/apache/commons/lang3/event/EventUtils.java#L18-L149).

## Setup

Choose an interface accepted by the proxy contract and register concrete listeners. Reflection-based target binding requires compatible methods rather than automatic classpath discovery.

## Examples

Register a property-change listener and dispatch one event. The listener prints the property name, showing that the call goes through the returned proxy.

```java
import java.beans.PropertyChangeEvent;
import java.beans.PropertyChangeListener;
import org.apache.commons.lang3.event.EventListenerSupport;

EventListenerSupport<PropertyChangeListener> events =
    EventListenerSupport.create(PropertyChangeListener.class);
events.addListener(event -> System.out.println(event.getPropertyName()));
events.fire().propertyChange(new PropertyChangeEvent(events, "state", "old", "new"));
```

# 11. Exceptions

## Overview

`org.apache.commons.lang3.exception` provides cause-chain inspection, contextual diagnostic values and unchecked exception wrappers. [ExceptionUtils:L45-L1127](../../src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java#L45-L1127) examines throwables; [ContextedException:L88-L256](../../src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L88-L256) and the runtime variant attach labels and values to failures. [ExceptionContext:L36-L103](../../src/main/java/org/apache/commons/lang3/exception/ExceptionContext.java#L36-L103) and [DefaultExceptionContext:L42-L150](../../src/main/java/org/apache/commons/lang3/exception/DefaultExceptionContext.java#L42-L150) define and implement that context model.

## Architecture

Contexted exceptions expose the context interface and delegate its storage. Additional wrappers represent clone, reflection, access and interruption failures; [package-info.java:L18-L31](../../src/main/java/org/apache/commons/lang3/exception/package-info.java#L18-L31) explains the diagnostic purpose.

```plantuml
@startuml
interface ExceptionContext
class DefaultExceptionContext
class ContextedException
ExceptionContext <|.. DefaultExceptionContext
ExceptionContext <|.. ContextedException
ContextedException --> ExceptionContext : delegates
@enduml
```

## API

`Throwable ExceptionUtils.getRootCause(Throwable throwable)` returns the last cause, with null input producing null; [implementation:L326-L329](../../src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java#L326-L329). `ContextedException addContextValue(String label, Object value)` appends context and returns the exception for chaining; [implementation:L170-L174](../../src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L170-L174).

## Dependencies

The package uses JDK throwable types and Lang value/collection helpers. Context is part of the exception object, so using it does not require an external logging implementation.

## Setup

Choose a checked or unchecked exception according to the caller's error contract. Attach the useful state where the failure occurs so later handlers can inspect it.

## Examples

Build an exception with a cause and contextual record identifier. This fragment constructs the diagnostic failure without throwing it, so it can also be used in a test or passed to a handler.

```java
import org.apache.commons.lang3.exception.ContextedException;
import org.apache.commons.lang3.exception.ExceptionUtils;

IllegalArgumentException cause = new IllegalArgumentException("bad value");
ContextedException failure = new ContextedException("Invalid record", cause)
    .addContextValue("recordId", 42);
Throwable root = ExceptionUtils.getRootCause(failure);
System.out.println(root.getMessage());
```

# 12. Functional interfaces

## Overview

`org.apache.commons.lang3.function` complements JDK functional interfaces with checked-failure support, primitive shapes and extra argument counts. [FailableFunction:L31-L111](../../src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L31-L111), predicates, consumers, suppliers, callable/runnable interfaces and primitive specializations declare the throwable type they can raise. [Failable:L73-L692](../../src/main/java/org/apache/commons/lang3/function/Failable.java#L73-L692) adapts or invokes these operations.

[TriFunction:L38-L65](../../src/main/java/org/apache/commons/lang3/function/TriFunction.java#L38-L65) and [TriConsumer:L40-L70](../../src/main/java/org/apache/commons/lang3/function/TriConsumer.java#L40-L70) accept three inputs. Method invokers and reusable function, predicate, consumer and supplier helpers support reflective and repeated functional operations. Choose a specialized interface when it matches the operation's argument and result types.

## Architecture

Direct invocation preserves the declared checked exception type. Adapting to a JDK function routes failure through the unchecked conversion policy; [asFunction:L352-L354](../../src/main/java/org/apache/commons/lang3/function/Failable.java#L352-L354) and [rethrow:L516-L523](../../src/main/java/org/apache/commons/lang3/function/Failable.java#L516-L523) show the distinction.

```plantuml
@startuml
interface FailableFunction
class Failable
interface "java.util.function.Function" as Function
Failable --> FailableFunction : invokes
Failable --> Function : asFunction
@enduml
```

## API

`R FailableFunction<T,R,E>.apply(T input) throws E` computes a result while retaining its throwable contract; [declaration:L96-L96](../../src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L96-L96). `Function<T,R> Failable.asFunction(FailableFunction<T,R,?> function)` returns a JDK adapter; [declaration:L352-L354](../../src/main/java/org/apache/commons/lang3/function/Failable.java#L352-L354). Existing runtime exceptions/errors propagate unchanged, I/O failures become `UncheckedIOException`, and other checked failures become `UndeclaredThrowableException` in [rethrow:L516-L523](../../src/main/java/org/apache/commons/lang3/function/Failable.java#L516-L523).

## Dependencies

JDK functional interfaces are adapter targets. Streams, lock visitors and concurrent initializers use Lang's interfaces internally, linking callback semantics across those packages.

## Setup

Choose the declared throwable type and decide whether the caller should handle it directly. These interfaces need neither an annotation processor nor a runtime registration step.

## Examples

Keep the checked I/O failure visible when reading a file. Place this fragment inside a method that declares or handles `IOException`; adapting it to a JDK function would instead change the failure surface.

```java
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import org.apache.commons.lang3.function.FailableFunction;

FailableFunction<Path, byte[], IOException> reader = Files::readAllBytes;
byte[] content = reader.apply(Paths.get("pom.xml"));
System.out.println(content.length);
```

# 13. Mathematics

## Overview

`org.apache.commons.lang3.math` offers basic business-oriented numeric helpers rather than a scientific computation framework. [Fraction:L38-L971](../../src/main/java/org/apache/commons/lang3/math/Fraction.java#L38-L971) models rational values, [NumberUtils:L34-L1700](../../src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L34-L1700) parses and compares numeric input, and [IEEE754rUtils:L32-L279](../../src/main/java/org/apache/commons/lang3/math/IEEE754rUtils.java#L32-L279) provides IEEE-oriented extrema operations. The intended scope is explicit in [package-info.java:L18-L38](../../src/main/java/org/apache/commons/lang3/math/package-info.java#L18-L38).

## Architecture

Fractions are immutable numeric values with arithmetic operations. Parsing helpers expose independent static methods, so a fraction instance is not a shared numeric configuration object.

```plantuml
@startuml
class Fraction
class NumberUtils
class IEEE754rUtils
Number <|-- Fraction
@enduml
```

## API

`Fraction getFraction(int numerator, int denominator)` rejects a zero denominator; [implementation:L195-L205](../../src/main/java/org/apache/commons/lang3/math/Fraction.java#L195-L205). `Fraction add(Fraction fraction)` returns the sum; [implementation:L534-L536](../../src/main/java/org/apache/commons/lang3/math/Fraction.java#L534-L536). `int NumberUtils.toInt(String str, int defaultValue)` returns the fallback for null or invalid input; [implementation:L1441-L1447](../../src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L1441-L1447).

## Dependencies

The package extends JDK numeric types and uses Lang validation/value helpers. Fraction arithmetic includes its own bounded-integer and overflow handling; consult [Fraction:L38-L971](../../src/main/java/org/apache/commons/lang3/math/Fraction.java#L38-L971) before relying on extreme operands.

## Setup

Select strict parsing or a fallback deliberately. Avoid zero denominators, and remember that the general number factory can return different `Number` subtypes according to its input; [package guidance:L27-L35](../../src/main/java/org/apache/commons/lang3/math/package-info.java#L27-L35).

## Examples

Use exact rational addition alongside a defensive integer parse. The fallback is explicit, so invalid input does not silently select an application-specific default hidden elsewhere.

```java
import org.apache.commons.lang3.math.Fraction;
import org.apache.commons.lang3.math.NumberUtils;

Fraction half = Fraction.getFraction(1, 2);
Fraction one = half.add(half);
int fallback = NumberUtils.toInt("invalid", 10);
System.out.println(one.doubleValue() + ":" + fallback);
```

# 14. Mutable wrappers

## Overview

`org.apache.commons.lang3.mutable` stores mutable primitive and reference values in typed wrapper objects. [Mutable:L36-L66](../../src/main/java/org/apache/commons/lang3/mutable/Mutable.java#L36-L66) defines the value contract; boolean, byte, short, integer, long, float and double wrappers provide the corresponding concrete shapes. [MutableInt:L34-L373](../../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L34-L373) and [MutableObject:L34-L128](../../src/main/java/org/apache/commons/lang3/mutable/MutableObject.java#L34-L128) illustrate numeric and object cases.

## Architecture

Numeric wrappers participate in JDK numeric and comparison contracts while allowing their stored value to change. They are not substitutes for atomic counters; [the package contract:L18-L25](../../src/main/java/org/apache/commons/lang3/mutable/package-info.java#L18-L25) explicitly says they are not thread-safe.

```plantuml
@startuml
interface Mutable
class MutableInt
class MutableObject
Mutable <|.. MutableInt
Mutable <|.. MutableObject
Number <|-- MutableInt
@enduml
```

## API

`int MutableInt.incrementAndGet()` mutates the stored integer and returns its new value; [implementation:L287-L290](../../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L287-L290). The common get/set interface is in [Mutable:L36-L66](../../src/main/java/org/apache/commons/lang3/mutable/Mutable.java#L36-L66); concrete numeric classes add arithmetic operations.

## Dependencies

These wrappers use JDK number and comparison contracts plus Lang helpers. They do not manage a lock or executor on the caller's behalf.

## Setup

Set an initial value through construction or the value API. Keep wrappers confined to one thread or provide external synchronization when sharing mutable state.

## Examples

Increment a counter in a single-threaded workflow. The returned primitive is a snapshot of the operation's result, not another mutable wrapper.

```java
import org.apache.commons.lang3.mutable.MutableInt;

MutableInt counter = new MutableInt(3);
int first = counter.incrementAndGet();
int second = counter.incrementAndGet();
System.out.println(first + ":" + second);
```

# 15. Reflection and generic types

## Overview

`org.apache.commons.lang3.reflect` provides higher-level access to constructors, fields, methods, inheritance distance and generic type information. [ConstructorUtils:L42-L343](../../src/main/java/org/apache/commons/lang3/reflect/ConstructorUtils.java#L42-L343), [FieldUtils:L46-L929](../../src/main/java/org/apache/commons/lang3/reflect/FieldUtils.java#L46-L929), [MethodUtils:L70-L1148](../../src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L70-L1148) and [InheritanceUtils:L26-L69](../../src/main/java/org/apache/commons/lang3/reflect/InheritanceUtils.java#L26-L69) cover ordinary reflection workflows. [TypeUtils:L51-L2024](../../src/main/java/org/apache/commons/lang3/reflect/TypeUtils.java#L51-L2024), [Typed:L28-L37](../../src/main/java/org/apache/commons/lang3/reflect/Typed.java#L28-L37) and [TypeLiteral:L77-L124](../../src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java#L77-L124) expose generic-type operations.

## Architecture

A parameterized anonymous literal captures generic type information through its superclass. The literal implements a small type-bearing interface and resolves its type arguments through the generic utilities.

```plantuml
@startuml
interface Typed
class TypeLiteral
class TypeUtils
Typed <|.. TypeLiteral
TypeLiteral --> TypeUtils
@enduml
```

## API

`Object MethodUtils.invokeMethod(Object object, String methodName, Object... args)` invokes a matching accessible method and declares reflection exceptions; [implementation:L931-L935](../../src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L931-L935). `Type TypeLiteral.getType()` returns the captured type; [implementation:L110-L113](../../src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java#L110-L113). Use overloads with explicit parameter types when argument-based matching is insufficient.

## Dependencies

The helpers wrap JDK reflection and use Lang class/value operations. They do not remove JVM access restrictions; the build's own reflective tests receive explicit module-opening options in [pom.xml:L489-L497](../../pom.xml#L489-L497).

## Setup

Create a parameterized anonymous subclass to retain the desired generic type. Configure a consuming JVM's access policy separately when it needs access that modern JDKs restrict; project test settings do not automatically configure an application.

## Examples

Capture a list type and invoke a public string method. Put the fragment in an enclosing method that handles or declares the reflection exceptions named by the API.

```java
import java.lang.reflect.Type;
import java.util.List;
import org.apache.commons.lang3.reflect.MethodUtils;
import org.apache.commons.lang3.reflect.TypeLiteral;

Type listType = new TypeLiteral<List<String>>() {}.getType();
Object upper = MethodUtils.invokeMethod("hello", "toUpperCase");
System.out.println(listType + ":" + upper);
```

# 16. Streams

## Overview

`org.apache.commons.lang3.stream` complements JDK streams with null-safe sources, checked-failure-capable transformations, primitive ranges and collectors. [Streams:L77-L854](../../src/main/java/org/apache/commons/lang3/stream/Streams.java#L77-L854) provides stream factories and its nested failable wrapper; [IntStreams:L29-L72](../../src/main/java/org/apache/commons/lang3/stream/IntStreams.java#L29-L72) adds integer conveniences. [LangCollectors:L43-L218](../../src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L43-L218) supplies collectors including object joining.

## Architecture

Failable pipelines accept interfaces from the functional package and operate over an underlying JDK stream. The older [root-package Streams:L58-L71](../../src/main/java/org/apache/commons/lang3/Streams.java#L58-L71) is deprecated; distinguish that class from this package's current entry point.

```plantuml
@startuml
class Streams
class FailableStream
interface FailableFunction
Streams --> FailableStream : failableStream
FailableStream --> FailableFunction : map
@enduml
```

## API

`Stream<E> Streams.of(Collection<E> collection)` returns an empty JDK stream for null input; [implementation:L675-L677](../../src/main/java/org/apache/commons/lang3/stream/Streams.java#L675-L677). `failableStream(Collection<T>)` creates the wrapper; [factory:L521-L523](../../src/main/java/org/apache/commons/lang3/stream/Streams.java#L521-L523). `IntStream IntStreams.range(int endExclusive)` begins at zero; [implementation:L49-L51](../../src/main/java/org/apache/commons/lang3/stream/IntStreams.java#L49-L51).

## Dependencies

The package uses JDK streams and Lang failable interfaces. Its `stream(...)` factories are deprecated in favor of `failableStream(...)`; [migration contracts:L775-L828](../../src/main/java/org/apache/commons/lang3/stream/Streams.java#L775-L828) give the exact replacement.

## Setup

Import the stream subpackage rather than the legacy root class. Cast or type a nullable input when a bare null literal would be ambiguous among factory overloads.

## Examples

Turn a nullable collection into a safe empty pipeline and compute a small integer range. These are JDK streams, so ordinary terminal operations apply.

```java
import java.util.List;
import org.apache.commons.lang3.stream.IntStreams;
import org.apache.commons.lang3.stream.Streams;

List<String> items = null;
long count = Streams.of(items).count();
int sum = IntStreams.range(4).sum();
System.out.println(count + ":" + sum);
```

# 17. Legacy text

## Overview

`org.apache.commons.lang3.text` is a deprecated compatibility package for text manipulation and formatting. [StrBuilder:L85-L3086](../../src/main/java/org/apache/commons/lang3/text/StrBuilder.java#L85-L3086), [StrSubstitutor:L154-L1295](../../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L154-L1295), [StrTokenizer:L96-L1114](../../src/main/java/org/apache/commons/lang3/text/StrTokenizer.java#L96-L1114), lookup/matcher classes and word helpers support existing callers. Extended/composite formatting and format factories cover formatting extension points.

## Architecture

The substitutor resolves variables through lookup logic and matches configured delimiters. The package recommends Commons Text replacements rather than new dependencies on these legacy types; [package-info.java:L18-L35](../../src/main/java/org/apache/commons/lang3/text/package-info.java#L18-L35) contains the migration contract.

```plantuml
@startuml
class StrSubstitutor
class StrLookup
class StrMatcher
StrSubstitutor --> StrLookup
StrSubstitutor --> StrMatcher
@enduml
```

## API

`static <V> String StrSubstitutor.replace(Object source, Map<String,V> valueMap)` returns substituted text; [implementation:L203-L205](../../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L203-L205). Overloads accept explicit prefix/suffix strings and alternate source types; [overloads:L203-L244](../../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L203-L244) make those configurations visible.

## Dependencies

The implementations use JDK text APIs and internal Lang helpers. Commons Text is a recommended migration destination, not a production dependency in this POM; [dependency declaration:L84-L90](../../pom.xml#L84-L90) scopes it to tests.

## Setup

Retain this package for compatibility work and evaluate the recommended replacement for new code. Supply the value map and any custom delimiters explicitly rather than relying on unrelated application configuration.

## Examples

Resolve a placeholder from a fixed map in an existing legacy integration. The example is intentionally marked as a compatibility workflow rather than a recommendation for new substitution code.

```java
import java.util.Collections;
import java.util.Map;
import org.apache.commons.lang3.text.StrSubstitutor;

Map<String, String> values = Collections.singletonMap("name", "Ada");
String greeting = StrSubstitutor.replace("Hello ${name}", values);
System.out.println(greeting);
```

# 18. Legacy translation

## Overview

`org.apache.commons.lang3.text.translate` contains deprecated composable escaping and unescaping building blocks. [CharSequenceTranslator:L38-L149](../../src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L38-L149) is the base abstraction, [AggregateTranslator:L33-L63](../../src/main/java/org/apache/commons/lang3/text/translate/AggregateTranslator.java#L33-L63) tries composed translators, and [LookupTranslator:L32-L95](../../src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java#L32-L95) replaces mapped character sequences. Numeric entities, Unicode, octal and code-point translators cover specific encodings, with tables in [EntityArrays:L29-L482](../../src/main/java/org/apache/commons/lang3/text/translate/EntityArrays.java#L29-L482).

## Architecture

Translators share a writer-oriented contract and can be combined. This package supports compatibility with the root escaping utility; its [package contract:L18-L31](../../src/main/java/org/apache/commons/lang3/text/translate/package-info.java#L18-L31) points new integrations toward Commons Text.

```plantuml
@startuml
abstract class CharSequenceTranslator
class AggregateTranslator
class LookupTranslator
CharSequenceTranslator <|-- AggregateTranslator
CharSequenceTranslator <|-- LookupTranslator
AggregateTranslator o-- CharSequenceTranslator
@enduml
```

## API

`LookupTranslator(CharSequence[]... lookup)` accepts source/replacement pairs; [constructor:L49-L69](../../src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java#L49-L69). `int translate(CharSequence input, int index, Writer out) throws IOException` writes a replacement and returns consumed input code points, or zero for no match; [implementation:L74-L94](../../src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java#L74-L94).

## Dependencies

The translators use JDK character sequences and writers plus internal helpers. They do not call a remote translation service or require a separate runtime engine.

## Setup

Provide lookup pairs or compose translator objects through the base API. Read the migration notice before introducing the package into new code.

## Examples

Replace a single mapped character sequence through the base string convenience method. Existing integrations can use the same construction to express small fixed replacement tables.

```java
import org.apache.commons.lang3.text.translate.LookupTranslator;

String[] replacement = {"&", "&amp;"};
LookupTranslator translator = new LookupTranslator(replacement);
String escaped = translator.translate("a&b");
System.out.println(escaped);
```

# 19. Dates and durations

## Overview

`org.apache.commons.lang3.time` provides date arithmetic, calendar/time-zone helpers, parsers, printers, duration formatting and timing. [DateUtils:L65-L2042](../../src/main/java/org/apache/commons/lang3/time/DateUtils.java#L65-L2042), [DateFormatUtils:L45-L427](../../src/main/java/org/apache/commons/lang3/time/DateFormatUtils.java#L45-L427), [FastDateFormat:L91-L666](../../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L91-L666) and [StopWatch:L74-L842](../../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L74-L842) are principal entry points. Calendar, instant, duration and time-zone utilities complement those types.

## Architecture

The date formatter combines parser and printer implementations behind their public interfaces. The package warns that the stopwatch is the exception to its thread-safety statement; [package-info.java:L18-L29](../../src/main/java/org/apache/commons/lang3/time/package-info.java#L18-L29) records that distinction.

```plantuml
@startuml
interface DateParser
interface DatePrinter
class FastDateFormat
class FastDateParser
class FastDatePrinter
DateParser <|.. FastDateFormat
DatePrinter <|.. FastDateFormat
FastDateFormat --> FastDateParser
FastDateFormat --> FastDatePrinter
@enduml
```

## API

`Date DateUtils.addDays(Date date, int amount)` returns an adjusted date; [implementation:L255-L257](../../src/main/java/org/apache/commons/lang3/time/DateUtils.java#L255-L257). `StopWatch createStarted()` starts timing immediately; [factory:L242-L246](../../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L242-L246). `void stop()` ends timing and `Duration getDuration()` returns elapsed time; [stop:L760-L768](../../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L760-L768), [duration:L370-L372](../../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L370-L372).

## Dependencies

The package uses JDK date/calendar APIs and `java.time` values. Internal parser/printer and formatting helpers implement the public date contracts rather than an external scheduling service.

## Setup

Pass locale and time-zone options explicitly where the chosen API supports them and reproducibility matters. Respect stopwatch state transitions; stopping an unstarted or already stopped watch fails its state checks in the linked stop implementation.

## Examples

Measure a short local operation and read its elapsed duration. The example follows the create-started, stop, inspect lifecycle rather than reusing an already stopped watch.

```java
import java.time.Duration;
import org.apache.commons.lang3.StringUtils;
import org.apache.commons.lang3.time.StopWatch;

StopWatch watch = StopWatch.createStarted();
String value = StringUtils.trimToEmpty(" value ");
watch.stop();
Duration elapsed = watch.getDuration();
System.out.println(value + ":" + elapsed);
```

# 20. Tuples

## Overview

`org.apache.commons.lang3.tuple` represents two or three associated values. [Pair:L46-L276](../../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276) also implements the JDK map-entry, comparison and serialization contracts; [Triple:L43-L208](../../src/main/java/org/apache/commons/lang3/tuple/Triple.java#L43-L208) models three components. [ImmutablePair:L39-L203](../../src/main/java/org/apache/commons/lang3/tuple/ImmutablePair.java#L39-L203), [MutablePair:L33-L195](../../src/main/java/org/apache/commons/lang3/tuple/MutablePair.java#L33-L195), [ImmutableTriple:L39-L167](../../src/main/java/org/apache/commons/lang3/tuple/ImmutableTriple.java#L39-L167) and [MutableTriple:L33-L172](../../src/main/java/org/apache/commons/lang3/tuple/MutableTriple.java#L33-L172) select component mutability.

## Architecture

Abstract tuple contracts separate component access from the mutable or immutable implementation. The model consists of in-memory component references, not database entities; immutable fields do not make referenced mutable objects deeply immutable, as [ImmutablePair:L18-L39](../../src/main/java/org/apache/commons/lang3/tuple/ImmutablePair.java#L18-L39) explains.

```plantuml
@startuml
abstract class Pair
class ImmutablePair
class MutablePair
Pair <|-- ImmutablePair
Pair <|-- MutablePair
abstract class Triple
class ImmutableTriple
class MutableTriple
Triple <|-- ImmutableTriple
Triple <|-- MutableTriple
@enduml
```

## API

`static <L,R> Pair<L,R> of(L left, R right)` returns an immutable pair; [factory:L83-L85](../../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L83-L85). `L getLeft()` returns its left component; [contract:L208-L208](../../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L208-L208). Its right value also corresponds to the JDK map-entry value.

## Dependencies

Tuple classes use JDK entry/comparison/serialization contracts and Lang comparison helpers. Builder differences reuse the pair abstraction, linking this package to object-difference reporting.

## Setup

Choose a mutable tuple only when callers must replace components. Keep the mutability of the stored values separate from the mutability of the tuple's component references.

## Examples

Return a label and count together without defining a domain object for a small local workflow. Component access preserves the declared generic types.

```java
import org.apache.commons.lang3.tuple.Pair;

Pair<String, Integer> result = Pair.of("count", 3);
String label = result.getLeft();
Integer count = result.getRight();
System.out.println(label + ":" + count);
```

# 21. Java util extensions

## Overview

`org.apache.commons.lang3.util` extends familiar JDK utility shapes. [FluentBitSet:L38-L636](../../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L38-L636) wraps bit operations with fluent mutation, while [IterableStringTokenizer:L35-L114](../../src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L35-L114) adds iteration and collection/stream conversion to tokenization. Use them when the underlying JDK behavior is appropriate but the calling style needs these conveniences.

## Architecture

The bit wrapper delegates to a bit set, while the tokenizer subclasses the JDK tokenizer. Token iteration consumes state, so conversions should not be treated as independent reads of an immutable token sequence.

```plantuml
@startuml
class FluentBitSet
class BitSet
class IterableStringTokenizer
class StringTokenizer
FluentBitSet --> BitSet
StringTokenizer <|-- IterableStringTokenizer
@enduml
```

## API

`FluentBitSet set(int bitIndex)` mutates a bit and returns the wrapper; [implementation:L460-L463](../../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L460-L463). `int cardinality()` counts set bits; [implementation:L136-L138](../../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L136-L138). `IterableStringTokenizer(String str, String delim)` accepts input/delimiters and `List<String> toList()` consumes remaining tokens; [constructor:L54-L56](../../src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L54-L56), [conversion:L100-L102](../../src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L100-L102).

## Dependencies

The wrappers build on JDK bit sets, tokenizers, collections and streams. The tokenizer's stream conversion uses the Lang stream utilities; [IterableStringTokenizer:L18-L114](../../src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L18-L114) shows the implementation.

## Setup

Choose delimiters at tokenizer construction and preserve ownership of its advancing state. Bit operations update the wrapper, so keep fluent chains within the intended mutation scope.

## Examples

Collect tokens once and count two selected bits. The list is retained so later code does not try to read the already consumed tokenizer again.

```java
import java.util.List;
import org.apache.commons.lang3.util.FluentBitSet;
import org.apache.commons.lang3.util.IterableStringTokenizer;

int selected = new FluentBitSet().set(1).set(3).cardinality();
List<String> tokens = new IterableStringTokenizer("a,b", ",").toList();
System.out.println(selected + ":" + tokens);
```

# 22. Build, tests and quality

Run Maven from the repository root. The commands below describe supported build workflows, not successful executions recorded for this environment. The no-argument build uses the long default-goal list from [pom.xml:L179-L180](../../pom.xml#L179-L180), so it does more than an explicit test invocation.

```bash
# Compile and run unit tests.
mvn test
# Focus the unit-test run.
mvn -Dtest=StringUtilsTest test
# Run verification lifecycle phases.
mvn clean verify
# Run the configured default goals, including static analysis.
mvn
# Generate the full public API reference.
mvn javadoc:javadoc
# Compile and execute JMH benchmarks via the profile.
mvn -Pbenchmark test
```

Surefire includes test classes matching `**/*Test.java`; [configuration:L253-L265](../../pom.xml#L253-L265). Test-scoped dependencies include JUnit Jupiter, JUnit Pioneer, EasyMock, Mockito, Commons Text and JMH; [dependencies:L60-L103](../../pom.xml#L60-L103). The benchmark profile skips the normal test run, enables benchmark compilation, invokes JMH and writes JSON under the build output directory; [profile:L555-L603](../../pom.xml#L555-L603).

| Build setting | Effect |
|---|---|
| Default goals | Clean verification, RAT, Checkstyle, compatibility comparison, SpotBugs, PMD and Javadoc; [L179-L180](../../pom.xml#L179-L180) |
| `java8` | Special SpotBugs filter and no default Javadoc goal due to link-format incompatibility; [L475-L487](../../pom.xml#L475-L487) |
| `java9+` | Test JVM opens selected JDK packages for reflection tests; [L489-L497](../../pom.xml#L489-L497) |
| `java15` | Excludes a JDK-specific parser test; [L514-L533](../../pom.xml#L514-L533) |
| `java-21-up` | Preserves dynamic-agent-loading settings in the custom test JVM arguments; [L534-L543](../../pom.xml#L534-L543) |
| `java-25-up` | Sets the class-coverage ratio property; [L544-L554](../../pom.xml#L544-L554) |
| `largeheap` | Sets heap size and `test.large.heap`; [L604-L610](../../pom.xml#L604-L610) |
| `setup-checkout` | Invokes SVN during `pre-site` when site content is absent; [L434-L474](../../pom.xml#L434-L474) |

Source encoding is `ISO-8859-1`, while reports use UTF-8; preserve the source encoding when editing Java files. Coverage ratios and halt-on-failure settings are declared build targets, not coverage measurements from this documentation run. See [encoding:L122-L127](../../pom.xml#L122-L127) and [coverage properties:L165-L174](../../pom.xml#L165-L174).

The CI workflow configures Linux, Windows and macOS with JDK matrix values 8, 11, 17, 21, 25 and 27, plus an experimental Ubuntu 28-ea entry. Its Maven step invokes the configured default goals; [.github/workflows/maven.yml:L27-L59](../../.github/workflows/maven.yml#L27-L59) is the source of these values. A configured job is not proof that its current run has passed.

# 23. Extension, troubleshooting and reference

### Extension and data flow

Extend the library through public Java contracts rather than private implementation state. Implement a failable interface, subclass an initializer, supply listener interfaces, configure rendering styles or compose a translator as appropriate. Entry points include [FailableFunction:L31-L111](../../src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L31-L111), [LazyInitializer:L72-L176](../../src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L72-L176), [ToStringStyle:L75-L2614](../../src/main/java/org/apache/commons/lang3/builder/ToStringStyle.java#L75-L2614) and [CharSequenceTranslator:L38-L149](../../src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L38-L149).

The adapter failure flow below follows [Failable.rethrow:L516-L523](../../src/main/java/org/apache/commons/lang3/function/Failable.java#L516-L523). It matters when replacing a direct checked callback with a JDK adapter, because the exception surface changes even if the successful return value does not.

```plantuml
@startuml
start
:Invoke callback;
if (Callback fails?) then (yes)
  if (RuntimeException or Error?) then (yes)
    :Rethrow unchanged;
  else (no)
    if (IOException?) then (yes)
      :Throw UncheckedIOException;
    else (no)
      :Throw UndeclaredThrowableException;
    endif
  endif
else (no)
  :Return result;
endif
stop
@enduml
```

### Migration and compatibility

| Existing surface | Source-supported replacement guidance |
|---|---|
| `org.apache.commons.lang3.text` | Deprecated; evaluate Commons Text equivalents; [contract:L18-L35](../../src/main/java/org/apache/commons/lang3/text/package-info.java#L18-L35) |
| `org.apache.commons.lang3.text.translate` | Deprecated; use the Commons Text translation package; [contract:L18-L31](../../src/main/java/org/apache/commons/lang3/text/translate/package-info.java#L18-L31) |
| Root `Streams` | Deprecated in favor of the stream subpackage; [declaration:L58-L71](../../src/main/java/org/apache/commons/lang3/Streams.java#L58-L71) |
| Subpackage `Streams.stream(...)` | Use `failableStream(...)`; [declarations:L775-L828](../../src/main/java/org/apache/commons/lang3/stream/Streams.java#L775-L828) |
| Static random-string methods | Select a secure, strong-secure or insecure instance explicitly; [deprecation:L122-L136](../../src/main/java/org/apache/commons/lang3/RandomStringUtils.java#L122-L136) |

### Troubleshooting and optimization

| Problem | Next action and evidence |
|---|---|
| Snapshot cannot be resolved | Install this checkout locally or choose an available published release; [coordinate:L22-L30](../../pom.xml#L22-L30) |
| Reflection tests fail on a modern JDK | Check the active profile and preserve the custom test JVM `argLine`; [properties:L117-L127](../../pom.xml#L117-L127), [module openings:L489-L497](../../pom.xml#L489-L497) |
| Javadoc link errors on Java 8 | Review the profile's package-list versus element-list compatibility note; [java8 profile:L475-L487](../../pom.xml#L475-L487) |
| Site build unexpectedly needs SVN | The checkout profile invokes it during `pre-site`; ordinary unit-test/verify workflows do not require that site phase; [profile:L434-L474](../../pom.xml#L434-L474) |
| Stopwatch rejects a stop call | Start before stopping and do not stop an already stopped watch; [state checks:L760-L768](../../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L760-L768) |
| Checked callback failure appears unchecked | Inspect the adapter's exact wrapper policy; [rethrow:L516-L523](../../src/main/java/org/apache/commons/lang3/function/Failable.java#L516-L523) |
| Mutable counter or builder races | Confine it or synchronize externally; [mutable contract:L18-L25](../../src/main/java/org/apache/commons/lang3/mutable/package-info.java#L18-L25), [builder contract:L18-L31](../../src/main/java/org/apache/commons/lang3/builder/package-info.java#L18-L31) |
| Initializer choice needs tuning | Preserve the required initialization guarantee first, then benchmark on the real workload; [package guidance:L100-L210](../../src/main/java/org/apache/commons/lang3/concurrent/package-info.java#L100-L210) |

Avoid unsupported performance rankings between initializer strategies. The concurrency package explicitly discusses dependence on platform and contention, while the POM provides a JMH profile for measurement. Use [the initializer discussion:L100-L210](../../src/main/java/org/apache/commons/lang3/concurrent/package-info.java#L100-L210) and [benchmark configuration:L555-L603](../../pom.xml#L555-L603) as the basis for performance work.

### API reference and evidence

Generate Javadoc with the command in Chapter 22 for full parameter descriptions, exceptions, inherited members and overloads. The accompanying [public API index](public_api.json) provides Tree-sitter-extracted top-level public types and direct public members with source coordinates; interface members with implicit public visibility are included. It is a source-navigation artifact, not an exhaustive index of nested and inherited API surfaces.

The [package block inventory](code_blocks.json) records the deterministic architectural extraction used alongside this guide. That extractor applies significance filters and should not be mistaken for the full public-method reference. For project policies and further navigation, use the [issue tracker](https://issues.apache.org/jira/browse/LANG) and [source repository](https://gitbox.apache.org/repos/asf/commons-lang.git), whose addresses appear in [pom.xml:L50-L58](../../pom.xml#L50-L58).

Relative source links are written for this iteration document in `.opencode/tmp`; publication to `.opencode/generated_document.md` rebases those links without changing their targets. Java snippets other than the initial complete class are usage fragments for an enclosing method, with checked exceptions handled as indicated in their introductions. License and attribution are in [LICENSE.txt:L1-L20](../../LICENSE.txt#L1-L20) and [NOTICE.txt:L1-L5](../../NOTICE.txt#L1-L5).
