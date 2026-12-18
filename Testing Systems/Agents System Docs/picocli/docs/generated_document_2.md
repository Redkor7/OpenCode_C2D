# Table of contents

- [1. Start with the right version](#1-start-with-the-right-version)
    - [Choose a learning route](#choose-a-learning-route)
    - [Consult official documentation](#consult-official-documentation)
- [2. Run the greeting](#2-run-the-greeting)
    - [Compile existing sources](#compile-existing-sources)
    - [Read the command shape](#read-the-command-shape)
    - [Add a library dependency](#add-a-library-dependency)
- [3. Find modules and data flow](#3-find-modules-and-data-flow)
    - [Locate the owning project](#locate-the-owning-project)
    - [Follow dependencies inward](#follow-dependencies-inward)
    - [Track mutable command state](#track-mutable-command-state)
- [4. Parse and execute Java commands](#4-parse-and-execute-java-commands)
  - [Overview](#overview)
  - [Architecture](#architecture)
    - [Separate parsing from invocation](#separate-parsing-from-invocation)
    - [Reuse the model for help](#reuse-the-model-for-help)
  - [Public API](#public-api)
    - [Pick an invocation API](#pick-an-invocation-api)
    - [Define values and constraints](#define-values-and-constraints)
    - [Choose a narrow extension hook](#choose-a-narrow-extension-hook)
  - [Dependencies](#dependencies)
  - [Configuration](#configuration)
  - [Usage Examples](#usage-examples)
    - [Parse a dynamic option](#parse-a-dynamic-option)
- [5. Generate metadata and man pages](#5-generate-metadata-and-man-pages)
  - [Overview](#overview-1)
  - [Architecture](#architecture-1)
    - [Build metadata during compilation](#build-metadata-during-compilation)
  - [Public API](#public-api-1)
    - [Select the artifact API](#select-the-artifact-api)
  - [Dependencies](#dependencies-1)
  - [Configuration](#configuration-1)
  - [Usage Examples](#usage-examples-1)
    - [Enable the annotation processor](#enable-the-annotation-processor)
    - [Run the configured manual task](#run-the-configured-manual-task)
- [6. Write Groovy command scripts](#6-write-groovy-command-scripts)
  - [Overview](#overview-2)
  - [Architecture](#architecture-2)
  - [Public API](#public-api-2)
  - [Dependencies](#dependencies-2)
  - [Configuration](#configuration-2)
  - [Usage Examples](#usage-examples-2)
    - [Declare a field-backed script option](#declare-a-field-backed-script-option)
- [7. Connect JLine 2 completion](#7-connect-jline-2-completion)
  - [Overview](#overview-3)
  - [Architecture](#architecture-3)
  - [Public API](#public-api-3)
  - [Dependencies](#dependencies-3)
  - [Configuration](#configuration-3)
  - [Usage Examples](#usage-examples-3)
    - [Isolate adapter construction](#isolate-adapter-construction)
- [8. Connect JLine 3 commands](#8-connect-jline-3-commands)
  - [Overview](#overview-4)
  - [Architecture](#architecture-4)
  - [Public API](#public-api-4)
  - [Dependencies](#dependencies-4)
  - [Configuration](#configuration-4)
  - [Usage Examples](#usage-examples-4)
    - [Create a reader completer](#create-a-reader-completer)
- [9. Construct commands with Spring](#9-construct-commands-with-spring)
  - [Overview](#overview-5)
  - [Architecture](#architecture-5)
  - [Public API](#public-api-5)
  - [Dependencies](#dependencies-5)
  - [Configuration](#configuration-5)
  - [Usage Examples](#usage-examples-5)
    - [Use an existing context](#use-an-existing-context)
- [10. Find examples and test builds](#10-find-examples-and-test-builds)
    - [Select a focused demonstration](#select-a-focused-demonstration)
    - [Choose a test entry point](#choose-a-test-entry-point)
- [11. Build and configure the project](#11-build-and-configure-the-project)
    - [Separate tool and target compatibility](#separate-tool-and-target-compatibility)
    - [Keep build tasks focused](#keep-build-tasks-focused)
    - [Find the owning configuration](#find-the-owning-configuration)
    - [Scope dependencies by consumer](#scope-dependencies-by-consumer)
    - [Read JPMS packaging explicitly](#read-jpms-packaging-explicitly)
- [12. Troubleshoot parsing and completion](#12-troubleshoot-parsing-and-completion)
    - [Match the failure to its owner](#match-the-failure-to-its-owner)
    - [Generate a completion script](#generate-a-completion-script)
    - [Extend before replacing internals](#extend-before-replacing-internals)
- [13. Read source and reference contracts](#13-read-source-and-reference-contracts)
    - [Follow portable source citations](#follow-portable-source-citations)
    - [Keep coverage claims scoped](#keep-coverage-claims-scoped)

<a id="1-start-with-the-right-version"></a>
# 1. Start with the right version

Picocli parses command-line arguments into typed Java values. It can also invoke commands, render usage help and supply completion candidates. Applications can use annotations or build the same command model programmatically ([build.gradle:L25-28](https://github.com/remkop/picocli/blob/main/build.gradle#L25-L28), [src/main/java/picocli/CommandLine.java:L177-223](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L177-L223)).

| Version | Meaning | Source |
|---|---|---|
| **4.7.8-SNAPSHOT** | Picocli project version in this checkout. | [dependencies.gradle:L5-13](https://github.com/remkop/picocli/blob/main/dependencies.gradle#L5-L13) |
| **8.14** | Gradle tool distribution selected by the root wrapper. | [gradle/wrapper/gradle-wrapper.properties:L1-5](https://github.com/remkop/picocli/blob/main/gradle/wrapper/gradle-wrapper.properties#L1-L5) |
| **4.7.7** | Picocli artifact version used by the Java annotation-processing sample. | [picocli-examples/annotation-processing/example-gradle-project/build.gradle:L19-28](https://github.com/remkop/picocli/blob/main/picocli-examples/annotation-processing/example-gradle-project/build.gradle#L19-L28) |

The root Maven POM has older project metadata; it is not the current Gradle build's version authority ([pom.xml:L3-10](https://github.com/remkop/picocli/blob/main/pom.xml#L3-L10)).

<a id="choose-a-learning-route"></a>
### Choose a learning route

- **First command:** follow [Run the greeting](#2-run-the-greeting).
- **Java application:** learn the [core lifecycle](#4-parse-and-execute-java-commands).
- **Build tooling:** use [code generation](#5-generate-metadata-and-man-pages).
- **Interactive/script applications:** choose [Groovy](#6-write-groovy-command-scripts), [JLine 2](#7-connect-jline-2-completion), [JLine 3](#8-connect-jline-3-commands) or [Spring](#9-construct-commands-with-spring).
- **Exact signatures:** open the [Declared API reference](api_reference_iteration_3_pc_2.md); the guide emphasizes decisions rather than repeating every overload.

<a id="consult-official-documentation"></a>
### Consult official documentation

Use the [picocli user manual](https://picocli.info/) for usage topics, its [execution guide](https://picocli.info/#execute) for command invocation, and the [completion guide](https://picocli.info/autocomplete.html) for shell setup. These official links are also named in [src/main/java9/module-info.java:L27-48](https://github.com/remkop/picocli/blob/main/src/main/java9/module-info.java#L27-L48).

<a id="2-run-the-greeting"></a>
# 2. Run the greeting

<a id="compile-existing-sources"></a>
### Compile existing sources

Run these commands from the repository root with a JDK's `javac` and `java` on PATH. The inputs already exist; `.opencode/tmp/quickstart` is the output directory the commands create.

```powershell
New-Item -ItemType Directory -Force .opencode/tmp/quickstart | Out-Null
javac -encoding UTF-8 -d .opencode/tmp/quickstart src/main/java/picocli/CommandLine.java src/main/java/picocli/AutoComplete.java picocli-examples/src/main/java/picocli/examples/Greet.java
java -cp .opencode/tmp/quickstart picocli.examples.Greet --user Ada
```

The checked-in [Greet](https://github.com/remkop/picocli/blob/main/picocli-examples/src/main/java/picocli/examples/Greet.java#L23-L36) has one required option and prints `Hello, ` followed by its value. This example does not enable standard help options ([picocli-examples/src/main/java/picocli/examples/Greet.java:L23-35](https://github.com/remkop/picocli/blob/main/picocli-examples/src/main/java/picocli/examples/Greet.java#L23-L35)).

<a id="read-the-command-shape"></a>
### Read the command shape

This is a compact rendering of that **complete Java class**, with whitespace condensed; compile the existing source named above:

```java
package picocli.examples;
import picocli.CommandLine;
import picocli.CommandLine.Command;
import picocli.CommandLine.Option;
@Command(name = "Greet", header = "%n@|green Hello world demo|@")
public class Greet implements Runnable {
    @Option(names = {"-u", "--user"}, required = true, description = "The user name.")
    String userName;
    public void run() { System.out.println("Hello, " + userName); }
    public static void main(String... args) {
        new CommandLine(new Greet()).execute(args);
    }
}
```

The constructor inspects annotations. Execution binds values before invoking the Runnable body; ordinary execute returns a status rather than terminating the JVM ([src/main/java/picocli/CommandLine.java:L177-223](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L177-L223), [src/main/java/picocli/CommandLine.java:L2169-2195](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L2169-L2195)).

<a id="add-a-library-dependency"></a>
### Add a library dependency

For an existing Gradle Java project, this **dependency fragment** follows the sample's actual artifact version:

```groovy
dependencies {
    implementation 'info.picocli:picocli:4.7.7'
}
```

The checkout's snapshot version is separate from this sample coordinate. Select a version available in your configured repositories; see the full [sample build](https://github.com/remkop/picocli/blob/main/picocli-examples/annotation-processing/example-gradle-project/build.gradle#L1-L28).

<a id="3-find-modules-and-data-flow"></a>
# 3. Find modules and data flow

<a id="locate-the-owning-project"></a>
### Locate the owning project

| Directory | Role |
|---|---|
| `src/main/java/picocli/` | Core parser, model, execution, help and completion. |
| `src/main/java9/`, `src/test/` | JPMS descriptor source; core regression tests. |
| `picocli-codegen/` | Compiler models, native-image metadata and man-page generators. |
| `picocli-groovy/` | Script annotations, AST transform and base classes. |
| `picocli-shell-jline2/`, `picocli-shell-jline3/` | Separate terminal integrations. |
| `picocli-spring-boot-starter/` | Spring factory and Boot autoconfiguration resources. |
| `picocli-examples/` | Demonstrations and independent Gradle/Maven samples. |
| `picocli-tests-java8/`, `picocli-tests-java9plus/` | Java-specific test projects. |
| `picocli-codegen-tests-java9plus/` | Processor tests and test-source generators. |
| `picocli-tests-java567/`, `picocli-tests-jpms-modules/` | Independent legacy/JPMS test builds. |
| `gradle/`, `.github/` | Build, docs, release and automation configuration. |

Root module selection has Java-version guards ([settings.gradle:L1-26](https://github.com/remkop/picocli/blob/main/settings.gradle#L1-L26)). The JPMS fixture has separate app/app-it settings ([picocli-tests-jpms-modules/settings.gradle:L1-4](https://github.com/remkop/picocli/blob/main/picocli-tests-jpms-modules/settings.gradle#L1-L4)).

<a id="follow-dependencies-inward"></a>
### Follow dependencies inward

```plantuml
@startuml
component "Core: parser, model, execution, help" as Core
component AutoComplete
component Codegen
component Groovy
component "JLine 2" as J2
component "JLine 3" as J3
component Spring
AutoComplete --> Core
Codegen --> Core
Groovy --> Core
J2 --> AutoComplete
J3 --> AutoComplete
J3 --> Core
Spring --> Core
@enduml
```

The adapters depend on core; they are not services required to run the greeting. Their build files declare their framework dependencies.

<a id="track-mutable-command-state"></a>
### Track mutable command state

Annotations and builders create a command model. Parsing updates argument values; help and completion read that same model. Execution adds application results and a status ([src/main/java/picocli/CommandLine.java:L177-223](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L177-L223), [src/main/java/picocli/CommandLine.java:L1540-1555](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L1540-L1555), [src/main/java/picocli/CommandLine.java:L2169-2195](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L2169-L2195)).

```plantuml
@startuml
entity CommandSpec {
 name
 arguments
 subcommands
}
entity ArgSpec {
 type
 arity
 value
}
entity ParseResult {
 matched arguments
 subcommand
}
CommandSpec ||--o{ ArgSpec
ParseResult }o--|| CommandSpec
@enduml
```

These are in-memory relationships, not a database schema. Compiler processors construct metadata models from compiler elements rather than running application commands ([picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java:L195-234](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L195-L234)).

<a id="4-parse-and-execute-java-commands"></a>
# 4. Parse and execute Java commands

<a id="overview"></a>
## Overview

Use [CommandLine](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L148-L19329) for fixed, annotated command shapes or dynamic builder-created models. Choose parse-only when the host owns invocation; choose execute for the integrated help/error/execution lifecycle.

<a id="architecture"></a>
## Architecture

<a id="separate-parsing-from-invocation"></a>
### Separate parsing from invocation

```plantuml
@startuml
actor Caller
participant CommandLine
participant "Execution strategy" as Strategy
participant "User command" as User
Caller -> CommandLine : execute(args)
CommandLine -> CommandLine : clear results; parseArgs(args)
alt valid parse
    CommandLine -> Strategy : execute(ParseResult)
    Strategy -> User : run / call / annotated method
    Strategy --> CommandLine : exit code
else invalid input
    CommandLine -> CommandLine : parameter-exception handler
end
CommandLine --> Caller : int status
@enduml
```

The default [CommandLine.RunLast](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L2423-L2494) runs the last selected subcommand. [CommandLine.RunFirst](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L2337-L2384) and [CommandLine.RunAll](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L2500-L2561) change the invocation scope. Execution failures have a separate handler ([src/main/java/picocli/CommandLine.java:L2153-2195](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L2153-L2195)).

<a id="reuse-the-model-for-help"></a>
### Reuse the model for help

```plantuml
@startuml
class CommandLine
class CommandSpec
abstract class ArgSpec
class OptionSpec
class PositionalParamSpec
class UsageMessageSpec
class Help
CommandLine *-- CommandSpec
CommandSpec o-- ArgSpec
ArgSpec <|-- OptionSpec
ArgSpec <|-- PositionalParamSpec
CommandSpec *-- UsageMessageSpec
Help --> CommandSpec
@enduml
```

The private interpreter is internal machinery. Public model builders, strategy/factory interfaces and renderer callbacks are the extension boundaries ([src/main/java/picocli/CommandLine.java:L13397-13415](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L13397-L13415), [src/main/java/picocli/CommandLine.java:L15581-15630](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L15581-L15630)).

<a id="public-api"></a>
## Public API

<a id="pick-an-invocation-api"></a>
### Pick an invocation API

| Signature | Inputs and result |
|---|---|
| <code>public CommandLine(Object command)</code> | Accept an annotated object/class or an existing command model. [Code](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L198-L200) |
| <code>public ParseResult parseArgs(String... args)</code> | Populate values and return ParseResult; caller handles errors, help and invocation. [Code](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L1551-L1554) |
| <code>public int execute(String... args)</code> | Parse, handle help/errors and invoke the strategy; return an exit code. [Code](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L2169-L2191) |
| <code>public CommandSpec getCommandSpec()</code> | Return the shared model. [Code](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L266-L266) |
| <code>public CommandLine addSubcommand(String name, Object command)</code> | Register a named command; return this facade. [Code](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L356-L358) |

<a id="define-values-and-constraints"></a>
### Define values and constraints

| API family | Purpose |
|---|---|
| [CommandLine.Command](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L4545-L4892) | Name, subcommands, versions, help metadata and exit policy. |
| [CommandLine.Option](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L3708-L4142), [CommandLine.Parameters](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L4168-L4388) | Named options or indexed positionals, including type, arity, defaults and converters. |
| [CommandLine.ArgGroup](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L4934-L4966) | Exclusivity, multiplicity and group validation. |
| [CommandLine.Mixin](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L4469-L4476), [CommandLine.ParentCommand](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L4421-L4423) | Reused definitions and parent injection. |
| [CommandLine.Spec](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L4490-L4508), [CommandLine.Unmatched](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L4431-L4433) | Model injection and explicit unmatched-value collection. |
| [CommandLine.Model.CommandSpec](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L6251-L7583) | Programmatic options, positionals, groups and subcommands. |
| [CommandLine.ParseResult](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L12493-L13369) | Matched values and the selected subcommand chain. |
| [CommandLine.Help](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L15581-L18477), [CommandLine.Model.Messages](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L11663-L11816) | Usage rendering and resource-bundle messages. |

The [Declared API reference](api_reference_iteration_3_pc_2.md) gives overloads, builder attributes and annotation defaults.

<a id="choose-a-narrow-extension-hook"></a>
### Choose a narrow extension hook

| Hook | Input → result |
|---|---|
| [CommandLine.ITypeConverter](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L5005-L5020) | String → typed value; may throw conversion failure. |
| [CommandLine.IFactory](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L5594-L5603) | Class → constructed/looked-up instance; may throw. |
| [CommandLine.IDefaultValueProvider](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L5097-L5109) | Argument model → string default or null; normal conversion follows. |
| [CommandLine.IExecutionStrategy](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L1658-L1669) | ParseResult → status after selecting commands. |
| [CommandLine.IParameterExceptionHandler](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L1737-L1746) | Parse failure and original args → status. |
| [CommandLine.IExecutionExceptionHandler](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L1773-L1786) | Failure, failing command and top-level ParseResult → status. |
| [CommandLine.IExitCodeExceptionMapper](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L1230-L1236) | Throwable → status. |
| [CommandLine.IModelTransformer](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L5071-L5087) | Completed hierarchy → replacement/modified model before parsing. |

A [CommandLine.IParameterConsumer](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L5148-L5174) pops the argument stack and saves consumed values itself. A [CommandLine.IParameterPreprocessor](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L5222-L5296) returning true takes responsibility for the consumed argument or command; false resumes normal processing.

<a id="dependencies"></a>
## Dependencies

Core uses Java reflection, I/O, collections and conversion types. Root third-party dependency declarations are build/test support, not mandatory application frameworks ([build.gradle:L110-118](https://github.com/remkop/picocli/blob/main/build.gradle#L110-L118)). Integrations call the public facade rather than replacing the private interpreter.

<a id="configuration"></a>
## Configuration

Configure writers, converters, providers and handlers before invocation. Some setters propagate to registered subcommands; propagation is setter-specific ([src/main/java/picocli/CommandLine.java:L1367-1371](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L1367-L1371), [src/main/java/picocli/CommandLine.java:L1421-1448](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L1421-L1448), [src/main/java/picocli/CommandLine.java:L3394-3401](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L3394-L3401)).

| JVM property | Purpose |
|---|---|
| `picocli.usage.width` | Explicit width or AUTO; invalid values warn. [src/main/java/picocli/CommandLine.java:L7880-7915](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L7880-L7915) |
| `picocli.ansi` | ANSI policy plus automatic terminal/environment detection. [src/main/java/picocli/CommandLine.java:L18028-18065](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L18028-L18065) |
| `picocli.trace` | OFF, WARN, INFO or DEBUG tracing. [src/main/java/picocli/CommandLine.java:L18508-18537](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L18508-L18537) |

Standard help/version options must be enabled by the command. No mandatory environment variable is defined for ordinary parsing.

<a id="usage-examples"></a>
## Usage Examples

<a id="parse-a-dynamic-option"></a>
### Parse a dynamic option

This is a **complete example class** using the same builder API as the checked-in [dynamic-model demonstration](https://github.com/remkop/picocli/blob/main/picocli-examples/src/main/java/picocli/examples/programmatic/Demo.java#L8-L38).

Create a new file named `.opencode/tmp/scripts/InspectName.java` with:

```java
import picocli.CommandLine;
import picocli.CommandLine.Model.CommandSpec;
import picocli.CommandLine.Model.OptionSpec;
public class InspectName {
    public static void main(String[] args) {
        CommandSpec spec = CommandSpec.create().name("inspect");
        spec.addOption(OptionSpec.builder("--name").type(String.class).required(true).build());
        CommandLine.ParseResult parsed = new CommandLine(spec).parseArgs(args);
        String name = parsed.matchedOptionValue("--name", "unknown");
        System.out.println(name);
    }
}
```

After the greeting's core compilation, compile this **new file** and pass the required option:

```powershell
javac -encoding UTF-8 -cp .opencode/tmp/quickstart -d .opencode/tmp/quickstart .opencode/tmp/scripts/InspectName.java
java -cp .opencode/tmp/quickstart InspectName --name Ada
```

This parse-only example intentionally leaves parse failures to its caller. Use execute when the application needs the integrated error/help lifecycle.

<a id="5-generate-metadata-and-man-pages"></a>
# 5. Generate metadata and man pages

<a id="overview-1"></a>
## Overview

The codegen module has three jobs: extract compiler command models, generate native-image configuration and write AsciiDoc man pages. It is separate from ordinary runtime parsing.

<a id="architecture-1"></a>
## Architecture

<a id="build-metadata-during-compilation"></a>
### Build metadata during compilation

```plantuml
@startuml
start
:Validate annotations;
:Build commands, mixins, groups and arguments;
:Connect command model;
:Call handleCommands hook;
:Generate requested artifacts;
stop
@enduml
```

The processor uses compiler elements and type mirrors, not executable command instances ([picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java:L195-234](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L195-L234)).

The [NativeImageConfigGeneratorProcessor](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L16-L48) combines reflection, resource and proxy generators. JNI has a separate [JniConfigGenerator](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/JniConfigGenerator.java#L16-L105) standalone tool; it is not part of that processor's output set.

```plantuml
@startuml
component NativeImageConfigGeneratorProcessor as Processor
artifact "reflect-config.json" as Reflection
artifact "resource-config.json" as Resources
artifact "proxy-config.json" as Proxy
Processor --> Reflection
Processor --> Resources
Processor --> Proxy
@enduml
```

[ManPageGenerator](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L45-L813) writes AsciiDoc for non-hidden commands. Embedded mode starts from the root hierarchy; standalone mode accepts class names. Asciidoctor conversion is a separate step ([picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java:L36-70](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L36-L70)).

<a id="public-api-1"></a>
## Public API

<a id="select-the-artifact-api"></a>
### Select the artifact API

| Signature | Inputs and output |
|---|---|
| <code>protected abstract boolean handleCommands(Map&lt;Element, CommandSpec&gt; commands, Set&lt;? extends TypeElement&gt; annotations, RoundEnvironment roundEnv)</code> | Element→model map, annotation set and round environment → whether annotations are claimed. [Code](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L232-L234) |
| <code>public static String generateReflectionConfig(CommandSpec... specs) throws Exception</code> | Command models → reflection JSON; may throw Exception. [Code](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ReflectionConfigGenerator.java#L151-L157) |
| <code>public static String generateResourceConfig(CommandSpec[] specs, String[] bundles, String[] resourceRegex)</code> | Models, bundles and patterns → resource JSON. [Code](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ResourceConfigGenerator.java#L117-L126) |
| <code>public static String generateProxyConfig(CommandSpec[] specs, String[] interfaceClasses)</code> | Models and interface names → proxy JSON. [Code](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/DynamicProxyConfigGenerator.java#L116-L122) |
| <code>public static int generateManPage(File outdir, File customizablePagesDirectory, boolean[] verbosity, boolean overwriteCustomizablePages, CommandSpec... specs) throws IOException</code> | Directories, controls and models → page files and status; may throw IOException. [Code](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L260-L272) |

Standalone main methods, the single-page PrintWriter API, metadata holders and codegen utilities are indexed in the [Declared API reference](api_reference_iteration_3_pc_2.md). Package-private validation/type helpers remain implementation details.

<a id="dependencies-1"></a>
## Dependencies

The declared main dependency is the root picocli project ([picocli-codegen/build.gradle:L19-21](https://github.com/remkop/picocli/blob/main/picocli-codegen/build.gradle#L19-L21)). Compiler extraction uses JDK processing/model APIs. Asciidoctor belongs to the documentation build; metadata generation does not invoke a native-image compiler.

<a id="configuration-1"></a>
## Configuration

Processor discovery is registered in [picocli-codegen/src/main/resources/META-INF/services/javax.annotation.processing.Processor:L1-1](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/resources/META-INF/services/javax.annotation.processing.Processor#L1-L1).

| Processor option | Meaning |
|---|---|
| `project` | Subdirectory under `META-INF/native-image/picocli-generated/`. |
| `verbose` | Enable compile-time NOTE messages. |
| `disable.reflect.config`, `disable.resource.config`, `disable.proxy.config` | Disable an output when its key is present. |
| `other.resource.bundles`, `other.resource.patterns` | Extra comma-separated resource inputs. |
| `other.proxy.interfaces` | Extra proxy interfaces. |

Definitions: [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java:L1-48](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L1-L48), [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/AbstractGenerator.java:L1-77](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/AbstractGenerator.java#L1-L77), [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/ResourceConfigGen.java:L1-45](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/ResourceConfigGen.java#L1-L45), [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/ProxyConfigGen.java:L1-34](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/ProxyConfigGen.java#L1-L34).

Resource-bundle loading during processing defaults to off because bundles may be unavailable on the compiler classpath ([picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java:L176-187](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L176-L187)).

Man-page settings include output/template directories, verbosity and forced-template overwrite ([picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java:L122-172](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L122-L172)). Standalone native-image tools also expose output/custom-factory options; arities vary by tool.

<a id="usage-examples-1"></a>
## Usage Examples

<a id="enable-the-annotation-processor"></a>
### Enable the annotation processor

Add this **fragment** to an existing Gradle Java build. It follows the checked-in [sample](https://github.com/remkop/picocli/blob/main/picocli-examples/annotation-processing/example-gradle-project/build.gradle#L19-L28):

```groovy
dependencies {
    implementation 'info.picocli:picocli:4.7.7'
    annotationProcessor 'info.picocli:picocli-codegen:4.7.7'
}
compileJava {
    options.compilerArgs += ["-Aproject=${project.group}/${project.name}"]
}
```

<a id="run-the-configured-manual-task"></a>
### Run the configured manual task

From the repository root:

```powershell
.\\gradlew.bat :picocli-codegen:generateManpageAsciiDoc
```

This task generates pages for its explicitly listed classes, not arbitrary application commands ([picocli-codegen/build.gradle:L62-84](https://github.com/remkop/picocli/blob/main/picocli-codegen/build.gradle#L62-L84)). For an application-specific build, use the complete [Gradle sample](https://github.com/remkop/picocli/blob/main/picocli-examples/generate-man-pages/example-gradle-project/build.gradle#L1-L79) or [Maven sample](https://github.com/remkop/picocli/blob/main/picocli-examples/generate-man-pages/example-maven-project/pom.xml#L1-L129).

<a id="6-write-groovy-command-scripts"></a>
# 6. Write Groovy command scripts

<a id="overview-2"></a>
## Overview

Use [PicocliScript2](https://github.com/remkop/picocli/blob/main/picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java#L91-L97) for a script parsed through picocli's execution API. Option variables need Groovy Field so they become script fields. The older script/base-script pair remains available for compatibility ([picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java:L27-59](https://github.com/remkop/picocli/blob/main/picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java#L27-L59)).

<a id="architecture-2"></a>
## Architecture

```plantuml
@startuml
component PicocliScript2 as Annotation
component PicocliScriptASTTransformation as Transform
component PicocliBaseScript2 as Base
component CommandLine
Annotation --> Transform
Transform --> Base : select base and move body
Base --> CommandLine : execute(script arguments)
@enduml
```

The base obtains a command line, applies its before-parse hook, executes arguments and postprocesses results. Exceptions are wrapped as GroovyRuntimeException by default ([picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java:L156-207](https://github.com/remkop/picocli/blob/main/picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L156-L207)).

<a id="public-api-2"></a>
## Public API

| Extension point | Result |
|---|---|
| [Class<?> value()](https://github.com/remkop/picocli/blob/main/picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java#L96-L96) | Base-script class; defaults to PicocliBaseScript2. |
| [Object run()](https://github.com/remkop/picocli/blob/main/picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L156-L162) | Script lifecycle result. |
| [Object call()](https://github.com/remkop/picocli/blob/main/picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L95-L95) | Abstract script body method. |
| [afterExecution(](https://github.com/remkop/picocli/blob/main/picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L186-L191) | Postprocess command, status and exception into a result. |

Construction and parsing hooks, plus the older APIs, are in the [Declared API reference](api_reference_iteration_3_pc_2.md).

<a id="dependencies-2"></a>
## Dependencies

Depends on core and Groovy. The build declares Groovy as compile-only and adds Ivy for compiling Grab scripts ([picocli-groovy/build.gradle:L24-42](https://github.com/remkop/picocli/blob/main/picocli-groovy/build.gradle#L24-L42)). Central versions are Groovy 2.4.21 and Ivy 2.5.3 ([dependencies.gradle:L18-20](https://github.com/remkop/picocli/blob/main/dependencies.gradle#L18-L20)).

<a id="configuration-2"></a>
## Configuration

A custom base class can override parsing/result hooks. Process termination is an explicit application choice, not automatic base-script behavior ([picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java:L143-190](https://github.com/remkop/picocli/blob/main/picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L143-L190)).

<a id="usage-examples-2"></a>
## Usage Examples

<a id="declare-a-field-backed-script-option"></a>
### Declare a field-backed script option

This **complete Groovy script** adapts the annotation's own example ([picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java:L40-56](https://github.com/remkop/picocli/blob/main/picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java#L40-L56)). Supply core and the Groovy module on the script classpath:

```groovy
@Command(name = "repeat")
@PicocliScript2
import picocli.groovy.PicocliScript2
import picocli.CommandLine.Command
import picocli.CommandLine.Option
import groovy.transform.Field
@Option(names = "-x", description = "repetitions")
@Field int count
count.times { println "hi" }
```

The base parses the arguments before evaluating the body; the body does not call the parser again.

<a id="7-connect-jline-2-completion"></a>
# 7. Connect JLine 2 completion

<a id="overview-3"></a>
## Overview

[PicocliJLineCompleter](https://github.com/remkop/picocli/blob/main/picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L17-L55) adapts a command model to JLine 2's completion interface. The application still owns its reader and input loop.

<a id="architecture-3"></a>
## Architecture

```plantuml
@startuml
participant "JLine 2 reader" as Reader
participant PicocliJLineCompleter as Adapter
participant AutoComplete
Reader -> Adapter : complete(buffer, cursor, candidates)
Adapter -> Adapter : tokenize with whitespace delimiter
Adapter -> AutoComplete : model, tokens, positions, output list
AutoComplete --> Adapter : completion position
Adapter --> Reader : completion position
@enduml
```

The adapter tokenizes; the core engine generates candidates ([picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java:L42-54](https://github.com/remkop/picocli/blob/main/picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L42-L54)).

<a id="public-api-3"></a>
## Public API

| Signature | Contract |
|---|---|
| <code>public PicocliJLineCompleter(CommandSpec spec)</code> | Require a non-null command model. [Code](https://github.com/remkop/picocli/blob/main/picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L24-L27) |
| <code>public int complete(String buffer, int cursor, List&lt;CharSequence&gt; candidates)</code> | Populate candidates; return completion-relative position or -1. [Code](https://github.com/remkop/picocli/blob/main/picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L42-L54) |


<a id="dependencies-3"></a>
## Dependencies

Requires core plus `jline:jline:2.14.6`; it does not depend on the JLine 3 adapter ([picocli-shell-jline2/build.gradle:L9-12](https://github.com/remkop/picocli/blob/main/picocli-shell-jline2/build.gradle#L9-L12), [dependencies.gradle:L23-24](https://github.com/remkop/picocli/blob/main/dependencies.gradle#L23-L24)).

<a id="configuration-3"></a>
## Configuration

Construct with the same model the application parses, then install the returned Completer through the host reader's setup. Null models fail immediately; this class defines no environment-variable configuration ([picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java:L17-54](https://github.com/remkop/picocli/blob/main/picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L17-L54)).

<a id="usage-examples-3"></a>
## Usage Examples

<a id="isolate-adapter-construction"></a>
### Isolate adapter construction

This **complete utility class** needs core, JLine 2 and the adapter on its classpath. It is not a standalone shell:

```java
import jline.console.completer.Completer;
import picocli.CommandLine;
import picocli.shell.jline2.PicocliJLineCompleter;
public final class JLine2Completion {
    public static Completer forCommand(CommandLine command) {
        return new PicocliJLineCompleter(command.getCommandSpec());
    }
}
```

<a id="8-connect-jline-3-commands"></a>
# 8. Connect JLine 3 commands

<a id="overview-4"></a>
## Overview

Use [PicocliJLineCompleter](https://github.com/remkop/picocli/blob/main/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L21-L63) for LineReader completion. Add [PicocliCommands](https://github.com/remkop/picocli/blob/main/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L44-L339) when console integration also needs command discovery, descriptions and invocation.

<a id="architecture-4"></a>
## Architecture

```plantuml
@startuml
class PicocliJLineCompleter
class AutoComplete
interface CommandRegistry
class PicocliCommands
class CommandLine
PicocliJLineCompleter --> AutoComplete
CommandRegistry <|.. PicocliCommands
PicocliCommands --> CommandLine
@enduml
```

The simple adapter converts candidate strings to JLine Candidate objects. The registry has its own completer and skips hidden commands/options ([picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java:L48-62](https://github.com/remkop/picocli/blob/main/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L48-L62), [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L163-203](https://github.com/remkop/picocli/blob/main/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L163-L203)).

<a id="public-api-4"></a>
## Public API

| Entry point | Inputs and result |
|---|---|
| [PicocliJLineCompleter(CommandSpec spec)](https://github.com/remkop/picocli/blob/main/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L28-L31) | Non-null model. |
| [void complete(](https://github.com/remkop/picocli/blob/main/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L48-L62) | Reader, parsed line and output list → appended candidates. |
| [PicocliCommands(CommandLine cmd)](https://github.com/remkop/picocli/blob/main/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L134-L142) | Root command → registry of its subcommands. |
| [compileCompleters()](https://github.com/remkop/picocli/blob/main/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L154-L161) | Return SystemCompleter. |
| [commandDescription(List<String> args)](https://github.com/remkop/picocli/blob/main/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L244-L273) | Return description, or null if unmatched. |
| [invoke(CommandRegistry.CommandSession session](https://github.com/remkop/picocli/blob/main/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L286-L293) | Convert object args to strings, execute and return ParseResult. |
| [execute(CommandRegistry.CommandSession session](https://github.com/remkop/picocli/blob/main/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L296-L302) | Legacy compatibility method; execute and return null. |

Names, aliases, descriptions and factory-chaining overloads are in the [Declared API reference](api_reference_iteration_3_pc_2.md).

<a id="dependencies-4"></a>
## Dependencies

Requires core and JLine reader/console 3.29.0. This module targets Java 8 bytecode ([picocli-shell-jline3/build.gradle:L10-19](https://github.com/remkop/picocli/blob/main/picocli-shell-jline3/build.gradle#L10-L19), [dependencies.gradle:L24-24](https://github.com/remkop/picocli/blob/main/dependencies.gradle#L24-L24)).

<a id="configuration-4"></a>
## Configuration

Set up subcommands before creating the registry. The cls/clear helper needs a Terminal supplied through PicocliCommandsFactory; without one, clearing is a no-op ([picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L65-127](https://github.com/remkop/picocli/blob/main/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L65-L127)). Reader/terminal lifecycle stays in the application.

<a id="usage-examples-4"></a>
## Usage Examples

<a id="create-a-reader-completer"></a>
### Create a reader completer

This **complete utility class** requires core and the JLine 3 module dependencies:

```java
import org.jline.reader.Completer;
import picocli.CommandLine;
import picocli.shell.jline3.PicocliJLineCompleter;
public final class JLine3Completion {
    public static Completer forCommand(CommandLine command) {
        return new PicocliJLineCompleter(command.getCommandSpec());
    }
}
```

<a id="9-construct-commands-with-spring"></a>
# 9. Construct commands with Spring

<a id="overview-5"></a>
## Overview

[PicocliSpringFactory](https://github.com/remkop/picocli/blob/main/picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L19-L68) obtains command/helper instances through ApplicationContext. Boot registers conditional factory beans; it does not automatically execute every command bean ([picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java:L16-31](https://github.com/remkop/picocli/blob/main/picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L16-L31)).

<a id="architecture-5"></a>
## Architecture

```plantuml
@startuml
start
:Try context.getBean(requested class);
if (lookup failed?) then (yes)
    :Try autowire-capable createBean;
endif
if (Spring construction failed?) then (yes)
    :Log and invoke fallback factory;
endif
:Return instance;
stop
@enduml
```

Lookup, Spring creation and fallback are separate stages. Context and fallback must be non-null; fallback construction may throw ([picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java:L31-67](https://github.com/remkop/picocli/blob/main/picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L31-L67)).

<a id="public-api-5"></a>
## Public API

| Signature | Contract |
|---|---|
| <code>public PicocliSpringFactory(ApplicationContext applicationContext)</code> | Use the context and default picocli fallback. [Code](https://github.com/remkop/picocli/blob/main/picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L31-L33) |
| <code>public PicocliSpringFactory(ApplicationContext applicationContext, CommandLine.IFactory fallbackFactory)</code> | Use an explicit fallback. [Code](https://github.com/remkop/picocli/blob/main/picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L44-L47) |
| <code>public &lt;K&gt; K create(Class&lt;K&gt; clazz) throws Exception</code> | Class → existing/new/fallback instance; may throw. [Code](https://github.com/remkop/picocli/blob/main/picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L49-L59) |


<a id="dependencies-5"></a>
## Dependencies

Requires core and Spring. The build selects Boot 3.1.2 on Java 17+, otherwise Boot 2.7.12 ([picocli-spring-boot-starter/build.gradle:L11-78](https://github.com/remkop/picocli/blob/main/picocli-spring-boot-starter/build.gradle#L11-L78), [dependencies.gradle:L28-28](https://github.com/remkop/picocli/blob/main/dependencies.gradle#L28-L28)).

<a id="configuration-5"></a>
## Configuration

Autoconfiguration has missing-bean conditions and a primary IFactory bean ([picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java:L16-31](https://github.com/remkop/picocli/blob/main/picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L16-L31)).

Registration resources are [picocli-spring-boot-starter/src/main/resources/META-INF/spring.factories:L1-1](https://github.com/remkop/picocli/blob/main/picocli-spring-boot-starter/src/main/resources/META-INF/spring.factories#L1-L1) and [picocli-spring-boot-starter/src/main/resources/META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports:L1-1](https://github.com/remkop/picocli/blob/main/picocli-spring-boot-starter/src/main/resources/META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports#L1-L1). The configuration defines no application-property prefix.

<a id="usage-examples-5"></a>
## Usage Examples

<a id="use-an-existing-context"></a>
### Use an existing context

This **complete utility class** assumes the host already manages the Spring context. It requires the starter dependencies, not a new Boot launcher:

```java
import org.springframework.context.ApplicationContext;
import picocli.CommandLine;
import picocli.spring.PicocliSpringFactory;
public final class SpringCommands {
    public static int execute(ApplicationContext context, Object command, String... args) {
        return new CommandLine(command, new PicocliSpringFactory(context)).execute(args);
    }
}
```

The host decides what to do with the returned status.

<a id="10-find-examples-and-test-builds"></a>
# 10. Find examples and test builds

<a id="select-a-focused-demonstration"></a>
### Select a focused demonstration

The examples project contains demonstrations, not one reusable application API.

| Task | Existing source |
|---|---|
| Required option and execution | [picocli-examples/src/main/java/picocli/examples/Greet.java:L16-36](https://github.com/remkop/picocli/blob/main/picocli-examples/src/main/java/picocli/examples/Greet.java#L16-L36) |
| Runtime-defined command model | [picocli-examples/src/main/java/picocli/examples/programmatic/Demo.java:L1-38](https://github.com/remkop/picocli/blob/main/picocli-examples/src/main/java/picocli/examples/programmatic/Demo.java#L1-L38) |
| Mutually exclusive arguments | [picocli-examples/src/main/java/picocli/examples/arggroup/MutuallyExclusiveOptionsDemo.java:L1-45](https://github.com/remkop/picocli/blob/main/picocli-examples/src/main/java/picocli/examples/arggroup/MutuallyExclusiveOptionsDemo.java#L1-L45) |
| Custom conversion | [picocli-examples/src/main/java/picocli/examples/typeconverter/InetSocketAddressConverterDemo.java:L1-47](https://github.com/remkop/picocli/blob/main/picocli-examples/src/main/java/picocli/examples/typeconverter/InetSocketAddressConverterDemo.java#L1-L47) |
| Nested subcommands | [picocli-examples/src/main/java/picocli/examples/subcommands/SubcommandDemo.java:L1-70](https://github.com/remkop/picocli/blob/main/picocli-examples/src/main/java/picocli/examples/subcommands/SubcommandDemo.java#L1-L70) |
| Property-backed defaults | [picocli-examples/src/main/java/picocli/examples/defaultprovider/PropertiesDefaultProvider.java:L1-200](https://github.com/remkop/picocli/blob/main/picocli-examples/src/main/java/picocli/examples/defaultprovider/PropertiesDefaultProvider.java#L1-L200) |
| Parse-result inspection | [picocli-examples/src/main/java/picocli/examples/parseresult/ParseResultDemo.java:L1-52](https://github.com/remkop/picocli/blob/main/picocli-examples/src/main/java/picocli/examples/parseresult/ParseResultDemo.java#L1-L52) |
| Interactive password | [picocli-examples/src/main/java/picocli/examples/interactive/PasswordDemo.java:L1-46](https://github.com/remkop/picocli/blob/main/picocli-examples/src/main/java/picocli/examples/interactive/PasswordDemo.java#L1-L46) |
| Localization | [picocli-examples/src/main/java/picocli/examples/i18n/I18NDemo.java:L1-34](https://github.com/remkop/picocli/blob/main/picocli-examples/src/main/java/picocli/examples/i18n/I18NDemo.java#L1-L34) |
| Custom help section | [picocli-examples/src/main/java/picocli/examples/customhelp/EnvironmentVariablesSection.java:L1-100](https://github.com/remkop/picocli/blob/main/picocli-examples/src/main/java/picocli/examples/customhelp/EnvironmentVariablesSection.java#L1-L100) |

Example-only logging, language and validation dependencies belong to [picocli-examples/build.gradle:L1-101](https://github.com/remkop/picocli/blob/main/picocli-examples/build.gradle#L1-L101), not mandatory core runtime setup.

<a id="choose-a-test-entry-point"></a>
### Choose a test entry point

Root settings include selected Java-specific projects conditionally ([settings.gradle:L1-26](https://github.com/remkop/picocli/blob/main/settings.gradle#L1-L26)). The legacy and JPMS fixtures have independent builds; CI enters the legacy directory explicitly ([.github/workflows/ci.yml:L150-156](https://github.com/remkop/picocli/blob/main/.github/workflows/ci.yml#L150-L156)).

From the root, run core tests or the included Java-8 test project:

```powershell
.\\gradlew.bat test
.\\gradlew.bat :picocli-tests-java8:test
```

CI's Java/OS matrix includes allowed-to-fail combinations; configured jobs are not test-pass guarantees ([.github/workflows/ci.yml:L9-18](https://github.com/remkop/picocli/blob/main/.github/workflows/ci.yml#L9-L18)).

<a id="11-build-and-configure-the-project"></a>
# 11. Build and configure the project

<a id="separate-tool-and-target-compatibility"></a>
### Separate tool and target compatibility

The root wrapper uses **Gradle 8.14**. The project it builds is **picocli 4.7.8-SNAPSHOT** ([gradle/wrapper/gradle-wrapper.properties:L1-5](https://github.com/remkop/picocli/blob/main/gradle/wrapper/gradle-wrapper.properties#L1-L5), [dependencies.gradle:L5-13](https://github.com/remkop/picocli/blob/main/dependencies.gradle#L5-L13)).

Root compilation targets Java 8 on Java 9+ and enables Error Prone on Java 17+. Older source/target declarations do not establish which JDK can run the current wrapper ([build.gradle:L69-96](https://github.com/remkop/picocli/blob/main/build.gradle#L69-L96)).

| Project | Declared target behavior |
|---|---|
| Core | Java 5 on older build JDKs; Java 8 on Java 9+. |
| Codegen | Java 6 on older build JDKs; Java 8 on Java 9+. |
| JLine 3 | Java 8. |
| Spring starter | Java 17/Boot 3 versus Java 8/Boot 2 path. |

See [build.gradle:L86-94](https://github.com/remkop/picocli/blob/main/build.gradle#L86-L94), [picocli-codegen/build.gradle:L10-17](https://github.com/remkop/picocli/blob/main/picocli-codegen/build.gradle#L10-L17), [picocli-shell-jline3/build.gradle:L10-19](https://github.com/remkop/picocli/blob/main/picocli-shell-jline3/build.gradle#L10-L19) and [picocli-spring-boot-starter/build.gradle:L11-78](https://github.com/remkop/picocli/blob/main/picocli-spring-boot-starter/build.gradle#L11-L78).

<a id="keep-build-tasks-focused"></a>
### Keep build tasks focused

From the root:

```powershell
.\\gradlew.bat classes
.\\gradlew.bat test
.\\gradlew.bat javadoc
```

Use `./gradlew` on Unix. Javadoc depends on Asciidoctor and refers to documentation inputs beyond core Java compilation ([gradle/docs.gradle:L30-64](https://github.com/remkop/picocli/blob/main/gradle/docs.gradle#L30-L64)).

<a id="find-the-owning-configuration"></a>
### Find the owning configuration

This is a selected build/automation map, not an inventory of every fixture or localized bundle.

| File | Responsibility |
|---|---|
| [settings.gradle:L1-26](https://github.com/remkop/picocli/blob/main/settings.gradle#L1-L26), [build.gradle:L1-228](https://github.com/remkop/picocli/blob/main/build.gradle#L1-L228) | Module guards; compilation, tests and plugin setup. |
| [dependencies.gradle:L1-64](https://github.com/remkop/picocli/blob/main/dependencies.gradle#L1-L64) | Picocli version and central dependency coordinates. |
| [gradle/wrapper/gradle-wrapper.properties:L1-5](https://github.com/remkop/picocli/blob/main/gradle/wrapper/gradle-wrapper.properties#L1-L5) | Gradle distribution. |
| [gradle/docs.gradle:L1-64](https://github.com/remkop/picocli/blob/main/gradle/docs.gradle#L1-L64), [gradle/modular-javadoc.gradle:L1-125](https://github.com/remkop/picocli/blob/main/gradle/modular-javadoc.gradle#L1-L125) | Documentation sources/options and alternative modular Javadoc setup. |
| [gradle/jacoco.gradle:L1-24](https://github.com/remkop/picocli/blob/main/gradle/jacoco.gradle#L1-L24) | Conditional coverage setup. |
| [gradle/publish-mavencentral.gradle:L1-85](https://github.com/remkop/picocli/blob/main/gradle/publish-mavencentral.gradle#L1-L85) | Publications, attached artifacts and local staging. |
| [gradle/release-tasks.gradle:L1-245](https://github.com/remkop/picocli/blob/main/gradle/release-tasks.gradle#L1-L245) | Version/release maintenance. |
| [bnd.bnd:L1-3](https://github.com/remkop/picocli/blob/main/bnd.bnd#L1-L3) | OSGi package metadata. |
| [.editorconfig:L1-11](https://github.com/remkop/picocli/blob/main/.editorconfig#L1-L11), [.gitattributes:L1-42](https://github.com/remkop/picocli/blob/main/.gitattributes#L1-L42), [.gitignore:L1-19](https://github.com/remkop/picocli/blob/main/.gitignore#L1-L19) | Text conventions and ignored outputs. |
| [logging.properties:L1-59](https://github.com/remkop/picocli/blob/main/logging.properties#L1-L59), [_config.yml:L1-1](https://github.com/remkop/picocli/blob/main/_config.yml#L1-L1) | Java logging; Jekyll theme. |
| [.github/workflows/ci.yml:L1-157](https://github.com/remkop/picocli/blob/main/.github/workflows/ci.yml#L1-L157) | Java/OS build matrix. |
| [.github/workflows/codeql-analysis.yml:L1-87](https://github.com/remkop/picocli/blob/main/.github/workflows/codeql-analysis.yml#L1-L87), [.github/workflows/scorecards-analysis.yml:L1-64](https://github.com/remkop/picocli/blob/main/.github/workflows/scorecards-analysis.yml#L1-L64) | Security automation. |

The [picocli-examples/annotation-processing/example-gradle-project-kotlin-graal-nativeimage/settings.gradle](https://github.com/remkop/picocli/blob/main/picocli-examples/annotation-processing/example-gradle-project-kotlin-graal-nativeimage/settings.gradle) file is empty: no settings directives or line coordinates exist there. YAML compiler fixtures and Kotlin localized bundles are project-local test/example resources.

<a id="scope-dependencies-by-consumer"></a>
### Scope dependencies by consumer

Core has no mandatory third-party runtime framework. Groovy, JLine and Spring belong to their adapters. JUnit/Hamcrest and helpers support tests; Asciidoctor, Bnd, Beryx, Error Prone and release plugins support the build ([build.gradle:L3-23](https://github.com/remkop/picocli/blob/main/build.gradle#L3-L23), [build.gradle:L69-118](https://github.com/remkop/picocli/blob/main/build.gradle#L69-L118)).

The exact coordinate map, including optional examples, is in [dependencies.gradle:L15-63](https://github.com/remkop/picocli/blob/main/dependencies.gradle#L15-L63). Publication tasks attach source/test/Javadoc artifacts and stage Maven output; they are not smoke-test commands ([gradle/publish-mavencentral.gradle:L6-32](https://github.com/remkop/picocli/blob/main/gradle/publish-mavencentral.gradle#L6-L32), [gradle/publish-mavencentral.gradle:L38-84](https://github.com/remkop/picocli/blob/main/gradle/publish-mavencentral.gradle#L38-L84)).

<a id="read-jpms-packaging-explicitly"></a>
### Read JPMS packaging explicitly

The core descriptor exports picocli and statically requires java.sql ([src/main/java9/module-info.java:L79-82](https://github.com/remkop/picocli/blob/main/src/main/java9/module-info.java#L79-L82)). Gradle's module setup includes `neverCompileModuleInfo = true`; a descriptor source file does not mean every build compiles it ([build.gradle:L149-155](https://github.com/remkop/picocli/blob/main/build.gradle#L149-L155)).

Legacy language-level IDE configurations may need to exclude `src/main/java9`, as its comments explain ([src/main/java9/module-info.java:L17-25](https://github.com/remkop/picocli/blob/main/src/main/java9/module-info.java#L17-L25)).

<a id="12-troubleshoot-parsing-and-completion"></a>
# 12. Troubleshoot parsing and completion

<a id="match-the-failure-to-its-owner"></a>
### Match the failure to its owner

| Symptom | Action |
|---|---|
| Invalid arguments do not run the command | Use the parameter-exception handler, or own the parse-only flow. [src/main/java/picocli/CommandLine.java:L1540-1555](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L1540-L1555), [src/main/java/picocli/CommandLine.java:L2169-2195](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L2169-L2195) |
| Command exception prints a stack trace | Set the execution-exception handler or exception/status mapper. [src/main/java/picocli/CommandLine.java:L2113-2131](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L2113-L2131) |
| Parent command does not run | Check the default RunLast strategy before changing command code. [src/main/java/picocli/CommandLine.java:L2153-2156](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L2153-L2156) |
| Help colors/width differ | Inspect ANSI and width configuration before replacing renderers. [src/main/java/picocli/CommandLine.java:L7880-7915](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L7880-L7915), [src/main/java/picocli/CommandLine.java:L18028-18065](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L18028-L18065) |
| Existing completion file is refused | Change output or explicitly request force; codes 2/3 identify existing command/completion scripts. [src/main/java/picocli/AutoComplete.java:L188-205](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/AutoComplete.java#L188-L205) |
| Completion main does not exit | Its system-exit properties explicitly control JVM termination. [src/main/java/picocli/AutoComplete.java:L84-100](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/AutoComplete.java#L84-L100) |
| Groovy Grab compilation lacks Ivy | Use the module's GroovyCompile classpath setup. [picocli-groovy/build.gradle:L24-42](https://github.com/remkop/picocli/blob/main/picocli-groovy/build.gradle#L24-L42) |
| Compiler cannot load a bundle | Bundle loading defaults off; enabling it requires compiler-classpath availability. [picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java:L176-187](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L176-L187) |
| Documentation inputs are missing | Check docs/overview paths, not the argument parser. [gradle/docs.gradle:L30-64](https://github.com/remkop/picocli/blob/main/gradle/docs.gradle#L30-L64) |
| Exit tests fail on newer JDKs | Inspect the security-manager allowance, limited to Java 18–23. [build.gradle:L207-213](https://github.com/remkop/picocli/blob/main/build.gradle#L207-L213) |

<a id="generate-a-completion-script"></a>
### Generate a completion script

After the greeting compilation, this command uses the existing command class. The completion script path is a **new output**, not an input file:

```powershell
java -cp .opencode/tmp/quickstart picocli.AutoComplete --completionScript=.opencode/tmp/Greet_completion picocli.examples.Greet
```

[AutoComplete](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/AutoComplete.java#L53-L1052) loads and instantiates the command class. Its CLI supports factory, name, output, optional command-script and force settings ([src/main/java/picocli/AutoComplete.java:L105-173](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/AutoComplete.java#L105-L173)). The embedded [AutoComplete.GenerateCompletion](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/AutoComplete.java#L220-L244) emits Bash/ZSH completion for the root command.

The candidate API, [int complete(](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/AutoComplete.java#L892-L957), accepts a model, tokens, cursor positions and output list, then returns a completion position. JLine adapters call this engine; it does not own a shell loop.

For shell installation, follow the [official completion guide](https://picocli.info/autocomplete.html).

<a id="extend-before-replacing-internals"></a>
### Extend before replacing internals

Prefer converters for one value, providers for defaults, factories for construction and strategies for invocation. Renderers customize help without changing parser behavior; their contracts are in the [Declared API reference](api_reference_iteration_3_pc_2.md).

Parsing mutates values and execute clears previous execution results ([src/main/java/picocli/CommandLine.java:L191-193](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L191-L193), [src/main/java/picocli/CommandLine.java:L2169-2174](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L2169-L2174)). Do not infer immutability or a general thread-safety guarantee from the facade.

<a id="13-read-source-and-reference-contracts"></a>
# 13. Read source and reference contracts

<a id="follow-portable-source-citations"></a>
### Follow portable source citations

Code citations display repository paths and line ranges and link to the upstream main branch. The repository's SCM metadata names that upstream ([pom.xml:L28-31](https://github.com/remkop/picocli/blob/main/pom.xml#L28-L31)). Hosted source links are navigation aids; main is not a revision pin.

Use the [Declared API reference](api_reference_iteration_3_pc_2.md) for declared public/protected interfaces, including annotation attributes, enum constants and builder overloads. It excludes inherited Java/framework members and demonstration/test APIs.

<a id="keep-coverage-claims-scoped"></a>
### Keep coverage claims scoped

The saved review's extraction scope is the root `picocli` package: its two returned top-level classes are CommandLine and AutoComplete. That core-only coverage result does not establish optional-module, nested-type or whole-repository completeness.

The component chapters provide source-backed integration guidance separately from that metric. Detailed scope is recorded in the supplied quality reports; there is no all-module coverage claim here.
