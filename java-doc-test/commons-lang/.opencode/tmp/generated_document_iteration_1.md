# Apache Commons Lang — Developer Guide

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

## 1. Project overview

Apache Commons Lang provides reusable Java utilities that complement the standard language and runtime APIs, including strings, arrays, object contracts, concurrency, reflection, dates and tuples. This checkout declares Maven artifact `org.apache.commons:commons-lang3:3.22.0-SNAPSHOT`, inherits `commons-parent:107`, and targets Java 8 bytecode. These are checkout-specific values, not a claim about the latest published release. Evidence: [pom.xml:L22-L44](../../pom.xml#L22-L44) and [compiler settings:L111-L145](../../pom.xml#L111-L145).

Lang is consumed through Java methods and types rather than an HTTP service or standalone server. The core package primarily exposes static utilities, while subpackages also provide interfaces, extensible classes and stateful objects. The package contract explicitly warns that not every type is universally thread-safe. Evidence: [core package contract:L18-L50](../../src/main/java/org/apache/commons/lang3/package-info.java#L18-L50).

The guide covers every production package and representative public signatures; overload-by-overload implementation details remain in the linked source Javadoc. Start with installation, choose a package chapter, then use the build and troubleshooting chapters when changing the library.

## 2. Getting started

Use a JDK supporting the Java 8 source baseline and a working Maven installation. The local POM does not declare an independent minimum Maven version; build-plugin versions and additional requirements are inherited from its parent. Source compatibility is explicitly set in [pom.xml:L122-L127](../../pom.xml#L122-L127).

To consume this exact checkout version, first install it into your local Maven repository from the project root:

```bash
mvn clean install
```

Then add this dependency to a consuming project's POM:

```xml
<dependency>
  <groupId>org.apache.commons</groupId>
  <artifactId>commons-lang3</artifactId>
  <version>3.22.0-SNAPSHOT</version>
</dependency>
```

The coordinates come from [pom.xml:L22-L30](../../pom.xml#L22-L30); a snapshot is not guaranteed to be downloadable from a release repository. For a published release, select an available release version instead of assuming this development version is published.

Try null-safe text handling with [StringUtils.isBlank:L3607-L3615](../../src/main/java/org/apache/commons/lang3/StringUtils.java#L3607-L3615) and [trimToEmpty:L8991-L8993](../../src/main/java/org/apache/commons/lang3/StringUtils.java#L8991-L8993):

```java
import org.apache.commons.lang3.StringUtils;

class QuickStart {
    public static void main(String[] args) {
        System.out.println(StringUtils.isBlank("  "));  // true
        System.out.println(StringUtils.trimToEmpty(null)); // empty line
    }
}
```

The POM declares all direct dependencies with test scope, so these test libraries are not application runtime dependencies. See [pom.xml:L60-L103](../../pom.xml#L60-L103).

## 3. Repository and architecture

This is one Maven library organized into Java packages, not independently deployed modules. Public types form the supported entry points; package-private helpers and private implementation state stay behind those boundaries. Evidence: [Maven artifact:L22-L30](../../pom.xml#L22-L30) and [package organization:L18-L37](../../src/main/java/org/apache/commons/lang3/package-info.java#L18-L37).

| Repository area | Responsibility |
|---|---|
| `src/main/java/org/apache/commons/lang3` | Production utility types and subpackages |
| `src/test/java` | Tests and JMH benchmark sources |
| `src/test/resources` | Test input and fixtures |
| `src/conf` | PMD rules and analysis exclusions |
| `src/assembly` | Source and binary distribution descriptors |
| `src/site/resources/checkstyle` | Checkstyle configuration |
| `.github/workflows` | CI and security workflows |
| `pom.xml` | Dependencies, plugin configuration, profiles and release metadata |

The build references the analysis and assembly paths in [pom.xml:L179-L207](../../pom.xml#L179-L207), [assembly:L271-L278](../../pom.xml#L271-L278) and [Checkstyle:L309-L314](../../pom.xml#L309-L314).

The diagram summarizes concrete package relationships rather than a service deployment:

```plantuml
@startuml
package "org.apache.commons.lang3" {
  class ArchUtils
  class StringUtils
}
package "org.apache.commons.lang3.arch" {
  class Processor
}
package "org.apache.commons.lang3.function" {
  class Failable
  interface FailableFunction
}
package "org.apache.commons.lang3.stream" {
  class Streams
}
package "org.apache.commons.lang3.concurrent.locks" {
  class LockingVisitors
}
ArchUtils --> Processor : lookup
Failable --> FailableFunction : invoke/adapt
Streams --> FailableFunction : failable operations
LockingVisitors --> Failable : callback invocation
@enduml
```

Most utility calls transform caller-owned values immediately; concurrency helpers, builders, mutable wrappers and stopwatches carry state. No framework bootstrap or central configuration is needed for the examples below. Specific runtime settings, locks, executors, locales and time zones are passed or read by the APIs that use them, rather than supplied through a global Lang configuration file.

## 4. Core utilities

## Overview

`org.apache.commons.lang3` contains the general-purpose utility surface. [StringUtils:L142-L9467](../../src/main/java/org/apache/commons/lang3/StringUtils.java#L142-L9467) handles text, while [Strings:L32-L1478](../../src/main/java/org/apache/commons/lang3/Strings.java#L32-L1478) separates case-sensitive and case-insensitive string strategies. [ArrayUtils:L61-L9848](../../src/main/java/org/apache/commons/lang3/ArrayUtils.java#L61-L9848) supplies primitive/object array operations.

Other entry points include object defaults and comparison in [ObjectUtils:L62-L1348](../../src/main/java/org/apache/commons/lang3/ObjectUtils.java#L62-L1348), argument checks in [Validate:L52-L1346](../../src/main/java/org/apache/commons/lang3/Validate.java#L52-L1346), ranges in [Range:L41-L675](../../src/main/java/org/apache/commons/lang3/Range.java#L41-L675), and serialization in [SerializationUtils:L56-L301](../../src/main/java/org/apache/commons/lang3/SerializationUtils.java#L56-L301).

Character, boolean and enum helpers complement these APIs; bit operations and conversions are provided by [BitField:L73-L455](../../src/main/java/org/apache/commons/lang3/BitField.java#L73-L455) and [Conversion:L62-L1412](../../src/main/java/org/apache/commons/lang3/Conversion.java#L62-L1412). JVM, system-property, locale, classpath and thread utilities sit alongside the value-oriented helpers. Randomness has explicit secure and insecure entry points in [RandomStringUtils:L81-L120](../../src/main/java/org/apache/commons/lang3/RandomStringUtils.java#L81-L120).

## Architecture

```plantuml
@startuml
class StringUtils
class Strings
class ArrayUtils
class ObjectUtils
class Validate
note bottom : Caller invokes utility APIs directly; no container.
@enduml
```

## API

| Signature | Parameters and result |
|---|---|
| `boolean StringUtils.isBlank(CharSequence cs)` | Null, empty or whitespace input returns true; [implementation:L3607-L3615](../../src/main/java/org/apache/commons/lang3/StringUtils.java#L3607-L3615) |
| `String StringUtils.trimToEmpty(String str)` | Null returns an empty string; otherwise returns trimmed text; [implementation:L8991-L8993](../../src/main/java/org/apache/commons/lang3/StringUtils.java#L8991-L8993) |
| `int[] ArrayUtils.add(int[] array, int element)` | Returns a new array with the appended element; [implementation:L561-L565](../../src/main/java/org/apache/commons/lang3/ArrayUtils.java#L561-L565) |
| `boolean Strings.equals(CharSequence cs1, CharSequence cs2)` | Abstract equality contract implemented by case strategies; [declaration:L700-L700](../../src/main/java/org/apache/commons/lang3/Strings.java#L700-L700) |

## Dependencies

The package builds on JDK APIs and other Lang helpers; it is not an external service layer. Specialized relationships include architecture lookup into the `arch` package and legacy escaping into text translators; see [ArchUtils:L33-L149](../../src/main/java/org/apache/commons/lang3/ArchUtils.java#L33-L149) and [StringEscapeUtils:L46-L877](../../src/main/java/org/apache/commons/lang3/StringEscapeUtils.java#L46-L877).

## Setup

Use static methods without utility construction. Runtime inspection uses the JVM's actual properties; random generators distinguish security choices rather than reading a project configuration file. The insecure string generator is explicitly documented as non-cryptographic in [RandomStringUtils:L105-L120](../../src/main/java/org/apache/commons/lang3/RandomStringUtils.java#L105-L120).

## Examples

Append an integer without changing the original array, using the linked array API:

```java
int[] original = {1, 2};
int[] extended = org.apache.commons.lang3.ArrayUtils.add(original, 3);
boolean blank = org.apache.commons.lang3.StringUtils.isBlank(null);
```

## 5. Processor architecture

## Overview

`org.apache.commons.lang3.arch` represents processor architecture information through [Processor:L24-L253](../../src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253), including nested architecture and processor-type enums. The package is about `os.arch` values, not CPU scheduling or instruction execution; see [package contract:L18-L23](../../src/main/java/org/apache/commons/lang3/arch/package-info.java#L18-L23).

## Architecture

```plantuml
@startuml
class ArchUtils
class Processor
ArchUtils --> Processor : architecture mapping
@enduml
```

## API

[ArchUtils.getProcessor():L76-L78](../../src/main/java/org/apache/commons/lang3/ArchUtils.java#L76-L78) looks up the running architecture; its `getProcessor(String value)` overload accepts an explicit architecture name. [Processor.getArch():L166-L168](../../src/main/java/org/apache/commons/lang3/arch/Processor.java#L166-L168) returns the architecture enum, and [is64Bit():L195-L197](../../src/main/java/org/apache/commons/lang3/arch/Processor.java#L195-L197) returns a boolean.

## Dependencies

The root-package lookup utility depends on the processor model and JVM system-property support; [ArchUtils:L18-L149](../../src/main/java/org/apache/commons/lang3/ArchUtils.java#L18-L149) contains the mapping.

## Setup

The no-argument lookup uses `os.arch`; pass a known mapping string for a deterministic explicit lookup. Unknown mappings can return null, so callers must check the result.

## Examples

Inspect an explicitly selected architecture:

```java
org.apache.commons.lang3.arch.Processor p =
    org.apache.commons.lang3.ArchUtils.getProcessor("x86_64");
boolean is64Bit = p != null && p.is64Bit();
```

## 6. Object builders

## Overview

`org.apache.commons.lang3.builder` provides consistent equality, hashing, ordering, string rendering and difference reporting. Main types include [EqualsBuilder:L110-L1172](../../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L110-L1172), [HashCodeBuilder:L110-L1012](../../src/main/java/org/apache/commons/lang3/builder/HashCodeBuilder.java#L110-L1012), [CompareToBuilder:L118-L1030](../../src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java#L118-L1030), [ToStringBuilder:L110-L1180](../../src/main/java/org/apache/commons/lang3/builder/ToStringBuilder.java#L110-L1180) and [DiffBuilder:L75-L630](../../src/main/java/org/apache/commons/lang3/builder/DiffBuilder.java#L75-L630).

Reflection variants inspect fields, and styles customize rendering. Public exclusion annotations allow individual fields to opt out of reflective operations, for example [EqualsExclude:L30-L34](../../src/main/java/org/apache/commons/lang3/builder/EqualsExclude.java#L30-L34). The package explicitly states that its builder classes are not thread-safe in [package-info.java:L18-L31](../../src/main/java/org/apache/commons/lang3/builder/package-info.java#L18-L31).

## Architecture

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

[EqualsBuilder.append(int lhs, int rhs):L681-L686](../../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L681-L686) accumulates equality and returns the builder; [isEquals():L947-L949](../../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L947-L949) returns the boolean result. [CompareToBuilder.append(int,int):L685-L691](../../src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java#L685-L691) accumulates ordering; [toComparison():L1027-L1029](../../src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java#L1027-L1029) returns the comparison integer.

## Dependencies

Builders use JDK reflection and Lang value/array utilities; reflection-specific sharing is visible in [AbstractReflection:L38-L217](../../src/main/java/org/apache/commons/lang3/builder/AbstractReflection.java#L38-L217). Diff results use the tuple abstraction in [Diff:L36-L108](../../src/main/java/org/apache/commons/lang3/builder/Diff.java#L36-L108).

## Setup

Create builders per operation; choose fields explicitly or use the reflection variants with their documented field-selection rules. Rendering behavior is configured through [ToStringStyle:L75-L2614](../../src/main/java/org/apache/commons/lang3/builder/ToStringStyle.java#L75-L2614), not environment variables.

## Examples

Compare two primitive values through a fresh builder:

```java
boolean same = new org.apache.commons.lang3.builder.EqualsBuilder()
    .append(10, 10).isEquals();
int order = new org.apache.commons.lang3.builder.CompareToBuilder()
    .append(10, 20).toComparison();
```

## 7. Comparison

## Overview

`org.apache.commons.lang3.compare` adds fluent checks and reusable predicates around `Comparable`, plus an object-to-string comparator. The principal types are [ComparableUtils:L36-L250](../../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L36-L250) and [ObjectToStringComparator:L30-L79](../../src/main/java/org/apache/commons/lang3/compare/ObjectToStringComparator.java#L30-L79).

## Architecture

```plantuml
@startuml
class ComparableUtils
class ComparableCheckBuilder
ComparableUtils --> ComparableCheckBuilder : is(value)
@enduml
```

## API

`<A extends Comparable<A>> ComparableCheckBuilder<A> is(A a)` wraps a value; [declaration:L186-L188](../../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L186-L188). Predicate factories such as `gt(A b)` return a `Predicate<A>` comparing against the bound; [gt:L175-L177](../../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L175-L177).

## Dependencies

The API builds on JDK comparison and predicate contracts; bounds and null checks are implemented in [ComparableUtils:L18-L250](../../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L18-L250).

## Setup

Supply mutually comparable values; configuration is the bound passed to the predicate or fluent check.

## Examples

Build a greater-than predicate:

```java
boolean aboveLimit = org.apache.commons.lang3.compare.ComparableUtils.gt(10).test(12);
```

## 8. Concurrency

## Overview

`org.apache.commons.lang3.concurrent` extends `java.util.concurrent` with initialization, task, memoization, throttling and circuit-breaker utilities. [ConcurrentInitializer:L43-L45](../../src/main/java/org/apache/commons/lang3/concurrent/ConcurrentInitializer.java#L43-L45) is the common initializer contract; it inherits the failable supplier API. [LazyInitializer:L72-L176](../../src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L72-L176), [AtomicInitializer:L68-L171](../../src/main/java/org/apache/commons/lang3/concurrent/AtomicInitializer.java#L68-L171) and [AtomicSafeInitializer:L59-L173](../../src/main/java/org/apache/commons/lang3/concurrent/AtomicSafeInitializer.java#L59-L173) offer different initialization strategies.

[BackgroundInitializer:L88-L411](../../src/main/java/org/apache/commons/lang3/concurrent/BackgroundInitializer.java#L88-L411), its callable variant and [MultiBackgroundInitializer:L96-L362](../../src/main/java/org/apache/commons/lang3/concurrent/MultiBackgroundInitializer.java#L96-L362) perform work through executors. [Memoizer:L50-L170](../../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L170) caches results of a computation. [BasicThreadFactory:L90-L402](../../src/main/java/org/apache/commons/lang3/concurrent/BasicThreadFactory.java#L90-L402), [TimedSemaphore:L115-L543](../../src/main/java/org/apache/commons/lang3/concurrent/TimedSemaphore.java#L115-L543), [CircuitBreaker:L41-L94](../../src/main/java/org/apache/commons/lang3/concurrent/CircuitBreaker.java#L41-L94) and its threshold/event-count implementations address thread configuration, rate limiting and failure gating. Future proxies, unchecked future wrappers and concurrent exception helpers complete the package.

## Architecture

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

`T LazyInitializer.get() throws ConcurrentException` returns the initialized value; [implementation:L141-L155](../../src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L141-L155). Subclasses implement the initialization hook. Background initializers expose start/get lifecycle operations, and the multi-initializer aggregates named results; see [BackgroundInitializer:L88-L411](../../src/main/java/org/apache/commons/lang3/concurrent/BackgroundInitializer.java#L88-L411) and [MultiBackgroundInitializer:L96-L362](../../src/main/java/org/apache/commons/lang3/concurrent/MultiBackgroundInitializer.java#L96-L362).

## Dependencies

Implementation uses JDK executors, atomics, locks and futures together with Lang failable suppliers and exception support. The package's initializer strategy and lifecycle explanations are in [package-info.java:L18-L310](../../src/main/java/org/apache/commons/lang3/concurrent/package-info.java#L18-L310).

## Setup

Choose an initializer according to its initialization guarantees: the atomic variant may invoke initialization more than once, whereas the safe and lazy variants address single initialization. Configure executors explicitly when the application needs control over threading. A timed semaphore has its own shutdown operation; executor and semaphore ownership must be considered separately. See [concurrency package contract:L18-L310](../../src/main/java/org/apache/commons/lang3/concurrent/package-info.java#L18-L310) and [TimedSemaphore:L115-L543](../../src/main/java/org/apache/commons/lang3/concurrent/TimedSemaphore.java#L115-L543).

## Examples

Defer construction until first use with a lazy initializer:

```java
org.apache.commons.lang3.concurrent.LazyInitializer<String> initializer =
    new org.apache.commons.lang3.concurrent.LazyInitializer<String>() {
        @Override
        protected String initialize() {
            return "ready";
        }
    };
String value = initializer.get(); // enclosing method handles ConcurrentException
```

## 9. Lock visitors

## Overview

`org.apache.commons.lang3.concurrent.locks` wraps an object with lock-controlled callbacks. [LockingVisitors:L137-L706](../../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L137-L706) contains nested visitors for read/write locks, reentrant locks and stamped locks.

## Architecture

The callback executes while the lock is held, and unlocking is guaranteed by `finally`; [implementation:L376-L405](../../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L376-L405).

```plantuml
@startuml
actor Caller
participant LockVisitor
participant Lock
participant Callback
Caller -> LockVisitor : applyReadLocked(function)
LockVisitor -> Lock : lock()
LockVisitor -> Callback : apply(guarded object)
Callback --> LockVisitor : result or exception
LockVisitor -> Lock : unlock() in finally
LockVisitor --> Caller : result or propagated exception
@enduml
```

## API

`<O> ReadWriteLockVisitor<O> reentrantReadWriteLockVisitor(O object)` creates a visitor; [factory:L680-L682](../../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L680-L682). `applyReadLocked(FailableFunction<O,T,?>)` returns the callback result; `acceptWriteLocked(FailableConsumer<O,?>)` performs mutation without a return value; [callbacks:L302-L346](../../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L302-L346).

## Dependencies

This package combines JDK lock APIs with [Failable:L73-L692](../../src/main/java/org/apache/commons/lang3/function/Failable.java#L73-L692). Callback exceptions go through those failable adapters.

## Setup

Pass the protected object and, if needed, a specific lock to a factory or builder. Keep object access inside the visitor callbacks; [getObject:L363-L365](../../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L363-L365) also exposes the raw reference and does not itself impose a lock on later access.

## Examples

Mutate and read a buffer through the same lock visitor:

```java
org.apache.commons.lang3.concurrent.locks.LockingVisitors.ReadWriteLockVisitor<StringBuilder> v =
    org.apache.commons.lang3.concurrent.locks.LockingVisitors
        .reentrantReadWriteLockVisitor(new StringBuilder());
v.acceptWriteLocked(b -> b.append("ready"));
String text = v.applyReadLocked(StringBuilder::toString);
```

## 10. Events

## Overview

`org.apache.commons.lang3.event` provides listener management and reflective event binding through [EventListenerSupport:L68-L364](../../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L68-L364) and [EventUtils:L35-L149](../../src/main/java/org/apache/commons/lang3/event/EventUtils.java#L35-L149). Listener support dispatches through a proxy implementing the listener interface.

## Architecture

```plantuml
@startuml
class EventListenerSupport
interface Listener
EventListenerSupport --> Listener : fire() proxy invokes listeners
@enduml
```

## API

`static <T> EventListenerSupport<T> create(Class<T> listenerInterface)` creates support for an interface; [factory:L154-L156](../../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L154-L156). `void addListener(L listener)` registers a listener, and `L fire()` returns the dispatch proxy; [registration:L227-L248](../../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L227-L248), [fire:L278-L280](../../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L278-L280).

## Dependencies

Listener support uses JDK proxies and listener storage; event binding uses Lang reflective method utilities. See [EventListenerSupport:L18-L80](../../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L18-L80) and [EventUtils:L18-L149](../../src/main/java/org/apache/commons/lang3/event/EventUtils.java#L18-L149).

## Setup

Supply an interface compatible with the proxy contract. Binding target methods and listener registration are explicit API operations, not classpath discovery.

## Examples

Register and dispatch a standard listener:

```java
org.apache.commons.lang3.event.EventListenerSupport<java.beans.PropertyChangeListener> events =
    org.apache.commons.lang3.event.EventListenerSupport.create(java.beans.PropertyChangeListener.class);
events.addListener(e -> System.out.println(e.getPropertyName()));
events.fire().propertyChange(new java.beans.PropertyChangeEvent(events, "state", "old", "new"));
```

## 11. Exceptions

## Overview

`org.apache.commons.lang3.exception` adds throwable inspection, diagnostic context and unchecked wrappers. [ExceptionUtils:L45-L1127](../../src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java#L45-L1127) examines cause chains. [ContextedException:L88-L256](../../src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L88-L256) and its runtime counterpart delegate contextual labels/values through [ExceptionContext:L36-L103](../../src/main/java/org/apache/commons/lang3/exception/ExceptionContext.java#L36-L103) and [DefaultExceptionContext:L42-L150](../../src/main/java/org/apache/commons/lang3/exception/DefaultExceptionContext.java#L42-L150). Clone, reflection, access and interruption failure wrappers cover additional exception categories.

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

`Throwable ExceptionUtils.getRootCause(Throwable throwable)` returns the last cause, or null for null input; [implementation:L326-L329](../../src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java#L326-L329). `ContextedException addContextValue(String label, Object value)` appends diagnostic context and returns the exception; [implementation:L170-L174](../../src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L170-L174).

## Dependencies

These types build on JDK throwables and Lang collection/value helpers. The diagnostic-context contract is documented in [package-info.java:L18-L32](../../src/main/java/org/apache/commons/lang3/exception/package-info.java#L18-L32).

## Setup

Create the appropriate checked or unchecked exception and attach labels at the failure site; no external logging framework is required by this API.

## Examples

Attach a record identifier to a checked failure:

```java
throw new org.apache.commons.lang3.exception.ContextedException("Invalid record")
    .addContextValue("recordId", 42);
```

## 12. Functional interfaces

## Overview

`org.apache.commons.lang3.function` extends Java functional programming with checked-exception-capable interfaces and additional primitive or multi-argument shapes. [FailableFunction:L31-L111](../../src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L31-L111), consumers, predicates, suppliers, callable/runnable interfaces and their primitive specializations declare a throwable type parameter. [Failable:L73-L692](../../src/main/java/org/apache/commons/lang3/function/Failable.java#L73-L692) invokes or adapts them; [TriFunction:L38-L65](../../src/main/java/org/apache/commons/lang3/function/TriFunction.java#L38-L65) and [TriConsumer:L40-L70](../../src/main/java/org/apache/commons/lang3/function/TriConsumer.java#L40-L70) provide three-input contracts. Other helpers include method invokers and reusable consumers, predicates, suppliers and functions.

## Architecture

```plantuml
@startuml
interface FailableFunction
class Failable
interface "java.util.function.Function" as Function
Failable --> FailableFunction : invokes
Failable --> Function : asFunction adapter
@enduml
```

## API

`R FailableFunction<T,R,E>.apply(T input) throws E` computes a value; [declaration:L96-L96](../../src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L96-L96). `static <T,R> Function<T,R> Failable.asFunction(FailableFunction<T,R,?> function)` adapts it to the JDK shape; [adapter:L352-L354](../../src/main/java/org/apache/commons/lang3/function/Failable.java#L352-L354). Direct invocation retains the declared exception, whereas adapter invocation rethrows through Lang's unchecked policy.

## Dependencies

JDK functional interfaces are the adapter targets; streams, lock visitors and initializers consume these interfaces internally. Checked I/O exceptions are wrapped in `UncheckedIOException`, existing runtime exceptions/errors are rethrown, and other checked failures use an unchecked wrapper; [rethrow policy:L491-L520](../../src/main/java/org/apache/commons/lang3/function/Failable.java#L491-L520).

## Setup

Select a throwable type matching the operation; choose direct invocation when the caller should handle that checked type. There is no annotation processor or runtime configuration for these interfaces.

## Examples

Use a directly invoked failable function in an enclosing method declaring `IOException`:

```java
org.apache.commons.lang3.function.FailableFunction<java.nio.file.Path, byte[], java.io.IOException> read =
    java.nio.file.Files::readAllBytes;
byte[] data = read.apply(java.nio.file.Paths.get("pom.xml"));
```

## 13. Mathematics

## Overview

`org.apache.commons.lang3.math` provides basic business-oriented number utilities, not a scientific computation framework. [Fraction:L38-L971](../../src/main/java/org/apache/commons/lang3/math/Fraction.java#L38-L971) represents rational values; [NumberUtils:L34-L1700](../../src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L34-L1700) parses and compares numbers; [IEEE754rUtils:L32-L279](../../src/main/java/org/apache/commons/lang3/math/IEEE754rUtils.java#L32-L279) provides IEEE-oriented extrema helpers. See [package contract:L18-L44](../../src/main/java/org/apache/commons/lang3/math/package-info.java#L18-L44).

## Architecture

```plantuml
@startuml
class Fraction
class NumberUtils
class IEEE754rUtils
Fraction --|> Number
@enduml
```

## API

`Fraction getFraction(int numerator, int denominator)` constructs a rational number, rejecting a zero denominator; [implementation:L195-L205](../../src/main/java/org/apache/commons/lang3/math/Fraction.java#L195-L205). `Fraction add(Fraction fraction)` returns the sum; [implementation:L534-L536](../../src/main/java/org/apache/commons/lang3/math/Fraction.java#L534-L536). `int NumberUtils.toInt(String str, int defaultValue)` returns the fallback for null or unparsable input; [implementation:L1441-L1447](../../src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L1441-L1447).

## Dependencies

The package uses JDK numeric types and Lang helpers; fraction arithmetic and overflow checks live in [Fraction:L38-L971](../../src/main/java/org/apache/commons/lang3/math/Fraction.java#L38-L971).

## Setup

Supply valid denominators and choose fallback parsing deliberately. Numeric conversion rules are per method, not a global locale setting.

## Examples

Add rational values and parse with a fallback:

```java
org.apache.commons.lang3.math.Fraction half =
    org.apache.commons.lang3.math.Fraction.getFraction(1, 2);
org.apache.commons.lang3.math.Fraction one = half.add(half);
int count = org.apache.commons.lang3.math.NumberUtils.toInt("invalid", 10);
```

## 14. Mutable wrappers

## Overview

`org.apache.commons.lang3.mutable` provides mutable wrappers for boolean, byte, short, int, long, float, double and object values. [Mutable:L36-L66](../../src/main/java/org/apache/commons/lang3/mutable/Mutable.java#L36-L66) defines the common value contract; [MutableInt:L34-L373](../../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L34-L373) and [MutableObject:L34-L128](../../src/main/java/org/apache/commons/lang3/mutable/MutableObject.java#L34-L128) illustrate numeric and reference wrappers. These wrappers are explicitly not thread-safe; [package contract:L18-L26](../../src/main/java/org/apache/commons/lang3/mutable/package-info.java#L18-L26).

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

`int MutableInt.incrementAndGet()` increments the wrapped integer and returns the new value; [implementation:L287-L290](../../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L287-L290). The shared get/set contract is in [Mutable:L36-L66](../../src/main/java/org/apache/commons/lang3/mutable/Mutable.java#L36-L66).

## Dependencies

These are JDK-compatible wrapper objects, not atomic primitives or executor components.

## Setup

Construct with an initial value and confine mutation or provide synchronization in the consuming application.

## Examples

Use a mutable counter in a single-threaded operation:

```java
org.apache.commons.lang3.mutable.MutableInt counter =
    new org.apache.commons.lang3.mutable.MutableInt(3);
int next = counter.incrementAndGet(); // 4
```

## 15. Reflection and generic types

## Overview

`org.apache.commons.lang3.reflect` provides higher-level access to constructors, fields, methods, inheritance distances and generic types. Its principal helpers are [ConstructorUtils:L42-L343](../../src/main/java/org/apache/commons/lang3/reflect/ConstructorUtils.java#L42-L343), [FieldUtils:L46-L929](../../src/main/java/org/apache/commons/lang3/reflect/FieldUtils.java#L46-L929), [MethodUtils:L70-L1148](../../src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L70-L1148), [InheritanceUtils:L26-L69](../../src/main/java/org/apache/commons/lang3/reflect/InheritanceUtils.java#L26-L69) and [TypeUtils:L51-L2024](../../src/main/java/org/apache/commons/lang3/reflect/TypeUtils.java#L51-L2024). [TypeLiteral:L77-L124](../../src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java#L77-L124) captures generic type information and implements [Typed:L28-L37](../../src/main/java/org/apache/commons/lang3/reflect/Typed.java#L28-L37).

## Architecture

```plantuml
@startuml
interface Typed
class TypeLiteral
class TypeUtils
Typed <|.. TypeLiteral
TypeLiteral --> TypeUtils : resolve type argument
@enduml
```

## API

`Object MethodUtils.invokeMethod(Object object, String methodName, Object... args)` invokes a matching method and declares reflective checked exceptions; [implementation:L931-L935](../../src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L931-L935). `Type TypeLiteral.getType()` returns the captured generic type; [implementation:L110-L113](../../src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java#L110-L113).

## Dependencies

This package wraps `java.lang.reflect` and uses root-package class and argument helpers. JDK module-access restrictions still apply to reflective operations.

## Setup

Use an anonymous parameterized subclass to capture a generic literal. The project's test JVM receives `--add-opens` options on Java 9+, but these are test-build settings, not an automatic change to consuming JVMs; [pom.xml:L489-L497](../../pom.xml#L489-L497).

## Examples

Capture a parameterized list type and invoke a public method; the enclosing method handles reflection exceptions:

```java
java.lang.reflect.Type type =
    new org.apache.commons.lang3.reflect.TypeLiteral<java.util.List<String>>() {}.getType();
Object upper = org.apache.commons.lang3.reflect.MethodUtils.invokeMethod("hello", "toUpperCase");
```

## 16. Streams

## Overview

`org.apache.commons.lang3.stream` complements JDK streams with null-safe stream sources, failable transformations, primitive range conveniences and collectors. The main types are [Streams:L77-L854](../../src/main/java/org/apache/commons/lang3/stream/Streams.java#L77-L854), [IntStreams:L29-L72](../../src/main/java/org/apache/commons/lang3/stream/IntStreams.java#L29-L72) and [LangCollectors:L43-L218](../../src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L43-L218). The older root-package [Streams:L71-L576](../../src/main/java/org/apache/commons/lang3/Streams.java#L71-L576) is deprecated.

## Architecture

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

`static <E> Stream<E> Streams.of(Collection<E> collection)` returns an empty stream for null; [implementation:L675-L677](../../src/main/java/org/apache/commons/lang3/stream/Streams.java#L675-L677). `failableStream(Collection<T>)` creates the failable wrapper; [factory:L521-L523](../../src/main/java/org/apache/commons/lang3/stream/Streams.java#L521-L523). `IntStreams.range(int endExclusive)` creates a range starting at zero; [implementation:L49-L51](../../src/main/java/org/apache/commons/lang3/stream/IntStreams.java#L49-L51). Collector factories support joining arbitrary objects; [LangCollectors:L132-L218](../../src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L132-L218).

## Dependencies

Failable streams depend on the functional-interface package and JDK stream machinery. The old `stream(...)` factories in this package are deprecated in favor of `failableStream(...)`; [migration declarations:L775-L828](../../src/main/java/org/apache/commons/lang3/stream/Streams.java#L775-L828).

## Setup

Import the `stream` subpackage explicitly to avoid confusing it with the deprecated root type. Pick a source overload explicitly when a null literal would be ambiguous.

## Examples

Convert a nullable collection to a JDK stream:

```java
java.util.List<String> items = null;
long size = org.apache.commons.lang3.stream.Streams.of(items).count(); // 0
int sum = org.apache.commons.lang3.stream.IntStreams.range(4).sum(); // 6
```

## 17. Legacy text

## Overview

`org.apache.commons.lang3.text` contains deprecated text manipulation and formatting APIs. [StrBuilder:L85-L3086](../../src/main/java/org/apache/commons/lang3/text/StrBuilder.java#L85-L3086), [StrSubstitutor:L154-L1295](../../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L154-L1295), [StrTokenizer:L96-L1114](../../src/main/java/org/apache/commons/lang3/text/StrTokenizer.java#L96-L1114), lookup/matcher types and word utilities support legacy callers. Extended/composite formats and format factories extend formatting behavior. The package recommends Apache Commons Text for replacement APIs; [deprecation contract:L18-L39](../../src/main/java/org/apache/commons/lang3/text/package-info.java#L18-L39).

## Architecture

```plantuml
@startuml
class StrSubstitutor
class StrLookup
class StrMatcher
StrSubstitutor --> StrLookup : resolve values
StrSubstitutor --> StrMatcher : delimiters
@enduml
```

## API

`static <V> String StrSubstitutor.replace(Object source, Map<String,V> valueMap)` substitutes values from the map; [implementation:L203-L205](../../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L203-L205). Additional overloads accept explicit prefix/suffix configuration and different source types.

## Dependencies

These legacy classes use JDK text APIs and Lang helpers. Commons Text is the recommended migration target, not a production dependency declared by this project's POM; [pom.xml:L84-L90](../../pom.xml#L84-L90).

## Setup

Keep this package for compatibility work; choose replacement APIs for new integrations. Variable lookup and placeholder delimiters are configured on the substitutor or its overloads.

## Examples

Resolve one legacy placeholder from a fixed map:

```java
String greeting = org.apache.commons.lang3.text.StrSubstitutor.replace(
    "Hello ${name}", java.util.Collections.singletonMap("name", "Ada"));
```

## 18. Legacy translation

## Overview

`org.apache.commons.lang3.text.translate` contains deprecated composable text translators. [CharSequenceTranslator:L38-L149](../../src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L38-L149) is the base abstraction, [AggregateTranslator:L33-L63](../../src/main/java/org/apache/commons/lang3/text/translate/AggregateTranslator.java#L33-L63) combines translators, and [LookupTranslator:L32-L95](../../src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java#L32-L95) performs lookup replacement. Unicode, numeric-entity, octal and code-point implementations cover escaping and unescaping, with entity tables in [EntityArrays:L29-L482](../../src/main/java/org/apache/commons/lang3/text/translate/EntityArrays.java#L29-L482). Migration guidance is in [package-info.java:L18-L33](../../src/main/java/org/apache/commons/lang3/text/translate/package-info.java#L18-L33).

## Architecture

```plantuml
@startuml
abstract class CharSequenceTranslator
class LookupTranslator
class AggregateTranslator
CharSequenceTranslator <|-- LookupTranslator
CharSequenceTranslator <|-- AggregateTranslator
AggregateTranslator o-- CharSequenceTranslator
@enduml
```

## API

`LookupTranslator(CharSequence[]... lookup)` accepts source/replacement pairs; [constructor:L49-L69](../../src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java#L49-L69). `int translate(CharSequence input, int index, Writer out) throws IOException` writes a replacement and returns the number of consumed input code points, or zero for no match; [implementation:L74-L94](../../src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java#L74-L94).

## Dependencies

Translators operate on JDK character sequences and writers and are used by the root escaping utility. There is no external translation service.

## Setup

Supply lookup pairs or compose translators with the base API. Treat the package as a compatibility layer and follow its Commons Text migration recommendation.

## Examples

Replace an ampersand with a fixed escaped form:

```java
org.apache.commons.lang3.text.translate.LookupTranslator translator =
    new org.apache.commons.lang3.text.translate.LookupTranslator(new String[] {"&", "&amp;"});
String escaped = translator.translate("a&b");
```

## 19. Dates and durations

## Overview

`org.apache.commons.lang3.time` works with dates, calendars, time zones, durations and elapsed time. [DateUtils:L65-L2042](../../src/main/java/org/apache/commons/lang3/time/DateUtils.java#L65-L2042) manipulates dates; [DateFormatUtils:L45-L427](../../src/main/java/org/apache/commons/lang3/time/DateFormatUtils.java#L45-L427) formats them. [FastDateFormat:L91-L666](../../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L91-L666) combines parser/printer behavior, while [DateParser:L37-L125](../../src/main/java/org/apache/commons/lang3/time/DateParser.java#L37-L125) and [DatePrinter:L36-L178](../../src/main/java/org/apache/commons/lang3/time/DatePrinter.java#L36-L178) define contracts. Calendar, instant, time-zone and duration helpers complement [StopWatch:L74-L842](../../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L74-L842). The package identifies the stopwatch as the exception to its thread-safety statement; [package-info.java:L18-L30](../../src/main/java/org/apache/commons/lang3/time/package-info.java#L18-L30).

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

`Date DateUtils.addDays(Date date, int amount)` returns an adjusted date; [implementation:L255-L257](../../src/main/java/org/apache/commons/lang3/time/DateUtils.java#L255-L257). `StopWatch createStarted()` creates and starts a stopwatch; [factory:L242-L246](../../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L242-L246). `void stop()` ends timing and `Duration getDuration()` returns elapsed duration; [stop:L760-L768](../../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L760-L768), [duration:L370-L372](../../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L370-L372).

## Dependencies

The package bridges JDK calendar/date and `java.time` types using internal parser/printer, formatting and validation helpers.

## Setup

Provide locale/time-zone arguments when using APIs that offer them and reproducibility requires explicit settings. Respect stopwatch lifecycle transitions; stopping an unstarted or already stopped watch throws an illegal-state exception in the linked implementation.

## Examples

Measure a local operation:

```java
org.apache.commons.lang3.time.StopWatch watch =
    org.apache.commons.lang3.time.StopWatch.createStarted();
String result = org.apache.commons.lang3.StringUtils.trimToEmpty(" value ");
watch.stop();
java.time.Duration elapsed = watch.getDuration();
```

## 20. Tuples

## Overview

`org.apache.commons.lang3.tuple` provides abstract pairs/triples and mutable/immutable implementations. [Pair:L46-L276](../../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276) also implements `Map.Entry`, comparison and serialization; [Triple:L43-L208](../../src/main/java/org/apache/commons/lang3/tuple/Triple.java#L43-L208) represents three values. [ImmutablePair:L39-L203](../../src/main/java/org/apache/commons/lang3/tuple/ImmutablePair.java#L39-L203), [MutablePair:L33-L195](../../src/main/java/org/apache/commons/lang3/tuple/MutablePair.java#L33-L195), [ImmutableTriple:L39-L167](../../src/main/java/org/apache/commons/lang3/tuple/ImmutableTriple.java#L39-L167) and [MutableTriple:L33-L172](../../src/main/java/org/apache/commons/lang3/tuple/MutableTriple.java#L33-L172) select mutability.

## Architecture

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

`static <L,R> Pair<L,R> of(L left, R right)` creates an immutable pair; [factory:L83-L85](../../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L83-L85). `L getLeft()` returns its left value; [contract:L208-L208](../../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L208-L208). The right component is also the map-entry value.

## Dependencies

Tuples implement JDK entry, comparable and serialization contracts and use Lang comparison helpers.

## Setup

Choose a mutable implementation only when component replacement is intended. Immutable tuple fields do not make referenced mutable objects deeply immutable; [ImmutablePair:L18-L39](../../src/main/java/org/apache/commons/lang3/tuple/ImmutablePair.java#L18-L39).

## Examples

Return two associated values:

```java
org.apache.commons.lang3.tuple.Pair<String, Integer> result =
    org.apache.commons.lang3.tuple.Pair.of("count", 3);
String label = result.getLeft();
Integer count = result.getRight();
```

## 21. Java util extensions

## Overview

`org.apache.commons.lang3.util` adds [FluentBitSet:L38-L636](../../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L38-L636), a fluent wrapper around a bit set, and [IterableStringTokenizer:L35-L114](../../src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L35-L114), a tokenizer exposing iteration, array, list and stream conversions.

## Architecture

```plantuml
@startuml
class FluentBitSet
class BitSet
class IterableStringTokenizer
class StringTokenizer
FluentBitSet --> BitSet : delegates
StringTokenizer <|-- IterableStringTokenizer
@enduml
```

## API

`FluentBitSet set(int bitIndex)` sets a bit and returns the wrapper; [implementation:L460-L463](../../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L460-L463). `int cardinality()` counts set bits; [implementation:L136-L138](../../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L136-L138). `IterableStringTokenizer(String str, String delim)` configures tokenization; [constructor:L54-L56](../../src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L54-L56). Its `toList()` consumes tokens into a list; [implementation:L100-L102](../../src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L100-L102).

## Dependencies

These wrappers use JDK `BitSet`, `StringTokenizer`, collection and stream contracts.

## Setup

Configure delimiters at construction; tokenization advances the tokenizer's state. Bit operations mutate the wrapped bits while returning the same fluent object.

## Examples

Set two bits and tokenize a comma-delimited string:

```java
int bits = new org.apache.commons.lang3.util.FluentBitSet().set(1).set(3).cardinality();
java.util.List<String> tokens =
    new org.apache.commons.lang3.util.IterableStringTokenizer("a,b", ",").toList();
```

## 22. Build, tests and quality

Run commands from the repository root; these are instructions, not a record that the commands have passed in this environment. The POM's no-argument default goal includes clean verification plus RAT, Checkstyle, binary compatibility, SpotBugs, PMD and Javadoc; [pom.xml:L179-L180](../../pom.xml#L179-L180).

```bash
# Compile and run unit tests.
mvn test
# Run a focused test class using Surefire.
mvn -Dtest=StringUtilsTest test
# Run Maven verification phases.
mvn clean verify
# Execute the project's full configured default goal list.
mvn
# Generate the public Javadoc reference.
mvn javadoc:javadoc
# Compile and execute benchmarks through the configured JMH profile.
mvn -Pbenchmark test
```

Surefire includes `**/*Test.java`; [pom.xml:L253-L265](../../pom.xml#L253-L265). JUnit Jupiter, JUnit Pioneer, EasyMock, Mockito, Commons Text and JMH are test-scoped dependencies; [dependencies:L60-L103](../../pom.xml#L60-L103). The benchmark profile sets `skipTests=true`, compiles benchmark sources, invokes the JMH main class and writes JSON beneath `target`; [profile:L555-L603](../../pom.xml#L555-L603).

| Configuration | Effect and source |
|---|---|
| `java8` | Uses a Java-8-specific SpotBugs exclusion filter and omits the default Javadoc goal; [L475-L487](../../pom.xml#L475-L487) |
| `java9+` | Supplies test JVM `--add-opens` for reflective tests; [L488-L513](../../pom.xml#L488-L513) |
| `java15` | Excludes a specific parser test on JDK 15; [L514-L533](../../pom.xml#L514-L533) |
| `java-21-up` | Enables dynamic agent loading through the custom test JVM arguments; [L534-L543](../../pom.xml#L534-L543) |
| `java-25-up` | Sets the class coverage ratio property; [L544-L554](../../pom.xml#L544-L554) |
| `largeheap` | Sets heap and `test.large.heap` system property; [L604-L610](../../pom.xml#L604-L610) |
| `setup-checkout` | Runs SVN checkout/update during `pre-site` when `site-content` is absent; [L434-L474](../../pom.xml#L434-L474) |

Source encoding is `ISO-8859-1`; reporting output is UTF-8. Preserve that source encoding when editing files. Coverage thresholds and halt-on-failure settings are declared in [pom.xml:L122-L174](../../pom.xml#L122-L174); they are configuration targets, not measured results for this checkout.

The checked-in CI matrix includes Linux, Windows and macOS, JDK values 8, 11, 17, 21, 25 and 27, plus an experimental 28-ea entry. Its Maven step runs the configured default goals; [.github/workflows/maven.yml:L27-L59](../../.github/workflows/maven.yml#L27-L59). Treat this as workflow configuration, not proof that every matrix entry currently succeeds.

## 23. Extension, troubleshooting and reference

### Extension and data flow

The extension points are Java contracts: implement failable interfaces, subclass an initializer's protected hook, configure a rendering style, supply an event-listener interface or compose a translator. There is no service registration needed for those workflows. Relevant contracts: [FailableFunction:L31-L111](../../src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L31-L111), [LazyInitializer:L72-L176](../../src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L72-L176), [ToStringStyle:L75-L2614](../../src/main/java/org/apache/commons/lang3/builder/ToStringStyle.java#L75-L2614) and [CharSequenceTranslator:L38-L149](../../src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L38-L149).

The functional adapter's failure path is defined by [Failable.rethrow:L491-L520](../../src/main/java/org/apache/commons/lang3/function/Failable.java#L491-L520):

```plantuml
@startuml
start
:Invoke failable callback;
if (Callback throws?) then (yes)
  if (RuntimeException or Error?) then (yes)
    :Rethrow unchanged;
  else (no)
    if (IOException?) then (yes)
      :Throw UncheckedIOException;
    else (no)
      :Throw UncheckedException;
    endif
  endif
else (no)
  :Return callback result;
endif
stop
@enduml
```

Lang's principal data objects are in-memory values rather than persisted entities. For example, a tuple contains component references; immutable and mutable implementations differ in whether those references can be reassigned. See [Pair:L46-L276](../../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276) and [MutablePair:L33-L195](../../src/main/java/org/apache/commons/lang3/tuple/MutablePair.java#L33-L195).

### Migration and compatibility

| Existing API | Guidance supported by source |
|---|---|
| `org.apache.commons.lang3.text` | Deprecated; follow its Commons Text replacement recommendation; [package contract:L18-L39](../../src/main/java/org/apache/commons/lang3/text/package-info.java#L18-L39) |
| `org.apache.commons.lang3.text.translate` | Deprecated; use the corresponding Commons Text translation package; [package contract:L18-L33](../../src/main/java/org/apache/commons/lang3/text/translate/package-info.java#L18-L33) |
| Root-package `Streams` | Deprecated in favor of the stream subpackage; [declaration:L58-L71](../../src/main/java/org/apache/commons/lang3/Streams.java#L58-L71) |
| Subpackage `Streams.stream(...)` | Use `failableStream(...)`; [declarations:L775-L828](../../src/main/java/org/apache/commons/lang3/stream/Streams.java#L775-L828) |
| Static random-string generation | Use explicit `secure()`, `secureStrong()` or `insecure()` instances; [deprecation:L122-L136](../../src/main/java/org/apache/commons/lang3/RandomStringUtils.java#L122-L136) |

### Troubleshooting and optimization

| Symptom or concern | Action and supporting evidence |
|---|---|
| Snapshot dependency cannot be resolved | Install this checkout locally or choose an available published version; the checked-in coordinate is a snapshot, [pom.xml:L22-L30](../../pom.xml#L22-L30) |
| Reflection tests fail under modern JDKs | Check that the Java-9+ profile's test JVM options have not been lost when overriding `argLine`; [pom.xml:L117-L127](../../pom.xml#L117-L127), [L489-L497](../../pom.xml#L489-L497) |
| Java 8 Javadoc link problems | The Java 8 profile documents package-list versus element-list incompatibility and removes Javadoc from its default goals; [pom.xml:L475-L486](../../pom.xml#L475-L486) |
| Site generation invokes SVN | The auto-activated checkout profile invokes `svn` at `pre-site`; use ordinary test/verify goals when only building code; [pom.xml:L434-L474](../../pom.xml#L434-L474) |
| Stopwatch throws on stop | Respect its running/suspended state checks; [StopWatch:L760-L768](../../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L760-L768) |
| A checked callback failure becomes unchecked | Inspect the failable adapter rethrow policy; [Failable:L491-L520](../../src/main/java/org/apache/commons/lang3/function/Failable.java#L491-L520) |
| Shared mutable counters or builders race | These packages explicitly do not promise thread-safety; confine instances or synchronize externally; [mutable contract:L18-L26](../../src/main/java/org/apache/commons/lang3/mutable/package-info.java#L18-L26), [builder contract:L18-L31](../../src/main/java/org/apache/commons/lang3/builder/package-info.java#L18-L31) |
| Choosing an initializer for performance | Compare initialization guarantees before benchmarking; the package cautions that performance depends on platform and concurrency; [concurrency contract:L18-L210](../../src/main/java/org/apache/commons/lang3/concurrent/package-info.java#L18-L210) |

### API reference and evidence

Use the source links in each package chapter for parameter contracts, null behavior, declared exceptions and overloads. Generate Javadoc with the command in Chapter 22 for the full human-oriented public API reference. The accompanying [public API index](public_api.json) records Tree-sitter-extracted top-level public types, explicitly public direct members and source coordinates; it is a navigation aid, not a substitute for inherited or nested API documentation. The [package block inventory](code_blocks.json) records the verifier's deterministic architectural extraction, whose significance filters intentionally omit most ordinary methods.

All source references are relative to this document's `.opencode/tmp` location and include verified source line anchors. The final selected document at `.opencode/generated_document.md` uses adjusted relative paths. The repository's [LICENSE.txt:L1-L20](../../LICENSE.txt#L1-L20) contains the Apache license terms and [NOTICE.txt:L1-L5](../../NOTICE.txt#L1-L5) carries attribution notices.
