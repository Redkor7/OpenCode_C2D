# Apache Commons Lang Developer Guide

## Table of Contents

- [1. Project Overview](#1-project-overview)
- [2. Getting Started](#2-getting-started)
- [3. Core Utilities](#3-core-utilities): [Overview](#core-overview), [Architecture](#core-architecture), [API](#core-api), [Dependencies](#core-dependencies), [Setup](#core-setup), [Examples](#core-examples)
- [4. Object Builders](#4-object-builders): [Overview](#builders-overview), [Architecture](#builders-architecture), [API](#builders-api), [Dependencies](#builders-dependencies), [Setup](#builders-setup), [Examples](#builders-examples)
- [5. Concurrency and Locks](#5-concurrency-and-locks): [Overview](#concurrent-overview), [Architecture](#concurrent-architecture), [API](#concurrent-api), [Dependencies](#concurrent-dependencies), [Setup](#concurrent-setup), [Examples](#concurrent-examples)
- [6. Events and Exceptions](#6-events-and-exceptions): [Overview](#events-overview), [Architecture](#events-architecture), [API](#events-api), [Dependencies](#events-dependencies), [Setup](#events-setup), [Examples](#events-examples)
- [7. Functions and Streams](#7-functions-and-streams): [Overview](#functions-overview), [Architecture](#functions-architecture), [API](#functions-api), [Dependencies](#functions-dependencies), [Setup](#functions-setup), [Examples](#functions-examples)
- [8. Numbers and Mutable Values](#8-numbers-and-mutable-values): [Overview](#numbers-overview), [Architecture](#numbers-architecture), [API](#numbers-api), [Dependencies](#numbers-dependencies), [Setup](#numbers-setup), [Examples](#numbers-examples)
- [9. Reflection and Types](#9-reflection-and-types): [Overview](#reflect-overview), [Architecture](#reflect-architecture), [API](#reflect-api), [Dependencies](#reflect-dependencies), [Setup](#reflect-setup), [Examples](#reflect-examples)
- [10. Legacy Text Processing](#10-legacy-text-processing): [Overview](#text-overview), [Architecture](#text-architecture), [API](#text-api), [Dependencies](#text-dependencies), [Setup](#text-setup), [Examples](#text-examples)
- [11. Dates and Timing](#11-dates-and-timing): [Overview](#time-overview), [Architecture](#time-architecture), [API](#time-api), [Dependencies](#time-dependencies), [Setup](#time-setup), [Examples](#time-examples)
- [12. Pairs and Triples](#12-pairs-and-triples): [Overview](#tuple-overview), [Architecture](#tuple-architecture), [API](#tuple-api), [Dependencies](#tuple-dependencies), [Setup](#tuple-setup), [Examples](#tuple-examples)
- [13. Development and Troubleshooting](#13-development-and-troubleshooting)
- [14. API and Source Reference](#14-api-and-source-reference)

# 1. Project Overview

Apache Commons Lang supplies Java utility classes that complement the standard language APIs. This checkout builds one Maven library, not an application or network service; callers enter through utility methods, value objects, builders, and functional interfaces. The artifact is `org.apache.commons:commons-lang3:3.22.0-SNAPSHOT`, and the compiler source and target are Java 8. See [project identity](../pom.xml#L22-L44) and [compiler settings](../pom.xml#L111-L145).

The public namespace is `org.apache.commons.lang3`, with specialized subpackages for builders, concurrency, events, exceptions, functions, mathematics, mutable values, reflection, streams, text, time, tuples, and collection helpers. The architectural boundary is a single JAR: these packages are not independently deployed services. The source inventory in [code_blocks.json](tmp/code_blocks.json) lists the public top-level types grouped by package.

The POM declares only test-scoped dependencies, so this library does not impose those libraries as runtime dependencies on consumers. Test tooling includes JUnit Jupiter, JUnit Pioneer, EasyMock, Mockito, Commons Text, and JMH. Its JAR manifest declares the automatic module name `org.apache.commons.lang3`; see [dependencies](../pom.xml#L60-L103) and [manifest configuration](../pom.xml#L281-L298).

```plantuml
@startuml
package "Consumer application" as app
package "commons-lang3 JAR" {
  [Core utilities] as core
  [Specialized packages] as packages
}
component "Java standard library" as jdk
app --> core
app --> packages
packages --> core
core --> jdk
packages --> jdk
@enduml
```

The source tree separates production code in `src/main/java`, tests in `src/test/java`, and site material in `src/site`. Build policies live in `pom.xml`, `src/conf`, and `src/site/resources/checkstyle`; distribution descriptors live in `src/assembly`. The project carries the Apache License 2.0 in [LICENSE.txt](../LICENSE.txt#L1-L15) and attribution in [NOTICE.txt](../NOTICE.txt#L1-L5).

# 2. Getting Started

Use a JDK compatible with the Java 8 target and Maven to build this checkout. The checked-in CI matrix also exercises newer JDKs and multiple operating systems, but a matrix entry is not proof that a local build succeeds. Consult [the actual workflow](../.github/workflows/maven.yml#L27-L59) rather than treating future or early-access JDK entries as a minimum requirement.

Add the following dependency only when this snapshot has been installed locally or is available from a configured snapshot repository. The version comes from this checkout; it is not a claim that Maven Central publishes that snapshot. See [artifact version](../pom.xml#L22-L30).

```xml
<dependency>
  <groupId>org.apache.commons</groupId>
  <artifactId>commons-lang3</artifactId>
  <version>3.22.0-SNAPSHOT</version>
</dependency>
```

Run the following commands from the repository root to check the toolchain, execute tests, and install the local artifact. Explicit lifecycle goals avoid accidentally invoking the much broader default goal, which also runs license, style, compatibility, bug-finding, PMD, and Javadoc checks. See [default goal](../pom.xml#L179-L193) and [test selection](../pom.xml#L253-L270).

```powershell
java -version
mvn -version
mvn test
mvn install
```

The build inherits configuration and dependency versions from `org.apache.commons:commons-parent:107`. Maven therefore needs access to that parent and its plugin/dependency repositories on an uncached build; this checkout does not include a Maven wrapper. No build or Java example execution is claimed by this guide; commands are instructions grounded in [the POM](../pom.xml#L22-L26).

# 3. Core Utilities

<a id="core-overview"></a>
## Overview

`org.apache.commons.lang3` is the general-purpose entry package for strings, arrays, objects, enums, ranges, validation, random values, system properties, class loading, conversion, and serialization. Choose a focused helper rather than building an application-wide utility layer around unrelated operations. Representative entry points are [StringUtils](../src/main/java/org/apache/commons/lang3/StringUtils.java#L142-L443), [ArrayUtils](../src/main/java/org/apache/commons/lang3/ArrayUtils.java#L61-L150), and [ObjectUtils](../src/main/java/org/apache/commons/lang3/ObjectUtils.java#L62-L140).

Three smaller packages complement that surface: `org.apache.commons.lang3.arch` describes processor architecture and type, `org.apache.commons.lang3.compare` turns comparisons into predicates and offers object-string ordering, and `org.apache.commons.lang3.util` adapts bit sets and tokenizers. Their core types are [Processor](../src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253), [ComparableUtils](../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L36-L250), [ObjectToStringComparator](../src/main/java/org/apache/commons/lang3/compare/ObjectToStringComparator.java#L30-L79), [FluentBitSet](../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L38-L186), and [IterableStringTokenizer](../src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L35-L114).

<a id="core-architecture"></a>
## Architecture

Most core helpers expose static methods, while descriptors and fluent wrappers hold state. Architecture lookup maps an architecture string to a processor descriptor rather than performing hardware discovery; unsupported strings can produce no descriptor. See [ArchUtils lookup](../src/main/java/org/apache/commons/lang3/ArchUtils.java#L63-L90).

```plantuml
@startuml
class ArchUtils
class Processor
class ComparableUtils
class FluentBitSet
class BitSet
ArchUtils --> Processor : architecture lookup
FluentBitSet o-- BitSet : wraps
ComparableUtils ..> Comparable : evaluates
@enduml
```

<a id="core-api"></a>
## API

| Public entry point | Parameters and result | Contract |
|---|---|---|
| [StringUtils](../src/main/java/org/apache/commons/lang3/StringUtils.java#L142-L9467) | `isBlank(CharSequence)` returns `boolean`; `trimToEmpty(String)` returns `String` | Blank checks accept null; trimming can normalize null to an empty string. |
| [Validate](../src/main/java/org/apache/commons/lang3/Validate.java#L26-L52) | `isTrue(boolean, String, Object...)` returns `void` | Invalid conditions throw; invalid null arguments and indexes have distinct exception families. |
| [ArchUtils](../src/main/java/org/apache/commons/lang3/ArchUtils.java#L63-L90) | `getProcessor(String)` returns `Processor` | Maps a supplied architecture name; check for null on unsupported input. |
| [ComparableUtils](../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L130-L188) | `between(A, A)` returns `Predicate<A>` | Tests bounds using comparable values. |
| [FluentBitSet](../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L38-L636) | `set(int)` returns the wrapper; `cardinality()` returns `int` | Updates a mutable bit set fluently. |
| [IterableStringTokenizer](../src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L35-L114) | Constructor accepts text and delimiters; `toList()` returns `List<String>` | Adds iteration and conversion to the standard tokenizer. |

<a id="core-dependencies"></a>
## Dependencies

These helpers use standard Java types and other Lang helpers rather than an external runtime framework. Internal class lookup connects the root package to processor descriptors, while serialization helpers operate on Java serialization contracts. Refer to [ClassUtils](../src/main/java/org/apache/commons/lang3/ClassUtils.java#L52-L130) and [ArchUtils](../src/main/java/org/apache/commons/lang3/ArchUtils.java#L18-L90) for concrete imports and boundaries.

<a id="core-setup"></a>
## Setup

No service registration or module-specific configuration file is required for these utility calls. Supply text, bounds, bit indexes, and architecture names through method arguments; system-oriented helpers instead read JVM properties. Validate input according to each method's contract, not a blanket assumption that every Lang API accepts null; see [validation policy](../src/main/java/org/apache/commons/lang3/Validate.java#L26-L52).

<a id="core-examples"></a>
## Examples

Normalize optional input before applying a business precondition, so a missing name fails with an intentional message. The example uses [string normalization](../src/main/java/org/apache/commons/lang3/StringUtils.java#L142-L9467) and [validation](../src/main/java/org/apache/commons/lang3/Validate.java#L513-L612); it is a method-body fragment, not a standalone program.

```java
String input = "  Ada  ";
String name = org.apache.commons.lang3.StringUtils.trimToEmpty(input);
org.apache.commons.lang3.Validate.isTrue(
    !org.apache.commons.lang3.StringUtils.isBlank(name), "Name is required");
System.out.println(name);
```

# 4. Object Builders

<a id="builders-overview"></a>
## Overview

`org.apache.commons.lang3.builder` helps implement equality, hash codes, ordering, string representations, and object differences. It centralizes repetitive field-by-field operations without turning domain objects into framework-managed entities. Its primary helpers are [EqualsBuilder](../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L110-L1172), [HashCodeBuilder](../src/main/java/org/apache/commons/lang3/builder/HashCodeBuilder.java#L110-L1012), [CompareToBuilder](../src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java#L118-L1030), and [ToStringBuilder](../src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java#L110-L1180).

<a id="builders-architecture"></a>
## Architecture

Builders accumulate a result across append operations, with reflection-based alternatives that inspect fields. [DiffBuilder](../src/main/java/org/apache/commons/lang3/builder/DiffBuilder.java#L75-L630) produces structured differences, while [ReflectionToStringBuilder](../src/main/java/org/apache/commons/lang3/builder/ReflectionToStringBuilder.java#L100-L853) applies reflective field selection. Keep the same relevant field set in equality and hashing to preserve their contract.

```plantuml
@startuml
interface "Builder<T>" as Builder
class EqualsBuilder
class HashCodeBuilder
class ToStringBuilder
class ReflectionToStringBuilder
Builder <|.. EqualsBuilder
Builder <|.. HashCodeBuilder
Builder <|.. ToStringBuilder
ToStringBuilder <|-- ReflectionToStringBuilder
@enduml
```

<a id="builders-api"></a>
## API

| Public API | Input and return | Use |
|---|---|---|
| [Builder](../src/main/java/org/apache/commons/lang3/builder/Builder.java#L75-L85) | `T build()` | Common result-building contract. |
| [EqualsBuilder](../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L442-L630) | `append(lhs, rhs)` returns the builder; `isEquals()` returns `boolean` | Compare relevant values with overloads for primitives and arrays. |
| [HashCodeBuilder](../src/main/java/org/apache/commons/lang3/builder/HashCodeBuilder.java#L110-L1012) | `append(value)` returns the builder; `toHashCode()` returns `int` | Accumulate a matching hash. |
| [CompareToBuilder](../src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java#L118-L1030) | `append(lhs, rhs)` and `toComparison()` | Construct lexicographic ordering. |
| [DiffBuilder](../src/main/java/org/apache/commons/lang3/builder/DiffBuilder.java#L75-L630) | Append named values and build a result | Record differences between objects. |

<a id="builders-dependencies"></a>
## Dependencies

Builder implementations use Lang utilities, Java reflection, and the package's styles and result types. They do not require a dependency injection container or code generation step. Inspect [reflection builder imports](../src/main/java/org/apache/commons/lang3/builder/ReflectionToStringBuilder.java#L18-L100) before using reflection-sensitive variants.

<a id="builders-setup"></a>
## Setup

Configure styles, excluded fields, and reflection behavior in the builder API rather than a global file. Reflective access remains subject to Java access rules, so use explicit append calls when a deployment restricts private-field access. See [reflection options](../src/main/java/org/apache/commons/lang3/builder/ReflectionToStringBuilder.java#L100-L853).

<a id="builders-examples"></a>
## Examples

Use the same pair of fields in equality and hashing to avoid diverging object contracts. This fragment demonstrates [EqualsBuilder](../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L442-L630) and [HashCodeBuilder](../src/main/java/org/apache/commons/lang3/builder/HashCodeBuilder.java#L110-L1012) without reflective access.

```java
boolean same = new org.apache.commons.lang3.builder.EqualsBuilder()
    .append("Ada", "Ada")
    .append(37, 37)
    .isEquals();
int hash = new org.apache.commons.lang3.builder.HashCodeBuilder()
    .append("Ada").append(37).toHashCode();
System.out.println(same + ": " + hash);
```

# 5. Concurrency and Locks

<a id="concurrent-overview"></a>
## Overview

`org.apache.commons.lang3.concurrent` supplies initialization strategies, memoization, background work, futures, thread factories, circuit breakers, and time-based admission control. Use these small components when you need their specific coordination policy, not as a substitute for a bounded application cache or executor lifecycle. Entry points include [LazyInitializer](../src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L72-L176), [BackgroundInitializer](../src/main/java/org/apache/commons/lang3/concurrent/BackgroundInitializer.java#L88-L411), [Memoizer](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L25-L170), and [TimedSemaphore](../src/main/java/org/apache/commons/lang3/concurrent/TimedSemaphore.java#L115-L543).

`org.apache.commons.lang3.concurrent.locks` provides lock visitors that run callbacks while holding the appropriate lock. [LockingVisitors](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L35-L137) combines protected state and read/write callbacks; shared reads are possible only when the supplied lock supports them. A reentrant exclusive lock does not become a read/write lock merely because the API uses a read method.

<a id="concurrent-architecture"></a>
## Architecture

The memoizer stores futures by input so callers for the same key share a computation. It installs a task with `putIfAbsent` and executes the winning task outside the backing map's internal locks; this avoids serializing unrelated calculations on that map lock. See [compute implementation](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L120-L157).

```plantuml
@startuml
actor Caller
participant Memoizer
participant "ConcurrentMap" as Cache
participant FutureTask
Caller -> Memoizer : compute(key)
Memoizer -> Cache : get(key)
alt no cached future
  Memoizer -> Cache : putIfAbsent(key, task)
  opt task installed by this caller
    Memoizer -> FutureTask : run()
  end
end
Memoizer -> FutureTask : get()
Memoizer --> Caller : result or failure
@enduml
```

<a id="concurrent-api"></a>
## API

| Public API | Parameters and result | Operational contract |
|---|---|---|
| [ConcurrentInitializer](../src/main/java/org/apache/commons/lang3/concurrent/ConcurrentInitializer.java#L43-L45) | `T get() throws ConcurrentException` | Shared initialization contract. |
| [LazyInitializer](../src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L121-L176) | `get()` returns an initialized value | Supplies synchronization for lazy creation; override initialization or use its builder. |
| [Memoizer](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L157) | `compute(I)` returns `O`, can throw `InterruptedException` | Constructors accept a computation and optional `recalculate` flag. |
| [BasicThreadFactory](../src/main/java/org/apache/commons/lang3/concurrent/BasicThreadFactory.java#L90-L402) | Builder configures a thread factory | Names threads and configures thread properties. |
| [EventCountCircuitBreaker](../src/main/java/org/apache/commons/lang3/concurrent/EventCountCircuitBreaker.java#L139-L596), [ThresholdCircuitBreaker](../src/main/java/org/apache/commons/lang3/concurrent/ThresholdCircuitBreaker.java#L55-L147) | Event or threshold checks return breaker state | Provide different state-transition policies. |
| [LockingVisitors](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L641-L694) | Factory accepts protected object and/or lock | Returns a visitor with locked callback operations. |

<a id="concurrent-dependencies"></a>
## Dependencies

Concurrency helpers build on standard Java futures, executors, concurrent maps, and locks. Lock visitors use Lang failable functions so a callback can express checked failures without exposing manual lock cleanup. See [lock visitor imports](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L18-L34).

<a id="concurrent-setup"></a>
## Setup

Choose initialization and locking policies explicitly through constructors or builders. The memoizer is unbounded and caches failures by default; set `recalculate=true` to remove failed entries so a later call can retry, not to enable size-based eviction. Review [memoizer retention and failure policy](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L25-L48) before using user-controlled keys.

<a id="concurrent-examples"></a>
## Examples

Memoize a deterministic function when the key space is controlled, and select retry behavior deliberately. This method-body fragment uses the [Function constructor](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L83-L110) and requires an enclosing method that handles or declares interruption.

```java
java.util.function.Function<Integer, Integer> square = value -> value * value;
org.apache.commons.lang3.concurrent.Memoizer<Integer, Integer> memo =
    new org.apache.commons.lang3.concurrent.Memoizer<>(square, true);
int first = memo.compute(7);
int again = memo.compute(7);
System.out.println(first == again);
```

# 6. Events and Exceptions

<a id="events-overview"></a>
## Overview

`org.apache.commons.lang3.event` manages listener registration and dispatch through a proxy, while `org.apache.commons.lang3.exception` supports cause-chain inspection, contextual diagnostics, and unchecked exception wrappers. These are independent helpers, not a message broker or centralized error service. Start with [EventListenerSupport](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L35-L68), [EventUtils](../src/main/java/org/apache/commons/lang3/event/EventUtils.java#L35-L149), and [ExceptionUtils](../src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java#L45-L1127).

<a id="events-architecture"></a>
## Architecture

Listener support invokes registered listeners in insertion order through Java reflection, and its default handler rethrows failures. Contextual exceptions instead attach labeled values to a context object so a failure can carry diagnostic state. See [proxy invocation](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L70-L132) and [DefaultExceptionContext](../src/main/java/org/apache/commons/lang3/exception/DefaultExceptionContext.java#L42-L150).

```plantuml
@startuml
class EventListenerSupport
class ProxyInvocationHandler
interface Listener
class ContextedException
class DefaultExceptionContext
EventListenerSupport *-- ProxyInvocationHandler
ProxyInvocationHandler --> Listener : invoke in registration order
ContextedException o-- DefaultExceptionContext : diagnostic values
@enduml
```

<a id="events-api"></a>
## API

| API | Parameters and return | Behavior |
|---|---|---|
| [EventListenerSupport.create](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L139-L157) | `Class<T>` to `EventListenerSupport<T>` | Requires a listener interface. |
| [Listener management](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L217-L299) | `addListener(L)` registers; `fire()` returns `L` | Invoke an event method on the returned proxy to dispatch it. |
| [ExceptionUtils](../src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java#L298-L342) | `getRootCause(Throwable)` returns `Throwable`; `getRootCauseMessage(Throwable)` returns `String` | Inspect the deepest cause and its message. |
| [ContextedException](../src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L88-L256), [ContextedRuntimeException](../src/main/java/org/apache/commons/lang3/exception/ContextedRuntimeException.java#L88-L257) | `addContextValue(String, Object)` returns the exception | Attach labels and values to checked or runtime failures. |

<a id="events-dependencies"></a>
## Dependencies

Event dispatch relies on standard reflection and proxy types, plus Lang exception and failable-function helpers. Context handling uses labeled values rather than an external logging backend. Review [listener imports](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L18-L34) before extending its protected invocation handler.

<a id="events-setup"></a>
## Setup

Supply the listener interface and optionally its class loader when constructing listener support. Keep listener serialization expectations explicit: serialization silently drops listeners that do not implement `Serializable`. See [listener contract](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L35-L68).

<a id="events-examples"></a>
## Examples

Attach an operation name and identifier at the point where a failure gains useful context. This fragment uses [ContextedRuntimeException](../src/main/java/org/apache/commons/lang3/exception/ContextedRuntimeException.java#L88-L257) and leaves exception handling to the calling application rather than introducing a logging dependency.

```java
IllegalArgumentException cause = new IllegalArgumentException("Invalid value");
org.apache.commons.lang3.exception.ContextedRuntimeException failure =
    new org.apache.commons.lang3.exception.ContextedRuntimeException(
        "Cannot update record", cause);
failure.addContextValue("operation", "update");
failure.addContextValue("recordId", 42);
System.out.println(failure.getMessage());
```

# 7. Functions and Streams

<a id="functions-overview"></a>
## Overview

`org.apache.commons.lang3.function` adds functional interfaces that can throw checked exceptions, primitive-specialized variants, three-argument operations, and supporting adapters. `org.apache.commons.lang3.stream` adapts inputs into streams and supplies collectors and failable pipelines. Prefer these dedicated packages over the deprecated root-package compatibility classes; see [Failable](../src/main/java/org/apache/commons/lang3/function/Failable.java#L35-L73), [stream Streams](../src/main/java/org/apache/commons/lang3/stream/Streams.java#L35-L77), and [deprecated root Streams](../src/main/java/org/apache/commons/lang3/Streams.java#L35-L71).

<a id="functions-architecture"></a>
## Architecture

Failable interfaces carry a throwable type parameter, while adapters convert them to standard Java functional types. The exception adapter preserves unchecked failures and errors, wraps I/O failures in `UncheckedIOException`, and wraps remaining checked failures in `UndeclaredThrowableException`. See [Failable.rethrow](../src/main/java/org/apache/commons/lang3/function/Failable.java#L516-L523).

```plantuml
@startuml
interface FailableFunction
class Failable
class "Streams.FailableStream" as FailableStream
class LangCollectors
Failable --> FailableFunction : adapts
FailableStream --> Failable : handles callback failures
FailableStream --> "Java Stream" : delegates
LangCollectors --> "Java Collector" : supplies
@enduml
```

<a id="functions-api"></a>
## API

| API | Parameters and return | Purpose |
|---|---|---|
| [FailableFunction](../src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L31-L111) | `R apply(T) throws E` | Checked-exception-aware mapping with composition. |
| [FailableSupplier](../src/main/java/org/apache/commons/lang3/function/FailableSupplier.java#L29-L66) | `T get() throws E` | Deferred value production. |
| [Failable.asFunction](../src/main/java/org/apache/commons/lang3/function/Failable.java#L342-L355) | Failable function to standard `Function<T,R>` | Adapts exception behavior at an explicit boundary. |
| [TriFunction](../src/main/java/org/apache/commons/lang3/function/TriFunction.java#L38-L65), [TriConsumer](../src/main/java/org/apache/commons/lang3/function/TriConsumer.java#L40-L70) | Three inputs; result or `void` | Operations beyond Java's two-input interfaces. |
| [Streams](../src/main/java/org/apache/commons/lang3/stream/Streams.java#L521-L745) | `of(Iterable<E>)` returns `Stream<E>`; `failableStream(Stream<T>)` returns `FailableStream<T>` | Adapt source collections, iterators, and streams. |
| [LangCollectors](../src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L132-L215), [IntStreams](../src/main/java/org/apache/commons/lang3/stream/IntStreams.java#L29-L72) | Joining collectors and integer stream utilities | Reduce objects into text or construct integer pipelines. |

<a id="functions-dependencies"></a>
## Dependencies

These packages integrate with Java functional interfaces and stream APIs, with exception utilities providing failure adaptation. A failable stream is a wrapper around a stream, not a separate reusable collection. Its implementation tracks termination to reject reuse after a terminal operation; see [failable pipeline implementation](../src/main/java/org/apache/commons/lang3/stream/Streams.java#L77-L510).

<a id="functions-setup"></a>
## Setup

No configuration registry is needed; select the intended throwable type and adapter in Java code. Use fully qualified names or careful imports when both standard and Lang stream helpers are in scope. The dedicated [Streams](../src/main/java/org/apache/commons/lang3/stream/Streams.java#L77-L854) and [LangCollectors](../src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L35-L43) names distinguish the available surfaces.

<a id="functions-examples"></a>
## Examples

Join arbitrary object values without converting each value to a string in advance. This fragment uses the [joining collector](../src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L139-L157), which exists to extend reduction beyond character-sequence inputs.

```java
java.util.List<Integer> ids = java.util.Arrays.asList(10, 20, 30);
String joined = ids.stream().collect(
    org.apache.commons.lang3.stream.LangCollectors.joining(", "));
String label = "Record IDs: " + joined;
System.out.println(label);
```

# 8. Numbers and Mutable Values

<a id="numbers-overview"></a>
## Overview

`org.apache.commons.lang3.math` covers numeric parsing and conversion, rational arithmetic, and floating-point min/max helpers. Its main types are [NumberUtils](../src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L34-L1700), [Fraction](../src/main/java/org/apache/commons/lang3/math/Fraction.java#L25-L38), and [IEEE754rUtils](../src/main/java/org/apache/commons/lang3/math/IEEE754rUtils.java#L32-L279). Choose tolerant conversion only when a fallback value is a meaningful application policy.

`org.apache.commons.lang3.mutable` provides mutable wrappers for primitive values and object references under the [Mutable](../src/main/java/org/apache/commons/lang3/mutable/Mutable.java#L36-L66) interface. Core wrappers include [MutableInt](../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L20-L34) and [MutableObject](../src/main/java/org/apache/commons/lang3/mutable/MutableObject.java#L34-L128), with Boolean, Byte, Double, Float, Long, and Short counterparts. A mutable numeric wrapper is not an atomic concurrency primitive.

<a id="numbers-architecture"></a>
## Architecture

Fractions store integer numerators and denominators in an immutable number type. Mutable wrappers instead keep a replaceable value, which lets callers update a shared reference without replacing the wrapper itself. The fraction Javadoc explicitly warns about integer overflow; see [numeric representation](../src/main/java/org/apache/commons/lang3/math/Fraction.java#L25-L38).

```plantuml
@startuml
class Number
class Fraction
class MutableInt
interface Mutable
Number <|-- Fraction
Number <|-- MutableInt
Mutable <|.. MutableInt
Fraction : numerator
Fraction : denominator
MutableInt : value
@enduml
```

<a id="numbers-api"></a>
## API

| API | Inputs and result | Contract |
|---|---|---|
| [NumberUtils.createNumber](../src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L355-L588) | `String` to `Number` | Parses supported numeric forms; invalid input can throw. |
| [NumberUtils.toInt](../src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L1405-L1450) | `String, int defaultValue` to `int` | Uses the caller's fallback when parsing fails. |
| [Fraction.getFraction](../src/main/java/org/apache/commons/lang3/math/Fraction.java#L195-L217) | Numerator and denominator to `Fraction` | Rejects invalid denominators. |
| [Fraction.add](../src/main/java/org/apache/commons/lang3/math/Fraction.java#L518-L609) | Another fraction to a result fraction | Performs checked integer-based arithmetic. |
| [MutableInt](../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L276-L330) | `incrementAndGet()` returns `int`; `setValue(int)` returns `void` | Mutates the wrapped value. |

<a id="numbers-dependencies"></a>
## Dependencies

Numeric parsing uses Java numeric classes, including arbitrary-precision types for supported conversion methods. The presence of those conversion methods does not make fractions arbitrary precision; the fraction class remains integer-based. See [NumberUtils parsing](../src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L183-L355) and [Fraction](../src/main/java/org/apache/commons/lang3/math/Fraction.java#L25-L38).

<a id="numbers-setup"></a>
## Setup

Pass defaults and validation rules at the call site instead of expecting a global parsing mode. Do not use a default-valued conversion when invalid input must be reported distinctly from a real zero. The difference is visible in the separate [strict creation](../src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L183-L355) and [fallback conversion](../src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L1405-L1450) APIs.

<a id="numbers-examples"></a>
## Examples

Keep exact rational inputs as fractions when a floating-point approximation would hide their intended relation. This fragment uses [fraction factories and addition](../src/main/java/org/apache/commons/lang3/math/Fraction.java#L195-L217), with small values that stay within the implementation's integer range.

```java
org.apache.commons.lang3.math.Fraction half =
    org.apache.commons.lang3.math.Fraction.getFraction(1, 2);
org.apache.commons.lang3.math.Fraction third =
    org.apache.commons.lang3.math.Fraction.getFraction(1, 3);
org.apache.commons.lang3.math.Fraction total = half.add(third);
System.out.println(total);
```

# 9. Reflection and Types

<a id="reflect-overview"></a>
## Overview

`org.apache.commons.lang3.reflect` offers constructor, field, and method access helpers plus generic type reasoning. [ConstructorUtils](../src/main/java/org/apache/commons/lang3/reflect/ConstructorUtils.java#L42-L343), [FieldUtils](../src/main/java/org/apache/commons/lang3/reflect/FieldUtils.java#L46-L929), and [MethodUtils](../src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L70-L1148) reduce repetitive lookup and invocation code. [TypeUtils](../src/main/java/org/apache/commons/lang3/reflect/TypeUtils.java#L51-L2024) and [TypeLiteral](../src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java#L25-L124) address generic type metadata rather than object construction.

<a id="reflect-architecture"></a>
## Architecture

Lookup helpers select reflective Java members and then invoke or read them through standard reflection. Type literals capture generic metadata from an anonymous subclass and expose it through a typed abstraction, preserving information that a raw class token cannot express. See [type-token explanation](../src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java#L25-L77).

```plantuml
@startuml
class MethodUtils
class FieldUtils
class TypeUtils
interface "Typed<T>" as Typed
abstract class "TypeLiteral<T>" as TypeLiteral
Typed <|.. TypeLiteral
TypeLiteral --> TypeUtils
MethodUtils --> "java.lang.reflect.Method"
FieldUtils --> "java.lang.reflect.Field"
@enduml
```

<a id="reflect-api"></a>
## API

| API | Parameters and result | Failure boundary |
|---|---|---|
| [MethodUtils.invokeMethod](../src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L899-L976) | Target, method name, arguments to `Object` | Declares lookup, access, and invocation exceptions. |
| [MethodUtils.invokeExactMethod](../src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L617-L687) | Target, name, argument and optional type arrays | Uses exact rather than compatible signature selection. |
| [FieldUtils](../src/main/java/org/apache/commons/lang3/reflect/FieldUtils.java#L46-L929) | Field lookup, reads, and writes | Access depends on member visibility and chosen access policy. |
| [TypeLiteral.getType](../src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java#L77-L124) | No arguments to `Type` | Exposes the captured generic type. |

<a id="reflect-dependencies"></a>
## Dependencies

The package combines standard reflection with internal class and type helpers. It does not bypass JVM access enforcement simply by providing a convenient invocation method. The [MethodUtils access discussion](../src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L35-L70) describes its access workaround and limitations.

<a id="reflect-setup"></a>
## Setup

Use public members when possible and enable forced access only when its consequences are acceptable. On modular JDKs, restricted private access can require explicit package opens; the repository's own Java 9+ test profile supplies targeted `--add-opens` options. Those test options are not a requirement for ordinary public-method use; see [profile configuration](../pom.xml#L488-L513).

<a id="reflect-examples"></a>
## Examples

Capture a parameterized type token when an API needs more information than `List.class` can carry. This fragment follows the [TypeLiteral pattern](../src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java#L25-L77) and needs no reflective access override.

```java
org.apache.commons.lang3.reflect.TypeLiteral<java.util.List<String>> token =
    new org.apache.commons.lang3.reflect.TypeLiteral<java.util.List<String>>() {
    };
java.lang.reflect.Type type = token.getType();
System.out.println(type.getTypeName());
```

# 10. Legacy Text Processing

<a id="text-overview"></a>
## Overview

`org.apache.commons.lang3.text` contains legacy string builders, tokenizers, variable lookup/substitution, matching, and extensible message formatting. Its major components include [StrBuilder](../src/main/java/org/apache/commons/lang3/text/StrBuilder.java#L85-L3086), [StrTokenizer](../src/main/java/org/apache/commons/lang3/text/StrTokenizer.java#L96-L1114), [StrSubstitutor](../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L35-L154), and [ExtendedMessageFormat](../src/main/java/org/apache/commons/lang3/text/ExtendedMessageFormat.java#L85-L533). Read deprecation notices before introducing these types into new code.

`org.apache.commons.lang3.text.translate` implements composable character-sequence and code-point translation. Its core abstraction is [CharSequenceTranslator](../src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L38-L149), with [AggregateTranslator](../src/main/java/org/apache/commons/lang3/text/translate/AggregateTranslator.java#L33-L63), [LookupTranslator](../src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java#L24-L95), Unicode and numeric-entity translators, and unescapers. The lookup translator's deprecation notice points to Apache Commons Text as its replacement.

<a id="text-architecture"></a>
## Architecture

Substitution resolves variable names through lookup objects and replaces references within input text. Translation uses a different pipeline: a translator consumes input at an index and writes output, while an aggregate tries its delegates. See [substitution contracts](../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L35-L154) and [aggregate translation](../src/main/java/org/apache/commons/lang3/text/translate/AggregateTranslator.java#L33-L63).

```plantuml
@startuml
abstract class CharSequenceTranslator
class AggregateTranslator
class LookupTranslator
class StrSubstitutor
class StrLookup
CharSequenceTranslator <|-- AggregateTranslator
CharSequenceTranslator <|-- LookupTranslator
AggregateTranslator o-- CharSequenceTranslator : delegates
StrSubstitutor --> StrLookup : resolves variables
@enduml
```

<a id="text-api"></a>
## API

| API | Parameters and result | Purpose |
|---|---|---|
| [StrSubstitutor](../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L203-L256) | `replace(Object, Map<String,V>)` returns `String` | Interpolates mapped variables. |
| [StrSubstitutor constructors](../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L307-L434) | Map or lookup, prefix, suffix, escape and default delimiter | Configures variable syntax and resolution. |
| [LookupTranslator](../src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java#L49-L95) | Lookup pairs; `translate(CharSequence,int,Writer)` returns consumed count | Applies lookup-driven replacements. |
| [CharSequenceTranslator](../src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L38-L149) | Translation methods and composition | Base extension contract for custom translators. |

<a id="text-dependencies"></a>
## Dependencies

These legacy implementations remain in the Lang source tree and use Java text and I/O APIs plus Lang helpers. Commons Text appears only as a test-scoped dependency in this POM, so using a deprecated Lang implementation does not automatically switch execution to Commons Text. See [dependency scope](../pom.xml#L84-L90).

<a id="text-setup"></a>
## Setup

Set variable syntax and resolvers on the substitution instance when defaults do not fit. The default form is `${variableName}`, and the default-value delimiter is `:-`; preserve escape behavior deliberately when processing templates. See [syntax and defaults](../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L35-L154).

<a id="text-examples"></a>
## Examples

Maintain an existing Lang-based template path by supplying an explicit map of values. This example illustrates the [legacy substitution API](../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L203-L217), not a recommendation to adopt a deprecated class in new code.

```java
java.util.Map<String, String> values = new java.util.HashMap<>();
values.put("name", "Ada");
String template = "Hello, ${name}";
String resolved = org.apache.commons.lang3.text.StrSubstitutor.replace(
    template, values);
System.out.println(resolved);
```

# 11. Dates and Timing

<a id="time-overview"></a>
## Overview

`org.apache.commons.lang3.time` supplies date/calendar operations, date formatting and parsing, duration formatting, time-zone helpers, and elapsed-time measurement. Core types include [DateUtils](../src/main/java/org/apache/commons/lang3/time/DateUtils.java#L65-L2042), [FastDateFormat](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L35-L91), [DurationFormatUtils](../src/main/java/org/apache/commons/lang3/time/DurationFormatUtils.java#L92-L780), and [StopWatch](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L25-L74). Distinguish calendar transformations from elapsed-time measurement before choosing an API.

<a id="time-architecture"></a>
## Architecture

The date formatter implements parser and printer contracts by delegating to separate parser and printer instances. Factory-created formatters share cached instances keyed by pattern, time zone, and locale, while a stopwatch maintains its own running and split state. See [formatter implementation](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L91-L420) and [stopwatch lifecycle](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L25-L74).

```plantuml
@startuml
class FastDateFormat
class FastDateParser
class FastDatePrinter
FastDateFormat *-- FastDateParser
FastDateFormat *-- FastDatePrinter
state Unstarted
state Running
state Suspended
state Stopped
Unstarted --> Running : start
Running --> Suspended : suspend
Suspended --> Running : resume
Running --> Stopped : stop
Suspended --> Stopped : stop
Stopped --> Unstarted : reset
@enduml
```

<a id="time-api"></a>
## API

| API | Parameters and result | Contract |
|---|---|---|
| [FastDateFormat.getInstance](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L265-L316) | Pattern, optional `TimeZone` and `Locale` to formatter | Factory API for thread-safe formatting and parsing. |
| [FastDateFormat.format](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L474-L516) | `Date` or milliseconds to `String` | Formats according to configured pattern, zone, and locale. |
| [FastDateParser](../src/main/java/org/apache/commons/lang3/time/FastDateParser.java#L94-L1363), [FastDatePrinter](../src/main/java/org/apache/commons/lang3/time/FastDatePrinter.java#L103-L1729) | Parser and printer implementations | Separate date input and output responsibilities. |
| [StopWatch](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L232-L395) | `createStarted()` returns watch; `getDuration()` returns `Duration` | Tracks elapsed time with lifecycle checks. |

<a id="time-dependencies"></a>
## Dependencies

Date helpers use Java date, calendar, locale, time-zone, and modern duration types. The formatter cache is process-local state rather than an external cache service. Its retained instances can be flushed, but callers should prefer fixed application-defined keys; see [cache warning](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L35-L69).

<a id="time-setup"></a>
## Setup

Supply an explicit locale and time zone when output must not depend on machine defaults. Do not share a stopwatch between threads without your own coordination, because its Javadoc states that it is not thread-safe. Calling lifecycle methods in an invalid order also fails; see [stopwatch contract](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L25-L74).

<a id="time-examples"></a>
## Examples

Use an explicit UTC zone and root locale to make a date-only format independent of local machine settings. This fragment follows the [three-argument formatter factory](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L303-L316) and formats a fixed instant rather than measuring elapsed time.

```java
org.apache.commons.lang3.time.FastDateFormat formatter =
    org.apache.commons.lang3.time.FastDateFormat.getInstance(
        "yyyy-MM-dd", java.util.TimeZone.getTimeZone("UTC"),
        java.util.Locale.ROOT);
String day = formatter.format(new java.util.Date(0));
System.out.println(day);
```

# 12. Pairs and Triples

<a id="tuple-overview"></a>
## Overview

`org.apache.commons.lang3.tuple` represents two- and three-element values with abstract, immutable, and mutable implementations. Use [Pair](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L25-L46) or [Triple](../src/main/java/org/apache/commons/lang3/tuple/Triple.java#L43-L208) for small generic combinations when domain-specific field names are not needed. The concrete families are [ImmutablePair](../src/main/java/org/apache/commons/lang3/tuple/ImmutablePair.java#L39-L203), [MutablePair](../src/main/java/org/apache/commons/lang3/tuple/MutablePair.java#L33-L195), [ImmutableTriple](../src/main/java/org/apache/commons/lang3/tuple/ImmutableTriple.java#L39-L167), and [MutableTriple](../src/main/java/org/apache/commons/lang3/tuple/MutableTriple.java#L33-L172).

<a id="tuple-architecture"></a>
## Architecture

A pair also implements `Map.Entry`, mapping left to key and right to value. Immutable tuple implementations prevent replacing their element references, but they do not freeze mutable objects stored inside those references. See [pair representation and mutability](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L25-L46).

```plantuml
@startuml
abstract class Pair
abstract class Triple
class ImmutablePair
class MutablePair
class ImmutableTriple
class MutableTriple
Pair <|-- ImmutablePair
Pair <|-- MutablePair
Triple <|-- ImmutableTriple
Triple <|-- MutableTriple
Pair ..|> "Map.Entry"
@enduml
```

<a id="tuple-api"></a>
## API

| API | Parameters and return | Contract |
|---|---|---|
| [Pair.of](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L73-L113) | `L left, R right` to `Pair<L,R>` | Returns an immutable pair; `ofNonNull` rejects null elements. |
| [Pair accessors](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L194-L235) | `getLeft()` to `L`, `getRight()` to `R` | Key/value accessors expose the same element roles. |
| [Pair.apply](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L120-L147) | Failable two-input function to result `V` | Applies a callback to both elements. |
| [Triple](../src/main/java/org/apache/commons/lang3/tuple/Triple.java#L43-L208) | `of(L,M,R)` and left/middle/right accessors | Represents three ordered elements. |

<a id="tuple-dependencies"></a>
## Dependencies

Tuples use Java comparison, serialization, and entry interfaces, plus Lang comparison and failable callback helpers. There is no persistence mapping or schema registry associated with a tuple. See [pair imports and declaration](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L18-L46).

<a id="tuple-setup"></a>
## Setup

Choose immutable or mutable implementations according to whether callers may replace element references. When tuples serve as keys, keep the state relevant to equality and hashing stable for the lifetime of the key. The pair's [element mutability warning](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L25-L46) applies even to an immutable wrapper.

<a id="tuple-examples"></a>
## Examples

Return a small name/count combination without introducing a mutable container. This example uses [Pair.of](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L73-L86) and reads each element with the documented left/right accessors.

```java
org.apache.commons.lang3.tuple.Pair<String, Integer> result =
    org.apache.commons.lang3.tuple.Pair.of("processed", 3);
String label = result.getLeft();
int count = result.getRight();
System.out.println(label + ": " + count);
```

# 13. Development and Troubleshooting

Tests belong under `src/test/java`, and the configured Surefire execution includes `**/*Test.java`. Run one test with Maven's standard test selector when investigating a specific helper, then run the broader lifecycle before proposing a change. The selector below targets the checked-in string utility tests; see [Surefire configuration](../pom.xml#L253-L270).

```powershell
mvn -Dtest=StringUtilsTest test
mvn verify
mvn
```

The final command invokes the project's default quality gate rather than merely compiling sources. That gate includes Apache RAT, Checkstyle, japicmp, SpotBugs, PMD, and Javadoc; the Java 8 profile omits the Javadoc goal due to remote-link compatibility. Review [default checks](../pom.xml#L179-L193), [plugin configuration](../pom.xml#L309-L322), and [Java 8 behavior](../pom.xml#L475-L486) before diagnosing version-dependent differences.

The benchmark profile runs JMH during the test phase, sets `skipTests=true`, and writes JSON under `target` using the selected benchmark expression. It measures code paths rather than defining application performance guarantees. See [benchmark profile](../pom.xml#L555-L603).

```powershell
mvn -Pbenchmark -Dbenchmark=org.apache test
```

| Symptom | Likely boundary and next action |
|---|---|
| Snapshot dependency cannot resolve | Install this checkout locally or configure an appropriate snapshot source; the snapshot version is declared in [pom.xml](../pom.xml#L22-L30). |
| Parent or plugin resolution fails | Check Maven repository access and the inherited [Commons parent](../pom.xml#L22-L26). |
| Private reflective access fails on a recent JDK | Prefer public APIs; compare the targeted test opens in the [Java 9+ profile](../pom.xml#L488-L497). |
| Memoized transient failure keeps recurring | Review `recalculate` and the unbounded failure-retention policy in [Memoizer](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L25-L48). |
| Date text changes across machines | Supply an explicit zone and locale to [FastDateFormat](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L303-L316). |
| Stopwatch rejects start/resume/stop | Follow the documented [state transitions](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L25-L74). |
| Site generation requests SVN | The auto-activated setup-checkout profile invokes SVN in `pre-site`; inspect [site setup](../pom.xml#L433-L474). |
| Full quality gate reports extra files | RAT scans distribution inputs; review [exclusions](../pom.xml#L195-L207) and keep local generated documentation separate from release inputs. |

The POM encodes coverage thresholds as failure conditions, not observed coverage results. It also uses ISO-8859-1 for source encoding and UTF-8 for reporting, so avoid assuming a single encoding for every file. See [encoding settings](../pom.xml#L117-L127) and [coverage policy](../pom.xml#L165-L174).

# 14. API and Source Reference

The module tables document the main entry points and their behavioral boundaries, not every overload of every utility. For complete public declarations in this checkout, consult [source_insights.json](tmp/source_insights.json), which records public types, declared public methods, signatures, Javadocs, and exact start/end lines extracted with Tree-sitter. Its coordinates refer to this checkout and can change when source files change.

The [package block inventory](tmp/code_blocks.json) provides deterministic package-level navigation, while the [documentation structure](tmp/documentation_structure.json) maps guide chapters to their source dependencies. The block inventory intentionally applies the verifier's significance filter, so it is not a complete method index. Use the source-signature inventory or generated Javadoc for overload-level reference.

```powershell
mvn javadoc:javadoc
```

Extension points are ordinary Java contracts: implement concurrent initialization, a failable functional interface, a listener interface, or a custom translator rather than searching for a plugin loader. Reflection-based builders and text format factories offer additional customization through their own APIs. Concrete extension contracts include [ConcurrentInitializer](../src/main/java/org/apache/commons/lang3/concurrent/ConcurrentInitializer.java#L43-L45), [FailableFunction](../src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L31-L111), and [CharSequenceTranslator](../src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L38-L149).

The upstream project site is [Apache Commons Lang](https://commons.apache.org/proper/commons-lang/), and the [published API reference](https://commons.apache.org/proper/commons-lang/apidocs/) provides release-oriented navigation. Published documentation may differ from this snapshot, so local source remains authoritative for the signatures and semantics described here. The site location and Java documentation build are configured in [pom.xml](../pom.xml#L45-L45) and [Javadoc configuration](../pom.xml#L212-L251).
