# Apache Commons Lang Developer Guide

## Table of Contents

- [1. Project Overview](#1-project-overview)
- [2. Getting Started](#2-getting-started)
- [3. Repository Architecture](#3-repository-architecture)
- [4. Core Language Utilities](#4-core-language-utilities)
- [5. Processor Architecture](#5-processor-architecture)
- [6. Object Method Builders](#6-object-method-builders)
- [7. Comparison Helpers](#7-comparison-helpers)
- [8. Concurrent Components](#8-concurrent-components)
- [9. Locking Visitors](#9-locking-visitors)
- [10. Event Dispatch](#10-event-dispatch)
- [11. Exception Context](#11-exception-context)
- [12. Functional Interfaces](#12-functional-interfaces)
- [13. Numeric Utilities](#13-numeric-utilities)
- [14. Mutable Wrappers](#14-mutable-wrappers)
- [15. Reflection Utilities](#15-reflection-utilities)
- [16. Stream Utilities](#16-stream-utilities)
- [17. Legacy Text Components](#17-legacy-text-components)
- [18. Legacy Translation Components](#18-legacy-translation-components)
- [19. Dates and Durations](#19-dates-and-durations)
- [20. Tuple Value Types](#20-tuple-value-types)
- [21. Java Util Extensions](#21-java-util-extensions)
- [22. Build and Maintenance](#22-build-and-maintenance)
- [23. Troubleshooting and Extension](#23-troubleshooting-and-extension)
- [24. API Reference Index](#24-api-reference-index)

## 1. Project Overview

Apache Commons Lang supplies reusable Java utilities that complement the Java language and standard library. Use it to avoid repeating string handling, array operations, object-method construction, reflection, exception inspection, and date formatting code. The local Maven project declares `commons-lang3` version `3.22.0-SNAPSHOT`; its parent is `org.apache.commons:commons-parent:107` ([pom.xml](../pom.xml#L22-L44)).

This is an in-process library, not a server or command-line application. Its entry points are Java classes and interfaces under `org.apache.commons.lang3`, with specialist subpackages for distinct tasks ([package overview](../src/main/java/org/apache/commons/lang3/package-info.java#L18-L39)). There are no application endpoints, database schemas, or deployment services to configure in the inspected project.

### Reading This Guide

Start with installation and the core utilities when adding Lang to an application. Read the relevant package chapter before using stateful helpers, because thread-safety differs by component. This guide describes the supplied source snapshot rather than assuming that its snapshot version is available in a public Maven repository.

The source links are relative to the final document in `.opencode/generated_document.md`. They include source line anchors for traceability; a local Markdown viewer may open the file without honoring the line selection. The repository's own Javadoc remains the detailed contract for individual overloads.

## 2. Getting Started

### Requirements and Installation

Use a Java development kit and Maven to work with this checkout. The POM sets both compiler source and target to `1.8`, and its description identifies Java 8 as the baseline ([compiler settings](../pom.xml#L111-L145)). The current workflow tests several operating systems and JDKs, including an experimental early-access configuration ([CI matrix](../.github/workflows/maven.yml#L27-L59)).

Run these commands from the repository root to inspect the tools and install the local snapshot. The install command runs the lifecycle through installation; it is not evidence that the build has already passed in your environment.

```shell
java -version
mvn -version
mvn clean install
```

Add this dependency to a consumer after installing the local artifact, or replace its version with a published release that your project has selected. The group is inherited from the Apache Commons parent, while the artifact and snapshot version come from the local POM ([coordinates](../pom.xml#L22-L30)).

```xml
<dependency>
  <groupId>org.apache.commons</groupId>
  <artifactId>commons-lang3</artifactId>
  <version>3.22.0-SNAPSHOT</version>
</dependency>
```

### First Usage Example

Use [StringUtils](../src/main/java/org/apache/commons/lang3/StringUtils.java#L142-L9467) when input may be null and the operation needs its documented null-handling policy. The following standalone example supplies a fallback for blank input and joins values without hand-written separator logic. It requires the Lang JAR on the classpath.

```java
import org.apache.commons.lang3.StringUtils;

public class GreetingExample {
    public static void main(String[] args) {
        String name = StringUtils.defaultIfBlank("  ", "reader");
        String message = StringUtils.join(new String[] {"Hello", name}, " ");
        System.out.println(message);
    }
}
```

## 3. Repository Architecture

### Source and Configuration Layout

The Maven project builds one library artifact rather than a collection of deployable services. Production Java sources live in `src/main/java`, tests in `src/test/java`, and site material in `src/site`. Build rules and release resources sit alongside these source trees.

| Path | Responsibility |
|---|---|
| `pom.xml` | Artifact metadata, compiler settings, dependencies, plugins, profiles |
| `src/main/java/org/apache/commons/lang3` | Library API and package-private implementation helpers |
| `src/test/java/org/apache/commons/lang3` | Behavioral tests for the library |
| `src/test/resources` | Test fixtures |
| `src/conf` | Static-analysis and checkstyle configuration |
| `src/assembly` | Distribution assembly descriptors |
| `src/changes` | Change-report inputs |
| `src/site` | Project website sources and resources |
| `.github/workflows` | Automated build and project workflows |

### Dependencies and Execution Flow

All dependencies explicitly declared in the POM have test scope. They include JUnit Jupiter, JUnit Pioneer, EasyMock, Mockito Inline, Commons Text for Javadoc links, and JMH for benchmarks ([dependency declarations](../pom.xml#L60-L103)). Javadoc also has additional dependencies for documentation links; those are not runtime dependencies of consumer applications ([Javadoc configuration](../pom.xml#L213-L251)).

Calls normally flow from consumer code directly into a utility or a configured helper object. Stateful packages expose objects such as initializers, builders, and mutable wrappers instead of relying on a framework container. This diagram summarizes the package roles rather than claiming that every utility depends on every other package.

```plantuml
@startuml
actor "Consumer code" as C
package "org.apache.commons.lang3" {
  component "Core utilities" as Core
  component "builder / compare / tuple" as Values
  component "concurrent / event" as State
  component "function / stream" as Functions
  component "reflect / exception / time" as Support
}
C --> Core
C --> Values
C --> State
C --> Functions
C --> Support
Functions --> Support : exception adaptation
@enduml
```

## 4. Core Language Utilities

## Overview

`org.apache.commons.lang3` contains the broad, directly callable utility API. Choose a class by the data it handles rather than treating Lang as a global service. The [package overview](../src/main/java/org/apache/commons/lang3/package-info.java#L18-L39) distinguishes static utility methods from subpackages that require instantiated or extended objects.

| Area | Public entry points and purpose |
|---|---|
| Text and characters | [StringUtils](../src/main/java/org/apache/commons/lang3/StringUtils.java#L142-L9467), [Strings](../src/main/java/org/apache/commons/lang3/Strings.java#L32-L1478), [RegExUtils](../src/main/java/org/apache/commons/lang3/RegExUtils.java#L29-L791), [AppendableJoiner](../src/main/java/org/apache/commons/lang3/AppendableJoiner.java#L84-L313), CharSequenceUtils, CharUtils, CharSet, CharSetUtils |
| Arrays and values | [ArrayUtils](../src/main/java/org/apache/commons/lang3/ArrayUtils.java#L61-L9848), ArrayFill, ArraySorter, BooleanUtils, ObjectUtils, Conversion, BitField |
| Contracts and metadata | [Validate](../src/main/java/org/apache/commons/lang3/Validate.java#L52-L1346), ClassUtils, ClassLoaderUtils, ClassPathUtils, AnnotationUtils, EnumUtils, LocaleUtils |
| Ranges | [Range](../src/main/java/org/apache/commons/lang3/Range.java#L41-L675), NumberRange, IntegerRange, LongRange, DoubleRange |
| Platform inspection | [SystemProperties](../src/main/java/org/apache/commons/lang3/SystemProperties.java#L35-L4282), SystemUtils, JavaVersion, RuntimeEnvironment, ArchUtils, ThreadUtils, CharEncoding |
| Random generation | [RandomStringUtils](../src/main/java/org/apache/commons/lang3/RandomStringUtils.java#L81-L1080), [RandomUtils](../src/main/java/org/apache/commons/lang3/RandomUtils.java#L71-L477) |
| Resources and serialization | [AutoCloseables](../src/main/java/org/apache/commons/lang3/AutoCloseables.java#L35-L146), SerializationUtils, SerializationException, NotImplementedException |
| Compatibility facades | Functions, Streams, StringEscapeUtils; inspect deprecation markers before choosing them for new code |

## Architecture

The string API offers case-sensitive and case-insensitive strategies through [Strings](../src/main/java/org/apache/commons/lang3/Strings.java#L32-L1478). Random generators expose explicit insecure, secure, and strong-secure factory choices. Keep the random source choice visible at the call site instead of depending on a deprecated static convenience method.

```plantuml
@startuml
class Strings
class "CsStrings (CS instance)" as CS
class "CiStrings (CI instance)" as CI
Strings <|-- CS
Strings <|-- CI
class RandomStringUtils
class RandomUtils
RandomStringUtils --> RandomUtils : random source
@enduml
```

## API

| Public signature | Parameters and result |
|---|---|
| `Strings.contains(CharSequence seq, CharSequence searchSeq)` | Returns whether the sequence contains the search text using the selected strategy |
| `Strings.replace(String text, String searchString, String replacement)` | Returns replaced text using the selected case policy |
| `AppendableJoiner.joinA(A appendable, Iterable<T> elements)` | Writes joined elements into an `Appendable`, returns that appendable, and may throw `IOException` |
| `RandomStringUtils.secure().nextAlphanumeric(int count)` | Returns a generated alphanumeric string of the requested length |
| `RandomUtils.insecure().randomInt(int startInclusive, int endExclusive)` | Returns an integer in the documented half-open range |

These signatures come from [Strings](../src/main/java/org/apache/commons/lang3/Strings.java#L535-L535), [replacement methods](../src/main/java/org/apache/commons/lang3/Strings.java#L1255-L1311), [joining](../src/main/java/org/apache/commons/lang3/AppendableJoiner.java#L272-L313), and the [random APIs](../src/main/java/org/apache/commons/lang3/RandomUtils.java#L404-L419). Null handling is method-specific, so do not assume that every Lang operation accepts null.

## Dependencies

Core utilities use JDK classes and other Lang helpers. The production artifact has no runtime dependency declaration in the local POM. Reflection, serialization, and platform queries still depend on the corresponding JDK facilities and caller-supplied objects.

## Setup

No package-level service configuration is required. System-property accessors read JVM properties, while random factories select the generator behavior. Use `secure()` or `secureStrong()` where the API's security guarantees are needed; `insecure()` explicitly chooses the non-cryptographic option ([factories](../src/main/java/org/apache/commons/lang3/RandomStringUtils.java#L99-L121), [secure factories](../src/main/java/org/apache/commons/lang3/RandomStringUtils.java#L694-L722)).

## Examples

Select the case policy explicitly so a reader can see why two differently cased names match. This example uses [Strings.equals](../src/main/java/org/apache/commons/lang3/Strings.java#L700-L739) and leaves the input unchanged.

```java
import org.apache.commons.lang3.Strings;

public class CaseExample {
    public static void main(String[] args) {
        boolean same = Strings.CI.equals("Lang", "LANG");
        boolean exact = Strings.CS.equals("Lang", "LANG");
        System.out.println(same + ":" + exact);
    }
}
```

## 5. Processor Architecture

## Overview

`org.apache.commons.lang3.arch` models processor architecture information derived from the `os.arch` system property. Its public [Processor](../src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253) type separates architecture width from processor family. This avoids scattering string comparisons across platform-specific application code.

## Architecture

The core [ArchUtils](../src/main/java/org/apache/commons/lang3/ArchUtils.java#L33-L149) helper maps architecture names to processor descriptions. The description exposes `Arch` and `Type` enums, plus convenience predicates for supported families.

```plantuml
@startuml
class ArchUtils
class Processor
enum "Processor.Arch" as Arch
enum "Processor.Type" as Type
ArchUtils --> Processor : lookup
Processor --> Arch
Processor --> Type
@enduml
```

## API

`Processor(Arch arch, Type type)` constructs a description; `getArch()` and `getType()` return its enum values. `is32Bit()`, `is64Bit()`, and family predicates return booleans ([public API](../src/main/java/org/apache/commons/lang3/arch/Processor.java#L154-L243)).

## Dependencies

The package uses the JDK and the core architecture lookup helper. It does not invoke an external hardware detection service.

## Setup

Use the current JVM property or supply an architecture name to the lookup API. Handle an unrecognized lookup result instead of assuming every platform string appears in the mapping ([ArchUtils](../src/main/java/org/apache/commons/lang3/ArchUtils.java#L33-L149)).

## Examples

For a known architecture string, call `ArchUtils.getProcessor("x86_64")` and inspect `is64Bit()`. Treat the result as a platform description, not a benchmark of the host CPU.

## 6. Object Method Builders

## Overview

`org.apache.commons.lang3.builder` helps implement consistent object methods and structured differences. [EqualsBuilder](../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L110-L1172), [HashCodeBuilder](../src/main/java/org/apache/commons/lang3/builder/HashCodeBuilder.java#L110-L1012), [CompareToBuilder](../src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java#L118-L1030), and [ToStringBuilder](../src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java#L110-L1180) accumulate field-level decisions. Use the same identity fields for equality and hashing.

## Architecture

The package includes the [Builder](../src/main/java/org/apache/commons/lang3/builder/Builder.java#L75-L85) interface, abstract reflection and supplier infrastructure, reflection builders, and configurable string styles. [DiffBuilder](../src/main/java/org/apache/commons/lang3/builder/DiffBuilder.java#L75-L630), Diff, Diffable, DiffResult, and ReflectionDiffBuilder represent differences rather than returning only an equality flag. Recursive and multiline styles customize nested object rendering.

```plantuml
@startuml
interface Builder
class EqualsBuilder
class ToStringBuilder
class ToStringStyle
class DiffBuilder
class DiffResult
Builder <|.. EqualsBuilder
Builder <|.. ToStringBuilder
ToStringBuilder --> ToStringStyle
DiffBuilder --> DiffResult : build
@enduml
```

## API

`EqualsBuilder.append(int lhs, int rhs)` returns the builder, and `isEquals()` returns the accumulated result. `reflectionEquals(Object lhs, Object rhs, String... excludeFields)` compares fields through reflection ([append](../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L681-L685), [result](../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L937-L949), [reflection](../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L388-L390)).

## Dependencies

Builders use JDK reflection and Lang value helpers. Reflection-based builders have access restrictions that explicit field appends avoid.

## Setup

Create a fresh builder for each calculation. The [package contract](../src/main/java/org/apache/commons/lang3/builder/package-info.java#L18-L39) says these classes are not thread-safe, so do not share mutable builders between threads.

## Examples

Append only fields that define the comparison to keep the equality rule explicit. This example demonstrates the primitive append chain without reflection or hidden field discovery.

```java
import org.apache.commons.lang3.builder.EqualsBuilder;

public class EqualityExample {
    public static void main(String[] args) {
        boolean equal = new EqualsBuilder()
                .append(7, 7)
                .append(true, true)
                .isEquals();
        System.out.println(equal);
    }
}
```

## 7. Comparison Helpers

## Overview

`org.apache.commons.lang3.compare` complements `Comparable` and `Comparator`. [ComparableUtils](../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L36-L250) offers fluent comparisons and reusable predicates, while [ObjectToStringComparator](../src/main/java/org/apache/commons/lang3/compare/ObjectToStringComparator.java#L30-L79) compares string representations. Choose the latter only when display-text ordering is the intended rule.

## Architecture

The fluent check builder evaluates a supplied comparable value, while static factories return predicates for later use. The comparator is a separate ordering strategy rather than a global replacement for natural ordering.

```plantuml
@startuml
class ComparableUtils
class "ComparableCheckBuilder<A>" as Check
interface "Predicate<A>" as Predicate
ComparableUtils --> Check : is(value)
ComparableUtils --> Predicate : between / ge / lt
@enduml
```

## API

`ComparableUtils.is(A a)` returns a fluent check builder, and `between(A b, A c)` returns a predicate. `min(A comparable1, A comparable2)` and `max(...)` return an input selected by comparison ([methods](../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L140-L247)).

## Dependencies

The package uses JDK comparison and predicate interfaces. It does not need a registered comparator provider.

## Setup

Supply comparable values with the ordering your domain needs. Define null behavior from the selected method's contract rather than assuming all comparator APIs share one policy.

## Examples

Use `ComparableUtils.between(1, 10).test(5)` to express a reusable range condition. Use `ComparableUtils.is(5)` when several checks belong to one value.

## 8. Concurrent Components

## Overview

`org.apache.commons.lang3.concurrent` supplies initialization, caching, background execution, circuit breakers, and rate limiting. [LazyInitializer](../src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L72-L176), AtomicInitializer, and AtomicSafeInitializer offer distinct lazy-initialization implementations. [BackgroundInitializer](../src/main/java/org/apache/commons/lang3/concurrent/BackgroundInitializer.java#L88-L411), CallableBackgroundInitializer, and MultiBackgroundInitializer move initialization work into executors.

## Architecture

ConcurrentInitializer, AbstractConcurrentInitializer, and ConstantInitializer define or implement the initialization contract. [Memoizer](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L170) caches computations through futures, while Computable supplies a checked-interruption-aware callback. CircuitBreaker, AbstractCircuitBreaker, EventCountCircuitBreaker, and ThresholdCircuitBreaker model open/closed protection; TimedSemaphore limits permits over time windows.

BasicThreadFactory configures created threads, and ConcurrentUtils adapts common concurrent tasks. AbstractFutureProxy, UncheckedFuture, FutureTasks, UncheckedExecutionException, and UncheckedTimeoutException provide future-related adapters. ConcurrentException, ConcurrentRuntimeException, and CircuitBreakingException report package-specific failure modes.

```plantuml
@startuml
actor Caller
participant Memoizer
participant "Future cache" as Cache
participant Computable
Caller -> Memoizer : compute(key)
Memoizer -> Cache : find or install future
alt new computation
  Memoizer -> Computable : compute(key)
  Computable --> Memoizer : value
end
Memoizer --> Caller : future result
@enduml
```

## API

`LazyInitializer<T>.get()` returns the initialized value and may throw `ConcurrentException`. `Memoizer<I,O>.compute(I arg)` returns the cached or computed result and may throw `InterruptedException`; its constructors accept either Computable or Function ([initializer](../src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L141-L176), [memoizer](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L66-L170)).

## Dependencies

These components use JDK executors, futures, atomics, and synchronization primitives. A supplied executor remains part of the caller's resource-lifecycle design; inspect the selected initializer's ownership contract before shutting it down.

## Setup

Configure the initializer callback, executor, breaker thresholds, or semaphore period on the object that needs them. There is no shared application configuration file for this package. Choose between lazy initializer variants using the detailed [package discussion](../src/main/java/org/apache/commons/lang3/concurrent/package-info.java#L18-L100), not by assuming their contention behavior is identical.

## Examples

Use a typed function to avoid ambiguity between the memoizer's callback overloads. The same key reuses a cached computation, which is useful when the function is stable for that key.

```java
import java.util.function.Function;
import org.apache.commons.lang3.concurrent.Memoizer;

public class MemoizerExample {
    public static void main(String[] args) throws InterruptedException {
        Function<String, Integer> length = String::length;
        Memoizer<String, Integer> cache = new Memoizer<>(length);
        System.out.println(cache.compute("lang"));
        System.out.println(cache.compute("lang"));
    }
}
```

## 9. Locking Visitors

## Overview

`org.apache.commons.lang3.concurrent.locks` wraps objects with lock-aware visitor operations. Its public [LockingVisitors](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L137-L706) facade creates wrappers for reentrant locks, read/write locks, and stamped locks. Use these wrappers to keep lock acquisition and release next to the protected operation.

## Architecture

Nested visitor types pair a target object with a lock and expose callback-based operations. The wrapper provides the lock boundary, but callers must consistently use the same synchronization discipline for all accesses to the target.

```plantuml
@startuml
class LockingVisitors
class "ReentrantLockVisitor<O>" as R
class "ReadWriteLockVisitor<O>" as RW
class "StampedLockVisitor<O>" as S
LockingVisitors --> R : factory
LockingVisitors --> RW : factory
LockingVisitors --> S : factory
@enduml
```

## API

`reentrantLockVisitor(O object)` creates a reentrant-lock wrapper, `reentrantReadWriteLockVisitor(O object)` creates a read/write wrapper, and `stampedLockVisitor(O object)` creates a stamped-lock wrapper. The two `create` overloads accept an object and an existing compatible lock ([factories](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L641-L695)).

## Dependencies

The implementation uses `java.util.concurrent.locks` and Lang's failable functional callbacks. It does not introduce a distributed locking protocol.

## Setup

Provide the protected object and optionally an existing lock. Do not mix direct unguarded mutation with visitor-based guarded mutation.

## Examples

Construct a wrapper with `LockingVisitors.reentrantLockVisitor(new StringBuilder())` before sharing mutable text. Perform protected work through the wrapper's callback operations rather than publishing the raw builder for concurrent writes.

## 10. Event Dispatch

## Overview

`org.apache.commons.lang3.event` supports listener management and event binding. [EventListenerSupport](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L68-L364) dispatches listener-interface calls, while [EventUtils](../src/main/java/org/apache/commons/lang3/event/EventUtils.java#L35-L149) binds events through reflection. This is a local Java listener mechanism, not a message broker.

## Architecture

Listener support creates a proxy that forwards interface method calls to registered listeners. The caller obtains this proxy through `fire()` instead of iterating the listener collection itself.

```plantuml
@startuml
actor Caller
participant EventListenerSupport as Support
participant "Listener proxy" as Proxy
participant Listener
Caller -> Support : fire()
Support --> Caller : proxy
Caller -> Proxy : listenerMethod(...)
Proxy -> Listener : listenerMethod(...)
@enduml
```

## API

`EventListenerSupport.create(Class<T> listenerInterface)` returns typed support, `addListener(L listener)` registers a listener, and `fire()` returns the dispatch proxy. `removeListener(L listener)` removes a registration ([methods](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L154-L156), [registration and dispatch](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L227-L300), [removal](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L337-L339)).

## Dependencies

Listener support uses JDK proxy and collection facilities. EventUtils uses Lang reflection helpers to find and invoke listener methods.

## Setup

Supply a listener interface and use the class-loader constructor where the default loader is unsuitable. Manage listener removal when the application no longer needs a subscription.

## Examples

For `Runnable`, create support with `EventListenerSupport.create(Runnable.class)`, add a callback, then call `support.fire().run()`. The returned object implements the listener interface; calling `fire()` alone does not invoke an event method.

## 11. Exception Context

## Overview

`org.apache.commons.lang3.exception` enriches failures and inspects throwable chains. [ContextedException](../src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L88-L256) and ContextedRuntimeException attach named values, while ExceptionContext and DefaultExceptionContext define and store that context. Use context to preserve the state needed to diagnose a failure without inventing new exception types for every field.

## Architecture

[ExceptionUtils](../src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java#L45-L1127) supplies throwable inspection and manipulation operations. CloneFailedException and the UncheckedException, UncheckedIllegalAccessException, UncheckedInterruptedException, and UncheckedReflectiveOperationException types cover specific adaptation failures. Context entries use tuple values from the tuple package.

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

`addContextValue(String label, Object value)` appends a value and returns the exception. `setContextValue(...)` replaces values for a label, `getContextEntries()` returns entries, and `getMessage()` includes formatted context ([context API](../src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L170-L256)).

## Dependencies

The package extends JDK exception types and uses Lang tuples for context entries. It has no logging-backend requirement.

## Setup

Choose checked or unchecked exception semantics to match the surrounding API. Attach only values appropriate to include in an exception message, since formatted context can reach logs.

## Examples

Add the failing identifier when constructing an error so the receiving layer can diagnose the cause. This example formats context without requiring a logging framework.

```java
import org.apache.commons.lang3.exception.ContextedException;

public class ExceptionExample {
    public static void main(String[] args) {
        ContextedException failure = new ContextedException("Invalid item");
        failure.addContextValue("itemId", 42);
        System.out.println(failure.getMessage());
    }
}
```

## 12. Functional Interfaces

## Overview

`org.apache.commons.lang3.function` complements `java.util.function`, particularly where lambdas may throw checked exceptions. [FailableFunction](../src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L31-L111), FailableConsumer, FailableSupplier, FailableCallable, FailableRunnable, and their primitive or multi-argument variants carry a throwable type parameter. This makes failure part of the callback contract instead of forcing each lambda to hide checked errors.

## Architecture

[Failable](../src/main/java/org/apache/commons/lang3/function/Failable.java#L73-L692) executes callbacks and adapts them to JDK interfaces. FailableBiFunction, FailableBiConsumer, FailablePredicate, FailableBiPredicate, numeric operators, primitive suppliers, conversion functions, and object/primitive consumers extend the same pattern. BooleanConsumer, ByteConsumer, ByteSupplier, IntToCharFunction, ToBooleanBiFunction, TriConsumer, TriFunction, Consumers, Predicates, Suppliers, Functions, and MethodInvokers fill additional functional-interface and helper roles.

```plantuml
@startuml
interface "FailableFunction<T,R,E>" as FF
class Failable
interface "Function<T,R>" as JF
Failable --> FF : executes
Failable --> JF : asFunction adapter
@enduml
```

## API

`Failable.apply(FailableFunction<T,R,E> function, T input)` returns the callback result through the adapter's failure policy. `asFunction(...)` returns a JDK Function, while `run(FailableRunnable<E> runnable)` runs a callback; `rethrow(Throwable throwable)` implements exception adaptation ([apply](../src/main/java/org/apache/commons/lang3/function/Failable.java#L162-L164), [adapters](../src/main/java/org/apache/commons/lang3/function/Failable.java#L340-L386), [failure handling](../src/main/java/org/apache/commons/lang3/function/Failable.java#L483-L533)).

## Dependencies

The package uses JDK functional interfaces and Lang exception/stream helpers. Adapting to a JDK interface changes how checked exceptions cross the call boundary; it does not make the operation infallible.

## Setup

Select the throwable type when declaring a failable callback. Keep checked propagation with the failable interface when the caller should handle it explicitly, or choose a documented adapter when an ordinary JDK interface is required.

## Examples

Declare the checked error in the callback type so the compiler preserves the contract. This example uses the interface directly and returns the input unchanged.

```java
import java.io.IOException;
import org.apache.commons.lang3.function.FailableFunction;

public class FunctionExample {
    public static void main(String[] args) throws IOException {
        FailableFunction<String, String, IOException> identity = value -> value;
        System.out.println(identity.apply("lang"));
    }
}
```

## 13. Numeric Utilities

## Overview

`org.apache.commons.lang3.math` provides business-oriented numeric helpers, not a scientific computing framework. [Fraction](../src/main/java/org/apache/commons/lang3/math/Fraction.java#L38-L971) models rational values, [NumberUtils](../src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L34-L1700) parses and inspects numbers, and [IEEE754rUtils](../src/main/java/org/apache/commons/lang3/math/IEEE754rUtils.java#L32-L279) provides floating-point min/max rules. The package documentation identifies these classes as immutable ([package contract](../src/main/java/org/apache/commons/lang3/math/package-info.java#L18-L43)).

## Architecture

Fraction is a Number and supports comparison and rational arithmetic. The other classes are static utility collections; they do not share a numeric execution engine.

```plantuml
@startuml
class Number
interface Comparable
class Fraction
Number <|-- Fraction
Comparable <|.. Fraction
@enduml
```

## API

`Fraction.getFraction(int numerator, int denominator)` creates a fraction, and `add(Fraction fraction)` returns a fraction result. `getReducedFraction(...)` explicitly produces a reduced representation, while `getNumerator()` and `getDenominator()` return integer components ([factories](../src/main/java/org/apache/commons/lang3/math/Fraction.java#L195-L205), [reduction factory](../src/main/java/org/apache/commons/lang3/math/Fraction.java#L327-L351), [arithmetic](../src/main/java/org/apache/commons/lang3/math/Fraction.java#L534-L536)).

## Dependencies

The package builds on JDK Number and primitive arithmetic. It does not depend on Commons Math.

## Setup

No configuration is required. Check fraction denominator and overflow contracts before applying arithmetic to untrusted numeric inputs.

## Examples

Use rational addition when a fractional value should not be approximated as floating point. The result is reduced explicitly before display.

```java
import org.apache.commons.lang3.math.Fraction;

public class FractionExample {
    public static void main(String[] args) {
        Fraction half = Fraction.getFraction(1, 2);
        Fraction total = half.add(Fraction.getFraction(1, 4)).reduce();
        System.out.println(total);
    }
}
```

## 14. Mutable Wrappers

## Overview

`org.apache.commons.lang3.mutable` provides mutable holders for primitives and objects. Mutable, MutableBoolean, MutableByte, MutableShort, [MutableInt](../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L34-L373), MutableLong, MutableFloat, MutableDouble, and MutableObject let callers change a wrapped value without replacing the holder. They are not atomic variables or thread-safe counters ([package contract](../src/main/java/org/apache/commons/lang3/mutable/package-info.java#L18-L25)).

## Architecture

The generic Mutable interface defines access and mutation, while numeric wrappers also extend Number. Each instance owns mutable local state rather than coordinating access across threads.

```plantuml
@startuml
interface "Mutable<T>" as Mutable
class Number
class MutableInt
Mutable <|.. MutableInt
Number <|-- MutableInt
@enduml
```

## API

`MutableInt(int value)` sets the initial state, `incrementAndGet()` mutates and returns the new integer, and `getAndIncrement()` returns the old one. `intValue()` reads the numeric state and `setValue(int value)` replaces it ([constructors](../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L49-L80), [mutation methods](../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L231-L300), [setter](../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L318-L320)).

## Dependencies

Wrappers use JDK value types and comparison contracts. They do not acquire locks.

## Setup

Use a separate wrapper for each independently owned value. For cross-thread updates, choose an appropriate JDK atomic type or explicit locking instead.

## Examples

For a single-threaded count, construct `new MutableInt(0)` and call `incrementAndGet()`. Do not infer atomic behavior from the method's similarity to AtomicInteger.

## 15. Reflection Utilities

## Overview

`org.apache.commons.lang3.reflect` offers higher-level reflection operations. [MethodUtils](../src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L70-L1148), ConstructorUtils, and FieldUtils find or access members, while TypeUtils, TypeLiteral, Typed, and InheritanceUtils support generic types and inheritance. Use these helpers where dynamic types are unavoidable, not as a substitute for an available compile-time interface.

## Architecture

Public facades delegate matching and access details to package-private helpers such as MemberUtils and AccessibleObjects. Those implementation classes are not extension APIs.

```plantuml
@startuml
class MethodUtils
class ConstructorUtils
class MemberUtils
class AccessibleObjects
MethodUtils --> MemberUtils
ConstructorUtils --> MemberUtils
MethodUtils --> AccessibleObjects
@enduml
```

## API

`MethodUtils.invokeMethod(Object object, String methodName, Object... args)` returns the invoked method's result and declares NoSuchMethodException, IllegalAccessException, and InvocationTargetException. `invokeExactMethod(...)` avoids the looser matching contract, while `getMatchingAccessibleMethod(...)` returns a Method ([invocation](../src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L931-L933), [exact invocation](../src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L649-L651), [lookup](../src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L374-L410)).

## Dependencies

The package uses JDK reflection and Lang class/type utilities. Runtime access restrictions still apply, including when an overload requests forced access.

## Setup

Supply parameter types explicitly when inference is ambiguous. Prefer accessible public members; forced access is not a portable guarantee that every JDK module will permit the call.

## Examples

Call a known public method to demonstrate the returned Object contract without private access. The caller declares reflective failures because they are part of this API.

```java
import org.apache.commons.lang3.reflect.MethodUtils;

public class ReflectionExample {
    public static void main(String[] args) throws ReflectiveOperationException {
        Object length = MethodUtils.invokeMethod("lang", "length");
        System.out.println(length);
    }
}
```

## 16. Stream Utilities

## Overview

`org.apache.commons.lang3.stream` complements JDK streams with adapters, failable pipelines, integer-stream helpers, and collectors. [Streams](../src/main/java/org/apache/commons/lang3/stream/Streams.java#L77-L854), [IntStreams](../src/main/java/org/apache/commons/lang3/stream/IntStreams.java#L29-L72), and [LangCollectors](../src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L43-L218) are the public entry points. Use this package instead of selecting the older root-package Streams facade by name alone.

## Architecture

Streams adapts collections, iterables, iterators, enumerations, arrays, and JDK streams. Its nested FailableStream accepts callbacks from the function package, and array collectors materialize typed results.

```plantuml
@startuml
class Streams
class "FailableStream<T>" as FS
interface "Stream<T>" as JS
Streams --> JS : of / nonNull
Streams --> FS : failableStream
FS --> JS : underlying pipeline
FS --> Failable : callback adaptation
@enduml
```

## API

`Streams.of(Iterable<E> iterable)` returns a JDK Stream, `nonNull(Collection<E> collection)` filters null elements, and `failableStream(Collection<T> stream)` returns a failable wrapper. `toArray(Class<T> elementType)` returns a collector for typed arrays ([factories](../src/main/java/org/apache/commons/lang3/stream/Streams.java#L521-L735), [collector](../src/main/java/org/apache/commons/lang3/stream/Streams.java#L841-L844)).

## Dependencies

The package uses JDK streams and Lang failable callbacks. Stream wrappers retain stream lifecycle rules and do not create a persistent data store.

## Setup

Choose the overload that matches the source shape. Close a pipeline when its underlying source owns a resource that requires closing.

## Examples

Filter null values before collecting so downstream code receives only actual strings. This example uses a typed array collector instead of an untyped Object array.

```java
import java.util.Arrays;
import org.apache.commons.lang3.stream.Streams;

public class StreamExample {
    public static void main(String[] args) {
        String[] values = Streams.nonNull(Arrays.asList("a", null, "b"))
                .collect(Streams.toArray(String.class));
        System.out.println(Arrays.toString(values));
    }
}
```

## 17. Legacy Text Components

## Overview

`org.apache.commons.lang3.text` contains legacy text manipulation classes. StrBuilder accumulates text, StrSubstitutor replaces variables, StrTokenizer tokenizes input, and StrLookup and StrMatcher support lookup and matching. The [package documentation](../src/main/java/org/apache/commons/lang3/text/package-info.java#L18-L38) marks this area deprecated and directs users to Apache Commons Text.

## Architecture

[ExtendedMessageFormat](../src/main/java/org/apache/commons/lang3/text/ExtendedMessageFormat.java#L85-L533), FormatFactory, CompositeFormat, and FormattableUtils extend formatting workflows. [WordUtils](../src/main/java/org/apache/commons/lang3/text/WordUtils.java#L39-L797) handles word-oriented operations. StrSubstitutor combines lookup and matching policies instead of acting as an application configuration framework.

```plantuml
@startuml
class StrSubstitutor
class StrLookup
class StrMatcher
StrSubstitutor --> StrLookup : resolve variables
StrSubstitutor --> StrMatcher : recognize delimiters
@enduml
```

## API

`StrSubstitutor(Map<String,V> valueMap)` configures map-backed substitution. `replace(String source)` returns substituted text, while `replaceIn(...)` overloads mutate supported buffers ([constructors](../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L307-L363), [string replacement](../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L689-L715), [in-place replacement](../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L771-L821)).

## Dependencies

The implementation uses JDK text facilities and Lang matching and lookup classes. Commons Text is a migration destination, not a runtime dependency that automatically replaces these classes.

## Setup

Existing applications may configure variable maps, delimiters, and escape behavior through constructors and setters. For new work, follow the migration direction in the package Javadoc and review behavior before replacing an existing implementation.

## Examples

For legacy maintenance, create a map containing `name -> Lang` and pass it to `new StrSubstitutor(map)`. Calling `replace("Hello ${name}")` demonstrates map substitution; it does not imply automatic environment or file lookup.

## 18. Legacy Translation Components

## Overview

`org.apache.commons.lang3.text.translate` composes character translation rules. CharSequenceTranslator and CodePointTranslator define traversal contracts, AggregateTranslator combines translators, and LookupTranslator replaces configured sequences. This package is also deprecated in favor of Commons Text ([package contract](../src/main/java/org/apache/commons/lang3/text/translate/package-info.java#L18-L33)).

## Architecture

NumericEntityEscaper, NumericEntityUnescaper, OctalUnescaper, UnicodeEscaper, JavaUnicodeEscaper, UnicodeUnescaper, and UnicodeUnpairedSurrogateRemover handle specific encodings. EntityArrays supplies entity tables. The translation chain writes into a Writer, so its flow is not a parser for arbitrary structured documents.

```plantuml
@startuml
abstract class CharSequenceTranslator
abstract class CodePointTranslator
class LookupTranslator
class AggregateTranslator
CharSequenceTranslator <|-- CodePointTranslator
CharSequenceTranslator <|-- LookupTranslator
CharSequenceTranslator <|-- AggregateTranslator
AggregateTranslator o-- CharSequenceTranslator
@enduml
```

## API

`LookupTranslator(CharSequence[]... lookup)` accepts replacement pairs. `translate(CharSequence input, int index, Writer out)` returns the count consumed at the index and may throw IOException ([implementation](../src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java#L49-L95)). The parent translator coordinates traversal and offers whole-input translation methods ([base API](../src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L38-L149)).

## Dependencies

Translators use JDK character, code-point, and Writer APIs. Aggregate composition reuses the translator abstraction.

## Setup

Choose translation rules and ordering explicitly. Prefer the maintained Commons Text equivalents for new code rather than extending this deprecated hierarchy.

## Examples

For a legacy lookup rule, instantiate `new LookupTranslator(new String[] {"&", "&amp;"})` and invoke its whole-input `translate` method. This single rule only escapes ampersands; it is not a complete HTML sanitization policy.

## 19. Dates and Durations

## Overview

`org.apache.commons.lang3.time` handles dates, formatting, durations, and elapsed-time measurement. DateUtils and CalendarUtils manipulate calendar values; DateFormatUtils, FastDateFormat, FastDateParser, FastDatePrinter, DateParser, and DatePrinter support formatting and parsing. DurationFormatUtils, DurationUtils, Instants, FastTimeZone, and TimeZones cover related duration and zone operations.

## Architecture

[FastDateFormat](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L91-L666) combines parser and printer implementations behind one API. [StopWatch](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L74-L842) is a separate state machine for elapsed time, splits, suspension, and resumption. The [package documentation](../src/main/java/org/apache/commons/lang3/time/package-info.java#L18-L31) explicitly excludes StopWatch from its general thread-safety statement.

```plantuml
@startuml
class FastDateFormat
class FastDateParser
class FastDatePrinter
interface DateParser
interface DatePrinter
DateParser <|.. FastDateFormat
DatePrinter <|.. FastDateFormat
FastDateFormat --> FastDateParser
FastDateFormat --> FastDatePrinter
@enduml
```

## API

`FastDateFormat.getInstance(String pattern, TimeZone timeZone, Locale locale)` returns a configured formatter. `format(Date date)` returns text and `parse(String source)` returns a Date or throws ParseException ([factory](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L313-L315), [formatting](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L474-L476), [parsing](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L622-L624)). `StopWatch.createStarted()` starts a new watch, `stop()` stops it, and `getDuration()` returns a Duration ([watch factories](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L232-L244), [duration](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L370-L372), [stop](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L760-L769)).

## Dependencies

The package uses JDK date, calendar, timezone, and java.time types. It does not provide a remote time service.

## Setup

Supply timezone and locale explicitly when output must be stable across machines. Give each independently timed operation its own stopwatch and follow its valid state transitions.

## Examples

Set UTC and a fixed locale to avoid host-dependent date formatting. This example formats the epoch and does not depend on the machine's current clock.

```java
import java.util.Date;
import java.util.Locale;
import java.util.TimeZone;
import org.apache.commons.lang3.time.FastDateFormat;

public class DateExample {
    public static void main(String[] args) {
        FastDateFormat format = FastDateFormat.getInstance(
                "yyyy-MM-dd", TimeZone.getTimeZone("UTC"), Locale.ROOT);
        System.out.println(format.format(new Date(0)));
    }
}
```

## 20. Tuple Value Types

## Overview

`org.apache.commons.lang3.tuple` provides Pair and Triple abstractions with mutable and immutable implementations. [Pair](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276), ImmutablePair, MutablePair, Triple, ImmutableTriple, and MutableTriple represent small positional groups. Use a named domain class instead when field meaning matters more than a lightweight transport shape.

## Architecture

Pair implements Map.Entry and Comparable, while Triple groups three comparable positions. Immutable containers prevent replacing their stored references, but they do not make referenced mutable objects immutable.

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

`Pair.of(L left, R right)` returns an immutable pair through the Pair abstraction. `ofNonNull(L left, R right)` rejects null members, `getLeft()` and `getRight()` read positions, and `apply(FailableBiFunction<L,R,V,E> function)` invokes a callback ([factories](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L83-L113), [callback](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L144-L146), [accessors](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L194-L231)).

## Dependencies

Tuples use JDK entry and comparison contracts, Lang builders, and failable callbacks. They are ordinary values, not database entities.

## Setup

Choose mutable or immutable containers intentionally. Check contained objects separately before sharing an immutable pair across threads.

## Examples

Group a name and count when both values travel together in a small local result. The accessors preserve their separate generic types.

```java
import org.apache.commons.lang3.tuple.Pair;

public class PairExample {
    public static void main(String[] args) {
        Pair<String, Integer> item = Pair.of("lang", 3);
        System.out.println(item.getLeft() + ":" + item.getRight());
    }
}
```

## 21. Java Util Extensions

## Overview

`org.apache.commons.lang3.util` adds convenience wrappers around JDK utility types. [FluentBitSet](../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L38-L636) supports chained bit operations, and [IterableStringTokenizer](../src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L35-L114) exposes tokenizer results through iteration. These types address specific JDK ergonomics rather than creating a collection framework.

## Architecture

FluentBitSet wraps a BitSet and returns fluent results for mutation. IterableStringTokenizer extends StringTokenizer and supplies iterator behavior.

```plantuml
@startuml
class FluentBitSet
class BitSet
class StringTokenizer
class IterableStringTokenizer
FluentBitSet --> BitSet : wraps
StringTokenizer <|-- IterableStringTokenizer
@enduml
```

## API

`FluentBitSet.set(int bitIndex)` and `clear(int bitIndex)` mutate and return the wrapper. `cardinality()` returns the number of set bits, while `bitSet()` exposes the wrapped BitSet ([read access](../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L127-L138), [clear](../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L171-L175), [set](../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L460-L464)).

## Dependencies

The package uses JDK utility classes and Lang array helpers. It has no external collection dependency.

## Setup

Construct the wrapper with a new bit set, an initial size, or an existing BitSet. Account for shared mutation when you expose or retain the underlying object.

## Examples

Chain bit updates when defining a small flag set so the intended combination stays visible. The count reflects the bits that remain set after mutation.

```java
import org.apache.commons.lang3.util.FluentBitSet;

public class BitSetExample {
    public static void main(String[] args) {
        FluentBitSet flags = new FluentBitSet().set(1).set(3).clear(1);
        System.out.println(flags.cardinality());
    }
}
```

## 22. Build and Maintenance

### Tests and Quality Gates

Use explicit Maven goals when you want a smaller feedback loop. The POM's default goal is broader than a normal test run: it includes verification, license checks, checkstyle, binary compatibility, SpotBugs, PMD, and Javadoc ([default goal](../pom.xml#L179-L180)). Running plain `mvn` therefore requests more work than `mvn test`.

```shell
mvn test
mvn -Dtest=StringUtilsTest test
mvn clean verify
mvn javadoc:javadoc
```

The declared quality configuration includes JaCoCo thresholds and PMD rule files. The compiler uses ISO-8859-1 source encoding and reporting uses UTF-8 ([encodings](../pom.xml#L122-L127), [coverage thresholds](../pom.xml#L165-L177), [PMD configuration](../pom.xml#L183-L193)). Preserve the repository's encoding and style when editing Java sources.

### Build Dependencies and Documentation

The build inherits substantial plugin and version management from the Apache Commons parent. Inspect the effective Maven configuration when a plugin version or inherited behavior is not visible in the local POM. The Javadoc plugin validates links, enables doclint, and generates documentation artifacts during packaging ([plugin configuration](../pom.xml#L213-L251)).

Use the [official project site](https://commons.apache.org/proper/commons-lang/) for published documentation and the [Apache license](https://www.apache.org/licenses/LICENSE-2.0) for licensing terms. Local source and the local POM take precedence when they differ from release documentation. No Maven build or Java example execution is asserted by this guide.

## 23. Troubleshooting and Extension

### Common Integration Problems

| Symptom | Check and response |
|---|---|
| Snapshot cannot be resolved | Install this checkout locally or select a published version rather than assuming the snapshot exists remotely |
| Unexpected null exception | Read the chosen overload's null contract; null tolerance is not uniform across all Lang classes |
| Reflection access fails | Verify the target type, overload, visibility, and JVM access policy; inspect the declared reflective exception |
| Counter loses concurrent updates | Mutable wrappers are not thread-safe; use atomics or a consistent lock boundary |
| Date output differs by host | Pass an explicit timezone and locale to the formatter factory |
| Old text imports trigger deprecation warnings | Follow the text and translate package migration guidance to Commons Text |
| Plain Maven invocation runs many checks | Read the default goal and choose an explicit lifecycle goal for the task |
| Stopwatch rejects an operation | Check its current state before start, stop, suspend, resume, or split operations |

### Extension and Performance Choices

Extend public callback and interface contracts rather than package-private implementation helpers. Examples include ConcurrentInitializer, Computable, failable functional interfaces, event listener interfaces, and formatting factories. These extension points are Java types, not plugins discovered from a service registry.

Keep explicit field builders when the identity rule is stable and reflective discovery adds no value. Use memoization only when retaining keyed results is acceptable, and review the cache lifecycle of [Memoizer](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L170). Use [StopWatch](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L74-L842) for elapsed-time observations without treating one timing result as a rigorous benchmark.

The deprecated translation hierarchy remains extensible for compatibility, but its package documentation recommends migration. Avoid introducing new dependencies on a deprecated extension point when the maintained replacement is the intended destination.

## 24. API Reference Index

### Public Surface and Source Evidence

The companion [API inventory](tmp/api_inventory.json) records tree-sitter-extracted type boundaries and directly declared public method signatures with source ranges. It is an overload lookup aid, not a replacement for Javadoc descriptions, inherited methods, protected extension hooks, or nested-type contracts. The [package/block inventory](tmp/code_blocks.json) records the verifier's more selective package-level architectural view.

Use each package chapter's API table for representative signatures and return behavior, then follow its source links for the exact contract. For generated full Javadoc, run `mvn javadoc:javadoc`; the build's plugin configuration is the authoritative guide to its documentation outputs. Package-private helpers are intentionally implementation details rather than consumer-facing extension contracts.

### Documentation Scope

This guide covers all 18 packages with public types found by the repository analyzer. It distinguishes the current source version, runtime dependencies, test/build dependencies, deprecated compatibility APIs, and per-component concurrency rules. It does not claim that every overload or nested public type has a prose entry here; source Javadoc and the companion inventory provide the next level of reference detail.
