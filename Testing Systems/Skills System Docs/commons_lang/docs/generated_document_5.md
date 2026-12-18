# Apache Commons Lang Guide

## Table of Contents

- [1. Project Overview](#1-project-overview)
- [2. Installation and Build](#2-installation-and-build)
- [3. Repository Architecture](#3-repository-architecture)
- [4. Core Language Utilities](#4-core-language-utilities)
- [5. Processor Architecture](#5-processor-architecture)
- [6. Object Contract Builders](#6-object-contract-builders)
- [7. Comparable Helpers](#7-comparable-helpers)
- [8. Concurrent Programming](#8-concurrent-programming)
- [9. Locking Visitors](#9-locking-visitors)
- [10. Event Dispatch](#10-event-dispatch)
- [11. Exception Context](#11-exception-context)
- [12. Functional Interfaces](#12-functional-interfaces)
- [13. Business Mathematics](#13-business-mathematics)
- [14. Mutable Wrappers](#14-mutable-wrappers)
- [15. Reflection Utilities](#15-reflection-utilities)
- [16. Stream Utilities](#16-stream-utilities)
- [17. Legacy Text Processing](#17-legacy-text-processing)
- [18. Legacy Translation Pipeline](#18-legacy-translation-pipeline)
- [19. Dates and Durations](#19-dates-and-durations)
- [20. Tuple Containers](#20-tuple-containers)
- [21. Java Util Extensions](#21-java-util-extensions)
- [22. Testing and Troubleshooting](#22-testing-and-troubleshooting)
- [23. Public API Reference](#23-public-api-reference)

# 1. Project Overview

### Purpose and Scope

Apache Commons Lang supplies reusable Java utilities that extend the standard language APIs. Use it for string handling, object contracts, reflection, concurrency helpers, numbers, and dates rather than implementing those operations again. This checkout declares version `3.22.0-SNAPSHOT` and targets Java 8 bytecode in [pom.xml:L22-L44](../pom.xml#L22-L44) and [pom.xml:L126-L145](../pom.xml#L126-L145).

Lang is an in-process library, not a server application. Its entry points are Java methods, interfaces, and builders, so there are no HTTP routes, database schemas, service credentials, or deployment manifests to configure. The package description explains the utility-class and extension-class model in [package-info.java:L18-L38](../src/main/java/org/apache/commons/lang3/package-info.java#L18-L38).

### Reading This Guide

Start with installation and the core utilities if you are adding Lang to an application. Read the package chapters when you need extension points or stateful helpers. Source links target the final document location, `.opencode/generated_document.md`, and use line anchors from this checkout.

The guide explains package responsibilities and selected public contracts rather than reproducing every overload. The accompanying [public API inventory](tmp/public_api.json) records source signatures and line ranges, while the source Javadocs supply detailed overload semantics. Internal classes remain implementation details unless a public contract exposes them.

# 2. Installation and Build

### Maven Dependency

The Maven coordinates are `org.apache.commons:commons-lang3`, inherited and declared in [pom.xml:L22-L30](../pom.xml#L22-L30). The dependency below selects this checkout's snapshot, so install the local build before using it from another local project. This is not a claim that the snapshot is available from Maven Central.

```xml
<dependency>
  <groupId>org.apache.commons</groupId>
  <artifactId>commons-lang3</artifactId>
  <version>3.22.0-SNAPSHOT</version>
</dependency>
```

### Build From Source

Use a JDK and a Maven installation that can resolve the inherited Commons parent and build plugins. Java 8 is the source and target level; the CI workflow also exercises later JDKs on Linux, Windows, and macOS. See [pom.xml:L22-L25](../pom.xml#L22-L25), [pom.xml:L126-L127](../pom.xml#L126-L127), and [maven.yml:L27-L59](../.github/workflows/maven.yml#L27-L59).

Run these commands from the repository root to test, package, and install the library. Explicit goals let you choose the work rather than invoking the much broader default goal. Maven writes its build products under `target`.

```shell
mvn test
mvn package
mvn install
mvn javadoc:javadoc
```

### Dependency Boundaries

Every dependency declared by this child POM has test scope. JUnit Jupiter and JUnit Pioneer support tests, EasyMock and Mockito support mocks, Commons Text supports Javadoc links, and JMH supports benchmarks. Build and reporting plugins are distinct from runtime library dependencies; inspect [pom.xml:L60-L103](../pom.xml#L60-L103) before adding dependencies to an application.

# 3. Repository Architecture

### Source Organization

The repository uses Maven source, test, reporting, and distribution directories. Java implementation lives below `src/main/java/org/apache/commons/lang3`, and test code lives below `src/test`. The following map identifies the major working areas rather than listing every source file.

| Path | Responsibility |
|---|---|
| `pom.xml` | Coordinates, dependencies, plugins, JDK profiles, release properties |
| `src/main/java` | Library packages and package-level Javadocs |
| `src/test` | Tests and test resources |
| `src/assembly` | Binary and source distribution descriptors |
| `src/conf` | PMD and SpotBugs configuration |
| `src/changes` | Change history |
| `src/site` | Website material and Checkstyle resources |
| `.github/workflows` | CI automation |

### Component Interaction

Static utility methods generally transform caller-owned values without an application lifecycle. Stateful helpers instead expose explicit state, such as a mutable number, a stopwatch, or an initializer. Package Javadocs distinguish thread-safe helpers from mutable builders in [core package-info.java:L18-L38](../src/main/java/org/apache/commons/lang3/package-info.java#L18-L38), [builder package-info.java:L18-L21](../src/main/java/org/apache/commons/lang3/builder/package-info.java#L18-L21), and [mutable package-info.java:L18-L25](../src/main/java/org/apache/commons/lang3/mutable/package-info.java#L18-L25).

```plantuml
@startuml
component "Caller application" as App
component "org.apache.commons.lang3" as Core
component "function" as Functions
component "stream" as Streams
component "concurrent" as Concurrent
component "JDK APIs" as JDK
App --> Core
App --> Streams
App --> Concurrent
Streams --> Functions
Functions --> Streams
Core --> JDK
Concurrent --> Functions
Concurrent --> JDK
@enduml
```

The function and stream packages reference each other to adapt checked exceptions into stream operations. This is a source dependency relationship, not a separate service boundary. The imports provide direct evidence in [Failable.java:L20-L38](../src/main/java/org/apache/commons/lang3/function/Failable.java#L20-L38) and [stream/Streams.java:L19-L45](../src/main/java/org/apache/commons/lang3/stream/Streams.java#L19-L45).

# 4. Core Language Utilities

## Overview

The `org.apache.commons.lang3` package supplies high-reuse operations around language-level types. Start with strings, arrays, objects, validation, ranges, and environment inspection; use subpackages for more specialized contracts. The package overview is the main source map in [package-info.java:L18-L38](../src/main/java/org/apache/commons/lang3/package-info.java#L18-L38).

| Family | Principal public components and purpose |
|---|---|
| Text and characters | `StringUtils`, `Strings`, `RegExUtils`, `CharSequenceUtils`, `CharUtils`, `CharSet`, `CharSetUtils`, `AppendableJoiner`, `CharEncoding` handle content and character conventions |
| Arrays and conversions | `ArrayUtils`, `ArrayFill`, `ArraySorter`, `Conversion`, `BitField` handle arrays and bit representations |
| Objects and contracts | `ObjectUtils`, `Validate`, `AnnotationUtils`, `EnumUtils`, `BooleanUtils` handle common value checks and operations |
| Classes and environment | `ClassUtils`, `ClassLoaderUtils`, `ClassPathUtils`, `ArchUtils`, `SystemUtils`, `SystemProperties`, `RuntimeEnvironment`, `JavaVersion`, `LocaleUtils`, `ThreadUtils` expose runtime and type information |
| Ranges | `Range`, `NumberRange`, `IntegerRange`, `LongRange`, `DoubleRange` describe bounded values |
| Random values and resources | `RandomUtils`, `RandomStringUtils`, `AutoCloseables`, `SerializationUtils`, `SerializationException`, `NotImplementedException` support generation, cleanup, serialization, and explicit failure |
| Compatibility facades | Root `Functions`, `Streams`, and `StringEscapeUtils` retain older API locations; inspect deprecations before new use |

## Architecture

```plantuml
@startuml
class StringUtils
abstract class Strings
class RandomStringUtils
class RandomUtils
RandomStringUtils --> RandomUtils
StringUtils --> Strings : delegates selected operations
@enduml
```

## API

| Public contract | Parameters and result |
|---|---|
| `StringUtils.isBlank(CharSequence cs)` | Returns true for null, empty, or whitespace content; [L3607-L3615](../src/main/java/org/apache/commons/lang3/StringUtils.java#L3607-L3615) |
| `StringUtils.trimToEmpty(String str)` | Returns trimmed text or an empty string for null; [L8991-L8993](../src/main/java/org/apache/commons/lang3/StringUtils.java#L8991-L8993) |
| `Strings.equals(CharSequence cs1, CharSequence cs2)` | Compares two sequences using the chosen instance's case policy; [L700](../src/main/java/org/apache/commons/lang3/Strings.java#L700) |
| `RandomStringUtils.secure()` | Returns the secure generator facade; [L705-L707](../src/main/java/org/apache/commons/lang3/RandomStringUtils.java#L705-L707) |
| `nextAlphanumeric(int count)` | Returns an alphanumeric string of the requested length; [L906-L908](../src/main/java/org/apache/commons/lang3/RandomStringUtils.java#L906-L908) |

## Dependencies

Core helpers use JDK types and other Lang utilities rather than a network service. Do not assume one null policy across all classes; each method's Javadoc defines its own input contract. For example, blank checks and validation serve different purposes.

## Setup

No package-specific configuration file is required. Choose the case-sensitive or case-insensitive strings instance explicitly, and choose the random generator appropriate to the use case. Environment helpers read JVM or operating-system properties rather than defining application settings.

## Examples

Normalize missing user input before deciding whether to supply a default. The example uses the null-safe trim and blank checks cited above, and it does not depend on a particular locale.

```java
import org.apache.commons.lang3.StringUtils;

String supplied = null;
String label = StringUtils.trimToEmpty(supplied);
if (StringUtils.isBlank(label)) {
    label = "untitled";
}
System.out.println(label);
```

# 5. Processor Architecture

## Overview

The `org.apache.commons.lang3.arch` package models values derived from the `os.arch` property. Its public `Processor` type separates architecture width from processor family, so callers need not encode those concepts in unrelated strings. See [Processor.java:L24-L154](../src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L154).

## Architecture

```plantuml
@startuml
class Processor
enum "Processor.Arch" as Arch
enum "Processor.Type" as Type
Processor --> Arch
Processor --> Type
@enduml
```

## API

`Processor(Arch arch, Type type)` stores the supplied architecture and family. The nested enums define supported values, and predicates on the object query those properties; inspect [Processor.java:L37-L253](../src/main/java/org/apache/commons/lang3/arch/Processor.java#L37-L253) for the exact enumeration and getters.

## Dependencies

`Processor` has no external library imports. The root `ArchUtils` utility is the related lookup entry point for architecture names, while `Processor` itself is the value model.

## Setup

No credentials or files are required. Construct the value directly for known metadata, or use the architecture lookup utility when inspecting the host JVM.

## Examples

Represent a known target explicitly when generating platform metadata. This avoids depending on the machine that happens to run the code.

```java
import org.apache.commons.lang3.arch.Processor;

Processor target = new Processor(
    Processor.Arch.BIT_64, Processor.Type.X86);
boolean wide = target.is64Bit();
System.out.println(wide);
```

# 6. Object Contract Builders

## Overview

The `org.apache.commons.lang3.builder` package helps implement equality, hashing, ordering, string rendering, and difference reporting. `EqualsBuilder`, `HashCodeBuilder`, `CompareToBuilder`, and `ToStringBuilder` let you choose fields explicitly; reflection variants inspect fields when that tradeoff is appropriate. The package states that these classes are not thread-safe in [package-info.java:L18-L38](../src/main/java/org/apache/commons/lang3/builder/package-info.java#L18-L38).

`Builder`, `AbstractSupplier`, and `AbstractReflection` provide shared construction infrastructure. `Diff`, `Diffable`, `DiffBuilder`, `DiffResult`, and `ReflectionDiffBuilder` model differences, while `ToStringStyle`, `StandardToStringStyle`, `RecursiveToStringStyle`, and `MultilineRecursiveToStringStyle` control rendering. `ReflectionToStringBuilder` supplies field-based output.

## Architecture

```plantuml
@startuml
interface "Builder<T>" as Builder
class EqualsBuilder
class DiffBuilder
class DiffResult
Builder <|.. EqualsBuilder
Builder <|.. DiffBuilder
DiffBuilder --> DiffResult : build
@enduml
```

## API

`EqualsBuilder.append(int lhs, int rhs)` returns the builder so comparisons can be chained. `append(Object lhs, Object rhs)` handles object values, and `isEquals()` reads the accumulated result; the append implementations are in [EqualsBuilder.java:L681-L686](../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L681-L686) and [L767-L787](../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L767-L787). `DiffBuilder.append(String fieldName, int lhs, int rhs)` records a named numeric difference and returns the builder in [DiffBuilder.java:L474-L476](../src/main/java/org/apache/commons/lang3/builder/DiffBuilder.java#L474-L476).

## Dependencies

Reflection builders use JDK reflection and Lang utilities. `EqualsBuilder` also uses `Pair` to track relationships during reflection work, as shown by [EqualsBuilder.java:L19-L29](../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L19-L29).

## Setup

Create a builder for each operation rather than sharing it across threads. Reflection access can be restricted by the JVM, so prefer explicit field selection when reflective access is unsuitable.

## Examples

Compare the same logical fields that define the object's contract. This fragment demonstrates the builder operation; a complete `equals` implementation must also handle identity, null, and type checks.

```java
import org.apache.commons.lang3.builder.EqualsBuilder;

int leftId = 7;
int rightId = 7;
boolean same = new EqualsBuilder()
    .append(leftId, rightId)
    .append("name", "name")
    .isEquals();
```

# 7. Comparable Helpers

## Overview

The `org.apache.commons.lang3.compare` package wraps common `Comparable` and `Comparator` operations. `ComparableUtils` builds readable comparison checks, while `ObjectToStringComparator` orders objects through their string forms. See [package-info.java:L18-L23](../src/main/java/org/apache/commons/lang3/compare/package-info.java#L18-L23) and [ComparableUtils.java:L36-L130](../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L36-L130).

## Architecture

```plantuml
@startuml
class ComparableUtils
class ComparableCheckBuilder
ComparableUtils --> ComparableCheckBuilder : is(value)
ComparableCheckBuilder --> Comparable : compareTo
@enduml
```

## API

`ComparableUtils.is(A a)` returns a `ComparableCheckBuilder<A>`. Its `greaterThan(A b)` method returns the comparison result; the implementations are in [ComparableUtils.java:L186-L188](../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L186-L188) and [L97-L99](../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L97-L99).

## Dependencies

The package builds on JDK comparison interfaces. `ComparableUtils` imports Lang `ObjectUtils` and JDK `Predicate`, not a sorting service.

## Setup

No package configuration is required. Supply mutually comparable values and choose a comparator that matches the domain rather than assuming string order is numeric order.

## Examples

Use the fluent check when it makes a business condition easier to read. The example compares integer values without introducing a custom comparator.

```java
import org.apache.commons.lang3.compare.ComparableUtils;

int quantity = 12;
boolean aboveMinimum = ComparableUtils.is(quantity)
    .greaterThan(10);
System.out.println(aboveMinimum);
```

# 8. Concurrent Programming

## Overview

The `org.apache.commons.lang3.concurrent` package extends JDK concurrency with initialization, caching, circuit breakers, futures, thread factories, and timed permits. `ConcurrentInitializer`, `AbstractConcurrentInitializer`, `LazyInitializer`, `AtomicInitializer`, `AtomicSafeInitializer`, and `ConstantInitializer` expose initialization choices, while `BackgroundInitializer`, `CallableBackgroundInitializer`, and `MultiBackgroundInitializer` move work into background execution. The initialization contract is explained in [package-info.java:L18-L70](../src/main/java/org/apache/commons/lang3/concurrent/package-info.java#L18-L70).

`Computable` and `Memoizer` cache computations; `CircuitBreaker`, `AbstractCircuitBreaker`, `EventCountCircuitBreaker`, and `ThresholdCircuitBreaker` model breaker state. `BasicThreadFactory`, `TimedSemaphore`, `ConcurrentUtils`, `FutureTasks`, `AbstractFutureProxy`, and `UncheckedFuture` support execution, while `ConcurrentException`, `ConcurrentRuntimeException`, `CircuitBreakingException`, `UncheckedExecutionException`, and `UncheckedTimeoutException` express failures. Select these primitives independently rather than treating the package as a task scheduler.

## Architecture

```plantuml
@startuml
actor Caller
participant Memoizer
participant "ConcurrentMap<I, Future<O>>" as Cache
participant Computable
Caller -> Memoizer : compute(key)
Memoizer -> Cache : get / putIfAbsent
Memoizer -> Computable : compute on cache miss
Memoizer --> Caller : Future.get result
@enduml
```

## API

`LazyInitializer<T>.get()` returns the initialized object or throws `ConcurrentException` in [LazyInitializer.java:L141-L155](../src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L141-L155). `Memoizer(Computable<I,O> computable)` wraps a computation, and `compute(I arg)` returns its cached or computed value while allowing interruption; see [Memoizer.java:L66-L78](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L66-L78) and [L132-L158](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L132-L158).

## Dependencies

`Memoizer` uses `ConcurrentHashMap`, `Future`, and `FutureTask`, plus Lang exception helpers. Initializer construction also uses failable functional interfaces, so callers can express initialization failures without hiding them in unrelated state.

## Setup

Choose initialization and failure-recalculation semantics before sharing an instance. Handle interruption and checked failures at the caller boundary, and configure any executor through the initializer API rather than assuming a global executor setting.

## Examples

Cache an expensive computation behind the `Computable` contract. The explicit cast chooses the constructor overload, and the surrounding method must handle `InterruptedException` from `compute`.

```java
import org.apache.commons.lang3.concurrent.Computable;
import org.apache.commons.lang3.concurrent.Memoizer;

Memoizer<String, Integer> lengths = new Memoizer<>(
    (Computable<String, Integer>) String::length);
int first = lengths.compute("commons");
int cached = lengths.compute("commons");
```

# 9. Locking Visitors

## Overview

The `org.apache.commons.lang3.concurrent.locks` package provides scoped access to objects protected by locks. `LockingVisitors` contains `LockVisitor` and visitors for read/write, reentrant, and stamped locks, so callers can express work without duplicating lock-release code. See [LockingVisitors.java:L137-L629](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L137-L629).

## Architecture

```plantuml
@startuml
class LockVisitor
class ReadWriteLockVisitor
class ReentrantLockVisitor
class StampedLockVisitor
LockVisitor <|-- ReadWriteLockVisitor
LockVisitor <|-- ReentrantLockVisitor
LockVisitor <|-- StampedLockVisitor
LockVisitor --> FailableConsumer
@enduml
```

## API

`LockVisitor.acceptReadLocked(FailableConsumer<O, ?> consumer)` performs an action under the read lock in [LockingVisitors.java:L302-L304](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L302-L304). Builder types construct visitors with the protected object and lock; inspect [L156-L243](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L156-L243) before selecting a lock variant.

## Dependencies

Visitors use JDK lock types and Lang failable functions. Their imports include `ReadWriteLock`, `ReentrantReadWriteLock`, `ReentrantLock`, and `StampedLock` in [LockingVisitors.java:L19-L31](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L19-L31).

## Setup

Keep access to the protected object within the chosen visitor policy. Read-locked work should not mutate state that requires exclusive access; the visitor cannot enforce the caller's data model.

## Examples

The visitor factory can protect a caller-owned list during updates and reads. Use the write action for mutation and the read action for inspection.

```java
import java.util.ArrayList;
import org.apache.commons.lang3.concurrent.locks.LockingVisitors;

LockingVisitors.ReadWriteLockVisitor<ArrayList<String>> guarded =
    LockingVisitors.reentrantReadWriteLockVisitor(new ArrayList<String>());
guarded.acceptWriteLocked(list -> list.add("ready"));
guarded.acceptReadLocked(list -> System.out.println(list.size()));
```

# 10. Event Dispatch

## Overview

The `org.apache.commons.lang3.event` package supports listener-based event delivery. `EventListenerSupport<L>` manages listeners behind a proxy, while `EventUtils` supplies listener binding helpers. The proxy implementation and listener storage are visible in [EventListenerSupport.java:L20-L38](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L20-L38).

## Architecture

```plantuml
@startuml
actor Publisher
participant EventListenerSupport
participant Proxy
participant Listener
Publisher -> EventListenerSupport : fire()
EventListenerSupport --> Publisher : listener proxy
Publisher -> Proxy : listener method
Proxy -> Listener : invoke method
@enduml
```

## API

`EventListenerSupport(Class<L> listenerInterface)` creates support for a listener interface. `addListener(L listener)` registers a listener, and `fire()` returns the proxy used to invoke listener methods; see [L194-L210](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L194-L210), [L227-L248](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L227-L248), and [L278-L280](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L278-L280).

## Dependencies

The implementation uses JDK reflection proxies and `CopyOnWriteArrayList`. Lang validation, serialization, and exception helpers support the listener infrastructure.

## Setup

Provide an interface type and a suitable class loader when needed. There is no message broker or external event transport to configure; dispatch occurs through Java listener calls.

## Examples

Use a standard listener interface for a small in-process notification. Calling the proxy method notifies the registered listener.

```java
import java.beans.PropertyChangeListener;
import org.apache.commons.lang3.event.EventListenerSupport;

EventListenerSupport<PropertyChangeListener> events =
    new EventListenerSupport<>(PropertyChangeListener.class);
events.addListener(event -> System.out.println(event));
events.fire().propertyChange(null);
```

# 11. Exception Context

## Overview

The `org.apache.commons.lang3.exception` package adds diagnostic context and throwable inspection. `ExceptionContext`, `DefaultExceptionContext`, `ContextedException`, and `ContextedRuntimeException` attach labeled values, while `ExceptionUtils` examines and manipulates throwable chains. The purpose is documented in [package-info.java:L18-L34](../src/main/java/org/apache/commons/lang3/exception/package-info.java#L18-L34).

`CloneFailedException` expresses cloning failure. `UncheckedException`, `UncheckedIllegalAccessException`, `UncheckedInterruptedException`, and `UncheckedReflectiveOperationException` provide unchecked wrappers for corresponding failure paths. Keep the original cause when adapting failures so diagnostic information remains available.

## Architecture

```plantuml
@startuml
interface ExceptionContext
class DefaultExceptionContext
class ContextedException
ExceptionContext <|.. DefaultExceptionContext
ExceptionContext <|.. ContextedException
ContextedException --> ExceptionContext : delegates context
@enduml
```

## API

`ContextedException(String message, Throwable cause)` preserves a cause. `addContextValue(String label, Object value)` returns the exception after adding diagnostic data; see [ContextedException.java:L125-L137](../src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L125-L137) and [L170-L174](../src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L170-L174).

## Dependencies

Context entries use Lang tuples and JDK collection types. These helpers do not require a logging framework or error-tracking server.

## Setup

Choose checked or runtime exceptions according to the caller contract. Attach useful non-secret context rather than credentials or entire request bodies, because formatted exception messages can expose these values.

## Examples

Record an operation identifier when translating a failure at a boundary. The exception retains both the original cause and the added label.

```java
import org.apache.commons.lang3.exception.ContextedException;

IllegalArgumentException cause = new IllegalArgumentException("bad input");
ContextedException failure = new ContextedException("Import failed", cause)
    .addContextValue("record", 42)
    .addContextValue("phase", "parse");
System.out.println(failure.getMessage());
```

# 12. Functional Interfaces

## Overview

The `org.apache.commons.lang3.function` package complements Java functional interfaces, especially where a lambda may throw a checked exception. `FailableFunction`, `FailableConsumer`, `FailableSupplier`, `FailablePredicate`, `FailableRunnable`, and `FailableCallable` express exception types directly; `Failable` adapts them for other APIs. See [package-info.java:L18-L30](../src/main/java/org/apache/commons/lang3/function/package-info.java#L18-L30).

Primitive and two-argument variants cover boolean, byte, short, int, long, float conversion, and double use cases. Additional interfaces include `BooleanConsumer`, `ByteConsumer`, `ByteSupplier`, `IntToCharFunction`, `ToBooleanBiFunction`, `TriConsumer`, and `TriFunction`; helpers include `Consumers`, `Predicates`, `Suppliers`, `MethodInvokers`, and `Functions`. Use the inventory to locate the exact primitive conversion instead of boxing by default.

## Architecture

```plantuml
@startuml
interface FailableFunction
class Failable
interface "java.util.function.Function" as Function
Failable --> FailableFunction : invokes
Failable --> Function : adapts
Failable --> ExceptionUtils : rethrow support
@enduml
```

## API

`FailableFunction<T,R,E>.apply(T input)` returns `R` and may throw `E`. `Failable.apply(FailableFunction<T,R,E> function, T input)` invokes the function through the facade; see [FailableFunction.java:L31-L111](../src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L31-L111) and [Failable.java:L162-L164](../src/main/java/org/apache/commons/lang3/function/Failable.java#L162-L164). Inspect the adapter's failure contract rather than assuming it swallows exceptions.

## Dependencies

The package uses JDK functional and stream APIs plus Lang exception and stream helpers. Failable adapters bridge exception models; they do not provide asynchronous execution.

## Setup

Choose the exception type in the functional interface declaration. Handle checked exceptions when calling the interface directly, or account for the facade's unchecked translation at the integration boundary.

## Examples

Represent a checked I/O operation without hiding its declared failure. The containing method must catch or declare `IOException` when invoking this function.

```java
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import org.apache.commons.lang3.function.FailableFunction;

FailableFunction<Path, byte[], IOException> reader = Files::readAllBytes;
Path source = java.nio.file.Paths.get("input.bin");
byte[] data = reader.apply(source);
```

# 13. Business Mathematics

## Overview

The `org.apache.commons.lang3.math` package provides small business-oriented numeric helpers, not a scientific computing framework. `Fraction` represents rational values, `NumberUtils` parses and compares numbers, and `IEEE754rUtils` supplies floating-point minimum and maximum operations with its specified NaN behavior. See [package-info.java:L18-L43](../src/main/java/org/apache/commons/lang3/math/package-info.java#L18-L43).

## Architecture

```plantuml
@startuml
class Fraction
class NumberUtils
class IEEE754rUtils
Number <|-- Fraction
Comparable <|.. Fraction
@enduml
```

## API

`Fraction.getFraction(int numerator, int denominator)` constructs a fraction and `add(Fraction fraction)` returns a sum. `NumberUtils.toInt(String str, int defaultValue)` returns a parsed integer or the supplied default; see [Fraction.java:L195-L205](../src/main/java/org/apache/commons/lang3/math/Fraction.java#L195-L205), [L534-L536](../src/main/java/org/apache/commons/lang3/math/Fraction.java#L534-L536), and [NumberUtils.java:L1441-L1447](../src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L1441-L1447).

## Dependencies

`Fraction` extends JDK `Number` and uses `BigInteger` internally. Package Javadocs describe its numeric classes as immutable and thread-safe.

## Setup

No numeric engine configuration is required. Respect denominator and overflow restrictions in the fraction methods, and use an explicit fallback only when invalid input should not fail the operation.

## Examples

Keep a rational quantity as a fraction until the caller needs another representation. The sum operation returns a new value rather than changing the operands.

```java
import org.apache.commons.lang3.math.Fraction;
import org.apache.commons.lang3.math.NumberUtils;

Fraction half = Fraction.getFraction(1, 2);
Fraction total = half.add(Fraction.getFraction(1, 4));
int retries = NumberUtils.toInt("invalid", 3);
System.out.println(total + " retries=" + retries);
```

# 14. Mutable Wrappers

## Overview

The `org.apache.commons.lang3.mutable` package provides wrappers whose contents can change without replacing the wrapper. `Mutable` defines the contract, and `MutableBoolean`, `MutableByte`, `MutableShort`, `MutableInt`, `MutableLong`, `MutableFloat`, `MutableDouble`, and `MutableObject` implement typed variants. The package explicitly states that these wrappers are not thread-safe in [package-info.java:L18-L25](../src/main/java/org/apache/commons/lang3/mutable/package-info.java#L18-L25).

## Architecture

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

`MutableInt(int value)` initializes the wrapper. `add(int operand)` and `increment()` mutate the held value without returning a new wrapper; see [MutableInt.java:L57-L59](../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L57-L59), [L88-L90](../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L88-L90), and [L276-L278](../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L276-L278).

## Dependencies

Numeric wrappers build on JDK `Number` and comparison interfaces. They are not replacements for atomic counters in shared concurrent code.

## Setup

Keep the wrapper within a thread-confined or externally synchronized scope. Avoid using a changing value as a map key when its equality or hash code participates in lookup.

## Examples

Use a mutable counter when a callback needs a stable reference to changing state. This example stays on one thread and does not claim atomic updates.

```java
import org.apache.commons.lang3.mutable.MutableInt;

MutableInt count = new MutableInt(0);
java.util.Arrays.asList("a", "b", "c")
    .forEach(value -> count.increment());
int result = count.intValue();
System.out.println(result);
```

# 15. Reflection Utilities

## Overview

The `org.apache.commons.lang3.reflect` package offers higher-level access to Java reflection. `ConstructorUtils`, `FieldUtils`, and `MethodUtils` locate and invoke members, while `InheritanceUtils`, `TypeUtils`, `Typed`, and `TypeLiteral` support hierarchy and generic-type reasoning. See [package-info.java:L18-L27](../src/main/java/org/apache/commons/lang3/reflect/package-info.java#L18-L27).

## Architecture

```plantuml
@startuml
class MethodUtils
class ClassUtils
class TypeUtils
abstract class TypeLiteral
interface Typed
MethodUtils --> ClassUtils
Typed <|.. TypeLiteral
TypeLiteral --> TypeUtils
@enduml
```

## API

`MethodUtils.invokeMethod(Object object, String methodName, Object... args)` returns the invocation result and declares reflection-related checked exceptions. `TypeLiteral<T>` captures generic type metadata through subclassing; see [MethodUtils.java:L931-L935](../src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L931-L935) and [TypeLiteral.java:L77-L124](../src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java#L77-L124).

## Dependencies

`MethodUtils` uses JDK reflection, Lang class and array helpers, and stream utilities. Module access rules still apply; these helpers do not grant permission to arbitrary private members.

## Setup

Prefer accessible public members unless there is a deliberate reason to use forced access. Handle `NoSuchMethodException`, `IllegalAccessException`, and `InvocationTargetException` at the caller boundary.

## Examples

Invoke an accessible method when its name is known only at runtime. A containing method must catch or declare the checked reflection exceptions.

```java
import org.apache.commons.lang3.reflect.MethodUtils;

String source = "commons";
Object result = MethodUtils.invokeMethod(source, "substring", 1);
String suffix = (String) result;
System.out.println(suffix);
```

# 16. Stream Utilities

## Overview

The `org.apache.commons.lang3.stream` package complements JDK streams and integrates failable operations. `Streams` supplies source adapters and a `FailableStream`, `IntStreams` provides primitive helpers, and `LangCollectors` supplies collectors such as object joining. See [package-info.java:L18-L30](../src/main/java/org/apache/commons/lang3/stream/package-info.java#L18-L30).

## Architecture

```plantuml
@startuml
class Streams
class FailableStream
class LangCollectors
interface Stream
Streams --> Stream : of
FailableStream --> Stream : wraps
FailableStream --> Failable
Stream --> LangCollectors : collect
@enduml
```

## API

`Streams.of(Iterable<E> iterable)` returns a JDK `Stream<E>`. `LangCollectors.joining(CharSequence delimiter)` returns a collector that joins object representations; see [Streams.java:L699-L701](../src/main/java/org/apache/commons/lang3/stream/Streams.java#L699-L701) and [LangCollectors.java:L154-L156](../src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L154-L156). The stream-returning APIs follow the underlying stream lifecycle rather than creating reusable collections.

## Dependencies

The implementation uses JDK streams and Lang failable interfaces. Prefer this package to the deprecated root `Streams` facade when choosing current package locations.

## Setup

No stream engine or external scheduler is required. Keep stream ownership clear, especially for closeable upstream resources, and do not reuse a consumed stream.

## Examples

Adapt an `Iterable` and collect its elements into a display string. This works with the broader object-joining collector rather than requiring a stream of strings.

```java
import org.apache.commons.lang3.stream.LangCollectors;
import org.apache.commons.lang3.stream.Streams;

Iterable<Integer> values = java.util.Arrays.asList(1, 2, 3);
String joined = Streams.of(values)
    .collect(LangCollectors.joining(", "));
System.out.println(joined);
```

# 17. Legacy Text Processing

## Overview

The `org.apache.commons.lang3.text` package contains legacy text builders, tokenizers, substitution, and formatting helpers. `StrBuilder`, `StrLookup`, `StrMatcher`, `StrSubstitutor`, and `StrTokenizer` handle mutable text and replacement; `CompositeFormat`, `ExtendedMessageFormat`, `FormatFactory`, `FormattableUtils`, and `WordUtils` support formatting and word operations. Package Javadocs mark this package deprecated and direct users toward Commons Text in [package-info.java:L18-L38](../src/main/java/org/apache/commons/lang3/text/package-info.java#L18-L38).

## Architecture

```plantuml
@startuml
class StrSubstitutor
abstract class StrLookup
abstract class StrMatcher
class StrBuilder
StrSubstitutor --> StrLookup : resolves variables
StrSubstitutor --> StrMatcher : matches delimiters
StrSubstitutor --> StrBuilder : edits text
@enduml
```

## API

`StrSubstitutor.replace(Object source, Map<String,V> valueMap)` resolves map-backed variables and returns text. The static implementation is in [StrSubstitutor.java:L203-L205](../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L203-L205), and instance replacement overloads appear at [L689-L722](../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L689-L722).

## Dependencies

The legacy substitutor uses local lookup, matcher, and builder classes plus root `StringUtils`. The presence of these classes in Lang does not make Commons Text a runtime dependency of these implementations.

## Setup

Use this chapter to maintain existing code, not as a recommendation for new template systems. Configure resolvers and delimiters through the class API, and review migration targets before moving deprecated calls.

## Examples

Resolve a small map-backed template in existing code. The example is deliberately labeled legacy because the package recommends migration.

```java
import java.util.Collections;
import org.apache.commons.lang3.text.StrSubstitutor;

String greeting = StrSubstitutor.replace(
    "Hello ${name}", Collections.singletonMap("name", "Ada"));
System.out.println(greeting);
```

# 18. Legacy Translation Pipeline

## Overview

The `org.apache.commons.lang3.text.translate` package composes character translation rules. `CharSequenceTranslator`, `CodePointTranslator`, and `AggregateTranslator` define translation structure, while `LookupTranslator`, Unicode escapers and unescapers, numeric entity helpers, `OctalUnescaper`, `EntityArrays`, and `UnicodeUnpairedSurrogateRemover` supply concrete rules. The package is deprecated in favor of Commons Text according to [package-info.java:L18-L33](../src/main/java/org/apache/commons/lang3/text/translate/package-info.java#L18-L33).

## Architecture

```plantuml
@startuml
abstract class CharSequenceTranslator
class AggregateTranslator
class LookupTranslator
abstract class CodePointTranslator
CharSequenceTranslator <|-- AggregateTranslator
CharSequenceTranslator <|-- LookupTranslator
CharSequenceTranslator <|-- CodePointTranslator
AggregateTranslator o-- CharSequenceTranslator
@enduml
```

## API

`LookupTranslator(CharSequence[]... lookup)` constructs a replacement table. `translate(CharSequence input, int index, Writer out)` writes a matching replacement and returns the number of consumed input characters; see [LookupTranslator.java:L49-L65](../src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java#L49-L65) and [L74-L94](../src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java#L74-L94).

## Dependencies

The lookup implementation uses JDK writers and hash collections. Translators compose local rules rather than invoking a remote encoding service.

## Setup

Supply explicit lookup pairs or choose a specialized translator. Treat escaping as format-specific, and do not assume one translation rule makes arbitrary HTML, XML, or JavaScript content safe.

## Examples

Translate a fixed marker while maintaining legacy integration code. The inherited whole-sequence method applies the configured rule across the input.

```java
import org.apache.commons.lang3.text.translate.LookupTranslator;

LookupTranslator translator = new LookupTranslator(
    new String[] {"&", "&amp;"});
String escaped = translator.translate("A&B");
System.out.println(escaped);
```

# 19. Dates and Durations

## Overview

The `org.apache.commons.lang3.time` package works with dates, calendars, time zones, and durations. `DateParser`, `DatePrinter`, `FastDateParser`, `FastDatePrinter`, and `FastDateFormat` support formatting and parsing; `DateUtils`, `DateFormatUtils`, `CalendarUtils`, `DurationUtils`, `DurationFormatUtils`, `Instants`, `FastTimeZone`, and `TimeZones` supply related operations. `StopWatch` provides elapsed-time measurement and is the mutability exception called out in [package-info.java:L18-L31](../src/main/java/org/apache/commons/lang3/time/package-info.java#L18-L31).

## Architecture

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

`FastDateFormat.getInstance(String pattern, TimeZone timeZone, Locale locale)` returns a formatter for explicit settings, and `format(Date date)` returns text. `StopWatch.start()`, `stop()`, and `getTime()` control measurement and read elapsed milliseconds; see [FastDateFormat.java:L313-L315](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L313-L315), [L474-L477](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L474-L477), [StopWatch.java:L727-L768](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L727-L768), and [L555-L557](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L555-L557).

## Dependencies

The formatting implementation uses JDK date, calendar, locale, and time-zone types. It does not require a time server or date database connection.

## Setup

Pass a locale and time zone explicitly when output must be stable across hosts. Treat a stopwatch as stateful and follow its start, stop, reset, and split contracts rather than sharing it as an immutable formatter.

## Examples

Format a known instant with an explicit time zone and locale. This avoids machine-default differences in reports and tests.

```java
import java.util.Date;
import java.util.Locale;
import java.util.TimeZone;
import org.apache.commons.lang3.time.FastDateFormat;

FastDateFormat format = FastDateFormat.getInstance(
    "yyyy-MM-dd", TimeZone.getTimeZone("UTC"), Locale.ROOT);
String epochDate = format.format(new Date(0));
```

# 20. Tuple Containers

## Overview

The `org.apache.commons.lang3.tuple` package groups two or three values without requiring a custom data type. `Pair` and `Triple` define the base contracts; `ImmutablePair`, `ImmutableTriple`, `MutablePair`, and `MutableTriple` expose immutable or mutable container choices. See [package-info.java:L18-L23](../src/main/java/org/apache/commons/lang3/tuple/package-info.java#L18-L23).

## Architecture

```plantuml
@startuml
abstract class Pair
class ImmutablePair
class MutablePair
abstract class Triple
class ImmutableTriple
class MutableTriple
Pair <|-- ImmutablePair
Pair <|-- MutablePair
Triple <|-- ImmutableTriple
Triple <|-- MutableTriple
@enduml
```

## API

`Pair.of(L left, R right)` returns a pair and `Triple.of(L left, M middle, R right)` returns a triple. `Pair` also implements `Map.Entry`, comparison, and serialization contracts; see [Pair.java:L46-L85](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L85) and [Triple.java:L83-L85](../src/main/java/org/apache/commons/lang3/tuple/Triple.java#L83-L85).

## Dependencies

Tuples use JDK contracts and Lang comparison or failable helpers. Container immutability does not by itself make the contained objects immutable.

## Setup

Choose mutable containers only when changing the tuple is part of the design. Prefer a named domain type when left, middle, and right would obscure the meaning of long-lived application data.

## Examples

Return two related values from a local computation without building a map. The caller can then read the typed left and right components.

```java
import org.apache.commons.lang3.tuple.Pair;

Pair<String, Integer> entry = Pair.of("success", 3);
String status = entry.getLeft();
int count = entry.getRight();
System.out.println(status + ": " + count);
```

# 21. Java Util Extensions

## Overview

The `org.apache.commons.lang3.util` package complements `java.util`. `FluentBitSet` wraps bit-set operations in a fluent API, and `IterableStringTokenizer` makes token iteration available through the iterable contract. See [package-info.java:L18-L23](../src/main/java/org/apache/commons/lang3/util/package-info.java#L18-L23), [FluentBitSet.java:L38-L70](../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L38-L70), and [IterableStringTokenizer.java:L35-L114](../src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L35-L114).

## Architecture

```plantuml
@startuml
class FluentBitSet
class BitSet
class IterableStringTokenizer
class StringTokenizer
interface Iterable
FluentBitSet --> BitSet : wraps
StringTokenizer <|-- IterableStringTokenizer
Iterable <|.. IterableStringTokenizer
@enduml
```

## API

`FluentBitSet.set(int bitIndex)` mutates the bit set and returns the wrapper, while `cardinality()` returns the number of set bits. `stream()` returns an `IntStream` of set indices; see [FluentBitSet.java:L460-L463](../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L460-L463), [L136-L138](../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L136-L138), and [L553-L555](../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L553-L555).

## Dependencies

The bit-set wrapper uses JDK `BitSet`, serialization, and integer streams. The tokenizer extends the JDK tokenizer rather than implementing a CSV parser.

## Setup

No package-level settings are required. Keep mutation and iteration ownership clear, and choose a format-aware parser when delimiter tokenization is insufficient.

## Examples

Build a compact set of enabled flags and count them. The chained calls mutate one wrapper rather than constructing independent sets.

```java
import org.apache.commons.lang3.util.FluentBitSet;

FluentBitSet flags = new FluentBitSet()
    .set(1)
    .set(3);
int enabled = flags.cardinality();
System.out.println(enabled);
```

# 22. Testing and Troubleshooting

### Verification Workflow

The default Maven goal runs verification plus RAT, Checkstyle, binary compatibility, SpotBugs, PMD, and Javadoc checks. Start with focused tests when changing a utility, then run broader checks before contributing. The goals and configuration paths are declared in [pom.xml:L179-L210](../pom.xml#L179-L210) and [L309-L322](../pom.xml#L309-L322).

```shell
mvn -Dtest=StringUtilsTest test
mvn verify
mvn checkstyle:check
mvn pmd:check
```

### Common Failure Paths

| Symptom | Evidence and next action |
|---|---|
| Parent or plugin resolution fails | The project inherits Commons parent 107; check Maven access to repositories before diagnosing Java code, [pom.xml:L22-L25](../pom.xml#L22-L25) |
| Reflection tests fail on a later JDK | The `java9+` profile adds test JVM `--add-opens` arguments; inspect profile activation and custom `argLine` overrides, [pom.xml:L489-L496](../pom.xml#L489-L496) |
| Javadoc fails under Java 8 | The Java 8 profile removes Javadoc from the default goal because of link-format incompatibilities; explicit Javadoc goals are a separate choice, [pom.xml:L475-L485](../pom.xml#L475-L485) |
| Windows Javadoc behavior differs | This checkout pins Javadoc plugin 3.11.2 with an explanatory comment, [pom.xml:L112-L115](../pom.xml#L112-L115) |
| Deprecation warning appears | Review the relevant source annotation and migration note rather than suppressing all warnings |
| Mutable helper behaves unexpectedly across threads | Check package thread-safety statements; mutable wrappers and object-contract builders are not generally shareable without coordination |

### Performance and Compatibility

Use JMH rather than stopwatch measurements for repeatable microbenchmarks. The POM includes test-scoped JMH dependencies and a `benchmark` profile; inspect its execution arguments before running it in [pom.xml:L91-L102](../pom.xml#L91-L102) and [L555-L601](../pom.xml#L555-L601). The project's JaCoCo thresholds are configured checks, not measured coverage results from this documentation run.

The automatic module name is `org.apache.commons.lang3`, and the JAR plugin writes it into manifest entries. Source encoding is `ISO-8859-1`, while reporting output uses UTF-8, so preserve source encoding when editing Java files. See [pom.xml:L122-L127](../pom.xml#L122-L127), [L139-L141](../pom.xml#L139-L141), and [L291-L296](../pom.xml#L291-L296).

# 23. Public API Reference

### Generated Source Indexes

The [public API inventory](tmp/public_api.json) contains explicit public declarations extracted with Tree-sitter, including signatures and source line ranges. The [package block inventory](tmp/code_blocks.json) groups public top-level classes, interfaces, and enums by package. The former complements this guide; neither should be mistaken for binary compatibility analysis or a complete list of implicit interface methods and inherited members.

Use source Javadocs for null handling, exceptions, overload selection, and version-specific deprecation details. Generate HTML API documentation with the Maven Javadoc goal when you need a browsable member reference. The [documentation structure](tmp/documentation_structure.json) records which source files support each chapter.

### Project Reference Links

The POM identifies the [project website](https://commons.apache.org/proper/commons-lang/) and [issue tracker](https://issues.apache.org/jira/browse/LANG). Its SCM metadata identifies the upstream repository, but this guide's source anchors refer to the local checkout rather than assuming the upstream branch has identical line numbers. The project is distributed under the Apache License, Version 2.0, with local terms in [LICENSE.txt](../LICENSE.txt) and notices in [NOTICE.txt](../NOTICE.txt).
