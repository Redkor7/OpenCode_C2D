# Apache Commons Lang: practical integration handbook

## Table of contents

- [1. Install Commons Lang and normalize one input](#chapter-1)
  - [Match the dependency to your Java baseline](#task-1-1)
  - [Separate a transformation from a precondition](#task-1-2)
  - [Compile an example against the packaged jar](#task-1-3)
- [2. Represent changing values, rational numbers and small associations](#chapter-2)
  - [Decide what may change and who owns it](#task-2-1)
  - [Choose fallback parsing only when losing an error is acceptable](#task-2-2)
  - [Accumulate tokens and return an explicit result](#task-2-3)
- [3. Choose fields for equality, hashes and ordering](#chapter-3)
  - [Keep object-method field choices consistent](#task-3-1)
  - [Make reflective accessibility a deliberate policy](#task-3-2)
- [4. Initialize a shared value or cache a calculation by key](#chapter-4)
  - [Select an initialization lifecycle before a synchronization strategy](#task-4-1)
  - [Understand success, cancellation and retained failures](#task-4-2)
  - [Observe reuse without inventing timing guarantees](#task-4-3)
- [5. Compose checked callbacks, locked mutation and local events](#chapter-5)
  - [Keep failure types distinct from inheritance](#task-5-1)
  - [Guard the object, not just the callback registration](#task-5-2)
  - [Parse once and update state through the guarded listener](#task-5-3)
- [6. Inspect runtime types and carry diagnostic context](#chapter-6)
  - [Distinguish JVM architecture from operating-system architecture](#task-6-1)
  - [Separate member discovery, access and invocation failures](#task-6-2)
  - [Attach useful values without discarding the cause](#task-6-3)
- [7. Adapt stream sources and collect non-string values](#chapter-7)
  - [Choose the source adapter and collector independently](#task-7-1)
  - [Treat pipeline termination as lifecycle state](#task-7-2)
- [8. Control date output and measure elapsed work](#chapter-8)
  - [Make the locale and time zone part of the call](#task-8-1)
  - [Observe stopwatch transitions without promising a duration](#task-8-2)
- [9. Maintain legacy text code without choosing it for new work](#chapter-9)
  - [Separate substitution, translation and migration](#task-9-1)
  - [Choose randomness and deserialization trust explicitly](#task-9-2)
- [10. Navigate package responsibilities and extension boundaries](#chapter-10)
  - [Locate production code, tests and build policy](#task-10-1)
  - [Choose an extension point at the smallest useful boundary](#task-10-2)
- [11. Build, test and diagnose configuration-dependent failures](#chapter-11)
  - [Run the phase you intend rather than the entire default goal](#task-11-1)
  - [Preserve the JVM flags selected for your JDK](#task-11-2)
  - [Find the dependency or analysis rule that owns a failure](#task-11-3)
  - [Measure one operation and troubleshoot its actual policy](#task-11-4)
- [12. Find package specifications and exact overload contracts](#chapter-12)
  - [Use the package index to choose a focused specification](#task-12-1)
  - [Use published resources without losing snapshot traceability](#task-12-2)

<a id="chapter-1"></a>
# 1. Install Commons Lang and normalize one input

<a id="task-1-1"></a>
## Match the dependency to your Java baseline


Apache Commons Lang is an in-process Java library that supplements the standard language/library classes. This checkout declares **org.apache.commons:commons-lang3:3.22.0-SNAPSHOT**, Java 8 source/target settings and Commons Parent 107. It has no application server to start. [pom.xml:L22-44](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L22-L44), [pom.xml:L122-145](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L122-L145).

Add these coordinates to your application's POM. A snapshot must be available from your configured repositories or installed locally from this checkout; its declaration is not a promise of remote availability.

```xml
<dependency>
  <groupId>org.apache.commons</groupId>
  <artifactId>commons-lang3</artifactId>
  <version>3.22.0-SNAPSHOT</version>
</dependency>
```

For released artifacts and public documentation, use the [Apache Commons Lang project](https://commons.apache.org/proper/commons-lang/), [current Javadoc](https://commons.apache.org/proper/commons-lang/apidocs/index.html) and [versioned Javadoc archive](https://javadoc.io/doc/org.apache.commons/commons-lang3). Published documentation can describe a different release from this snapshot; local source-coordinate links identify the exact contracts discussed here. The project records these destinations in [pom.xml:L45-45](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L45-L45) and [src/site/site.xml:L37-40](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/site.xml#L37-L40).

<a id="task-1-2"></a>
## Separate a transformation from a precondition


[`StringUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/StringUtils.java#L142-L9467) can normalize a value or test it without rejecting it. [`Validate`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/Validate.java#L52-L1346) enforces an application's precondition by throwing on invalid input. In particular, trimToEmpty(null) returns an empty string, isBlank(null) returns true, and notBlank rejects null/blank input. Their different policies are intentional, not contradictory.

Use the result of normalization; do not assume the original reference changed. The example then rejects a blank name at the boundary.

```plantuml
@startuml
start
:StringUtils.trimToEmpty(input);
if (Normalized text is blank?) then (yes)
  :Validate.notBlank throws IllegalArgumentException;
  stop
else (no)
  :Use the validated string;
endif
stop
@enduml
```

[Complete NormalizeInput.java source](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/NormalizeInput.java)

```java
import org.apache.commons.lang3.StringUtils;
import org.apache.commons.lang3.Validate;

public class NormalizeInput {
    public static void main(String[] args) throws Exception {
        String normalized = StringUtils.trimToEmpty("  Ada  ");
        System.out.println(Validate.notBlank(normalized));
        System.out.println(StringUtils.isBlank(null));
        try {
            Validate.notBlank("   ");
        } catch (IllegalArgumentException failure) {
            System.out.println("Rejected blank name");
        }
    }
}
```

Expected output:

```text
Ada
true
Rejected blank name
```


Contracts: [src/main/java/org/apache/commons/lang3/StringUtils.java:L3591-3615](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/StringUtils.java#L3591-L3615), [src/main/java/org/apache/commons/lang3/StringUtils.java:L8975-8993](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/StringUtils.java#L8975-L8993), [src/main/java/org/apache/commons/lang3/Validate.java:L792-843](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/Validate.java#L792-L843). Published lookup: [StringUtils API](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/StringUtils.html), [Validate API](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/Validate.html).

<a id="task-1-3"></a>
## Compile an example against the packaged jar


From the repository root, Maven's package phase creates the jar under target. The example is a complete compilation unit; compile it to a separate directory and run its main class. [src/site/xdoc/building.xml:L46-55](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/xdoc/building.xml#L46-L55).

```bash
mvn package
mkdir -p .opencode/tmp/example-classes
javac -cp target/commons-lang3-3.22.0-SNAPSHOT.jar -d .opencode/tmp/example-classes .opencode/examples/NormalizeInput.java
java -cp "target/commons-lang3-3.22.0-SNAPSHOT.jar:.opencode/tmp/example-classes" NormalizeInput
```

On Windows, replace the runtime classpath's `:` separator with `;`. In PowerShell, create the directory with `New-Item -ItemType Directory -Force .opencode/tmp/example-classes`. Substitute another supplied class name to try another recipe. Output blocks throughout this guide describe expected results, not captured execution logs.

<a id="chapter-2"></a>
# 2. Represent changing values, rational numbers and small associations

<a id="task-2-1"></a>
## Decide what may change and who owns it


The [`Mutable`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/Mutable.java#L36-L66) family provides replaceable primitive/object values; its wrappers are **not thread-safe**. [`Pair`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L46-L276) and [`Triple`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Triple.java#L43-L208) associate two or three elements and offer mutable/immutable implementations. An immutable tuple prevents replacing its references, not mutation of the referenced objects. [src/main/java/org/apache/commons/lang3/mutable/package-info.java:L1-25](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/package-info.java#L1-L25), [src/main/java/org/apache/commons/lang3/tuple/Pair.java:L27-46](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L27-L46).

| Requirement | Choose | Do not assume |
|---|---|---|
| An owned, changing count | [`MutableInt`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L34-L373) | Atomicity or cross-thread visibility |
| An immutable association | [`ImmutablePair`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/ImmutablePair.java#L39-L203), [`ImmutableTriple`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/ImmutableTriple.java#L39-L167) | Deep immutability of element objects |
| Replaceable tuple elements | [`MutablePair`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/MutablePair.java#L33-L195), [`MutableTriple`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/MutableTriple.java#L33-L172) | Safe sharing without coordination |
| Chained bit operations | [`FluentBitSet`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L38-L636) | That fluent syntax makes BitSet mutation immutable |
| Legacy tokens in an enhanced-for loop | [`IterableStringTokenizer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L35-L114) | That a second traversal restarts the consumed tokenizer |

The util package complements java.util rather than defining persistence models. Token iteration delegates to the tokenizer's own advancing state. [src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java:L70-103](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/IterableStringTokenizer.java#L70-L103).

<a id="task-2-2"></a>
## Choose fallback parsing only when losing an error is acceptable


[`NumberUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L34-L1700) offers both default-returning primitive conversions and general Number creation. Use toInt(text, fallback) when a fallback is the required policy; it is not equivalent to validating numeric input. A Number-producing parser can return different Number types, so its caller must choose how to consume the result. [src/main/java/org/apache/commons/lang3/math/package-info.java:L1-38](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/package-info.java#L1-L38), [src/main/java/org/apache/commons/lang3/math/NumberUtils.java:L1423-1447](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/NumberUtils.java#L1423-L1447).

[`Fraction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/Fraction.java#L38-L971) represents rational values and returns new arithmetic results. Zero denominators and arithmetic overflow can fail; this is not unlimited-precision arithmetic. [`IEEE754rUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/IEEE754rUtils.java#L32-L279) supplies separate floating-point helpers. [src/main/java/org/apache/commons/lang3/math/Fraction.java:L183-205](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/Fraction.java#L183-L205), [src/main/java/org/apache/commons/lang3/math/Fraction.java:L520-536](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/math/Fraction.java#L520-L536).

<a id="task-2-3"></a>
## Accumulate tokens and return an explicit result


This example deliberately maps an invalid numeric token to zero, keeps its counter locally owned, and returns a fixed association through an immutable pair. The fraction calculation is independent of the integer parsing policy.

[Complete RepresentValues.java source](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/RepresentValues.java)

```java
import org.apache.commons.lang3.math.Fraction;
import org.apache.commons.lang3.math.NumberUtils;
import org.apache.commons.lang3.mutable.MutableInt;
import org.apache.commons.lang3.tuple.Pair;
import org.apache.commons.lang3.util.FluentBitSet;
import org.apache.commons.lang3.util.IterableStringTokenizer;

public class RepresentValues {
    public static void main(String[] args) throws Exception {
        MutableInt count = new MutableInt();
        for (String token : new IterableStringTokenizer("2,3", ",")) {
            count.add(NumberUtils.toInt(token, 0));
        }
        Fraction share = Fraction.getFraction(1, 3).add(Fraction.getFraction(1, 3));
        Pair<String, Integer> total = Pair.of("items", count.intValue());
        FluentBitSet flags = new FluentBitSet().set(3);
        System.out.println(total.getLeft() + "=" + total.getRight());
        System.out.println(share);
        System.out.println(flags.get(3));
    }
}
```

Expected output:

```text
items=5
2/3
true
```


The methods used are declared in [src/main/java/org/apache/commons/lang3/mutable/MutableInt.java:L1-373](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/mutable/MutableInt.java#L1-L373), [src/main/java/org/apache/commons/lang3/tuple/Pair.java:L74-85](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/tuple/Pair.java#L74-L85), [src/main/java/org/apache/commons/lang3/util/FluentBitSet.java:L446-463](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/util/FluentBitSet.java#L446-L463) and the numeric sources above. Continue with the [numeric package guide](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/math.md), [mutable-wrapper guide](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/mutable.md), [tuple guide](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/tuple.md) or [java.util companion guide](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/util.md) for alternatives.

<a id="chapter-3"></a>
# 3. Choose fields for equality, hashes and ordering

<a id="task-3-1"></a>
## Keep object-method field choices consistent


The builder package supplies accumulated calculations for equality, hash codes, ordering, string representations and field differences. Explicit append calls let the application select participating fields. Reflection variants discover fields, while to-string styles select rendering behavior. [src/main/java/org/apache/commons/lang3/builder/package-info.java:L1-35](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/package-info.java#L1-L35), [`DiffBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/DiffBuilder.java#L75-L630), [`ReflectionDiffBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ReflectionDiffBuilder.java#L82-L345), [`ToStringStyle`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ToStringStyle.java#L75-L2614).

Use a fresh builder for an independent calculation; these instances are not thread-safe. When implementing application equals/hashCode methods, keep their field choices aligned. The following recipe calculates results from the same name field rather than hiding that decision behind reflection.

[Complete SelectObjectFields.java source](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/SelectObjectFields.java)

```java
import org.apache.commons.lang3.builder.EqualsBuilder;
import org.apache.commons.lang3.builder.HashCodeBuilder;
import org.apache.commons.lang3.builder.CompareToBuilder;
import org.apache.commons.lang3.compare.ComparableUtils;

public class SelectObjectFields {
    public static void main(String[] args) throws Exception {
        String first = "Ada";
        String second = "Ada";
        boolean equal = new EqualsBuilder().append(first, second).isEquals();
        int firstHash = new HashCodeBuilder().append(first).toHashCode();
        int secondHash = new HashCodeBuilder().append(second).toHashCode();
        int order = new CompareToBuilder().append(first, "Zoe").toComparison();
        System.out.println(equal);
        System.out.println(firstHash == secondHash);
        System.out.println(ComparableUtils.is(order).lessThan(0));
    }
}
```

Expected output:

```text
true
true
true
```


Declarations and overload contracts: [`EqualsBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/EqualsBuilder.java#L110-L1172), [`HashCodeBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/HashCodeBuilder.java#L110-L1012), [`CompareToBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/CompareToBuilder.java#L118-L1030). The compare package's [`ComparableUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/compare/ComparableUtils.java#L36-L250) builds checks/predicates around Comparable values; [`ObjectToStringComparator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/compare/ObjectToStringComparator.java#L30-L79) is a separate choice for ordering by string representation.

<a id="task-3-2"></a>
## Make reflective accessibility a deliberate policy


Reflection-based builders share [`AbstractReflection`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/AbstractReflection.java#L38-L217). The JVM property `AbstractReflection.forceAccessible` defaults to true for compatibility, and a builder's setForceAccessible option can override the policy. A request to force access can still be denied; the default is not an entitlement to inspect arbitrary JVM state. [src/main/java/org/apache/commons/lang3/builder/AbstractReflection.java:L70-159](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/AbstractReflection.java#L70-L159).

Use exclusion/summary annotations when a reflective method should omit or abbreviate fields, and choose a to-string style when only rendering should change. These are different customization points: traversal determines which fields participate; styling determines how the selected values appear. See the [object-method builder specification](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/builder.md) and [ToStringBuilder API](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/builder/ToStringBuilder.html).

<a id="chapter-4"></a>
# 4. Initialize a shared value or cache a calculation by key

<a id="task-4-1"></a>
## Select an initialization lifecycle before a synchronization strategy


The concurrent package extends java.util.concurrent with value initialization, background tasks, memoization, circuit breakers, futures, thread factories and timed acquisition. [`ConcurrentInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/ConcurrentInitializer.java#L43-L45) is the shared value-supply contract, not a general task scheduler. [src/main/java/org/apache/commons/lang3/concurrent/package-info.java:L1-526](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/package-info.java#L1-L526).

| Need | Candidate | Important constraint |
|---|---|---|
| Supply an existing value through an initializer interface | [`ConstantInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/ConstantInitializer.java#L39-L135) | No delayed creation |
| Defer one shared value | [`LazyInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/LazyInitializer.java#L72-L176) | Synchronized lazy-initialization policy |
| Initialize with compare-and-set | [`AtomicInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/AtomicInitializer.java#L68-L171) | Competing threads may create multiple candidates |
| Prevent repeated initialization calls | [`AtomicSafeInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/AtomicSafeInitializer.java#L59-L173) | Different atomic coordination strategy |
| Start initialization on an executor | [`BackgroundInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/BackgroundInitializer.java#L88-L411) | Explicit startup/executor lifecycle |
| Reuse one result per input key | [`Memoizer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L50-L170) | Future cache with no size limit or eviction API |

The atomic variants' distinction is documented directly: [src/main/java/org/apache/commons/lang3/concurrent/AtomicInitializer.java:L25-62](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/AtomicInitializer.java#L25-L62), [src/main/java/org/apache/commons/lang3/concurrent/AtomicSafeInitializer.java:L26-53](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/AtomicSafeInitializer.java#L26-L53). Select based on creation semantics; do not treat a class name as a benchmark result.

<a id="task-4-2"></a>
## Understand success, cancellation and retained failures


Memoizer looks up a future for the input key. On a miss, callers race to install a FutureTask; the winner runs the task **outside map locks**, and others wait on the selected future. Cancellation removes the entry and retries. Execution failure removes the entry only when recalculate is true, then propagates the cause. [src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java:L112-168](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L112-L168).

```plantuml
@startuml
actor Caller
participant Memoizer
participant ConcurrentMap as Cache
participant "Selected Future" as Work
Caller -> Memoizer: compute(key)
Memoizer -> Cache: get(key)
alt cache miss
  Memoizer -> Cache: putIfAbsent(key, new task)
  alt task installed by this caller
    Memoizer -> Work: run outside map locks
  end
end
Memoizer -> Work: get
alt success
  Memoizer --> Caller: value
else cancellation
  Memoizer -> Cache: remove(key, future)
  Memoizer -> Memoizer: retry loop
else execution failure
  opt recalculate is true
    Memoizer -> Cache: remove(key, future)
  end
  Memoizer --> Caller: propagate cause
end
@enduml
```

The default recalculate=false can retain a transient failure for the lifetime of that key's cached entry. Setting it true allows a **later** call to try again; it does not immediately retry the failing calculation or turn the structure into a bounded cache. [src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java:L29-39](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L29-L39), [src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java:L56-80](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/Memoizer.java#L56-L80).

<a id="task-4-3"></a>
## Observe reuse without inventing timing guarantees


The calculation below counts invocations so reuse is visible without making a performance claim. Passing a typed Function also disambiguates Memoizer's Function and Computable constructor families.

[Complete CacheByKey.java source](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/CacheByKey.java)

```java
import org.apache.commons.lang3.concurrent.Memoizer;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.function.Function;

public class CacheByKey {
    public static void main(String[] args) throws Exception {
        AtomicInteger calls = new AtomicInteger();
        Function<String, Integer> calculation = text -> {
            calls.incrementAndGet();
            return text.length();
        };
        Memoizer<String, Integer> lengths = new Memoizer<>(calculation, true);
        System.out.println(lengths.compute("commons"));
        System.out.println(lengths.compute("commons"));
        System.out.println(calls.get());
    }
}
```

Expected output:

```text
7
7
1
```


For other coordination needs, inspect [`TimedSemaphore`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/TimedSemaphore.java#L115-L543), [`EventCountCircuitBreaker`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/EventCountCircuitBreaker.java#L139-L596), [`ThresholdCircuitBreaker`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/ThresholdCircuitBreaker.java#L55-L147) and [`BasicThreadFactory`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/BasicThreadFactory.java#L90-L402). Their periods, thresholds and thread settings are configured through the chosen constructor/builder; they do not share the memoizer's key-cache lifecycle. Full contracts: [concurrency package specification](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/concurrent.md).

<a id="chapter-5"></a>
# 5. Compose checked callbacks, locked mutation and local events

<a id="task-5-1"></a>
## Keep failure types distinct from inheritance


The function package complements JDK functional interfaces with primitive forms and failable operations. A [`FailableFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L31-L111) declares the failure type its apply method may throw. Its `E extends Throwable` generic bound does **not** make the interface extend Throwable. Direct calls still require checked-exception handling. [src/main/java/org/apache/commons/lang3/function/FailableFunction.java:L25-111](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L25-L111).

[`Failable`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/Failable.java#L73-L692) adapts these callbacks to conventional JDK functions or invokes them at a wrapping/rethrow boundary. Choose that boundary explicitly rather than assuming an adapter removes failure. Published contracts: [Failable API](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/function/Failable.html).

<a id="task-5-2"></a>
## Guard the object, not just the callback registration


The concurrent.locks package binds a guarded object to read/write lock callbacks. [`LockingVisitors`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L137-L706) supplies ReentrantLock, ReadWriteLock and StampedLock visitors. Consumers perform operations without a result; functions compute one under a lock. A write helper releases its lock in a finally block. [src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java:L29-55](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L29-L55), [src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java:L305-316](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L305-L316).

The event package solves a different problem. [`EventListenerSupport`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L68-L364) creates a proxy for a listener interface and forwards method calls to registered listeners in order using a copy-on-write list. [`EventUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventUtils.java#L35-L149) binds event methods to target methods reflectively. Neither utility is a network event bus. [src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java:L107-171](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L107-L171), [src/main/java/org/apache/commons/lang3/event/EventUtils.java:L28-45](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventUtils.java#L28-L45).

Protect listener-owned mutable state separately from listener registration. A visitor cannot guard callers that bypass it and mutate the original object directly.

<a id="task-5-3"></a>
## Parse once and update state through the guarded listener


This recipe parses a count with a checked IOException contract, dispatches an IntConsumer event, and updates state through the lock visitor. It keeps the guarded array out of direct caller use.

[Complete GuardListenerUpdates.java source](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/GuardListenerUpdates.java)

```java
import org.apache.commons.lang3.concurrent.locks.LockingVisitors;
import org.apache.commons.lang3.event.EventListenerSupport;
import org.apache.commons.lang3.function.FailableFunction;
import java.io.IOException;
import java.util.function.IntConsumer;

public class GuardListenerUpdates {
    public static void main(String[] args) throws Exception {
        FailableFunction<String, Integer, IOException> parse = text -> {
            try {
                return Integer.valueOf(text);
            } catch (NumberFormatException cause) {
                throw new IOException("Invalid count", cause);
            }
        };
        LockingVisitors.ReentrantLockVisitor<int[]> guarded =
            LockingVisitors.reentrantLockVisitor(new int[] {0});
        EventListenerSupport<IntConsumer> listeners =
            EventListenerSupport.create(IntConsumer.class);
        listeners.addListener(value ->
            guarded.acceptWriteLocked(state -> state[0] += value));
        listeners.fire().accept(parse.apply("3"));
        int total = guarded.applyReadLocked(state -> state[0]);
        System.out.println(total);
    }
}
```

Expected output:

```text
3
```


The listener type must be an interface; registered listeners must be non-null. Duplicate policy is configurable, and callback failures follow the dispatch handler's policy. [src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java:L182-248](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L182-L248). Continue with the [functional callback guide](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/function.md), [locking visitor guide](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/concurrent-locks.md) and [listener guide](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/event.md).

<a id="chapter-6"></a>
# 6. Inspect runtime types and carry diagnostic context

<a id="task-6-1"></a>
## Distinguish JVM architecture from operating-system architecture


The arch package models processor bit architecture and type through [`Processor`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/arch/Processor.java#L24-L253). [`ArchUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ArchUtils.java#L33-L149) owns the architecture-name lookup table and offers current-JVM or explicit-name lookups. Its os.arch input describes the **JVM architecture**, not necessarily the host operating system. Handle null for an unsupported lookup value. [src/main/java/org/apache/commons/lang3/ArchUtils.java:L26-31](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ArchUtils.java#L26-L31), [src/main/java/org/apache/commons/lang3/ArchUtils.java:L67-89](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/ArchUtils.java#L67-L89).

Use a supplied name when decoding known runtime information and the no-argument operation when asking about this JVM. Neither operation proves the bitness of the host operating system.

<a id="task-6-2"></a>
## Separate member discovery, access and invocation failures


The reflect package raises the abstraction level of java.lang.reflect: [`ConstructorUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/ConstructorUtils.java#L42-L343), [`FieldUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/FieldUtils.java#L46-L929) and [`MethodUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L70-L1148) cover member operations; [`TypeUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/TypeUtils.java#L51-L2024), [`Typed`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/Typed.java#L28-L37) and [`TypeLiteral`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java#L77-L124) work with generic Type information. An anonymous TypeLiteral subclass captures a type parameter where a raw Class cannot represent it. [src/main/java/org/apache/commons/lang3/reflect/package-info.java:L1-26](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/package-info.java#L1-L26), [src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java:L26-80](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/TypeLiteral.java#L26-L80).

Use explicit parameter types when overload selection needs control. Distinguish a missing method, denied access and a target-method exception; they are not interchangeable failures. forceAccess is not a universal escape from module/security restrictions. [src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java:L904-974](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/reflect/MethodUtils.java#L904-L974).

<a id="task-6-3"></a>
## Attach useful values without discarding the cause


The exception package defines [`ExceptionContext`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ExceptionContext.java#L36-L103) and labeled context values alongside Throwable inspection helpers. Checked and runtime contexted exceptions delegate to a context object; [`DefaultExceptionContext`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/DefaultExceptionContext.java#L42-L150) stores label-value pairs. Its serialization depends on the stored values being serializable. [src/main/java/org/apache/commons/lang3/exception/DefaultExceptionContext.java:L31-63](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/DefaultExceptionContext.java#L31-L63).

```plantuml
@startuml
entity DefaultExceptionContext {
  contextValues : List<Pair<String,Object>>
}
entity ImmutablePair {
  left : String label
  right : Object value
}
DefaultExceptionContext o-- ImmutablePair : context entries
@enduml
```

This is an in-memory object relationship, not a persistence schema. [`ExceptionUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java#L45-L1127) walks cause chains, including loops, to find the root cause. [src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java:L303-329](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/exception/ExceptionUtils.java#L303-L329).

[Complete InspectInvocationFailure.java source](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/InspectInvocationFailure.java)

```java
import org.apache.commons.lang3.ArchUtils;
import org.apache.commons.lang3.arch.Processor;
import org.apache.commons.lang3.reflect.MethodUtils;
import org.apache.commons.lang3.exception.ContextedException;
import org.apache.commons.lang3.exception.ExceptionUtils;

public class InspectInvocationFailure {
    public static void main(String[] args) throws Exception {
        Processor processor = ArchUtils.getProcessor("x86_64");
        System.out.println(processor != null && processor.is64Bit());
        Object result = MethodUtils.invokeMethod("abc", "substring", 1);
        System.out.println(result);
        IllegalArgumentException cause = new IllegalArgumentException("bad row");
        ContextedException failure = new ContextedException("Import failed", cause);
        failure.addContextValue("row", 12);
        System.out.println(failure.getFirstContextValue("row"));
        System.out.println(ExceptionUtils.getRootCause(failure).getMessage());
    }
}
```

Expected output:

```text
true
bc
12
bad row
```


The architecture lookup is explicit and deterministic in this example. The contexted exception retains the original cause and separately records the row. Package details: [processor model](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/arch.md), [reflection contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/reflect.md), [failure context contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/exception.md).

<a id="chapter-7"></a>
# 7. Adapt stream sources and collect non-string values

<a id="task-7-1"></a>
## Choose the source adapter and collector independently


The stream package complements java.util.stream. [`Streams`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/Streams.java#L77-L854) adapts collections, iterables, iterators and enumerations; [`IntStreams`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/IntStreams.java#L29-L72) adds integer-stream helpers. [`LangCollectors`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L43-L218) includes joining collectors that accept Object elements instead of requiring CharSequence values. [src/main/java/org/apache/commons/lang3/stream/package-info.java:L1-29](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/package-info.java#L1-L29), [src/main/java/org/apache/commons/lang3/stream/LangCollectors.java:L136-156](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/LangCollectors.java#L136-L156).

Use the overload for the source you actually own. Then select a collector for the output and ordering you need:

[Complete JoinObjectValues.java source](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/JoinObjectValues.java)

```java
import org.apache.commons.lang3.stream.Streams;
import org.apache.commons.lang3.stream.LangCollectors;
import java.util.Arrays;

public class JoinObjectValues {
    public static void main(String[] args) throws Exception {
        String joined = Streams.of(Arrays.asList(1, 2, 3))
            .collect(LangCollectors.joining("-"));
        System.out.println(joined);
    }
}
```

Expected output:

```text
1-2-3
```


The example's result is a conventional JDK stream reduction. It does not need a failable pipeline simply because Lang supplied the source adapter.

<a id="task-7-2"></a>
## Treat pipeline termination as lifecycle state


Streams.FailableStream wraps a Stream and tracks termination while adapting callbacks through the function package. Terminal operations consume a pipeline; do not assume an instance can be reused after a result is produced. Check the exact operation's contract when mixing failable callbacks, parallel behavior and collectors. [src/main/java/org/apache/commons/lang3/stream/Streams.java:L167-236](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/stream/Streams.java#L167-L236).

For all source overloads and collector contracts, use the [stream package guide](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/stream.md) or [Streams API](https://commons.apache.org/proper/commons-lang/apidocs/org/apache/commons/lang3/stream/Streams.html). Root-package Streams is a deprecated compatibility facade, not the same declaration as the current stream-package class. [src/main/java/org/apache/commons/lang3/Streams.java:L50-80](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/Streams.java#L50-L80).

<a id="chapter-8"></a>
# 8. Control date output and measure elapsed work

<a id="task-8-1"></a>
## Make the locale and time zone part of the call


The time package contains date/calendar transformations, parser/printer contracts, duration utilities, time-zone helpers and elapsed-time measurement. [`FastDateFormat`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L91-L666) extends Format and implements [`DateParser`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/DateParser.java#L37-L125) and [`DatePrinter`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/DatePrinter.java#L36-L178); parser/printer components handle the work. Supply a pattern, locale and time zone for deterministic output. [src/main/java/org/apache/commons/lang3/time/FastDateFormat.java:L91-91](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L91-L91), [src/main/java/org/apache/commons/lang3/time/FastDateFormat.java:L304-315](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/FastDateFormat.java#L304-L315).

```plantuml
@startuml
class FastDateFormat
class Format
interface DateParser
interface DatePrinter
Format <|-- FastDateFormat
DateParser <|.. FastDateFormat
DatePrinter <|.. FastDateFormat
@enduml
```

Use [`DateUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/DateUtils.java#L65-L2042) for date transformations, [`DurationUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/DurationUtils.java#L41-L301) and [`DurationFormatUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/DurationFormatUtils.java#L92-L780) for duration operations. A formatter's immutable configuration and a stopwatch's changing measurement state are different ownership models. [src/main/java/org/apache/commons/lang3/time/package-info.java:L1-29](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/package-info.java#L1-L29).

<a id="task-8-2"></a>
## Observe stopwatch transitions without promising a duration


[`StopWatch`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/StopWatch.java#L74-L842) has start, stop, suspend/resume and reset constraints. Stopping an instance that is not running can throw; a measured duration is an observation of that run, not a stable expected number. [src/main/java/org/apache/commons/lang3/time/StopWatch.java:L742-768](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/StopWatch.java#L742-L768).

The recipe checks the sign of the elapsed Duration rather than fabricating a millisecond result:

[Complete FormatAndMeasure.java source](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/FormatAndMeasure.java)

```java
import org.apache.commons.lang3.time.FastDateFormat;
import org.apache.commons.lang3.time.StopWatch;
import java.util.Locale;
import java.util.TimeZone;

public class FormatAndMeasure {
    public static void main(String[] args) throws Exception {
        FastDateFormat format = FastDateFormat.getInstance(
            "yyyy-MM-dd", TimeZone.getTimeZone("GMT"), Locale.ROOT);
        StopWatch watch = StopWatch.createStarted();
        String formatted = format.format(0L);
        watch.stop();
        System.out.println(formatted);
        System.out.println(watch.getDuration().isNegative());
    }
}
```

Expected output:

```text
1970-01-01
false
```


For time-zone lookup, TimeZones.mapShortIDs defaults to true and maps ZoneId.SHORT_IDS on Java 25+. Set the property to false to disable that mapping. Defaults can therefore matter even when the underlying API accepts a short identifier. [src/main/java/org/apache/commons/lang3/time/TimeZones.java:L59-81](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/time/TimeZones.java#L59-L81). Reference: [date, duration and stopwatch guide](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/time.md).

<a id="chapter-9"></a>
# 9. Maintain legacy text code without choosing it for new work

<a id="task-9-1"></a>
## Separate substitution, translation and migration


The deprecated text package retains [`StrBuilder`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/StrBuilder.java#L85-L3086), [`StrTokenizer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/StrTokenizer.java#L96-L1114), lookups, matchers, substitution and formatting APIs. The deprecated text.translate package retains composable escaping/unescaping operations. Its [`CharSequenceTranslator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L38-L149) defines the sequence/Writer boundary; [`CodePointTranslator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/CodePointTranslator.java#L31-L62) supports code-point implementations and [`AggregateTranslator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/AggregateTranslator.java#L33-L63) combines translators.

Both package guides direct new work to [Apache Commons Text](https://commons.apache.org/proper/commons-text/). That is a migration destination, not a production dependency automatically supplied by Lang. [src/main/java/org/apache/commons/lang3/text/package-info.java:L1-35](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/package-info.java#L1-L35), [src/main/java/org/apache/commons/lang3/text/translate/package-info.java:L1-31](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/package-info.java#L1-L31), [pom.xml:L84-90](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L84-L90).

This compatibility example makes two independent policies visible: map-based variable substitution, then a single explicit ampersand mapping.

[Complete MaintainLegacyTranslation.java source](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/examples/MaintainLegacyTranslation.java)

```java
import org.apache.commons.lang3.text.StrSubstitutor;
import org.apache.commons.lang3.text.translate.LookupTranslator;
import java.util.Collections;

public class MaintainLegacyTranslation {
    public static void main(String[] args) throws Exception {
        String message = StrSubstitutor.replace("Hello ${name}",
            Collections.singletonMap("name", "A&B"));
        LookupTranslator ampersands =
            new LookupTranslator(new String[] {"&", "&amp;"});
        System.out.println(ampersands.translate(message));
    }
}
```

Expected output:

```text
Hello A&amp;B
```


The lookup is not a complete HTML/XML/JSON safety policy. Select the proper syntax-specific behavior when maintaining escaping code. Deprecation warnings are expected for these compatibility classes. Details: [legacy text guide](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/text.md), [legacy translation guide](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/text-translate.md).

<a id="task-9-2"></a>
## Choose randomness and deserialization trust explicitly


[`RandomUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/RandomUtils.java#L71-L477) and [`RandomStringUtils`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/RandomStringUtils.java#L81-L1080) support explicit generator policies. The distinction below comes from RandomUtils, not from assumptions about method names. [src/main/java/org/apache/commons/lang3/RandomUtils.java:L28-85](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/RandomUtils.java#L28-L85).

| Factory | Underlying generator policy | Security boundary |
|---|---|---|
| secure() | SecureRandom using the default algorithm | Secure generation |
| secureStrong() | SecureRandom.getInstanceStrong using configured providers/algorithms | JDK securerandom.strongAlgorithms affects selection |
| insecure() | ThreadLocalRandom.current | Not cryptographically secure, including when a secure seed is requested |

The repository security page records CVE-2025-48924 affecting Lang 2.0–2.6 and Lang3 versions before 3.18.0, with 3.18.0 named as the fix for long class-name input recursion. This is the checked-in advisory, not a comprehensive vulnerability inventory. [src/site/xdoc/security.xml:L38-60](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/xdoc/security.xml#L38-L60).

Use [Apache Commons security guidance](https://commons.apache.org/security.html) for private reporting and the project's [security page](https://commons.apache.org/proper/commons-lang/security.html) for component guidance. Serialization convenience does not establish an input trust boundary; the checked-in security page points to safe-deserialization guidance. [src/site/xdoc/security.xml:L13-36](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/xdoc/security.xml#L13-L36), [src/site/xdoc/security.xml:L87-90](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/xdoc/security.xml#L87-L90).

<a id="chapter-10"></a>
# 10. Navigate package responsibilities and extension boundaries

<a id="task-10-1"></a>
## Locate production code, tests and build policy


Commons Lang is one Maven library artifact, not a set of deployable services. Production Java is under src/main/java/org/apache/commons/lang3; mirrored test packages, fixtures and benchmarks are under src/test. Website material, release history and build policy live alongside the code rather than in a running service. [pom.xml:L22-30](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L22-L30), [pom.xml:L60-103](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L60-L103).

| Path | Responsibility |
|---|---|
| src/main/java | Production classes, interfaces, package Javadoc and doc-files |
| src/test/java, src/test/resources | JUnit tests, fixtures, benchmark sources and resources |
| src/site/xdoc, src/site/resources, src/site/site.xml | User/developer pages, site assets and navigation |
| src/conf, src/site/resources/checkstyle | Static-analysis configuration |
| src/changes, src/assembly | Release history/templates and distribution descriptors |
| .github/workflows | Maven CI and repository-analysis workflows |

The package guide describes simple static utility calls separately from interfaces and subclasses used for extension. Caller-owned wrappers/builders, initializers, streams and listener lists retain their own state; there is no central application state store. [src/main/java/org/apache/commons/lang3/package-info.java:L19-43](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/package-info.java#L19-L43).

<a id="task-10-2"></a>
## Choose an extension point at the smallest useful boundary


| Customization need | Boundary |
|---|---|
| Change which fields participate | Explicit builder append calls or reflective field annotations |
| Change how a diagnostic string looks | ToStringStyle |
| Defer object creation | ConcurrentInitializer contract or a supplied initializer builder |
| Execute under a lock | LockVisitor consumer/function callbacks |
| Carry a checked callback failure | Failable functional interface |
| Fan out local interface calls | EventListenerSupport proxy |
| Compose legacy escaping rules | CharSequenceTranslator implementations |

These are Java type-level extension points, not a discovered plugin registry. Source boundaries: [`ToStringStyle`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/builder/ToStringStyle.java#L75-L2614), [`ConcurrentInitializer`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/ConcurrentInitializer.java#L43-L45), [`LockingVisitors`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/concurrent/locks/LockingVisitors.java#L137-L706), [`FailableFunction`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/function/FailableFunction.java#L31-L111), [`EventListenerSupport`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/event/EventListenerSupport.java#L68-L364), [`CharSequenceTranslator`](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/main/java/org/apache/commons/lang3/text/translate/CharSequenceTranslator.java#L38-L149).

Package specifications linked in Chapter 12 identify incoming/outgoing imports, implementation-only types, configuration and complete public signatures. Import edges describe static dependencies; class hierarchy arrows describe actual superclass/interface relationships. Generic bounds such as E extends Exception do not add inheritance edges.

<a id="chapter-11"></a>
# 11. Build, test and diagnose configuration-dependent failures

<a id="task-11-1"></a>
## Run the phase you intend rather than the entire default goal


Use [Maven](https://maven.apache.org/) from the repository root. Packaging produces the jar under target; install makes the local artifact available to other Maven projects. [src/site/xdoc/building.xml:L27-30](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/xdoc/building.xml#L27-L30), [src/site/xdoc/building.xml:L46-55](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/xdoc/building.xml#L46-L55).

```bash
mvn package
mvn install
mvn test
mvn -Dtest=StringUtilsTest test
mvn javadoc:javadoc
```

A bare Maven invocation has a broader default goal: clean, verify, license checking, Checkstyle, binary compatibility, SpotBugs, PMD and Javadoc. Surefire includes `**/*Test.java`. [pom.xml:L179-193](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L179-L193), [pom.xml:L253-269](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L253-L269). The [building guide](https://commons.apache.org/proper/commons-lang/building.html) and [developer guide](https://commons.apache.org/proper/commons-lang/developerguide.html) are the public counterparts of checked-in website pages.

<a id="task-11-2"></a>
## Preserve the JVM flags selected for your JDK


| Profile | Trigger and effect |
|---|---|
| setup-checkout | Missing site-content; pre-site performs SVN website checkout/update |
| java8 | JDK 1.8; alternate SpotBugs filter and no final standalone default Javadoc goal |
| java9+ | JDK 9+; selected java.base packages opened for reflective tests |
| java15 | JDK 15 only; excludes the named parser regression test |
| java-21-up | JDK 21+; dynamic agent loading for Mockito tests |
| java-25-up | JDK 25+; specified JaCoCo class-ratio setting |
| benchmark | Explicit; compiles benchmarks and runs JMH during test, skipping regular tests |
| largeheap | Explicit; -Xmx1024m and test.large.heap=true |

Profile definitions: [pom.xml:L434-610](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L434-L610). Test argLine combines heapSize, extraArgs, systemProperties and agentArgs. Replacing the whole argument line can lose reflection/agent flags; preserve the composition when customizing it. These flags support tests, not a blanket application deployment requirement. [pom.xml:L117-127](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L117-L127), [pom.xml:L488-542](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L488-L542).

CI lists Linux, Windows and macOS with Java 8, 11, 17, 21, 25 and 27, plus an experimental Ubuntu 28-ea job. That is a workflow configuration, not a guarantee of passed runs. [.github/workflows/maven.yml:L27-59](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.github/workflows/maven.yml#L27-L59).

<a id="task-11-3"></a>
## Find the dependency or analysis rule that owns a failure


| Configuration | What it controls |
|---|---|
| [pom.xml:L60-103](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L60-L103) | Test dependencies: JUnit Jupiter, JUnit Pioneer, EasyMock 5.6.0, Mockito Inline, Commons Text and JMH |
| [pom.xml:L175-177](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L175-L177), [pom.xml:L229-240](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L229-L240) | Commons Text 1.15.0; Commons IO 2.22.0 as a Javadoc additional dependency |
| [src/conf/pmd-ruleset.xml:L1-27](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/conf/pmd-ruleset.xml#L1-L27), [src/conf/pmd-exclude.properties:L1-25](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/conf/pmd-exclude.properties#L1-L25) | PMD rules and failure exclusions |
| [src/conf/spotbugs-exclude-filter.xml:L1-246](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/conf/spotbugs-exclude-filter.xml#L1-L246), [src/conf/spotbugs-exclude-filter-java8-sb-4.8.6.xml:L1-247](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/conf/spotbugs-exclude-filter-java8-sb-4.8.6.xml#L1-L247) | SpotBugs exclusions, including the Java 8 alternative |
| [src/site/resources/checkstyle/checkstyle.xml:L1-97](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/resources/checkstyle/checkstyle.xml#L1-L97), [src/site/resources/checkstyle/checkstyle-suppressions.xml:L1-29](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/resources/checkstyle/checkstyle-suppressions.xml#L1-L29) | Checkstyle rules and suppressions |
| [src/conf/checkstyle/import-control.xml:L1-24](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/conf/checkstyle/import-control.xml#L1-L24) | Disallows java.sql and javax.sql imports |
| [src/test/resources/java.policy:L1-375](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/test/resources/java.policy#L1-L375) | Security-manager test policy; its POM execution is commented out |
| [src/assembly/bin.xml:L1-49](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/assembly/bin.xml#L1-L49), [src/assembly/src.xml:L1-46](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/assembly/src.xml#L1-L46) | Binary/source distribution contents |

The POM sets source encoding to ISO-8859-1 and report encoding to UTF-8. JaCoCo thresholds and compatibility settings are configured gates, not measured results. Most tool versions are inherited/property-managed; use the effective build configuration rather than inventing resolved versions. [pom.xml:L122-127](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L122-L127), [pom.xml:L158-174](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L158-L174).

Repository hosting, file handling and ignore settings live in [.asf.yaml:L1-53](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.asf.yaml#L1-L53), [.gitattributes:L1-24](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.gitattributes#L1-L24) and [.gitignore:L1-29](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.gitignore#L1-L29). Site navigation/release rendering use [src/site/site.xml:L1-50](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/site.xml#L1-L50) and [src/changes/release-notes.vm:L1-133](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/changes/release-notes.vm#L1-L133); security-analysis workflows are in [.github/workflows/codeql-analysis.yml:L1-86](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.github/workflows/codeql-analysis.yml#L1-L86), [.github/workflows/dependency-review.yml:L1-31](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.github/workflows/dependency-review.yml#L1-L31) and [.github/workflows/scorecards-analysis.yml:L1-69](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.github/workflows/scorecards-analysis.yml#L1-L69).

<a id="task-11-4"></a>
## Measure one operation and troubleshoot its actual policy


Select the benchmark matching the operation. Historical result files are not current performance guarantees. This command uses the existing join benchmark; the profile writes JMH JSON under target:

```bash
mvn -Pbenchmark -Dbenchmark=org.apache.commons.lang3.StringUtilsJoinBenchmark test
```

Sources: [pom.xml:L555-603](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L555-L603), [src/test/java/org/apache/commons/lang3/StringUtilsJoinBenchmark.java:L1-645](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/test/java/org/apache/commons/lang3/StringUtilsJoinBenchmark.java#L1-L645).

| Symptom | Next policy to inspect |
|---|---|
| A cached key keeps failing | Memoizer's failed-future retention and recalculate flag, Chapter 4 |
| An inaccessible field stops a builder | AbstractReflection.forceAccessible and JVM restrictions, Chapter 3 |
| Reflection tests fail after argument changes | java9+ profile and argLine composition |
| Date output differs by machine | Explicit locale/zone and short-ID mapping, Chapter 8 |
| A shared counter loses updates | Mutable-wrapper ownership or a locking/atomic alternative, Chapters 2 and 5 |
| Site generation needs SVN/network access | setup-checkout pre-site profile and the building guide |

For source changes, place regression tests in the matching package. Site generation requires online access according to the checked-in guide. [src/site/xdoc/building.xml:L46-55](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/xdoc/building.xml#L46-L55), [src/site/xdoc/developerguide.xml:L1-151](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/xdoc/developerguide.xml#L1-L151).

<a id="chapter-12"></a>
# 12. Find package specifications and exact overload contracts

<a id="task-12-1"></a>
## Use the package index to choose a focused specification


The table below is a **package index**: each row states a package's responsibility and links to its specification. It is not a per-type index. Each specification has Overview, Architecture, Public API, Dependencies, Configuration and Usage Examples sections; its Public API table lists individual types and links to declaration-level overload pages.

For an individual type by name, open the [type reference index](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/reference/index.md). It groups type entries under their real packages. Public methods, constructors, constants, nested public types and protected extension hooks appear on their declaring source type's reference page; inherited members remain at their declaring type.

| Package | Responsibility and specification |
|---|---|

| `org.apache.commons.lang3` | The root package adds reusable operations around strings, arrays, objects, enums, ranges, conversions, serialization, system information and Java runtime facilities. [Open package specification](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/core.md) |
| `org.apache.commons.lang3.arch` | Processor models bit architecture and processor type; the parent-package ArchUtils maps architecture names to Processor instances. [Open package specification](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/arch.md) |
| `org.apache.commons.lang3.builder` | Object-method builders help implement equals, hashCode, compareTo and toString, and produce structured field differences. [Open package specification](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/builder.md) |
| `org.apache.commons.lang3.compare` | ComparableUtils builds readable comparisons and predicates; ObjectToStringComparator orders objects by their string representations. [Open package specification](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/compare.md) |
| `org.apache.commons.lang3.concurrent` | This package extends JDK concurrency with initializers, background tasks, memoization, circuit breakers, futures, thread factories and timed acquisition. [Open package specification](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/concurrent.md) |
| `org.apache.commons.lang3.concurrent.locks` | Locking visitors associate an object with a JDK lock and invoke consumers or functions while holding read or write access. [Open package specification](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/concurrent-locks.md) |
| `org.apache.commons.lang3.event` | EventListenerSupport manages local listener registration and dispatch; EventUtils binds event methods to methods on a target object. [Open package specification](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/event.md) |
| `org.apache.commons.lang3.exception` | Contexted exceptions carry labeled diagnostic values; Throwable helpers inspect causes and unchecked adapters propagate failures at Java API boundaries. [Open package specification](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/exception.md) |
| `org.apache.commons.lang3.function` | Functional interfaces supplement the JDK's consumers, suppliers, predicates and functions, including primitive forms and declared failure types. [Open package specification](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/function.md) |
| `org.apache.commons.lang3.math` | NumberUtils supplies primitive conversions and general Number creation; Fraction represents rational arithmetic, while IEEE754rUtils supplies floating-point helpers. [Open package specification](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/math.md) |
| `org.apache.commons.lang3.mutable` | Mutable wraps a replaceable value; numeric, boolean and object implementations allow in-place updates without replacing the wrapper. [Open package specification](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/mutable.md) |
| `org.apache.commons.lang3.reflect` | Reflection utilities cover constructors, fields, methods, inheritance and generic Type relationships. Typed and TypeLiteral provide explicit type representations. [Open package specification](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/reflect.md) |
| `org.apache.commons.lang3.stream` | Streams adapts collections, iterables, iterators and enumerations; LangCollectors and IntStreams add collection and integer-stream helpers. [Open package specification](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/stream.md) |
| `org.apache.commons.lang3.text` | The deprecated text package retains builders, matchers, tokenizers, variable substitution and formatting for compatibility. [Open package specification](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/text.md) |
| `org.apache.commons.lang3.text.translate` | Deprecated translation classes combine character-sequence and code-point operations for escaping and unescaping. [Open package specification](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/text-translate.md) |
| `org.apache.commons.lang3.time` | The time package contains date/calendar manipulation, parser and printer interfaces, duration helpers, time-zone operations and elapsed-time measurement. [Open package specification](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/time.md) |
| `org.apache.commons.lang3.tuple` | Pair and Triple define tuple contracts with mutable and immutable implementations for two or three associated values. [Open package specification](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/tuple.md) |
| `org.apache.commons.lang3.util` | FluentBitSet wraps BitSet with chaining operations; IterableStringTokenizer adds Iterable access to StringTokenizer. [Open package specification](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/.opencode/guides/packages/util.md) |

<a id="task-12-2"></a>
## Use published resources without losing snapshot traceability


| Resource | Use it for |
|---|---|
| [Apache Commons Lang](https://commons.apache.org/proper/commons-lang/) | Project overview and distribution navigation |
| [Current API documentation](https://commons.apache.org/proper/commons-lang/apidocs/index.html) | Browsable published types and contracts |
| [Javadoc archive](https://javadoc.io/doc/org.apache.commons/commons-lang3) | Selecting a released API version |
| [Release history](https://commons.apache.org/proper/commons-lang/changes.html) | Release-level changes |
| [Apache Commons security](https://commons.apache.org/security.html) | Security reporting guidance |
| [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0) | License terms |

These resources are recorded by the project's POM/site material: [pom.xml:L45-45](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/pom.xml#L45-L45), [src/site/site.xml:L26-47](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/site.xml#L26-L47), [src/site/xdoc/security.xml:L13-36](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/xdoc/security.xml#L13-L36). The checked-in user guide also points to package Javadoc. [src/site/xdoc/userguide.xml:L27-32](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/xdoc/userguide.xml#L27-L32).

Exact implementation references in this handbook use absolute local file URIs with line coordinates, so moving a copy of the handbook to another directory inside this checkout does not change their base. A trusted local renderer/editor may be needed for file links. For readers outside this checkout, use the published API/archive and select the appropriate release rather than assuming snapshot line numbers match another version.

Lang 3 uses org.apache.commons.lang3 instead of the earlier Lang 2 namespace; the checked-in upgrade guide records migration details. [src/site/xdoc/upgradeto3_0.xml:L1-174](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/src/site/xdoc/upgradeto3_0.xml#L1-L174). Redistribution should retain [LICENSE.txt:L1-202](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/LICENSE.txt#L1-L202) and [NOTICE.txt:L1-5](file:///D:/VSOpenCode/C2D_skills/java-doc-test/commons-lang/NOTICE.txt#L1-L5).
