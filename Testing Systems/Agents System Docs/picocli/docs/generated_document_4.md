# Picocli repository documentation

## Table of contents

- [1. Purpose and repository map](#1-purpose-and-repository-map)
- [2. Installation and executable quickstart](#2-installation-and-executable-quickstart)
- [3. Core command definitions, parsing and help](#3-core-command-definitions-parsing-and-help)
  - [Overview](#overview)
  - [Architecture](#architecture)
  - [Public API](#public-api)
  - [Dependencies](#dependencies)
  - [Configuration](#configuration)
  - [Usage Examples](#usage-examples)
- [4. Task recipes and API navigation](#4-task-recipes-and-api-navigation)
  - [Parse values without confusing results and exit status](#parse-values-without-confusing-results-and-exit-status)
  - [Load command-specific defaults from a properties file](#load-command-specific-defaults-from-a-properties-file)
  - [Share parent settings and capture pass-through arguments](#share-parent-settings-and-capture-pass-through-arguments)
  - [Build a command model without annotations](#build-a-command-model-without-annotations)
  - [Find detailed signatures without reading a declaration dump](#find-detailed-signatures-without-reading-a-declaration-dump)
- [5. Completion generation](#5-completion-generation)
  - [Overview](#overview-1)
  - [Architecture](#architecture-1)
  - [Public API](#public-api-1)
  - [Dependencies](#dependencies-1)
  - [Configuration](#configuration-1)
  - [Usage Examples](#usage-examples-1)
- [6. Code generation and annotation processing](#6-code-generation-and-annotation-processing)
  - [Overview](#overview-2)
  - [Architecture](#architecture-2)
  - [Public API](#public-api-2)
  - [Dependencies](#dependencies-2)
  - [Configuration](#configuration-2)
  - [Usage Examples](#usage-examples-2)
- [7. Groovy script integration](#7-groovy-script-integration)
  - [Overview](#overview-3)
  - [Architecture](#architecture-3)
  - [Public API](#public-api-3)
  - [Dependencies](#dependencies-3)
  - [Configuration](#configuration-3)
  - [Usage Examples](#usage-examples-3)
- [8. JLine 2 completion adapter](#8-jline-2-completion-adapter)
  - [Overview](#overview-4)
  - [Architecture](#architecture-4)
  - [Public API](#public-api-4)
  - [Dependencies](#dependencies-4)
  - [Configuration](#configuration-4)
  - [Usage Examples](#usage-examples-4)
- [9. JLine 3 completion and command registry](#9-jline-3-completion-and-command-registry)
  - [Overview](#overview-5)
  - [Architecture](#architecture-5)
  - [Public API](#public-api-5)
  - [Dependencies](#dependencies-5)
  - [Configuration](#configuration-5)
  - [Usage Examples](#usage-examples-5)
- [10. Spring Boot factory integration](#10-spring-boot-factory-integration)
  - [Overview](#overview-6)
  - [Architecture](#architecture-6)
  - [Public API](#public-api-6)
  - [Dependencies](#dependencies-6)
  - [Configuration](#configuration-6)
  - [Usage Examples](#usage-examples-6)
- [11. Examples and compatibility suites](#11-examples-and-compatibility-suites)
  - [Overview](#overview-7)
  - [Architecture](#architecture-7)
  - [Public API](#public-api-7)
  - [Dependencies](#dependencies-7)
  - [Configuration](#configuration-7)
  - [Usage Examples](#usage-examples-7)
- [12. Build, configuration and maintenance reference](#12-build-configuration-and-maintenance-reference)
- [13. Advanced usage and troubleshooting](#13-advanced-usage-and-troubleshooting)


<a id="1-purpose-and-repository-map"></a>
# 1. Purpose and repository map

Picocli is an embeddable command-line parser, not a network service. It offers annotation-based and programmatic command definitions, nested subcommands, generated usage help with ANSI styling, and completion. The root artifact is `info.picocli:picocli`; this checkout identifies itself as **4.7.8-SNAPSHOT**, not a released 4.7.8. Evidence: [build.gradle:L25-28](https://github.com/remkop/picocli/blob/main/build.gradle#L25-L28) and [dependencies.gradle:L4-12](https://github.com/remkop/picocli/blob/main/dependencies.gradle#L4-L12).

<analysis_results>
The architecture is a Java library core with optional adapters and model-driven generators. Java is the implementation language; Groovy supplies scripts and Gradle builds; examples also use Kotlin and Scala. The shared command model connects parsing, help, completion, Spring instantiation, JLine shells and code generation. There is no HTTP gateway or persistent database in these modules. Start with the executable quickstart, then choose an integration chapter or the task recipes. Detailed signatures are in a separate reference so they do not obscure the learning path.
</analysis_results>

| Directory or file | Responsibility |
|---|---|
| `src/main/java/picocli` | Core parser, nested model/help API, completion generator |
| `src/main/java9` | JPMS module descriptor |
| `src/test` | Core behavior and regression tests |
| `picocli-codegen` | Annotation processing, native-image metadata and AsciiDoc man pages |
| `picocli-groovy` | Base scripts, annotations and AST transformation |
| `picocli-shell-jline2`, `picocli-shell-jline3` | Interactive completion adapters; JLine 3 command registry |
| `picocli-spring-boot-starter` | Spring factory and conditional Boot beans |
| `picocli-examples` | Java, Groovy, Kotlin and Scala usage examples; separate example builds |
| `picocli-tests-java567`, `picocli-tests-java8`, `picocli-tests-java9plus` | Version-specific compatibility suites |
| `picocli-codegen-tests-java9plus` | Compiler/model tests and testing generators |
| `picocli-tests-jpms-modules` | Modular application integration fixtures |
| `gradle`, `gradlew`, `gradlew.bat` | Wrapper and documentation, release, publishing and coverage build scripts |
| `.github` | CI and repository automation |
| `.opencode` | Generated documentation and analysis artifacts for this assignment |

Gradle's active project list and Java-dependent inclusion rules are authoritative: [settings.gradle:L1-26](https://github.com/remkop/picocli/blob/main/settings.gradle#L1-L26). The legacy compatibility and JPMS directories are not all included by this root settings file.

**Artifact paths are repository-root-relative, not document-relative**, including when this guide is archived in another directory: `.opencode/tmp/repository_structure.json` contains the toolkit tree; `.opencode/tmp/api_blocks.json` contains detailed declarations; `.opencode/tmp/api_reference.md` contains the separate signature reference; `.opencode/tmp/code_blocks.json` contains the workflow package inventory.

**Coverage scope:** the workflow package extractor selects root `src/main/java` and currently records only package `picocli` and its two top-level public classes, the command facade and completion engine. A coverage score computed from that inventory does **not** measure Groovy, codegen, Spring, JLine, nested public types or tests. Those modules are described here from separate source inspection; the score is not a whole-repository completeness guarantee.


<a id="2-installation-and-executable-quickstart"></a>
# 2. Installation and executable quickstart

Use a JDK and Java compilation tools for the core; use the Gradle wrapper for this checkout. A modern full build can use JDK 17: the starter chooses Spring Boot 3 on Java 17+, while older JVMs select a Boot 2 branch. Do not equate historical core bytecode compatibility with the requirements of the current wrapper. Its distribution is Gradle 8.14: [gradle/wrapper/gradle-wrapper.properties:L1-5](https://github.com/remkop/picocli/blob/main/gradle/wrapper/gradle-wrapper.properties#L1-L5); starter branching is in [picocli-spring-boot-starter/build.gradle:L10-84](https://github.com/remkop/picocli/blob/main/picocli-spring-boot-starter/build.gradle#L10-L84).

For an application using the repository's recorded previous published release, add this Maven dependency. This is **4.7.7**, not the checkout's unpublished snapshot ([dependencies.gradle:L7-11](https://github.com/remkop/picocli/blob/main/dependencies.gradle#L7-L11)).

```xml
<dependency>
  <groupId>info.picocli</groupId>
  <artifactId>picocli</artifactId>
  <version>4.7.7</version>
</dependency>
```

The root `pom.xml` still declares `4.0.0-alpha-3` and is not the current Gradle multi-project build definition: [pom.xml:L1-10](https://github.com/remkop/picocli/blob/main/pom.xml#L1-L10). Prefer the wrapper when building this source tree.

From the repository root on Windows, these are suggested contributor commands, not commands executed during documentation generation:

```powershell
.\gradlew.bat classes
.\gradlew.bat test
.\gradlew.bat build
```

On a POSIX shell, substitute `./gradlew`. Full builds can run documentation tasks as well as compilation and tests; network access to the configured repositories may be required ([build.gradle:L3-18](https://github.com/remkop/picocli/blob/main/build.gradle#L3-L18), [build.gradle:L99-118](https://github.com/remkop/picocli/blob/main/build.gradle#L99-L118)).

To try the checkout without resolving any release jar, use the self-contained example below. It adapts the repository's greeting ([picocli-examples/src/main/java/picocli/examples/Greet.java:L18-35](https://github.com/remkop/picocli/blob/main/picocli-examples/src/main/java/picocli/examples/Greet.java#L18-L35)) by adding standard help options and explicitly returning the execution status to the process ([src/main/java/picocli/CommandLine.java:L2150-2159](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L2150-L2159)). A ready-to-copy file is saved at repository path `.opencode/tmp/scripts/examples/Greet.java`; the following commands compile that file and the two core sources into `.opencode/tmp/classes`.

```java
import picocli.CommandLine;
import static picocli.CommandLine.Command;
import static picocli.CommandLine.Option;

@Command(name = "greet", mixinStandardHelpOptions = true)
public class Greet implements Runnable {
    @Option(names = {"-u", "--user"}, required = true, description = "The user name.")
    String userName;
    public void run() {
        System.out.println("Hello, " + userName);
    }
    public static void main(String... args) {
        System.exit(new CommandLine(new Greet()).execute(args));
    }
}
```

Run these commands from the **repository root** with `javac` and `java` on `PATH`. They need no Gradle download or third-party runtime jar:

```powershell
New-Item -ItemType Directory -Force .opencode/tmp/classes | Out-Null
javac -d .opencode/tmp/classes src/main/java/picocli/CommandLine.java src/main/java/picocli/AutoComplete.java .opencode/tmp/scripts/examples/Greet.java
java -cp .opencode/tmp/classes Greet --user Ada
java -cp .opencode/tmp/classes Greet --help
java -cp .opencode/tmp/classes Greet
```

The first invocation prints `Hello, Ada`; the second prints generated help without running the body. The last intentionally omits the required user option and demonstrates invalid-input handling. Inspect `$LASTEXITCODE` immediately afterward to see the status returned by [`CommandLine.execute`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L2169-L2191). Exact help styling depends on terminal configuration; do not compare ANSI escape bytes across terminals.

On POSIX shells the same `javac`/`java` invocations work after `mkdir -p .opencode/tmp/classes`. These are usage instructions, not a report of test results.


<a id="3-core-command-definitions-parsing-and-help"></a>
# 3. Core command definitions, parsing and help

<a id="overview"></a>
## Overview

The public entry point is [`CommandLine`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L148-L175). Its nested types deliberately keep the parser, model, annotations, help and extension contracts together. The constructor accepts an annotated object, a command class/interface, a command method or a programmatic model. Reflection builds a model for annotated objects; an annotated interface can be backed by a proxy. Constructor behavior and failure conditions are documented in [src/main/java/picocli/CommandLine.java:L177-235](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L177-L235).

<a id="architecture"></a>
## Architecture

Public boundaries are the facade, nested annotations, model/builders, parsing results, strategies and help contracts. The private interpreter, reflection support, converter registry and validation implementation are internals. Construction creates the model, applies model transformations recursively and validates it; parsing populates model values and bound user fields ([src/main/java/picocli/CommandLine.java:L227-245](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L227-L245)).

```plantuml
@startuml
class CommandLine
class "Model.CommandSpec" as Spec
class "Model.OptionSpec" as Option
class "Model.PositionalParamSpec" as Param
class "Model.ArgGroupSpec" as Group
class ParseResult
interface IFactory
interface IExecutionStrategy
CommandLine *-- Spec
CommandLine --> IFactory
CommandLine --> IExecutionStrategy
CommandLine --> ParseResult
Spec o-- Option
Spec o-- Param
Spec o-- Group
Spec o-- Spec : subcommands
@enduml
```

The model is an in-memory command tree, not a persisted entity schema. Options, positional arguments and groups describe allowed input; parse results record matches and selected subcommands. The facade also holds output writers, execution result, error handlers and color scheme ([src/main/java/picocli/CommandLine.java:L154-175](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L154-L175)).

Keep three return values distinct: [`CommandLine.parseArgs`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L1551-L1554) returns a **parse result**, [`CommandLine.execute`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L2169-L2191) returns an **integer exit status**, and [`CommandLine.getExecutionResult`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L1566-L1566) returns the **command's result object**. Parsing alone does not produce an exit status or run the business command.

<a id="public-api"></a>
## Public API

| Entry point | Inputs and result |
|---|---|
| [`CommandLine.CommandLine`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L198-L200) | Command object/model; creates the interpreter; invalid definitions can raise initialization errors |
| [`CommandLine.parseArgs`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L1551-L1554) | Varargs argument strings; returns a parse result and binds values, without executing the command body |
| [`CommandLine.execute`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L2169-L2191) | Varargs strings; parses and dispatches; returns integer exit code, routes parsing/execution failures to handlers |
| [`CommandLine.addSubcommand`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L305-L307) | Command or named command overloads; returns this facade for chaining |
| [`CommandLine.addMixin`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L278-L281) | Mixin name and object/model; adds reusable options/parameters and returns this facade |
| [`CommandLine.registerConverter`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L3394-L3400) | Target class and conversion strategy; returns this facade |
| [`CommandLine.getCommandSpec`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L266-L266) | No arguments; returns the mutable command model |
| [`CommandLine.getExecutionResult`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L1566-L1566) | No arguments; returns the stored command execution result |

The separate `.opencode/tmp/api_reference.md` indexes extracted public members, including annotation attributes, parser settings, builders, argument groups, result inspection, error types, help layout and compatibility overloads. It is a **signature index, not a guarantee of API completeness**: inherited framework members and marker types without members need separate context. Prefer the task recipes for working code and the linked source for detailed contracts.

Two useful marker annotations have no attributes to list: [`@ParentCommand`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L4390-L4423) injects the parent object into a subcommand field; [`@Unmatched`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L4425-L4433) captures unmatched arguments and automatically permits them. Use unmatched capture intentionally: it relaxes normal rejection of unknown arguments.

Definition features include options, positional parameters, mixins, parent/spec injection, subcommands, exclusive/dependent argument groups, default values, custom converters, negatable options, interactive input, completion candidates, localization and usage configuration. Annotation defaults appear in the signature index; detailed behavior remains in each linked declaration's Javadoc. Environment-variable defaults in application examples are not global required configuration.

The execution strategy defaults to the last specified command. Built-in alternatives execute the first or all commands; help requests are handled by the built-in result-handler path. Source: [src/main/java/picocli/CommandLine.java:L2153-2195](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L2153-L2195).

```plantuml
@startuml
actor Caller
participant CommandLine
participant "parseArgs" as Parse
participant "IExecutionStrategy" as Strategy
participant "Command body" as Body
Caller -> CommandLine : execute(args)
CommandLine -> CommandLine : clearExecutionResults()
CommandLine -> Parse : parseArgs(args)
alt valid parse
  Parse --> CommandLine : ParseResult
  CommandLine -> Strategy : execute(result)
  Strategy -> Body : invoke selected command unless help requested
else ParameterException
  CommandLine -> CommandLine : parameterExceptionHandler
else ExecutionException
  CommandLine -> CommandLine : executionExceptionHandler
end
CommandLine --> Caller : exit code
@enduml
```


<a id="dependencies"></a>
## Dependencies

The root production library is built from Java sources without an external runtime library declaration in the root build. Jansi and Groovy in that build are test dependencies, not mandatory core runtime dependencies ([build.gradle:L110-118](https://github.com/remkop/picocli/blob/main/build.gradle#L110-L118)). Optional adapters depend outward on this core; core does not require Spring, JLine or codegen.

Extension contracts include factories for object creation, converters for strings, default-value providers, parameter consumers/preprocessors, model transformers, execution strategies, exception handlers and help renderers. They are nested public interfaces, fully linked in the reference; these are library callbacks rather than a remote plugin protocol.

<a id="configuration"></a>
## Configuration

Configure annotations or the model before parsing. Parser settings and usage settings are separate model concerns. The source supports JVM properties `picocli.ansi`, `picocli.usage.width` (including `AUTO`) and `picocli.trace`; see [src/main/java/picocli/CommandLine.java:L7888-7915](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L7888-L7915), [src/main/java/picocli/CommandLine.java:L18028-18041](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L18028-L18041) and [src/main/java/picocli/CommandLine.java:L18521-18555](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L18521-L18555). ANSI auto-detection also consults terminal environment values; that does not make them required application credentials.

<a id="usage-examples"></a>
## Usage Examples

To parse without running business code, use the complete `ParseDemo.java` in the task recipes. The key distinction is that [`CommandLine.parseArgs`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L1551-L1554) binds fields but does not invoke a runnable or callable. Run the quickstart's greeting with [`CommandLine.execute`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L2169-L2191) when invocation is intended.

Register custom converters **after** adding subcommands if they must apply throughout the existing hierarchy: [src/main/java/picocli/CommandLine.java:L336-355](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L336-L355). Reusing the mutable command object means values belong to that instance; create separate objects when independent state is required.


<a id="4-task-recipes-and-api-navigation"></a>
# 4. Task recipes and API navigation

<a id="parse-values-without-confusing-results-and-exit-status"></a>
## Parse values without confusing results and exit status

Save or open `.opencode/tmp/scripts/examples/ParseDemo.java`. This complete program first binds a required option without invoking the callable, then executes it and prints the separate status and return value. The generic types are literal Java: `Callable<String>` is a callable returning a string; `CommandLine.ParseResult` is not that string and is not an exit code. The underlying contracts are [`CommandLine.parseArgs`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L1551-L1554), [`CommandLine.execute`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L2169-L2191) and [`CommandLine.getExecutionResult`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L1566-L1566).

```java
import java.util.concurrent.Callable;
import picocli.CommandLine;
import picocli.CommandLine.Command;
import picocli.CommandLine.Option;

@Command(name = "parse-demo")
public class ParseDemo implements Callable<String> {
    @Option(names = "--user", required = true)
    String user;
    public String call() {
        return "Hello, " + user;
    }
    public static void main(String[] args) {
        ParseDemo command = new ParseDemo();
        CommandLine cli = new CommandLine(command);
        CommandLine.ParseResult parsed = cli.parseArgs(args);
        System.out.println("Parsed user=" + command.user);
        int status = cli.execute(args);
        String result = cli.getExecutionResult();
        System.out.println("status=" + status + " result=" + result);
    }
}
```

After the quickstart, compile **all four task recipes** with the core classes already on the classpath:

```powershell
$examples = (Get-ChildItem .opencode/tmp/scripts/examples -Filter *.java).FullName
javac -cp .opencode/tmp/classes -d .opencode/tmp/classes $examples
java -cp .opencode/tmp/classes ParseDemo --user Ada
```

Expected application output is `Parsed user=Ada`, followed by `status=0 result=Hello, Ada`. The first line demonstrates binding; only the second phase invokes the callable. Parsing twice here is deliberate for teaching; choose one path in a real command.

<a id="load-command-specific-defaults-from-a-properties-file"></a>
## Load command-specific defaults from a properties file

Use the exact JVM-property pattern `picocli.defaults.<YOURCOMMAND>.path`, replacing `<YOURCOMMAND>` with the command's declared name. It is not `picocli.defaults..path`. The provider also searches a command-named properties file under the user home and can fall back to a classpath resource ([src/main/java/picocli/CommandLine.java:L18928-18965](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L18928-L18965), [src/main/java/picocli/CommandLine.java:L19074-19109](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L19074-L19109)).

The runnable file `.opencode/tmp/scripts/examples/DefaultsDemo.java` opts into that provider; there is no globally mandatory defaults file:

```java
import picocli.CommandLine;
import picocli.CommandLine.Command;
import picocli.CommandLine.Option;
import picocli.CommandLine.PropertiesDefaultProvider;

@Command(name = "defaults-demo", defaultValueProvider = PropertiesDefaultProvider.class)
public class DefaultsDemo implements Runnable {
    @Option(names = "--user")
    String user;
    public void run() {
        System.out.println("Hello, " + user);
    }
    public static void main(String[] args) {
        System.exit(new CommandLine(new DefaultsDemo()).execute(args));
    }
}
```

For this command, the concrete property is `picocli.defaults.defaults-demo.path`. Option lookup uses `descriptionKey` first and otherwise strips the prefix from the longest name, so `--user` maps to key `user` ([src/main/java/picocli/CommandLine.java:L19125-19134](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L19125-L19134)). Create the file and run the already compiled recipe:

```powershell
Set-Content -Encoding ascii .opencode/tmp/defaults.properties 'user=Ada'
java "-Dpicocli.defaults.defaults-demo.path=.opencode/tmp/defaults.properties" -cp .opencode/tmp/classes DefaultsDemo
java "-Dpicocli.defaults.defaults-demo.path=.opencode/tmp/defaults.properties" -cp .opencode/tmp/classes DefaultsDemo --user Grace
```

The first invocation uses the file's default; the second supplies an explicit argument instead. If no default loads, check the **command name**, readable path and stripped option key before changing parser settings.

<a id="share-parent-settings-and-capture-pass-through-arguments"></a>
## Share parent settings and capture pass-through arguments

This complete recipe is `.opencode/tmp/scripts/examples/ParentDemo.java`. [`@ParentCommand`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L4390-L4423) injects the root command; [`@Unmatched`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L4425-L4433) collects unknown arguments and permits them. Do not enable unmatched capture merely to hide typos in commands that should reject unknown options.

```java
import java.util.List;
import picocli.CommandLine;
import picocli.CommandLine.Command;
import picocli.CommandLine.Option;
import picocli.CommandLine.ParentCommand;
import picocli.CommandLine.Unmatched;

@Command(name = "parent-demo", subcommands = ParentDemo.Show.class)
public class ParentDemo implements Runnable {
    @Option(names = "--prefix", defaultValue = "root")
    String prefix;
    public void run() {
        System.out.println("Choose the show subcommand.");
    }
    @Command(name = "show")
    public static class Show implements Runnable {
        @ParentCommand ParentDemo parent;
        @Unmatched List<String> remaining;
        public void run() {
            System.out.println(parent.prefix + ": " + remaining);
        }
    }
    public static void main(String[] args) {
        System.exit(new CommandLine(new ParentDemo()).execute(args));
    }
}
```

Run the parent option **before** the subcommand. The default last-command strategy executes the nested runnable:

```powershell
java -cp .opencode/tmp/classes ParentDemo --prefix demo show --extra value
```

The nested command prints the parent's prefix and its captured arguments. Put common state in the parent when it belongs to that command hierarchy; use mixins when you need reusable option definitions across unrelated commands ([`CommandLine.addMixin`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L278-L281)).

<a id="build-a-command-model-without-annotations"></a>
## Build a command model without annotations

Use a programmatic specification when option definitions are supplied dynamically. This recipe only parses and reads a value; it does not attach a runnable business command. Model construction follows the builders used in [picocli-examples/src/main/java/picocli/examples/programmatic/Demo.java:L10-36](https://github.com/remkop/picocli/blob/main/picocli-examples/src/main/java/picocli/examples/programmatic/Demo.java#L10-L36).

```java
import picocli.CommandLine;
import picocli.CommandLine.Model.CommandSpec;
import picocli.CommandLine.Model.OptionSpec;

public class ProgrammaticDemo {
    public static void main(String[] args) {
        CommandSpec spec = CommandSpec.create().name("programmatic-demo");
        OptionSpec count = OptionSpec.builder("--count")
            .type(int.class).defaultValue("1").description("Number of items.").build();
        spec.addOption(count);
        new CommandLine(spec).parseArgs(args);
        System.out.println("count=" + count.getValue());
    }
}
```

Run `.opencode/tmp/scripts/examples/ProgrammaticDemo.java` after compiling the recipes:

```powershell
java -cp .opencode/tmp/classes ProgrammaticDemo --count 3
```

It prints `count=3`; omitting the option uses the declared default of 1. Conversion to `int` is requested by the option type, not a manual string parse in application code.

The following entity-relationship view describes **in-memory specifications**, not database tables. Source: [src/main/java/picocli/CommandLine.java:L6251-6269](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L6251-L6269), [src/main/java/picocli/CommandLine.java:L9993-10013](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L9993-L10013), [src/main/java/picocli/CommandLine.java:L10280-10297](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L10280-L10297).

```plantuml
@startuml
entity CommandSpec
entity OptionSpec
entity PositionalParamSpec
CommandSpec ||--o{ OptionSpec : options
CommandSpec ||--o{ PositionalParamSpec : positionalParameters
CommandSpec ||--o{ CommandSpec : subcommands
@enduml
```


<a id="find-detailed-signatures-without-reading-a-declaration-dump"></a>
## Find detailed signatures without reading a declaration dump

Use `.opencode/tmp/api_reference.md` for a searchable, source-linked member index. It labels signatures as **reference declarations, not runnable snippets**. Generic parameter/return syntax is HTML-escaped as code so types such as `Map<String, CommandLine>` and placeholders such as `<YOURCOMMAND>` remain visible. Original Javadoc and source bodies remain in `.opencode/tmp/api_blocks.json`; consult linked source for all overload-specific constraints.

| Your task | Start here |
|---|---|
| Add a command or shared option set | Core constructor, subcommand and mixin API table |
| Customize conversion, defaults or token consumption | Core extension contracts and source-linked member index |
| Change help or execution/error policy | Core help/rendering interfaces, execution strategies and troubleshooting |
| Generate completion or documentation | Completion chapter, then codegen chapter |
| Embed in an interactive shell | The adapter for your JLine major version |
| Instantiate through Spring | Starter chapter and factory fallback sequence |
| Check integration coverage | Repository map and explicit core-only package-inventory scope |

These task entry points intentionally omit inherited framework APIs and do not claim that every nested type is inventoried. Marker-annotation behavior is explained above even though those annotations have no member signatures.


<a id="5-completion-generation"></a>
# 5. Completion generation

<a id="overview-1"></a>
## Overview

[`AutoComplete`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/AutoComplete.java#L41-L73) generates Bash completion scripts and supplies the candidate engine used by the JLine adapters. The generated-completion subcommand can expose completion from an application's own command hierarchy ([src/main/java/picocli/AutoComplete.java:L210-229](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/AutoComplete.java#L210-L229)).

<a id="architecture-1"></a>
## Architecture

The standalone CLI loads a command class through a default/custom factory, constructs its command model, derives a command name, checks existing output paths, then writes scripts. Completion operates on the same model as parsing, rather than a separate option schema ([src/main/java/picocli/AutoComplete.java:L166-206](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/AutoComplete.java#L166-L206)).

```plantuml
@startuml
start
:Load command class and factory;
:Construct CommandLine model;
:Resolve command name and output paths;
if (Existing output without --force?) then (yes)
  :Report existing file and return error code;
else (no)
  :Generate Bash completion and optional command script;
endif
stop
@enduml
```


<a id="public-api-1"></a>
## Public API

[`AutoComplete.bash`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/AutoComplete.java#L497-L518) has a string-producing overload and a file-writing overload; file output can throw an I/O exception. [`AutoComplete.complete`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/AutoComplete.java#L892-L957) takes the command model, token array, argument index, position within that argument, absolute cursor and mutable candidate list. It returns the completion insertion position or the documented no-candidate result. Exact overload contracts are in the reference.

The CLI accepts a fully qualified command class plus `--factory`, `--name`, `--completionScript`, `--writeCommandScript`, `--force` and standard help/version options ([src/main/java/picocli/AutoComplete.java:L105-162](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/AutoComplete.java#L105-L162)). Exit constants distinguish success (0), invalid input (1), existing command script (2), existing completion script (3) and execution error (4), [src/main/java/picocli/AutoComplete.java:L53-63](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/AutoComplete.java#L53-L63).

<a id="dependencies-1"></a>
## Dependencies

Depends on the core command model and Java file/reflection facilities. The target command class and its dependencies must be loadable on the generator's classpath. Neither JLine adapter is needed to generate a shell script.

<a id="configuration-1"></a>
## Configuration

Without an explicit output path, the CLI writes `<commandName>_completion` to the current directory. Existing files are protected unless forced. `picocli.autocomplete.systemExitOnSuccess` and `picocli.autocomplete.systemExitOnError` control whether its standalone entry point terminates the JVM; undefined or `false` avoids termination ([src/main/java/picocli/AutoComplete.java:L90-116](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/AutoComplete.java#L90-L116)).

<a id="usage-examples-1"></a>
## Usage Examples

After the executable quickstart, generate completion directly from its compiled classes. No illustrative jar names or unavailable snapshot artifacts are needed:

```powershell
java -cp .opencode/tmp/classes picocli.AutoComplete --name greet --completionScript=.opencode/tmp/greet_completion Greet
```

This uses the actual CLI class-loading path ([src/main/java/picocli/AutoComplete.java:L137-196](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/AutoComplete.java#L137-L196)). The file is generated under `.opencode/tmp`; rerunning with an existing file requires a new output path or explicit `--force`. Generated scripts target Bash/Zsh usage, not PowerShell completion. In a Bash shell, load the result with `source .opencode/tmp/greet_completion`.


<a id="6-code-generation-and-annotation-processing"></a>
# 6. Code generation and annotation processing

<a id="overview-2"></a>
## Overview

`picocli-codegen` transforms command models into native-image configuration and AsciiDoc man-page sources. Compile-time processors provide a model of annotated declarations using the Java annotation-processing API; these are not runtime command executions.

<a id="architecture-2"></a>
## Architecture

The annotation-processing package assembles command specifications from compiler elements, validates annotations and represents factories, converters, providers and member types through metadata wrappers. The AOT processor composes reflection, resource and proxy generators ([picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java:L16-47](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L16-L47)). The man-page generator consumes the same model and supports generated content plus separately maintained templates ([picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java:L122-151](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L122-L151)).

```plantuml
@startuml
[Java compiler elements] --> [AbstractCommandSpecProcessor]
[AbstractCommandSpecProcessor] --> [CommandSpec models]
[CommandSpec models] --> [ReflectConfigGen]
[CommandSpec models] --> [ResourceConfigGen]
[CommandSpec models] --> [ProxyConfigGen]
[CommandSpec models] --> [ManPageGenerator]
[ManPageGenerator] --> [AsciiDoc files]
[AsciiDoc files] --> [Asciidoctor conversion]
@enduml
```


<a id="public-api-2"></a>
## Public API

The public declaration reference includes compiler lifecycle methods and metadata wrappers, plus these generator entry points:

* [`ReflectionConfigGenerator.generateReflectionConfig`](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ReflectionConfigGenerator.java#L151-L157): command specifications to JSON string; declares `Exception`.
* [`ResourceConfigGenerator.generateResourceConfig`](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ResourceConfigGenerator.java#L117-L126): command specifications, bundle names and resource regexes to JSON string.
* [`DynamicProxyConfigGenerator.generateProxyConfig`](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/DynamicProxyConfigGenerator.java#L116-L122): command specifications and additional interface names to JSON string.
* [`ManPageGenerator.generateManPage`](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L260-L272): output/template directories, verbosity flags, overwrite choice and command specifications to exit status; declares I/O failure.
* [`ManPageGenerator.writeSingleManPage`](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L415-L426): writer and model; emits one man-page document.

Standalone main methods support generation without embedding; JNI configuration generation is also present. The public utility package supplies model loading, assertion and logging helpers; compile-time wrappers expose type/member information rather than executable user objects. See their exact signatures and source contracts in the reference.

<a id="dependencies-2"></a>
## Dependencies

The module declares the root project as its API dependency. Java compiler APIs are used by annotation processors. Asciidoctor is applied by its build for converting generated documents; it is not required by the core parser ([picocli-codegen/build.gradle:L19-21](https://github.com/remkop/picocli/blob/main/picocli-codegen/build.gradle#L19-L21), [picocli-codegen/build.gradle:L63-99](https://github.com/remkop/picocli/blob/main/picocli-codegen/build.gradle#L63-L99)).

<a id="configuration-2"></a>
## Configuration

The native-image processor writes under `META-INF/native-image/picocli-generated/`; processor option `project` controls the relative location. Supported options include `verbose`, `disable.reflect.config`, `disable.resource.config`, `disable.proxy.config`, `other.resource.bundles`, `other.resource.patterns` and `other.proxy.interfaces` (constants are included in the reference).

The man-page CLI accepts one or more command classes, `--outdir`, `--template-dir`, repeated `-v` and `--force`/`--no-force`. Templates are designed to be generated once and maintained manually. An existing template without force gives status 4. Localization uses `user.language`, `user.country`, `user.variant` JVM properties ([picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java:L122-200](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L122-L200)).

<a id="usage-examples-2"></a>
## Usage Examples

After the executable quickstart, compile this module against the already compiled core and generate the greeting's AsciiDoc. The module declares only the core as its API dependency ([picocli-codegen/build.gradle:L19-21](https://github.com/remkop/picocli/blob/main/picocli-codegen/build.gradle#L19-L21)):

```powershell
$sources = (Get-ChildItem picocli-codegen/src/main/java -Recurse -Filter *.java).FullName
javac -cp .opencode/tmp/classes -d .opencode/tmp/classes $sources
java -cp .opencode/tmp/classes picocli.codegen.docgen.manpage.ManPageGenerator --outdir=.opencode/tmp/man-src Greet
```

This follows the CLI's class-loading and output-directory contract ([picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java:L179-200](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L179-L200)). It generates AsciiDoc, not a roff man page. If the `asciidoctor` executable is installed, convert separately from a Bash shell:

```bash
asciidoctor --backend=manpage --destination-dir=.opencode/tmp/man .opencode/tmp/man-src/*.adoc
```

The source directory and destination should be separate. Keep manually edited templates separate from regenerated output. For native-image configuration instead, use the processor on the compiler's processor path or a generator's `main` entry point; consult the listed processor options before excluding metadata.


<a id="7-groovy-script-integration"></a>
# 7. Groovy script integration

<a id="overview-3"></a>
## Overview

`picocli-groovy` lets annotated script fields participate in parsing before the script body runs. There are original and second-generation script annotations/base classes; distinguish the modern execution-based lifecycle from the older parse-handler hooks. [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java:L91-161](https://github.com/remkop/picocli/blob/main/picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L91-L161) describes the newer lifecycle.

<a id="architecture-3"></a>
## Architecture

The script annotation is connected to an AST transformation; the base script wraps execution, supplies a cached command facade, installs handlers and collects results. Public base classes are extension surfaces; AST and property-binding details implement the transformation/lifecycle, not a separate command language.

```plantuml
@startuml
start
:Obtain script args;
:Get or create cached CommandLine;
:beforeParseArgs installs handlers;
:execute(args);
:Store exit code;
:afterExecution;
if (Stored exception?) then (yes)
  :Throw GroovyRuntimeException;
else (no)
  :Return script result;
endif
stop
@enduml
```


<a id="public-api-3"></a>
## Public API

[`PicocliBaseScript2.run`](https://github.com/remkop/picocli/blob/main/picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L156-L162) returns the script result after parsing and execution. [`PicocliBaseScript2.call`](https://github.com/remkop/picocli/blob/main/picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L95-L95) is the abstract script body; [`PicocliBaseScript2.getScriptArguments`](https://github.com/remkop/picocli/blob/main/picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L216-L218) returns the `args` property; [`PicocliBaseScript2.createCommandLine`](https://github.com/remkop/picocli/blob/main/picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L294-L300) creates a facade and derives the default name from the script class when needed.

Protected customization points include `beforeParseArgs`, `getOrCreateCommandLine` and `afterExecution`; the last rethrows stored exceptions wrapped in a Groovy runtime exception, otherwise returning one result, multiple results or null. These contracts are in [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java:L164-299](https://github.com/remkop/picocli/blob/main/picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L164-L299). The reference also lists the original base class's parse/help/error hooks.

<a id="dependencies-3"></a>
## Dependencies

The module exposes the root library and compiles against Groovy. Its Gradle build adds Ivy to Groovy compilation for scripts using `@Grab`; this is an explicit build workaround ([picocli-groovy/build.gradle:L27-43](https://github.com/remkop/picocli/blob/main/picocli-groovy/build.gradle#L27-L43)).

<a id="configuration-3"></a>
## Configuration

Use the script annotation/base class and field annotations; there is no separate required environment-variable configuration in these classes. The `commandLine` property caches the facade. Process termination is not automatic: scripts can override the post-execution hook to call `System.exit` ([picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java:L143-161](https://github.com/remkop/picocli/blob/main/picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L143-L161)).

<a id="usage-examples-3"></a>
## Usage Examples

This complete script follows the annotation/import and field pattern documented in [picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java:L27-59](https://github.com/remkop/picocli/blob/main/picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java#L27-L59). Save it as `.opencode/tmp/scripts/greet.groovy` and run it with Groovy, the compiled core and the optional Groovy module on the classpath:

```groovy
@Command(name = 'greet', mixinStandardHelpOptions = true)
@PicocliScript2
import picocli.groovy.PicocliScript2
import picocli.CommandLine.Command
import picocli.CommandLine.Option
import groovy.transform.Field

@Option(names = ['-u', '--user'], required = true)
@Field String user

println "Hello, $user"
```

After the core quickstart and with a suitable Groovy installation, compile the optional module and invoke the script on Windows:

```powershell
.\gradlew.bat :picocli-groovy:classes
groovy -cp ".opencode/tmp/classes;picocli-groovy/build/classes/java/main" .opencode/tmp/scripts/greet.groovy --user Ada
```

The script body sees the already parsed user field. For application-specific exit handling, override the documented post-execution hook ([picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java:L143-161](https://github.com/remkop/picocli/blob/main/picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L143-L161)). Only terminate the JVM when the script owns the process; embedded callers should retain result/exception behavior.


<a id="8-jline-2-completion-adapter"></a>
# 8. JLine 2 completion adapter

<a id="overview-4"></a>
## Overview

[`picocli.shell.jline2.PicocliJLineCompleter`](https://github.com/remkop/picocli/blob/main/picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L10-L27) implements the JLine 2 completer contract using a supplied command specification.

<a id="architecture-4"></a>
## Architecture

The adapter retains a non-null model, tokenizes the input buffer with JLine's whitespace argument delimiter, and forwards token/cursor information to the core candidate engine. It does not execute the command ([picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java:L29-54](https://github.com/remkop/picocli/blob/main/picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L29-L54)).

```plantuml
@startuml
[JLine 2 buffer and cursor] --> [WhitespaceArgumentDelimiter]
[WhitespaceArgumentDelimiter] --> [PicocliJLineCompleter]
[CommandSpec] --> [PicocliJLineCompleter]
[PicocliJLineCompleter] --> [AutoComplete.complete]
[AutoComplete.complete] --> [Candidate list and insertion index]
@enduml
```


<a id="public-api-4"></a>
## Public API

The constructor accepts a non-null command specification, otherwise throws a null-pointer exception. [`PicocliJLineCompleter.complete`](https://github.com/remkop/picocli/blob/main/picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L42-L54) is ambiguous across adapters in name alone; the JLine 2 signature is `int complete(String buffer, int cursor, List<CharSequence> candidates)`, linked directly at [picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java:L42-54](https://github.com/remkop/picocli/blob/main/picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L42-L54). It mutates the list and returns the insertion position, or -1 when no completion is found.

<a id="dependencies-4"></a>
## Dependencies

Root picocli plus JLine 2 are API dependencies ([picocli-shell-jline2/build.gradle:L10-13](https://github.com/remkop/picocli/blob/main/picocli-shell-jline2/build.gradle#L10-L13)); the pinned JLine version is 2.14.6 ([dependencies.gradle:L23-24](https://github.com/remkop/picocli/blob/main/dependencies.gradle#L23-L24)). The core library has no reverse dependency on this adapter.

<a id="configuration-4"></a>
## Configuration

Supply the model to the constructor and register the completer with your shell. No module-specific environment variables are read by this class. Input splitting follows the JLine delimiter used in its implementation, not a new parser configuration layer.

<a id="usage-examples-4"></a>
## Usage Examples

This complete Java entry point performs a candidate lookup without starting a terminal UI. It requires the JLine 2 module and its transitive dependencies on your application's classpath. Source contract: [picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java:L17-54](https://github.com/remkop/picocli/blob/main/picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L17-L54).

```java
import java.util.ArrayList;
import java.util.List;
import picocli.CommandLine;
import picocli.shell.jline2.PicocliJLineCompleter;

@CommandLine.Command(name = "completion-demo", mixinStandardHelpOptions = true)
public class CompletionDemo {
    public static void main(String[] args) {
        CommandLine cli = new CommandLine(new CompletionDemo());
        PicocliJLineCompleter completer = new PicocliJLineCompleter(cli.getCommandSpec());
        List<CharSequence> candidates = new ArrayList<CharSequence>();
        int insertion = completer.complete("--h", 3, candidates);
        System.out.println("insertion=" + insertion + " candidates=" + candidates);
    }
}
```

Do not substitute the JLine 3 adapter without changing the shell-facing completion interface.


<a id="9-jline-3-completion-and-command-registry"></a>
# 9. JLine 3 completion and command registry

<a id="overview-5"></a>
## Overview

The JLine 3 adapter maps model completions to JLine candidates. Its companion [`PicocliCommands`](https://github.com/remkop/picocli/blob/main/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L134-L158) bridges a command facade to the JLine console command-registry API.

<a id="architecture-5"></a>
## Architecture

The completer converts parsed-line words to an array, forwards the word index and cursor to the core completion engine, then wraps each returned string in a JLine candidate. JLine's reader performs final sorting/filtering ([picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java:L33-61](https://github.com/remkop/picocli/blob/main/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L33-L61)). The registry exposes names, aliases, descriptions, completers and command execution; its factory supports terminal injection.

```plantuml
@startuml
[JLine ParsedLine] --> [PicocliJLineCompleter]
[PicocliJLineCompleter] --> [AutoComplete.complete]
[AutoComplete.complete] --> [JLine Candidates]
[JLine console] --> [PicocliCommands]
[PicocliCommands] --> [CommandLine]
[PicocliCommandsFactory] --> [Terminal-aware commands]
@enduml
```


<a id="public-api-5"></a>
## Public API

`PicocliJLineCompleter(CommandSpec spec)` rejects null; `void complete(LineReader reader, ParsedLine line, List<Candidate> candidates)` appends results ([picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java:L24-61](https://github.com/remkop/picocli/blob/main/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L24-L61)).

The registry constructor accepts a command facade. Public operations include `hasCommand`, `compileCompleters`, command descriptions/info, `invoke`, `execute`, command names/aliases and registry name accessors. `PicocliCommandsFactory` accepts an optional next factory, creates command objects and accepts a terminal. Exact signatures, arguments, results and thrown exceptions appear in the reference for [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L108-158](https://github.com/remkop/picocli/blob/main/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L108-L158) and [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L244-338](https://github.com/remkop/picocli/blob/main/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L244-L338).

<a id="dependencies-5"></a>
## Dependencies

Root picocli plus JLine reader/console artifacts; target Java level is 8 in this module ([picocli-shell-jline3/build.gradle:L10-19](https://github.com/remkop/picocli/blob/main/picocli-shell-jline3/build.gradle#L10-L19)). Shared dependency pins select JLine 3.29.0 ([dependencies.gradle:L23-24](https://github.com/remkop/picocli/blob/main/dependencies.gradle#L23-L24)).

<a id="configuration-5"></a>
## Configuration

Provide a command model to the completer, a facade to the registry and a terminal to the terminal-aware factory when using that integration. No separate required environment variables are declared by the completer.

<a id="usage-examples-5"></a>
## Usage Examples

In a JLine 3 application, install this completer while constructing your line reader. This is an **integration fragment**, not a standalone program: `parser` must be your configured command facade, and the reader/terminal setup belongs to the host application.

```java
picocli.shell.jline3.PicocliJLineCompleter completer =
    new picocli.shell.jline3.PicocliJLineCompleter(parser.getCommandSpec());
```

This mirrors the non-null model constructor ([picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java:L24-31](https://github.com/remkop/picocli/blob/main/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L24-L31)); supplying it to an application's line reader remains the shell application's responsibility.


<a id="10-spring-boot-factory-integration"></a>
# 10. Spring Boot factory integration

<a id="overview-6"></a>
## Overview

The starter provides object creation through Spring and conditional auto-configuration; it does not automatically implement an application's business command or process-exit policy. The factory implements the core object-creation interface ([picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java:L9-23](https://github.com/remkop/picocli/blob/main/picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L9-L23)).

<a id="architecture-6"></a>
## Architecture

The private lookup path first requests an existing bean, then asks Spring's autowire-capable bean factory to create one. If that path fails, the public factory logs and delegates to its fallback factory ([picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java:L49-66](https://github.com/remkop/picocli/blob/main/picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L49-L66)).

```plantuml
@startuml
start
:create(requested class);
if (Existing Spring bean available?) then (yes)
  :Return bean;
else (no)
  :Attempt autowired bean creation;
  if (Creation succeeded?) then (yes)
    :Return created bean;
  else (no)
    :Log and delegate to fallback factory;
  endif
endif
stop
@enduml
```


<a id="public-api-6"></a>
## Public API

Constructors accept an application context and optionally a fallback factory. Both collaborators must be non-null; the one-argument form uses picocli's default factory. `<K> K create(Class<K> clazz) throws Exception` returns the created/looked-up object ([picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java:L25-66](https://github.com/remkop/picocli/blob/main/picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L25-L66)).

Auto-configuration supplies a primary core factory bean only when that interface is missing, plus a concrete Spring factory bean only when that concrete type is missing. It is conditional on the command facade being present ([picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java:L16-31](https://github.com/remkop/picocli/blob/main/picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L16-L31)). Applications can provide their own bean rather than relying on these defaults.

<a id="dependencies-6"></a>
## Dependencies

Root library plus Spring Boot starter; Boot configuration processor is an annotation-processor dependency and Boot test starter is a test dependency. The build selects Boot 3.1.2 on Java 17+ and Boot 2.7.12 otherwise ([dependencies.gradle:L28-28](https://github.com/remkop/picocli/blob/main/dependencies.gradle#L28-L28), [picocli-spring-boot-starter/build.gradle:L50-84](https://github.com/remkop/picocli/blob/main/picocli-spring-boot-starter/build.gradle#L50-L84)).

<a id="configuration-6"></a>
## Configuration

The factory requires an application context, not a dedicated environment-variable namespace. Boot auto-configuration registration is provided in the starter's resource metadata. Java-dependent source/target and dependency selection belong to the build, not command-line runtime flags.

<a id="usage-examples-6"></a>
## Usage Examples

Inside an application with a Spring context, construct a facade using the Spring-aware factory. This is an **integration fragment**: `applicationContext` and `command` are existing host objects, not names to copy into a standalone `main` unchanged.

```java
picocli.spring.PicocliSpringFactory factory =
    new picocli.spring.PicocliSpringFactory(applicationContext);
CommandLine parser = new CommandLine(command, factory);
```

Here `applicationContext` and `command` are supplied by the host application. The two constructors' contracts are [picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java:L25-46](https://github.com/remkop/picocli/blob/main/picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L25-L46) and [src/main/java/picocli/CommandLine.java:L201-225](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L201-L225). When investigating fallback logs, inspect Spring bean lookup and autowiring errors before assuming picocli ignored injection.


<a id="11-examples-and-compatibility-suites"></a>
# 11. Examples and compatibility suites

<a id="overview-7"></a>
## Overview

Examples demonstrate application-level usage rather than extending the runtime API. They include argument groups, defaults, help customization, exit codes, exception handlers, interactive options, localization, mixins, programmatic models, subcommands and language integrations. Separate annotation-processing and man-page example projects demonstrate build integration.

<a id="architecture-7"></a>
## Architecture

Examples depend on the core or the adapter being demonstrated. Compatibility suites isolate language/JVM/compiler behaviors so these concerns do not become runtime dependencies. The root CI uses a modern-Java matrix; the Java 6/7 job runs a separate wrapper from the compatibility subdirectory ([.github/workflows/ci.yml:L8-42](https://github.com/remkop/picocli/blob/main/.github/workflows/ci.yml#L8-L42), [.github/workflows/ci.yml:L124-156](https://github.com/remkop/picocli/blob/main/.github/workflows/ci.yml#L124-L156)).

```plantuml
@startuml
[picocli-examples] --> [Core and selected adapters]
[Core tests] --> [Core]
[Java 8 tests] --> [Core]
[Java 9+ tests] --> [Core]
[Codegen Java 9+ tests] --> [Codegen]
[JPMS fixtures] --> [Modular application]
[Java 5/6/7 compatibility build] --> [Core source compatibility]
@enduml
```


<a id="public-api-7"></a>
## Public API

The primary example entry points are application `main` methods, not a stable library extension API. The greeting's `main(String... args)` delegates to parsing/execution and its `run()` prints the greeting ([picocli-examples/src/main/java/picocli/examples/Greet.java:L23-35](https://github.com/remkop/picocli/blob/main/picocli-examples/src/main/java/picocli/examples/Greet.java#L23-L35)). Test fixtures and example-only types are not a production API commitment; they are excluded from the production reference except for separately identified codegen testing declarations.

<a id="dependencies-7"></a>
## Dependencies

The examples build declares language-specific tools and demonstration libraries. Read [picocli-examples/build.gradle:L1-101](https://github.com/remkop/picocli/blob/main/picocli-examples/build.gradle#L1-L101) before running an entire example build; do not copy all example dependencies into a simple application. Root shared test dependencies include JUnit, Hamcrest, system-rules and JUnitParams ([build.gradle:L110-118](https://github.com/remkop/picocli/blob/main/build.gradle#L110-L118)).

<a id="configuration-7"></a>
## Configuration

Root settings conditionally include Java 8+ integrations and Java 9+ tests. The older compatibility build and JPMS fixtures have separate build context. These conditional inclusions mean absence from a particular task graph is not proof that a directory is unused ([settings.gradle:L8-26](https://github.com/remkop/picocli/blob/main/settings.gradle#L8-L26)).

<a id="usage-examples-7"></a>
## Usage Examples

Run the core tests and one adapter's tests without treating that as a release:

```powershell
.\gradlew.bat test :picocli-shell-jline3:test
```

For old-Java compatibility, CI changes to `picocli-tests-java567` and runs that directory's wrapper ([.github/workflows/ci.yml:L150-156](https://github.com/remkop/picocli/blob/main/.github/workflows/ci.yml#L150-L156)). Run this only with an appropriate legacy-JDK environment; the root wrapper is a separate build toolchain.


<a id="12-build-configuration-and-maintenance-reference"></a>
# 12. Build, configuration and maintenance reference

The build is a Gradle multi-project build, with shared Java conventions at the root and specialized build scripts in each module. This is a build-time dependency graph, not deployed services.

| Configuration | Purpose and evidence |
|---|---|
| [settings.gradle:L1-26](https://github.com/remkop/picocli/blob/main/settings.gradle#L1-L26) | Root name, included projects and JVM-conditional projects |
| [dependencies.gradle:L1-64](https://github.com/remkop/picocli/blob/main/dependencies.gradle#L1-L64) | Snapshot/release bookkeeping and third-party version map |
| [build.gradle:L69-135](https://github.com/remkop/picocli/blob/main/build.gradle#L69-L135) | Java plugins, compatibility branches, repositories, test dependencies, compiler and Javadoc settings |
| [gradle/wrapper/gradle-wrapper.properties:L1-5](https://github.com/remkop/picocli/blob/main/gradle/wrapper/gradle-wrapper.properties#L1-L5) | Wrapper distribution location |
| [gradle/docs.gradle:L1-64](https://github.com/remkop/picocli/blob/main/gradle/docs.gradle#L1-L64) | Documentation tooling and Javadoc/AsciiDoc tasks |
| [gradle/jacoco.gradle:L1-24](https://github.com/remkop/picocli/blob/main/gradle/jacoco.gradle#L1-L24) | Coverage task setup; applied only by the root JVM condition |
| [gradle/publish-mavencentral.gradle:L1-85](https://github.com/remkop/picocli/blob/main/gradle/publish-mavencentral.gradle#L1-L85) | Publishing/signing configuration |
| [gradle/release-tasks.gradle:L1-245](https://github.com/remkop/picocli/blob/main/gradle/release-tasks.gradle#L1-L245) | Release tasks and release procedure |
| [bnd.bnd:L1-3](https://github.com/remkop/picocli/blob/main/bnd.bnd#L1-L3) | OSGi bundle metadata |
| [src/main/java9/module-info.java:L1-82](https://github.com/remkop/picocli/blob/main/src/main/java9/module-info.java#L1-L82) | Core JPMS descriptor; optional modules have their own descriptors |
| [.editorconfig:L1-11](https://github.com/remkop/picocli/blob/main/.editorconfig#L1-L11) | Contributor editor conventions |
| [logging.properties:L1-59](https://github.com/remkop/picocli/blob/main/logging.properties#L1-L59) | Java logging configuration |
| [_config.yml:L1-1](https://github.com/remkop/picocli/blob/main/_config.yml#L1-L1) | Site configuration |
| [.github/workflows/ci.yml:L1-157](https://github.com/remkop/picocli/blob/main/.github/workflows/ci.yml#L1-L157) | Cross-platform build and test workflow |
| [LICENSE:L1-201](https://github.com/remkop/picocli/blob/main/LICENSE#L1-L201) and [NOTICE-DOCS:L1-351](https://github.com/remkop/picocli/blob/main/NOTICE-DOCS#L1-L351) | Repository licensing and documentation notices |

The root jar declares the completion generator as its main class ([build.gradle:L156-165](https://github.com/remkop/picocli/blob/main/build.gradle#L156-L165)). Build scripts specify multi-release descriptor paths but also set `neverCompileModuleInfo = true`; do not infer that every built jar contains freshly compiled JPMS metadata ([build.gradle:L149-155](https://github.com/remkop/picocli/blob/main/build.gradle#L149-L155)).

Core dependencies and optional dependencies must be distinguished: Spring and JLine belong to adapters; the Groovy module uses compile-only Groovy; codegen depends on the core. Version pins such as JUnit 4.13.2, Groovy 2.4.21 and JLine versions are build facts rather than compatibility guarantees for every downstream combination ([dependencies.gradle:L15-63](https://github.com/remkop/picocli/blob/main/dependencies.gradle#L15-L63)).

The root build probes `MAVEN_OSS_USER` to decide how to apply the bundle plugin ([build.gradle:L33-40](https://github.com/remkop/picocli/blob/main/build.gradle#L33-L40)). Publishing credentials are not required runtime parser configuration. Consult the publishing/release scripts before performing a release; ordinary contributors should use compilation/test tasks, not publishing tasks.


<a id="13-advanced-usage-and-troubleshooting"></a>
# 13. Advanced usage and troubleshooting

| Symptom or goal | Source-backed investigation or action |
|---|---|
| Invalid command definition at construction | Check that the supplied object/model has the expected annotations and valid command structure; construction validates the model ([src/main/java/picocli/CommandLine.java:L177-235](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L177-L235)) |
| Parse succeeds but body does not run | Parsing alone only initializes values; use [`CommandLine.execute`](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L2169-L2191) when execution is intended |
| Unexpected command selected | Default strategy is last-command execution; configure a different strategy rather than manually invoking every parsed command ([src/main/java/picocli/CommandLine.java:L2153-2174](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L2153-L2174)) |
| Custom converter missing on a subcommand | Add subcommands before converter registration so the converter propagates through the existing hierarchy ([src/main/java/picocli/CommandLine.java:L336-355](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L336-L355)) |
| Need application-specific exit codes | Separate parsing failures and command exceptions; install the corresponding handler/exit mapper rather than swallowing all exceptions ([src/main/java/picocli/CommandLine.java:L2169-2195](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L2169-L2195)) |
| Completion generation refuses to overwrite | Inspect which output already exists; choose a different path or explicitly use `--force` ([src/main/java/picocli/AutoComplete.java:L181-206](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/AutoComplete.java#L181-L206)) |
| Man-page template exists | Preserve manual content; omit template generation or use force only deliberately ([picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java:L128-151](https://github.com/remkop/picocli/blob/main/picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L128-L151)) |
| Groovy compilation cannot resolve Ivy reporting types | The Groovy build adds Ivy to `groovyClasspath` specifically for `@Grab` scripts ([picocli-groovy/build.gradle:L27-43](https://github.com/remkop/picocli/blob/main/picocli-groovy/build.gradle#L27-L43)) |
| Spring injection falls back | Factory attempts existing bean, then Spring bean creation, then fallback; inspect the logged failure and context ([picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java:L49-66](https://github.com/remkop/picocli/blob/main/picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L49-L66)) |
| Modern JVM fails SecurityManager-based tests | Root build enables the security manager only for Java 18 through 23; its comment explicitly notes Java 24 no longer supports enabling it ([build.gradle:L207-214](https://github.com/remkop/picocli/blob/main/build.gradle#L207-L214)) |
| Coverage unexpectedly skipped | Root build skips the JaCoCo script on Java 11+ ([build.gradle:L199-205](https://github.com/remkop/picocli/blob/main/build.gradle#L199-L205)) |

For diagnostics, launch the application with the trace property; valid levels and default selection are in [src/main/java/picocli/CommandLine.java:L18521-18555](https://github.com/remkop/picocli/blob/main/src/main/java/picocli/CommandLine.java#L18521-L18555):

```powershell
java -Dpicocli.trace=DEBUG -cp .opencode/tmp/classes Greet --user Ada
```

For help-output tuning, use usage configuration rather than editing parser internals; width and ANSI switches are documented in the core chapter. For native-image deployment, move model metadata generation to the codegen processor and inspect its generated configuration. Choose optimizations only after measuring your application's actual parsing, startup or generation workload; these source paths do not supply a performance baseline.
