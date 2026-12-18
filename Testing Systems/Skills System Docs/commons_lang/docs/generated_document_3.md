# Apache Commons Lang Developer Handbook

## Table of Contents

- [1. Purpose and Architecture](#1-purpose-and-architecture)
- [2. Installation and First Use](#2-installation-and-first-use)
- [3. Core Language Utilities](#3-core-language-utilities)
- [4. Processor Architecture Model](#4-processor-architecture-model)
- [5. Object Contract Builders](#5-object-contract-builders)
- [6. Fluent Comparison Helpers](#6-fluent-comparison-helpers)
- [7. Concurrent Execution Primitives](#7-concurrent-execution-primitives)
- [8. Protected Object Visitors](#8-protected-object-visitors)
- [9. Listener Event Support](#9-listener-event-support)
- [10. Exception Context and Inspection](#10-exception-context-and-inspection)
- [11. Throwable-Aware Functional Interfaces](#11-throwable-aware-functional-interfaces)
- [12. Number and Fraction Operations](#12-number-and-fraction-operations)
- [13. Mutable Value Holders](#13-mutable-value-holders)
- [14. Reflection and Generic Types](#14-reflection-and-generic-types)
- [15. Stream Sources and Reductions](#15-stream-sources-and-reductions)
- [16. Legacy Text Processing](#16-legacy-text-processing)
- [17. Legacy Translation Framework](#17-legacy-translation-framework)
- [18. Dates, Durations and Timing](#18-dates-durations-and-timing)
- [19. Pair and Triple Values](#19-pair-and-triple-values)
- [20. Bit Sets and Tokenizers](#20-bit-sets-and-tokenizers)
- [21. Development and Troubleshooting](#21-development-and-troubleshooting)

## 1. Purpose and Architecture

Apache Commons Lang fills gaps in Java's language utilities with reusable types and helper methods. This source tree builds `org.apache.commons:commons-lang3:3.22.0-SNAPSHOT`, not a web service or an executable application ([pom.xml:L22-L44](../pom.xml#L22-L44)).

Start with the [official project website](https://commons.apache.org/proper/commons-lang/) for published project information. The URL comes from the local [POM:L45-L45](../pom.xml#L45-L45); use this handbook's source links for behavior specific to the checkout rather than assuming the website matches the snapshot.

### Repository Layout and Boundaries

The repository separates main Java code, tests and fixtures, assembly descriptors, analysis rules, site material and change history. [pom.xml:L179-L324](../pom.xml#L179-L324) connects those concerns through the Maven build, while the library API is organized into language-focused packages.

The root package offers common utility entry points; specialized packages own builders, concurrency, functional interfaces, numeric values, reflection, streams, text, time and tuples. Public classes are the consumer boundary, whereas package-private member-access helpers and formatter caches support implementation rather than independent public modules.

```plantuml
@startuml
component "Application code" as App
package "commons-lang3 library" {
  component "Core language helpers" as Core
  component "Object and type helpers" as Types
  component "Execution and callbacks" as Exec
  component "Value and time helpers" as Values
  component "Legacy text compatibility" as Text
}
component "Java standard library" as JDK
App --> Core
App --> Types
App --> Exec
App --> Values
App --> Text
Core --> JDK
Types --> JDK
Exec --> JDK
Values --> JDK
Text --> JDK
@enduml
```

### Dependencies and Data Ownership

The declared dependency block is test-scoped, including JUnit Jupiter, JUnit Pioneer, EasyMock, Mockito, Commons Text and JMH components ([pom.xml:L60-L103](../pom.xml#L60-L103)). There is no declared production dependency in that block, so using an optional replacement from another Commons library is a separate dependency decision.

Static helpers transform arguments and return results without a global application container. Stateful types instead retain local state: memoizers retain futures, mutable holders retain values, visitor objects retain locks, and stopwatches retain timing state ([Memoizer:L50-L80](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L80), [StopWatch:L74-L246](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L74-L246)).

## 2. Installation and First Use

### Build the Local Snapshot

Use Maven with a JDK; this POM compiles with Java 8 source and target settings. Its description lists LTS test releases 8, 11, 17, 21 and 25, which describes project intent rather than a claim about a successful build on this machine ([pom.xml:L32-L41](../pom.xml#L32-L41), [pom.xml:L126-L127](../pom.xml#L126-L127)).

Run the commands below from the project root to execute tests, install the snapshot locally and generate Javadoc. Install first when a separate local project needs to resolve the exact snapshot version ([pom.xml:L28-L29](../pom.xml#L28-L29), [pom.xml:L213-L250](../pom.xml#L213-L250)).

```shell
mvn test
mvn install
mvn javadoc:javadoc
```

Add this dependency to a consuming Maven project after installing the checkout. The declaration matches the local artifact; it does not require an assumption that a public repository publishes this snapshot ([pom.xml:L22-L29](../pom.xml#L22-L29)).

```xml
<dependency>
  <groupId>org.apache.commons</groupId>
  <artifactId>commons-lang3</artifactId>
  <version>3.22.0-SNAPSHOT</version>
</dependency>
```

### Make the First Call

Use [StringUtils.isBlank(CharSequence):L3607-L3615](../src/main/java/org/apache/commons/lang3/StringUtils.java#L3607-L3615) when null, empty and whitespace-only values should all count as blank. The public static entry point works directly from Java application code without service startup.

```java
import org.apache.commons.lang3.StringUtils;

public class FirstCall {
    public static void main(String[] args) {
        String input = "   ";
        System.out.println(StringUtils.isBlank(input));
    }
}
```

## 3. Core Language Utilities

## Overview

`org.apache.commons.lang3` covers strings, arrays, character sets, booleans, ranges, validation and runtime inspection. Use [StringUtils:L142-L9467](../src/main/java/org/apache/commons/lang3/StringUtils.java#L142-L9467) for its supported static operations and [Strings:L32-L40](../src/main/java/org/apache/commons/lang3/Strings.java#L32-L40) when a case-sensitive or case-insensitive strategy should be explicit.

## Architecture

Utility families are separate entry points rather than stages in a mandatory pipeline. Numeric range types refine the generic inclusive range model, so callers can choose a typed bound without changing its basic containment semantics ([Range:L29-L41](../src/main/java/org/apache/commons/lang3/Range.java#L29-L41), [NumberRange:L29-L49](../src/main/java/org/apache/commons/lang3/NumberRange.java#L29-L49)).

```plantuml
@startuml
class "Range<T>" as R
class "NumberRange<N>" as N
class IntegerRange
class LongRange
class DoubleRange
R <|-- N
N <|-- IntegerRange
N <|-- LongRange
N <|-- DoubleRange
class Strings
class StringUtils
class Validate
@enduml
```

## API

| Public signature | Inputs, return and failure contract |
|---|---|
| [boolean isBlank(CharSequence cs):L3607-L3615](../src/main/java/org/apache/commons/lang3/StringUtils.java#L3607-L3615) | Accept null; return true for blank input |
| [String normalizeSpace(String str):L5523-L5552](../src/main/java/org/apache/commons/lang3/StringUtils.java#L5523-L5552) | Return normalized text, or null for null input |
| [T notBlank(T chars, String message, Object... values):L837-L843](../src/main/java/org/apache/commons/lang3/Validate.java#L837-L843) | Return the validated CharSequence; throw for invalid input |
| [int[] add(int[] array, int element):L561-L565](../src/main/java/org/apache/commons/lang3/ArrayUtils.java#L561-L565) | Return a new array with the appended element |
| [Range<T> of(T fromInclusive, T toInclusive):L204-L206](../src/main/java/org/apache/commons/lang3/Range.java#L204-L206) | Build a range for Comparable values |
| [boolean contains(T element):L312-L317](../src/main/java/org/apache/commons/lang3/Range.java#L312-L317) | Test inclusive membership |

Other public families supply array filling/sorting, character and sequence operations, bit fields, enum operations, class/class-loader/path helpers, locale utilities, object defaults and conversions. The package also includes annotation comparison, close helpers, regex replacement, random values, runtime/system-property queries, thread helpers and serialization.

## Dependencies

These APIs use JDK values plus shared internal utilities. Serialization wraps Java object streams, with [SerializationException:L32-L81](../src/main/java/org/apache/commons/lang3/SerializationException.java#L32-L81) reporting failures rather than introducing a new wire protocol.

## Setup

Set behavior at the call site rather than through a library configuration file. [Validate:L29-L52](../src/main/java/org/apache/commons/lang3/Validate.java#L29-L52) distinguishes null, invalid values and bad indexes with different exception categories; do not assume every utility shares the same null policy.

Select secure or insecure random generation deliberately using [RandomStringUtils:L29-L81](../src/main/java/org/apache/commons/lang3/RandomStringUtils.java#L29-L81). Its secure/default, secure-strong and insecure factories use different JDK random sources, so the insecure choice must not become an accidental security decision.

## Examples

Normalize a label with [normalizeSpace:L5523-L5552](../src/main/java/org/apache/commons/lang3/StringUtils.java#L5523-L5552) before validating it through [notBlank:L837-L843](../src/main/java/org/apache/commons/lang3/Validate.java#L837-L843). This sequence makes data cleanup and rejection separate decisions.

```java
import org.apache.commons.lang3.StringUtils;
import org.apache.commons.lang3.Validate;

class LabelExample {
    String label(String raw) {
        String normalized = StringUtils.normalizeSpace(raw);
        return Validate.notBlank(normalized, "A label is required");
    }
}
```

## 4. Processor Architecture Model

## Overview

`org.apache.commons.lang3.arch` represents processor architecture and type through [Processor:L24-L253](../src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253). Use the model to describe the architecture reported by the JVM, not to infer the operating system's architecture ([ArchUtils:L26-L33](../src/main/java/org/apache/commons/lang3/ArchUtils.java#L26-L33)).

## Architecture

```plantuml
@startuml
class ArchUtils
class Processor
ArchUtils --> Processor : architecture-name mapping
@enduml
```

## API

[Processor getProcessor():L76-L78](../src/main/java/org/apache/commons/lang3/ArchUtils.java#L76-L78) resolves the current architecture. [Processor getProcessor(String value):L87-L89](../src/main/java/org/apache/commons/lang3/ArchUtils.java#L87-L89) resolves a supplied name and returns null when it has no mapping.

## Dependencies

The root-package resolver produces an arch-package value. The [processor model:L24-L253](../src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253) exposes architecture/type information without a platform-specific native dependency.

## Setup

The no-argument lookup reads `os.arch`. Supply the string explicitly for deterministic mapping tests rather than binding a test to the current machine.

## Examples

Resolve a known name with [getProcessor(String):L87-L89](../src/main/java/org/apache/commons/lang3/ArchUtils.java#L87-L89). Keep the null check when processing a name from an external environment.

```java
import org.apache.commons.lang3.ArchUtils;
import org.apache.commons.lang3.arch.Processor;

class ProcessorExample {
    boolean recognized(String architecture) {
        Processor result = ArchUtils.getProcessor(architecture);
        return result != null;
    }
}
```

## 5. Object Contract Builders

## Overview

`org.apache.commons.lang3.builder` assists equality, hashing, ordering, diagnostic string output and object differences. [EqualsBuilder:L110-L143](../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L110-L143) accumulates comparisons, while [DiffBuilder:L75-L211](../src/main/java/org/apache/commons/lang3/builder/DiffBuilder.java#L75-L211) collects differences under field names.

## Architecture

```plantuml
@startuml
interface Builder
class EqualsBuilder
class DiffBuilder
class DiffResult
class ToStringBuilder
class ToStringStyle
Builder <|.. EqualsBuilder
Builder <|.. DiffBuilder
DiffBuilder --> DiffResult
ToStringBuilder --> ToStringStyle
@enduml
```

## API

[EqualsBuilder append(int lhs,int rhs):L681-L686](../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L681-L686) contributes an integer comparison and returns the builder. [Boolean build():L937-L940](../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L937-L940) returns the accumulated result; [DiffResult<T> build():L607-L610](../src/main/java/org/apache/commons/lang3/builder/DiffBuilder.java#L607-L610) finishes a difference collection.

The package includes hash-code/compare-to builders, reflection-based equality and string/diff helpers, rendering styles and recursive styles. Use an explicit field list when the object contract should not change merely because an implementation field is added.

## Dependencies

The builders use JDK objects, reflection and internal helpers. [DiffBuilder:L526-L561](../src/main/java/org/apache/commons/lang3/builder/DiffBuilder.java#L526-L561) handles primitive/object arrays as well as ordinary object values.

## Setup

Choose fields and string style in Java code. Reflection-based alternatives must respect runtime access boundaries and are not an application-wide configuration mechanism.

## Examples

Build a two-field comparison through [integer append:L681-L686](../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L681-L686), [object append:L767-L787](../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L767-L787) and [build:L937-L940](../src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L937-L940). A complete equality override must still handle identity, null and compatible types before comparing fields.

```java
import org.apache.commons.lang3.builder.EqualsBuilder;

class FieldsExample {
    boolean same(int a, int b, String first, String second) {
        EqualsBuilder comparison = new EqualsBuilder();
        comparison.append(a, b).append(first, second);
        return comparison.build();
    }
}
```

## 6. Fluent Comparison Helpers

## Overview

`org.apache.commons.lang3.compare` converts comparison operations into readable boolean tests and predicates. [ComparableUtils:L36-L250](../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L36-L250) supplies the fluent entry point and predicate factories; its companion comparator orders objects through their string values.

## Architecture

```plantuml
@startuml
class ComparableUtils
class "ComparableCheckBuilder<A>" as Check
ComparableUtils --> Check : is(a)
Check --> Comparable : compareTo
@enduml
```

## API

[ComparableUtils:L36-L250](../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L36-L250) declares `<A extends Comparable<A>> ComparableCheckBuilder<A> is(A a)`. The returned builder exposes boolean comparisons; predicate factories such as less/greater-or-equal variants support functional call sites.

## Dependencies

The implementation uses JDK Comparable and Predicate contracts. A string-based comparator expresses presentation-based ordering, so choose a domain comparator instead when textual order is not the desired rule.

## Setup

Supply values whose natural order matches the intended comparison. The caller selects inclusive/exclusive boundaries through the chosen method, with no global comparison configuration.

## Examples

Use the fluent check from [ComparableUtils:L36-L250](../src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L36-L250) to state a lower bound. The result is a boolean, not an uninterpreted `compareTo` sign.

```java
import org.apache.commons.lang3.compare.ComparableUtils;

class BoundExample {
    boolean nonnegative(int value) {
        return ComparableUtils.is(value)
                .greaterThanOrEqualTo(0);
    }
}
```

## 7. Concurrent Execution Primitives

## Overview

`org.apache.commons.lang3.concurrent` covers lazy/atomic/background initialization, computations, memoization, future wrappers, thread factories, circuit breakers and timed permits. Choose [Memoizer:L29-L50](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L29-L50) to reuse a result per key, or [LazyInitializer:L110-L155](../src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L110-L155) to defer creation of a shared object.

## Architecture

```plantuml
@startuml
actor Caller
participant Memoizer
participant "Concurrent map" as Map
participant FutureTask as Future
Caller -> Memoizer : compute(key)
Memoizer -> Map : get(key)
alt no entry
  Memoizer -> Map : putIfAbsent(key, new task)
  alt this caller installed task
    Memoizer -> Future : run()
  end
end
Memoizer -> Future : get()
Future --> Memoizer : result / failure
Memoizer --> Caller : result / propagated failure
@enduml
```

## API

| Public entry | Parameters and result |
|---|---|
| [Memoizer(Computable<I,O>,boolean):L78-L81](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L78-L81) | Wrap a computation and select failed-entry recalculation |
| [O compute(I arg):L132-L158](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L132-L158) | Return cached/new result; declare InterruptedException |
| [T get():L141-L155](../src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L141-L155) | Return a lazy initialized value; declare ConcurrentException |
| [void acquire():L327-L357](../src/main/java/org/apache/commons/lang3/concurrent/TimedSemaphore.java#L327-L357) | Wait for a timed permit; declare InterruptedException |

Constant and atomic initializers refine initialization behavior, while background and multi-background variants handle asynchronous creation. Abstract future proxies, unchecked futures and execution/timeout wrappers adapt failure boundaries; basic thread factories, threshold/event-count breakers and concurrent helper contracts cover related execution concerns.

## Dependencies

[Memoizer:L19-L27](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L19-L27) depends on JDK concurrent maps and futures plus internal exception support. The installed task runs outside the map lock, so a slow computation for one key does not hold that map lock while user code executes ([compute:L132-L158](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L132-L158)).

## Setup

Set executors, permit periods/limits and breaker thresholds through each component's constructors or builders. The memoizer has no size bound or eviction API, and its default policy caches failures; `recalculate=true` removes failed entries for later retry ([Memoizer:L33-L39](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L33-L39)).

## Examples

Define a typed computation before constructing [Memoizer:L66-L81](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L66-L81). This avoids lambda ambiguity with the function overload and makes retry-on-failure policy visible.

```java
import org.apache.commons.lang3.concurrent.Computable;
import org.apache.commons.lang3.concurrent.Memoizer;

class ComputationExample {
    int cachedLength(String key) throws InterruptedException {
        Computable<String, Integer> computation = String::length;
        Memoizer<String, Integer> values = new Memoizer<>(computation, true);
        return values.compute(key);
    }
}
```

## 8. Protected Object Visitors

## Overview

`org.apache.commons.lang3.concurrent.locks` couples an object with guarded callbacks through [LockingVisitors:L137-L706](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L137-L706). Use the visitor to keep lock acquisition around the callback instead of spreading lock/unlock calls across callers.

## Architecture

```plantuml
@startuml
class LockVisitor
class ReentrantLockVisitor
class ReadWriteLockVisitor
class StampedLockVisitor
LockVisitor <|-- ReentrantLockVisitor
LockVisitor <|-- ReadWriteLockVisitor
LockVisitor <|-- StampedLockVisitor
LockVisitor --> "Protected object"
LockVisitor --> "Read/write lock suppliers"
@enduml
```

## API

[reentrantReadWriteLockVisitor(O):L680-L682](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L680-L682) returns a read/write visitor for the object. The [reentrant:L668-L670](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L668-L670) and [stamped:L692-L694](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L692-L694) factories choose other lock strategies; consumer callbacks return no value, while function callbacks return a result.

## Dependencies

The implementation uses JDK locks and the failable callback interfaces. Reentrant visitors use an exclusive lock, whereas read/write and stamped visitors select the corresponding read/write views ([LockingVisitors:L560-L568](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L560-L568)).

## Setup

Supply an object and optionally an existing lock through the factory overloads. Drop independent references to the protected object so unguarded access cannot bypass the visitor ([LockingVisitors:L619-L627](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L619-L627)).

## Examples

Access a list only through the [read/write visitor factory:L680-L682](../src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L680-L682). Returning the size through a read callback keeps the mutable list inside the protection boundary.

```java
import java.util.ArrayList;
import java.util.List;
import org.apache.commons.lang3.concurrent.locks.LockingVisitors;

class GuardedExample {
    int count() {
        LockingVisitors.ReadWriteLockVisitor<List<String>> guard =
                LockingVisitors.reentrantReadWriteLockVisitor(new ArrayList<String>());
        guard.acceptWriteLocked(values -> values.add("ready"));
        return guard.applyReadLocked(List::size);
    }
}
```

## 9. Listener Event Support

## Overview

`org.apache.commons.lang3.event` offers listener-list management and reflection-based event binding. [EventListenerSupport:L29-L68](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L29-L68) lets publishers call a proxy implementing their listener interface instead of manually looping over registered listeners.

## Architecture

```plantuml
@startuml
participant Publisher
participant EventListenerSupport as Support
participant "Listener-interface proxy" as Proxy
participant "Registered listener" as Listener
Publisher -> Support : fire()
Support --> Publisher : proxy
Publisher -> Proxy : event method
Proxy -> Listener : forward method invocation
@enduml
```

## API

[void addListener(L):L227-L229](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L227-L229) registers a listener and [L fire():L278-L280](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L278-L280) exposes the broadcaster. [EventUtils.bindEventsToMethod:L133-L138](../src/main/java/org/apache/commons/lang3/event/EventUtils.java#L133-L138) accepts a target, method name, event source, listener type and selected event names.

## Dependencies

Dispatch relies on JDK proxies/reflection and listener storage. It remains an in-process helper, not a durable queue or remote event transport.

## Setup

Supply a listener interface and register compatible implementations. When binding events to a method, ensure the source supports the listener and the target method matches the intended event call.

## Examples

Publish a JDK action event with the [support API:L68-L364](../src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L68-L364). No custom event class is needed when a standard listener interface already fits the event.

```java
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import org.apache.commons.lang3.event.EventListenerSupport;

class PublishExample {
    void ready() {
        EventListenerSupport<ActionListener> support =
                EventListenerSupport.create(ActionListener.class);
        support.addListener(event -> System.out.println(event.getActionCommand()));
        support.fire().actionPerformed(new ActionEvent(this, 0, "ready"));
    }
}
```

## 10. Exception Context and Inspection

## Overview

`org.apache.commons.lang3.exception` groups cause analysis, contextual failures and unchecked exception wrappers. Use [ExceptionUtils:L29-L45](../src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java#L29-L45) to inspect throwables and [ContextedException:L88-L174](../src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L88-L174) when the failure needs local diagnostic values.

## Architecture

```plantuml
@startuml
interface ExceptionContext
class DefaultExceptionContext
class ContextedException
class ContextedRuntimeException
ExceptionContext <|.. DefaultExceptionContext
ExceptionContext <|.. ContextedException
ExceptionContext <|.. ContextedRuntimeException
ContextedException --> DefaultExceptionContext
ContextedRuntimeException --> DefaultExceptionContext
@enduml
```

## API

[Throwable getRootCause(Throwable):L326-L329](../src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java#L326-L329) traverses a failure's cause chain. [ContextedException addContextValue(String,Object):L170-L174](../src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L170-L174) appends a diagnostic entry and returns the same exception for chaining.

Clone-failure, unchecked access/reflection/interruption and generic unchecked wrappers support specific exception boundaries. These types describe failures; they do not select a logging backend or application-wide retry policy.

## Dependencies

Exception context stores label/value data using internal collections and tuple values. Cause utilities accept JDK throwables, so they also work on failures originating outside Commons Lang.

## Setup

Attach context labels at the point where useful values are available. Do not include secrets in context because exception rendering can include those values in diagnostic output.

## Examples

Preserve the cause and add a request identifier through [addContextValue:L170-L174](../src/main/java/org/apache/commons/lang3/exception/ContextedException.java#L170-L174). The caller can then report the failure with local context rather than only a generic message.

```java
import org.apache.commons.lang3.exception.ContextedException;

class ContextExample {
    ContextedException wrap(Exception cause, String requestId) {
        return new ContextedException("Request failed", cause)
                .addContextValue("requestId", requestId);
    }
}
```

## 11. Throwable-Aware Functional Interfaces

## Overview

`org.apache.commons.lang3.function` supports checked-exception-aware callbacks and additional primitive/three-argument functions. [Failable:L29-L73](../src/main/java/org/apache/commons/lang3/function/Failable.java#L29-L73) bridges these callbacks to standard functional APIs so checked exceptions do not force repeated try/catch blocks inside every lambda.

## Architecture

```plantuml
@startuml
interface FailableFunction
interface FailableSupplier
interface FailableConsumer
class Failable
Failable --> FailableFunction
Failable --> FailableSupplier
Failable --> FailableConsumer
Failable --> "JDK functional interfaces" : adapter methods
@enduml
```

## API

[Function<T,R> asFunction(FailableFunction<T,R,?>):L352-L354](../src/main/java/org/apache/commons/lang3/function/Failable.java#L352-L354) returns a JDK function backed by the throwable-aware function. [T get(FailableSupplier<T,E>):L408-L414](../src/main/java/org/apache/commons/lang3/function/Failable.java#L408-L414) returns the supplied value or routes the failure through the rethrow policy.

The failable families cover runnable/callable, object and primitive suppliers/consumers/functions/predicates/operators, with bi-argument specializations where provided. Non-failable helpers include three-argument functions/consumers, extra primitive adapters, predicate/supplier/consumer factories and method-to-lambda conversion.

## Dependencies

Adapters produce JDK interfaces and cooperate with the stream package. [tryWithResources:L629-L664](../src/main/java/org/apache/commons/lang3/function/Failable.java#L629-L664) executes resource actions in order and forwards the first failure to the selected error handler.

## Setup

Choose the throwable type on the callback or select an adapter at the boundary. Inspect [Failable:L73-L692](../src/main/java/org/apache/commons/lang3/function/Failable.java#L73-L692) before relying on a specific exception conversion; adaptation is not silent failure suppression.

## Examples

Adapt a checked class lookup with [asFunction:L352-L354](../src/main/java/org/apache/commons/lang3/function/Failable.java#L352-L354). A normal function can then call the lookup while the adapter owns the checked-failure boundary.

```java
import java.util.function.Function;
import org.apache.commons.lang3.function.Failable;

class LookupExample {
    Class<?> type(String name) {
        Function<String, Class<?>> resolver = Failable.asFunction(Class::forName);
        return resolver.apply(name);
    }
}
```

## 12. Number and Fraction Operations

## Overview

`org.apache.commons.lang3.math` supplies number parsing, exact fraction values and IEEE-754r variants of numeric helpers. [Fraction:L29-L38](../src/main/java/org/apache/commons/lang3/math/Fraction.java#L29-L38) uses integer components, making it useful for common rational arithmetic but not arbitrary precision.

## Architecture

```plantuml
@startuml
class NumberUtils
class IEEE754rUtils
class Fraction
Number <|-- Fraction
@enduml
```

## API

[int toInt(String,int):L1441-L1447](../src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L1441-L1447) parses or returns the caller's default. [Fraction getFraction(int,int):L195-L205](../src/main/java/org/apache/commons/lang3/math/Fraction.java#L195-L205) accepts numerator/denominator, and [Fraction add(Fraction):L534-L536](../src/main/java/org/apache/commons/lang3/math/Fraction.java#L534-L536) returns a result without mutating the operands.

## Dependencies

Numeric helpers rely on JDK numeric values and internal arithmetic support. IEEE-754r helpers are separate entry points so callers can choose the floating-point behavior they require.

## Setup

Choose fallback values deliberately when tolerant parsing is appropriate. Fractions reject zero denominators and remain subject to integer arithmetic limits, so validate the domain rather than treating them as unlimited-precision values.

## Examples

Use [toInt:L1441-L1447](../src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L1441-L1447) to retain an explicit default on invalid input. The default is a caller policy, not an inferred configuration value.

```java
import org.apache.commons.lang3.math.NumberUtils;

class NumberExample {
    int configuredCount(String text) {
        int fallback = 10;
        return NumberUtils.toInt(text, fallback);
    }
}
```

## 13. Mutable Value Holders

## Overview

`org.apache.commons.lang3.mutable` stores changing values behind a stable holder reference. [Mutable:L29-L66](../src/main/java/org/apache/commons/lang3/mutable/Mutable.java#L29-L66) defines the value-access contract; object, boolean and numeric wrappers specialize it for different stored values.

## Architecture

```plantuml
@startuml
interface "Mutable<T>" as Mutable
class MutableObject
class MutableBoolean
class MutableInt
Mutable <|.. MutableObject
Mutable <|.. MutableBoolean
Mutable <|.. MutableInt
@enduml
```

## API

[void increment():L276-L278](../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L276-L278) updates the integer holder. [void add(int):L88-L90](../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L88-L90) adds an operand; corresponding byte, short, long, float and double types provide their numeric holder operations.

## Dependencies

Numeric holders participate in JDK number APIs and implement the mutable-value contract. Their purpose differs from atomic classes: a mutable holder does not promise atomic concurrent updates ([MutableInt:L29-L42](../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L29-L42)).

## Setup

Construct the holder with an initial value and control its ownership. If multiple threads update it, supply coordination or use a concurrency primitive designed for that task instead.

## Examples

Keep one holder while changing its stored value through [increment:L276-L278](../src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L276-L278). This is useful when a referenced value must change without replacing its enclosing reference.

```java
import org.apache.commons.lang3.mutable.MutableInt;

class CounterExample {
    MutableInt counter() {
        MutableInt count = new MutableInt(0);
        count.increment();
        return count;
    }
}
```

## 14. Reflection and Generic Types

## Overview

`org.apache.commons.lang3.reflect` assists constructor, field and method reflection, inheritance checks and generic type inspection. [TypeLiteral:L77-L124](../src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java#L77-L124) represents parameterized type tokens so callers are not restricted to raw class literals.

## Architecture

```plantuml
@startuml
interface Typed
abstract class TypeLiteral
class TypeUtils
class MethodUtils
class FieldUtils
class ConstructorUtils
Typed <|.. TypeLiteral
TypeLiteral --> TypeUtils
MethodUtils --> "JDK reflection"
FieldUtils --> "JDK reflection"
ConstructorUtils --> "JDK reflection"
@enduml
```

## API

[Object invokeMethod(Object,String):L899-L902](../src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L899-L902) invokes a public no-argument method and declares lookup/access/invocation exceptions. [TypeUtils:L51-L2024](../src/main/java/org/apache/commons/lang3/reflect/TypeUtils.java#L51-L2024) exposes generic type inspection operations, while field/constructor helpers address their corresponding reflective members.

## Dependencies

The helpers wrap JDK reflection and reuse internal member-resolution utilities. Field access can cross normal scoping boundaries, so successful reflection is not a reason to ignore encapsulation.

## Setup

Supply the target, member names and parameter types explicitly when required. The Java 9+ test profile opens selected JDK packages for tests only; it does not grant equivalent access to a consuming application ([pom.xml:L489-L497](../pom.xml#L489-L497)).

## Examples

Invoke a public method through [invokeMethod:L899-L902](../src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L899-L902). Preserve the checked exception boundary so callers can respond to a failed lookup or invocation.

```java
import org.apache.commons.lang3.reflect.MethodUtils;

class InvokeExample {
    Object result(String value) throws ReflectiveOperationException {
        return MethodUtils.invokeMethod(value, "length");
    }
}
```

## 15. Stream Sources and Reductions

## Overview

`org.apache.commons.lang3.stream` adapts sources into streams and supports throwable-aware pipelines. [Streams:L29-L77](../src/main/java/org/apache/commons/lang3/stream/Streams.java#L29-L77), [IntStreams:L29-L72](../src/main/java/org/apache/commons/lang3/stream/IntStreams.java#L29-L72) and [LangCollectors:L43-L218](../src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L43-L218) cover general sources, integer factories and reductions respectively.

## Architecture

```plantuml
@startuml
class Streams
class IntStreams
class LangCollectors
Streams --> "JDK Stream"
Streams --> "Failable callbacks"
IntStreams --> "JDK IntStream"
LangCollectors --> "JDK Collector"
@enduml
```

## API

[Stream<E> of(Collection<E>):L675-L677](../src/main/java/org/apache/commons/lang3/stream/Streams.java#L675-L677) creates a source stream; overloads also accept enumerations, iterators and iterables. [IntStream range(int endExclusive):L49-L51](../src/main/java/org/apache/commons/lang3/stream/IntStreams.java#L49-L51) creates a zero-based range excluding the end.

## Dependencies

The implementation combines JDK streams and the function package's failable contracts. Prefer this stream-package API when updating uses of the root package's older stream helper.

## Setup

Select the input adapter and terminal operation in application code. A stream remains a consumed pipeline, so create a new one rather than trying to replay an already completed instance.

## Examples

Count values from [IntStreams.range:L49-L51](../src/main/java/org/apache/commons/lang3/stream/IntStreams.java#L49-L51). The exclusive bound matches the intended number of zero-based values.

```java
import org.apache.commons.lang3.stream.IntStreams;

class RangeStreamExample {
    long count(int end) {
        return IntStreams.range(end)
                .count();
    }
}
```

## 16. Legacy Text Processing

## Overview

`org.apache.commons.lang3.text` preserves older builders, lookups, matchers, tokenizers, substitution and formatting APIs. [StrSubstitutor:L29-L154](../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L29-L154) describes placeholder replacement and directs new development toward its Commons Text replacement.

## Architecture

```plantuml
@startuml
class StrSubstitutor
abstract class StrLookup
abstract class StrMatcher
class ExtendedMessageFormat
interface FormatFactory
StrSubstitutor --> StrLookup
StrSubstitutor --> StrMatcher
ExtendedMessageFormat --> FormatFactory
@enduml
```

## API

[String replace(Object,Map):L203-L205](../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L203-L205) substitutes values from a map. Composite/extended formatting, format factories, formattable helpers, string builders and tokenizers cover the other principal legacy text responsibilities.

## Dependencies

Substitution combines lookup/matcher abstractions with string-building support. Extended message formatting uses a format-factory registry over JDK message formatting rather than a network template service.

## Setup

Provide a map or lookup and choose delimiters where needed. Follow each type's replacement guidance for new code; Commons Text is a separate artifact even though it already appears as a test-scoped dependency here ([pom.xml:L84-L90](../pom.xml#L84-L90)).

## Examples

Keep a compatibility call explicit with [replace:L203-L205](../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L203-L205). The example explains existing code and does not recommend adopting the deprecated type for a new design.

```java
import java.util.Collections;
import org.apache.commons.lang3.text.StrSubstitutor;

class SubstitutionExample {
    String message() {
        return StrSubstitutor.replace("Owner: ${owner}",
                Collections.singletonMap("owner", "Ada"));
    }
}
```

## 17. Legacy Translation Framework

## Overview

`org.apache.commons.lang3.text.translate` provides the deprecated translation framework behind legacy escape/unescape behavior. [CharSequenceTranslator:L29-L38](../src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L29-L38) defines the abstraction, while [AggregateTranslator:L29-L63](../src/main/java/org/apache/commons/lang3/text/translate/AggregateTranslator.java#L29-L63) chooses the first translator that consumes input.

## Architecture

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

[int translate(CharSequence,int,Writer):L74-L94](../src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java#L74-L94) writes a replacement and reports consumed code points, or zero for no match. The [base API:L38-L149](../src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L38-L149) performs whole-input traversal around that per-position contract.

The package includes entity tables, lookup translation, Unicode/Java-Unicode escapers, numeric entity escaping/unescaping, octal/Unicode unescaping and unpaired-surrogate removal. Each belongs to legacy compatibility; source deprecations identify Commons Text successors.

## Dependencies

Translation operates on JDK character sequences and writers. Composed translators share the consumed-code-point contract rather than a separate parser framework.

## Setup

Supply lookup pairs or compose translators in Java. Custom translators must report consumed code points correctly to prevent the outer traversal from advancing incorrectly.

## Examples

Translate a lookup pair with [LookupTranslator:L32-L95](../src/main/java/org/apache/commons/lang3/text/translate/LookupTranslator.java#L32-L95). This small example illustrates legacy composition without obscuring the package's deprecation status.

```java
import org.apache.commons.lang3.text.translate.LookupTranslator;

class TranslateExample {
    String expand() {
        LookupTranslator lookup = new LookupTranslator(
                new String[] {"abbr", "expanded"});
        return lookup.translate("abbr");
    }
}
```

## 18. Dates, Durations and Timing

## Overview

`org.apache.commons.lang3.time` handles dates/calendars, parsing/printing, durations, time zones and elapsed timing. [FastDateFormat:L29-L91](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L29-L91) supports thread-safe formatter reuse, while [StopWatch:L29-L74](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L29-L74) makes measurement state explicit.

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
DateParser <|.. FastDateParser
DatePrinter <|.. FastDatePrinter
FastDateFormat --> FastDateParser
FastDateFormat --> FastDatePrinter
@enduml
```

## API

| Signature | Purpose and result |
|---|---|
| [FastDateFormat getInstance(String,TimeZone,Locale):L313-L315](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L313-L315) | Return a formatter with explicit pattern/zone/locale |
| [String format(long millis):L513-L516](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L513-L516) | Format epoch milliseconds |
| [StopWatch createStarted():L242-L246](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L242-L246) | Create an active measurement |
| [void stop():L760-L768](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L760-L768) | Stop a running or suspended watch; reject invalid states |
| [Duration getDuration():L370-L372](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L370-L372) | Return elapsed time as a JDK duration |

Date arithmetic/rounding/truncation, calendar helpers, duration formatting/operations, instant helpers and time-zone factories/constants complete the main families. Date parser/printer interfaces describe library implementations; their source warns consumers not to implement them as general extension contracts.

## Dependencies

The formatter combines parser/printer implementations, internal caches and JDK calendar/date types. Duration and instant helpers also expose modern JDK time values without requiring an external clock service.

## Setup

Pass locale and zone explicitly for reproducible formatting. Stopwatch calls must follow the state contract, so do not stop an unstarted watch or restart a stopped instance without resetting it ([StopWatch:L74-L842](../src/main/java/org/apache/commons/lang3/time/StopWatch.java#L74-L842)).

## Examples

Format epoch milliseconds through [getInstance:L313-L315](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L313-L315) and [format:L513-L516](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L513-L516). Explicit UTC and root locale make the example independent of local defaults.

```java
import java.util.Locale;
import java.util.TimeZone;
import org.apache.commons.lang3.time.FastDateFormat;

class UtcExample {
    String date(long millis) {
        FastDateFormat formatter = FastDateFormat.getInstance(
                "yyyy-MM-dd", TimeZone.getTimeZone("UTC"), Locale.ROOT);
        return formatter.format(millis);
    }
}
```

## 19. Pair and Triple Values

## Overview

`org.apache.commons.lang3.tuple` groups two or three typed components. [Pair:L29-L46](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L29-L46) names its values left/right and implements the map-entry contract; triple types add a middle component.

## Architecture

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
@enduml
```

## API

[Pair<L,R> of(L left,R right):L83-L85](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L83-L85) returns the immutable pair implementation through the abstract pair type. [V apply(FailableBiFunction<L,R,V,E>):L144-L146](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L144-L146) applies a function to both values and declares its throwable type.

## Dependencies

The tuple family uses JDK map-entry/comparison/serialization contracts and the function package. Mutable and immutable variants share the abstract access pattern so callers can select ownership semantics separately from tuple arity.

## Setup

Choose container mutability explicitly. An immutable tuple does not freeze referenced objects, so its effective state and thread-safety depend on those contents ([ImmutablePair:L29-L39](../src/main/java/org/apache/commons/lang3/tuple/ImmutablePair.java#L29-L39)).

## Examples

Return two typed values with [Pair.of:L83-L85](../src/main/java/org/apache/commons/lang3/tuple/Pair.java#L83-L85). This compact result can be useful where introducing a dedicated domain result type would add little meaning.

```java
import org.apache.commons.lang3.tuple.Pair;

class OutcomeExample {
    Pair<String, Integer> outcome() {
        return Pair.of("processed", 12);
    }
}
```

## 20. Bit Sets and Tokenizers

## Overview

`org.apache.commons.lang3.util` supplies a fluent bit set and a tokenizer that supports iteration and conversions. [FluentBitSet:L29-L38](../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L29-L38) chains updates, while [IterableStringTokenizer:L29-L35](../src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L29-L35) adapts JDK tokenization for collection/stream-oriented callers.

## Architecture

```plantuml
@startuml
class FluentBitSet
class BitSet
class StringTokenizer
class IterableStringTokenizer
FluentBitSet --> BitSet
StringTokenizer <|-- IterableStringTokenizer
Iterable <|.. IterableStringTokenizer
@enduml
```

## API

[FluentBitSet set(int bitIndex):L460-L463](../src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L460-L463) returns the modified wrapper. [List<String> toList():L100-L104](../src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L100-L104) collects remaining tokens; the tokenizer also supports arrays, streams and iteration.

## Dependencies

These objects wrap or extend JDK utilities. They do not depend on remote services or introduce a repository-specific input format.

## Setup

Supply bit indexes or tokenizer input/delimiters through Java APIs. Token conversions consume current traversal state, so construct a new tokenizer when a second complete pass is required.

## Examples

Collect delimited words with [IterableStringTokenizer:L35-L114](../src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L35-L114). This is simple delimiter tokenization, not a CSV parser with quoted-field semantics.

```java
import java.util.List;
import org.apache.commons.lang3.util.IterableStringTokenizer;

class WordsExample {
    List<String> words() {
        IterableStringTokenizer input =
                new IterableStringTokenizer("one|two|three", "|");
        return input.toList();
    }
}
```

## 21. Development and Troubleshooting

### Build Profiles and Quality Gates

The default Maven goal performs clean verification, license checks, Checkstyle, binary compatibility, SpotBugs, PMD and Javadoc ([pom.xml:L179-L180](../pom.xml#L179-L180)). Run an explicit goal to isolate a failure; configured coverage thresholds are quality policy rather than coverage results measured by this handbook ([pom.xml:L165-L174](../pom.xml#L165-L174)).

```shell
mvn verify
mvn checkstyle:check
mvn pmd:check
mvn spotbugs:check
mvn japicmp:cmp
```

The benchmark profile compiles/runs JMH during the test phase and stores JSON results, while the large-heap profile changes heap and test properties ([pom.xml:L555-L610](../pom.xml#L555-L610)). Use benchmarks to measure a concrete change rather than infer a performance improvement from the name of a utility class.

```shell
mvn -Pbenchmark test
mvn -Plargeheap test
```

### Common Failure Patterns

| Failure | Evidence-backed action |
|---|---|
| Snapshot dependency is unresolved | Install this checkout and match [artifact/version:L22-L29](../pom.xml#L22-L29) |
| A memoized key keeps failing | Inspect default cached exceptions and the retry flag ([Memoizer:L33-L39](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L33-L39)) |
| Memoized data keeps growing | Account for the absence of bounds/eviction ([Memoizer:L33-L39](../src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L33-L39)) |
| Reflection fails after a JDK upgrade | Review module access; test opens do not configure consumer applications ([pom.xml:L489-L497](../pom.xml#L489-L497)) |
| Date output varies by machine | Supply a time zone and locale ([formatter factory:L313-L315](../src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L313-L315)) |
| Legacy text APIs produce warnings | Follow source deprecation guidance ([StrSubstitutor:L29-L154](../src/main/java/org/apache/commons/lang3/text/StrSubstitutor.java#L29-L154)) |
| Java 8 Javadoc behaves differently | Check the Java 8 profile's remote-link workaround ([pom.xml:L475-L486](../pom.xml#L475-L486)) |

### Extension and Security Boundaries

Extend through ordinary Java contracts: computations/initializers, listeners, failable callbacks, string styles and the documented legacy formatting/translation abstractions. None of these requires an invented plugin registry or network API.

Treat Java deserialization as a trust boundary when using [SerializationUtils:L29-L56](../src/main/java/org/apache/commons/lang3/SerializationUtils.java#L29-L56). Its documentation points to a validating Commons IO stream for allow/block-list needs; serialization-based cloning also requires a serializable object graph.

Do not infer universal thread safety from the library's utility focus. Mutable holders, immutable containers with mutable contents, visitor-protected objects and thread-safe formatters have different ownership contracts that callers must preserve.

### Complete API and Source References

Generate Javadoc for the exhaustive overload-level reference, including parameter/return/exception contracts and deprecations. The selected API entries here provide a learning path; the companion [source signature inventory](tmp/java_inventory.json) and [public package extraction](tmp/code_blocks.json) support detailed navigation back to implementation.

The [issue tracker](https://issues.apache.org/jira/browse/LANG) and [upstream repository](https://gitbox.apache.org/repos/asf/commons-lang.git) are configured in [pom.xml:L50-L59](../pom.xml#L50-L59). Use those project resources for issue history and upstream work, but use local source coordinates when reviewing this snapshot.
