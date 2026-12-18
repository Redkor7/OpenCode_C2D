# Picocli Developer Guide

## Table of Contents

- [1. Project Overview](#1-project-overview)
- [2. Getting Started](#2-getting-started)
- [3. Parser Core](#3-parser-core)
  - [Overview](#core-overview) · [Architecture](#core-architecture) · [API](#core-api) · [Dependencies](#core-dependencies) · [Setup](#core-setup) · [Examples](#core-examples)
- [4. Completion Support](#4-completion-support)
  - [Overview](#completion-overview) · [Architecture](#completion-architecture) · [API](#completion-api) · [Dependencies](#completion-dependencies) · [Setup](#completion-setup) · [Examples](#completion-examples)
- [5. Code Generation](#5-code-generation)
  - [Overview](#codegen-overview) · [Architecture](#codegen-architecture) · [API](#codegen-api) · [Dependencies](#codegen-dependencies) · [Setup](#codegen-setup) · [Examples](#codegen-examples)
- [6. Groovy Scripting](#6-groovy-scripting)
  - [Overview](#groovy-overview) · [Architecture](#groovy-architecture) · [API](#groovy-api) · [Dependencies](#groovy-dependencies) · [Setup](#groovy-setup) · [Examples](#groovy-examples)
- [7. Terminal Integration](#7-terminal-integration)
  - [Overview](#terminal-overview) · [Architecture](#terminal-architecture) · [API](#terminal-api) · [Dependencies](#terminal-dependencies) · [Setup](#terminal-setup) · [Examples](#terminal-examples)
- [8. Spring Integration](#8-spring-integration)
  - [Overview](#spring-overview) · [Architecture](#spring-architecture) · [API](#spring-api) · [Dependencies](#spring-dependencies) · [Setup](#spring-setup) · [Examples](#spring-examples)
- [9. Examples and Tests](#9-examples-and-tests)
- [10. Troubleshooting and Reference](#10-troubleshooting-and-reference)

# 1. Project Overview

Picocli builds command-line applications from annotated Java objects or a programmatic command model. It converts argument strings into typed values, binds them to application state, and provides usage help, subcommands, completion, and execution handling. The `picocli` package exposes two top-level public classes: [CommandLine](../src/main/java/picocli/CommandLine.java#L148-L235) for parsing and execution, and [AutoComplete](../src/main/java/picocli/AutoComplete.java#L50-L87) for completion.

The checkout declares `4.7.8-SNAPSHOT` in both [dependencies.gradle:11](../dependencies.gradle#L5-L13) and [CommandLine.VERSION](../src/main/java/picocli/CommandLine.java#L148-L151). The root [pom.xml:4-9](../pom.xml#L4-L9) instead declares `4.0.0-alpha-3`; do not treat that POM as an equivalent multi-module build for this checkout.

| Boundary | Responsibility | Build/source evidence |
|---|---|---|
| Root project | Parser, annotations, command model, help, runtime completion and script generation | [build.gradle:25-28](../build.gradle#L25-L28), [core source](../src/main/java/picocli/CommandLine.java#L148-L235) |
| `picocli-codegen` | Compile-time command models, GraalVM configuration and man-page generation | [build.gradle:5-21](../picocli-codegen/build.gradle#L5-L21) |
| `picocli-groovy` | Script base classes and AST transformation | [PicocliScript2.java:27-37](../picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java#L27-L37) |
| `picocli-shell-jline2` / `picocli-shell-jline3` | Adapt the command model to terminal completion and JLine 3 command registries | [JLine 2 adapter](../picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L10-L55), [JLine 3 registry](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L134-L161) |
| `picocli-spring-boot-starter` | Spring object creation and conditional factory beans | [factory](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L19-L68), [configuration](../picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L16-L32) |
| Examples and compatibility suites | Demonstrate integrations and test Java-version-specific behavior | [settings.gradle:1-26](../settings.gradle#L1-L26) |

This is a library with optional adapters, not a network service. Its shared model links command parsing, help rendering, code generation, and completion, so changes to model semantics can affect several modules.

```plantuml
@startuml
package "Root: picocli" {
  class CommandLine
  class "Model.CommandSpec" as Spec
  class AutoComplete
}
CommandLine --> Spec
AutoComplete --> Spec
package "Optional modules" {
  class "picocli-codegen" as Codegen
  class "picocli-groovy" as Groovy
  class "picocli-shell-jline2/3" as Shell
  class "picocli-spring-boot-starter" as Spring
}
Codegen --> Spec
Groovy --> CommandLine
Shell --> AutoComplete
Spring --> CommandLine : IFactory
@enduml
```

# 2. Getting Started

Use the checked-in Gradle wrapper to build this source tree. Its [wrapper configuration](../gradle/wrapper/gradle-wrapper.properties#L1-L5) selects Gradle `8.14`, while [settings.gradle](../settings.gradle#L1-L26) chooses modules according to the JDK running Gradle.

For a modern contributor setup, use JDK 17 and make its tools available to the wrapper. This matches the starter's Java 17 branch and the root's conditional Error Prone integration; the old Java source targets in [build.gradle:86-93](../build.gradle#L86-L93) are not a statement that Gradle 8.14 itself runs on Java 5.

Run these commands from the repository root in PowerShell; `:test` targets the root parser tests, while `test` selects test tasks across included projects.

```powershell
.\gradlew.bat projects
.\gradlew.bat :test
.\gradlew.bat :jar
.\gradlew.bat test
```

For an application consuming a published release, the repository's [Gradle annotation-processing example](../picocli-examples/annotation-processing/example-gradle-project/build.gradle#L19-L22) uses the dependency below. That release version is distinct from this checkout's snapshot version; optional modules use the same `info.picocli` group and their own module artifact names.

```groovy
dependencies {
    implementation 'info.picocli:picocli:4.7.7'
    annotationProcessor 'info.picocli:picocli-codegen:4.7.7'
}
```

The annotation processor is optional for normal JVM parsing. Start with the runtime dependency alone if you do not need generated native-image metadata.

The following complete command adapts the repository's [Example.java:27-52](../picocli-examples/src/main/java/picocli/examples/Example.java#L27-L52) and the standard-help pattern in [CommandLine.java:65-89](../src/main/java/picocli/CommandLine.java#L65-L89). Save it as `FilesCommand.java` in your application: it accepts one or more files, supports repeated verbosity flags, and lets the execution API handle help and invalid input.

```java
import java.io.File;
import picocli.CommandLine;
import picocli.CommandLine.Command;
import picocli.CommandLine.Option;
import picocli.CommandLine.Parameters;

@Command(name = "files", mixinStandardHelpOptions = true)
public class FilesCommand implements Runnable {
    @Option(names = {"-v", "--verbose"})
    private boolean[] verbose = new boolean[0];
    @Parameters(arity = "1..*", paramLabel = "FILE")
    private File[] files;

    @Override
    public void run() {
        if (verbose.length > 0) {
            System.out.println(files.length + " files to process...");
        }
    }

    public static void main(String[] args) {
        System.exit(new CommandLine(new FilesCommand()).execute(args));
    }
}
```

Invoke the application with `--help` to inspect its argument contract, then pass `-v` and a filename to run it. The library's [execute implementation](../src/main/java/picocli/CommandLine.java#L2169-L2191) returns an exit code; the application above explicitly chooses to terminate the JVM.

# 3. Parser Core

<a id="core-overview"></a>
## Overview

The `picocli` package keeps its parser API and most supporting types nested inside [CommandLine](../src/main/java/picocli/CommandLine.java#L148-L235). This makes the command model, annotations, execution policies, help renderers, and exception types available without a framework dependency.

Use [parseArgs](../src/main/java/picocli/CommandLine.java#L1551-L1554) when application code must inspect parse results and control execution itself. Use [execute](../src/main/java/picocli/CommandLine.java#L2169-L2191) when standard help handling, execution, and exit-code handling should stay in one path.

<a id="core-architecture"></a>
## Architecture

Construction creates a model from the annotated object, applies configured model transformations, and validates the model. The private interpreter consumes arguments and updates that model and its user-object bindings, while the execution strategy decides which matched command runs.

Evidence: [constructor flow](../src/main/java/picocli/CommandLine.java#L227-L245), [model bindings](../src/main/java/picocli/CommandLine.java#L12139-L12240), [Interpreter](../src/main/java/picocli/CommandLine.java#L13397-L15049), and [execution flow](../src/main/java/picocli/CommandLine.java#L2169-L2191).

```plantuml
@startuml
actor Caller
participant CommandLine
participant Interpreter
participant "CommandSpec / argument bindings" as Model
participant "IExecutionStrategy (default RunLast)" as Strategy
participant "User command" as User
Caller -> CommandLine : execute(args)
CommandLine -> CommandLine : clearExecutionResults()
CommandLine -> Interpreter : parseArgs via parser
Interpreter -> Model : match, convert, bind values
Interpreter --> CommandLine : ParseResult
CommandLine -> Strategy : execute(ParseResult)
Strategy -> User : run / call / command method
Strategy --> Caller : exit code via CommandLine
@enduml
```

The model is an in-memory object graph, not a persistence schema. [CommandSpec](../src/main/java/picocli/CommandLine.java#L6251-L7583) owns command metadata and its child commands; [ArgSpec](../src/main/java/picocli/CommandLine.java#L8761-L9951) provides common argument metadata for [OptionSpec](../src/main/java/picocli/CommandLine.java#L9993-L10238) and [PositionalParamSpec](../src/main/java/picocli/CommandLine.java#L10280-L10377).

```plantuml
@startuml
entity CommandSpec
entity OptionSpec
entity PositionalParamSpec
entity ArgGroupSpec
entity ParserSpec
entity UsageMessageSpec
CommandSpec ||--o{ CommandSpec : subcommands
CommandSpec ||--o{ OptionSpec : options
CommandSpec ||--o{ PositionalParamSpec : positionals
CommandSpec ||--o{ ArgGroupSpec : groups
CommandSpec ||--|| ParserSpec : parser settings
CommandSpec ||--|| UsageMessageSpec : help settings
@enduml
```

<a id="core-api"></a>
## API

### Entry Points

| Public signature | Parameters and result | Source |
|---|---|---|
| `CommandLine(Object command)` | Annotated instance, class, method, or model accepted by the constructor contract; creates a parser or throws an initialization error | [198-200](../src/main/java/picocli/CommandLine.java#L177-L200) |
| `CommandLine(Object command, IFactory factory)` | Adds a factory for declaratively registered subcommands and helpers | [202-225](../src/main/java/picocli/CommandLine.java#L202-L225) |
| `ParseResult parseArgs(String... args)` | Parses input strings and returns match information; may throw a parameter error | [1551-1554](../src/main/java/picocli/CommandLine.java#L1551-L1554) |
| `int execute(String... args)` | Parses, delegates to the execution strategy, handles exceptions, and returns an exit code | [2169-2191](../src/main/java/picocli/CommandLine.java#L2169-L2191) |
| `CommandSpec getCommandSpec()` | Returns the associated model | [266](../src/main/java/picocli/CommandLine.java#L262-L266) |
| `CommandLine addMixin(String name, Object mixin)` | Adds reusable options and positional parameters; returns this parser | [278-281](../src/main/java/picocli/CommandLine.java#L268-L281) |
| `CommandLine addSubcommand(Object command)` | Registers a child by its declared name; returns this parser | [305-307](../src/main/java/picocli/CommandLine.java#L295-L307) |
| `<K> CommandLine registerConverter(Class<K> cls, ITypeConverter<K> converter)` | Registers string conversion for a target type; returns this parser | [3394-3400](../src/main/java/picocli/CommandLine.java#L3394-L3400) |

### Annotation Contract

| Annotation | Role and notable attributes | Source |
|---|---|---|
| `@Command` | Command name, descriptions, subcommands, version, standard help and execution settings | [4545-4892](../src/main/java/picocli/CommandLine.java#L4545-L4892) |
| `@Option` | Named arguments, aliases, arity, conversion, defaults and required flags | [3708-4142](../src/main/java/picocli/CommandLine.java#L3708-L4142) |
| `@Parameters` | Positional arguments with index, arity and conversion metadata | [4168-4388](../src/main/java/picocli/CommandLine.java#L4168-L4388) |
| `@ArgGroup` | Exclusive or co-occurring argument groups and multiplicity | [4934-4966](../src/main/java/picocli/CommandLine.java#L4934-L4966) |
| `@Mixin` | Reuse an object's options and positional arguments | [4469-4476](../src/main/java/picocli/CommandLine.java#L4469-L4476) |
| `@ParentCommand` | Inject the parent command into a child | [4421-4423](../src/main/java/picocli/CommandLine.java#L4421-L4423) |
| `@Spec` | Inject the command model | [4490-4508](../src/main/java/picocli/CommandLine.java#L4490-L4508) |
| `@Unmatched` | Bind unmatched input for application-defined handling | [4431-4433](../src/main/java/picocli/CommandLine.java#L4431-L4433) |

### Extension Interfaces

| Interface | Contract and purpose | Source |
|---|---|---|
| `ITypeConverter<K>` | `K convert(String value) throws Exception`: turn one string into an application type | [5005-5020](../src/main/java/picocli/CommandLine.java#L5005-L5020) |
| `IFactory` | `<K> K create(Class<K> cls) throws Exception`: instantiate commands and helpers | [5594-5603](../src/main/java/picocli/CommandLine.java#L5594-L5603) |
| `IVersionProvider` | `String[] getVersion() throws Exception`: supply version lines dynamically | [5026-5033](../src/main/java/picocli/CommandLine.java#L5026-L5033) |
| `IDefaultValueProvider` | `String defaultValue(ArgSpec argSpec) throws Exception`: supply an argument default | [5097-5109](../src/main/java/picocli/CommandLine.java#L5097-L5109) |
| `IExecutionStrategy` | `int execute(ParseResult parseResult)`: control command execution | [1658-1669](../src/main/java/picocli/CommandLine.java#L1658-L1669) |
| `IParameterExceptionHandler` | Handle invalid input with access to the exception and original arguments | [1737-1746](../src/main/java/picocli/CommandLine.java#L1737-L1746) |
| `IExecutionExceptionHandler` | Handle application failures with command and parse-result context | [1773-1786](../src/main/java/picocli/CommandLine.java#L1773-L1786) |
| `IModelTransformer` | Transform a command model before validation | [5071-5087](../src/main/java/picocli/CommandLine.java#L5071-L5087) |
| `IParameterConsumer` / `IParameterPreprocessor` | Customize argument consumption or preprocessing | [5148-5174](../src/main/java/picocli/CommandLine.java#L5148-L5174), [5222-5296](../src/main/java/picocli/CommandLine.java#L5222-L5296) |
| `INegatableOptionTransformer` | Map between positive and negative option names | [5316-5330](../src/main/java/picocli/CommandLine.java#L5316-L5330) |
| `IHelpFactory` / `IHelpSectionRenderer` | Create help objects or render custom sections | [5538-5545](../src/main/java/picocli/CommandLine.java#L5538-L5545), [15532-15541](../src/main/java/picocli/CommandLine.java#L15532-L15541) |

Use [RunFirst](../src/main/java/picocli/CommandLine.java#L2337-L2384), [RunLast](../src/main/java/picocli/CommandLine.java#L2423-L2494), or [RunAll](../src/main/java/picocli/CommandLine.java#L2500-L2561) to choose which commands in a parsed hierarchy execute. The default field is [RunLast](../src/main/java/picocli/CommandLine.java#L154-L175), so parent commands do not all run automatically.

The [Help API](../src/main/java/picocli/CommandLine.java#L15581-L18477) provides option and parameter renderers, layouts, text tables, color schemes, and ANSI text. The [ParseResult API](../src/main/java/picocli/CommandLine.java#L12493-L13369) exposes matches and nested results, while [ParserSpec](../src/main/java/picocli/CommandLine.java#L8542-L8757) controls parsing and [UsageMessageSpec](../src/main/java/picocli/CommandLine.java#L7652-L8539) controls help.

The source links above are the detailed reference for overloads, builder attributes, and legacy handler APIs. The generated `tmp/source_insights.json` also inventories public method signatures and nested type ranges across the production Java modules.

<a id="core-dependencies"></a>
## Dependencies

The parser core imports JDK APIs and its own nested types, rather than external application frameworks. Its [JPMS descriptor](../src/main/java9/module-info.java#L79-L82) names the module `info.picocli`, exports `picocli`, and declares `requires static java.sql`.

The root's JUnit, Hamcrest, Groovy, Jansi, and system-rules declarations are [test dependencies](../build.gradle#L110-L118), not evidence of mandatory runtime framework dependencies. Keep optional shell, scripting, and dependency-injection adapters separate when choosing an application's classpath.

<a id="core-setup"></a>
## Setup

Define argument contracts with annotations or build the model explicitly. No server, database, or service credentials are involved in the parser constructor; application-specific settings belong in your own options, defaults, and factories.

Register custom type converters after constructing the subcommand hierarchy. The [subcommand API documentation](../src/main/java/picocli/CommandLine.java#L336-L339) warns that converter registration only reaches the hierarchy that exists at registration time.

<a id="core-examples"></a>
## Examples

Use the programmatic model when commands must be assembled dynamically instead of discovered from annotations. This example follows the builders in [CommandSpec](../src/main/java/picocli/CommandLine.java#L6369-L6369) and [OptionSpec](../src/main/java/picocli/CommandLine.java#L9993-L10238); it parses only and leaves business execution to the caller.

```java
import picocli.CommandLine;
import picocli.CommandLine.Model.CommandSpec;
import picocli.CommandLine.Model.OptionSpec;

public class ModelDemo {
    public static void main(String[] args) {
        CommandSpec spec = CommandSpec.create().name("model-demo");
        spec.addOption(OptionSpec.builder("-v", "--verbose")
                .type(boolean.class).build());
        CommandLine.ParseResult result = new CommandLine(spec).parseArgs(args);
        System.out.println(result.hasMatchedOption("--verbose"));
    }
}
```

# 4. Completion Support

<a id="completion-overview"></a>
## Overview

[AutoComplete](../src/main/java/picocli/AutoComplete.java#L50-L87) serves two workflows: produce shell completion scripts or compute candidates for an interactive line editor. Both use the command model so users see options and subcommands consistent with the parser.

<a id="completion-architecture"></a>
## Architecture

The runtime [complete implementation](../src/main/java/picocli/AutoComplete.java#L892-L957) temporarily enables error collection to parse partial input and uses tentative matches to choose candidates. A `finally` block restores the prior error-collection setting, which matters when a shell reuses the same model.

```plantuml
@startuml
start
:Validate model, tokens and cursor indices;
:Remember collectErrors setting;
:Parse partial input with collectErrors enabled;
:Use tentative matches to select candidate context;
:Filter candidates by committed prefix;
:Restore collectErrors in finally;
:Return cursor or -1;
stop
@enduml
```

<a id="completion-api"></a>
## API

| Public API | Inputs and output | Source |
|---|---|---|
| `static String bash(String scriptName, CommandLine commandLine)` | Script command name and parser; returns shell script text | [526-542](../src/main/java/picocli/AutoComplete.java#L526-L542) |
| `static void bash(String scriptName, File out, File command, CommandLine commandLine) throws IOException` | Writes completion output and an optional command wrapper | [497-518](../src/main/java/picocli/AutoComplete.java#L497-L518) |
| `static int complete(CommandSpec spec, String[] args, int argIndex, int positionInArg, int cursor, List<CharSequence> candidates)` | Tokenized input and cursor context; populates candidates and returns cursor or `-1` | [892-957](../src/main/java/picocli/AutoComplete.java#L892-L957) |
| `static void main(String... args)` | Standalone script-generation CLI | [73-87](../src/main/java/picocli/AutoComplete.java#L73-L87) |
| `GenerateCompletion` | Runnable subcommand that prints completion for the root command | [220-244](../src/main/java/picocli/AutoComplete.java#L220-L244) |

<a id="completion-dependencies"></a>
## Dependencies

Script generation and runtime candidate generation ship in the core package. JLine is only needed for the adapters in [Terminal Integration](#7-terminal-integration), not for creating script text through the core API.

<a id="completion-setup"></a>
## Setup

The [standalone generator](../src/main/java/picocli/AutoComplete.java#L137-L196) requires the fully qualified annotated command class on the classpath. Options include `--factory`, `--name`, `--completionScript`, `--writeCommandScript`, and `--force`; existing output is protected unless overwrite is requested.

The generator defines exit codes `0` success, `1` invalid input, `2` existing command script, `3` existing completion script, and `4` execution error. Unlike ordinary application mains, it only calls `System.exit` when `picocli.autocomplete.systemExitOnSuccess` or `picocli.autocomplete.systemExitOnError` is defined and not `false`; see [exit control](../src/main/java/picocli/AutoComplete.java#L54-L99).

<a id="completion-examples"></a>
## Examples

Generate completion after compiling the application from [Getting Started](#2-getting-started). On Windows, separate classpath entries with a semicolon and replace the example application/JAR locations with your actual build output.

```powershell
java -cp "app.jar;picocli-4.7.8-SNAPSHOT.jar" picocli.AutoComplete --name files --completionScript files_completion FilesCommand
```

The generated script targets a shell, not PowerShell completion. The built-in [GenerateCompletion Javadoc](../src/main/java/picocli/AutoComplete.java#L210-L227) also shows how an installed command can print completion for sourcing in Bash/Zsh.

# 5. Code Generation

<a id="codegen-overview"></a>
## Overview

The `picocli-codegen` module reuses the command model to generate documentation and native-image configuration. Its [build definition](../picocli-codegen/build.gradle#L5-L21) depends on the root library, so generation remains optional for ordinary JVM applications.

The `picocli.codegen.annotation.processing` package constructs model information from compiler elements rather than runtime field reflection. Its [AbstractCommandSpecProcessor](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L94-L175) coordinates processing, with metadata wrappers for type information, converters, providers, and members.

<a id="codegen-architecture"></a>
## Architecture

The [native-image processor](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L16-L48) composes reflection, resource, and proxy generators. Runtime generator entry points provide another route when a command model can be built from loadable command classes.

```plantuml
@startuml
class AbstractCommandSpecProcessor
class AbstractCompositeGeneratorProcessor
class NativeImageConfigGeneratorProcessor
class ReflectConfigGen
class ResourceConfigGen
class ProxyConfigGen
AbstractCommandSpecProcessor <|-- AbstractCompositeGeneratorProcessor
AbstractCompositeGeneratorProcessor <|-- NativeImageConfigGeneratorProcessor
NativeImageConfigGeneratorProcessor o-- ReflectConfigGen
NativeImageConfigGeneratorProcessor o-- ResourceConfigGen
NativeImageConfigGeneratorProcessor o-- ProxyConfigGen
@enduml
```

<a id="codegen-api"></a>
## API

| Generator | Public signature or extension contract | Source |
|---|---|---|
| Reflection | `static String generateReflectionConfig(CommandSpec... specs) throws Exception` | [ReflectionConfigGenerator:151-157](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ReflectionConfigGenerator.java#L151-L157) |
| Resources | `static String generateResourceConfig(CommandSpec[] specs, String[] bundles, String[] resourceRegex)` | [ResourceConfigGenerator:117-126](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ResourceConfigGenerator.java#L117-L126) |
| Proxies | `static String generateProxyConfig(CommandSpec[] specs, String[] interfaceClasses)` | [DynamicProxyConfigGenerator:116-122](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/DynamicProxyConfigGenerator.java#L116-L122) |
| JNI | `static void main(String... args)` | [JniConfigGenerator:63-69](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/JniConfigGenerator.java#L63-L69) |
| Man pages | `static int generateManPage(File outdir, File customizablePagesDirectory, boolean[] verbosity, boolean overwriteCustomizablePages, CommandSpec... specs) throws IOException` | [ManPageGenerator:260-272](../picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L260-L272) |
| Single page | `static void writeSingleManPage(PrintWriter pw, CommandSpec spec)` | [ManPageGenerator:415-426](../picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L415-L426) |

The first three APIs return configuration text from one or more command models; resource and proxy APIs also accept extra bundles, patterns, or interface names. Man-page generation writes files, while the single-page API writes to a caller-supplied writer.

<a id="codegen-dependencies"></a>
## Dependencies

The Java generation code uses the root model and compiler APIs; the Gradle documentation workflow also applies Asciidoctor. [generateManpageAsciiDoc and asciidoctor](../picocli-codegen/build.gradle#L62-L94) first create AsciiDoc and then render man-page and HTML output, rather than treating AsciiDoc text as an already rendered manual.

<a id="codegen-setup"></a>
## Setup

Add the codegen artifact to the annotation-processor configuration to enable compile-time generation. The [processor service file](../picocli-codegen/src/main/resources/META-INF/services/javax.annotation.processing.Processor#L1-L1) registers the native-image processor; its [configuration constants](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L16-L37) define supported options and `META-INF/native-image/picocli-generated/` as the base output path.

Use the `project` processor option to control the generated path below that base. Inspect the processor's supported-option list before adding disable, bundle, pattern, or interface options; these are compiler options, not core parser environment variables.

<a id="codegen-examples"></a>
## Examples

Run the module's documentation tasks to reproduce its own generated man-page sources and rendered documentation. These task names and their dependency chain are defined in [picocli-codegen/build.gradle](../picocli-codegen/build.gradle#L62-L94).

```powershell
.\gradlew.bat :picocli-codegen:generateManpageAsciiDoc
.\gradlew.bat :picocli-codegen:asciidoctor
```

For application-specific native-image setup, start from the checked-in [Gradle processor example](../picocli-examples/annotation-processing/example-gradle-project/build.gradle#L19-L22). This keeps processor dependencies separate from the application's runtime classpath.

# 6. Groovy Scripting

<a id="groovy-overview"></a>
## Overview

The `picocli.groovy` package adapts script execution so argument parsing and help do not need to be rewritten in each script. [PicocliScript2](../picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java#L27-L37) selects [PicocliBaseScript2](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L79-L95), while the older [PicocliScript](../picocli-groovy/src/main/java/picocli/groovy/PicocliScript.java#L88-L96) and [PicocliBaseScript](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java#L64-L79) remain present.

<a id="groovy-architecture"></a>
## Architecture

The annotation registers [PicocliScriptASTTransformation](../picocli-groovy/src/main/java/picocli/groovy/PicocliScriptASTTransformation.java#L45-L203), which changes the script base class. The modern base class [run method](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L156-L162) builds a parser, executes script arguments, and returns its execution result.

```plantuml
@startuml
class "Groovy Script" as Script
class PicocliBaseScript2
class PicocliScriptASTTransformation
class CommandLine
PicocliBaseScript2 <|-- Script
PicocliScriptASTTransformation --> Script : sets base class
PicocliBaseScript2 --> CommandLine : createCommandLine / execute
@enduml
```

<a id="groovy-api"></a>
## API

| Public contract | Purpose | Source |
|---|---|---|
| `@PicocliScript2`, `Class<?> value()` | Select a custom base class, defaulting to the modern script base | [91-97](../picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java#L91-L97) |
| `abstract Object call()` | Script body execution contract | [95](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L95-L95) |
| `Object run()` | Script lifecycle entry point | [156-162](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L156-L162) |
| `String[] getScriptArguments()` | Retrieve arguments supplied to the script | [216-218](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L216-L218) |
| `CommandLine createCommandLine()` | Customize parser creation and handlers | [294-300](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L294-L300) |

<a id="groovy-dependencies"></a>
## Dependencies

The module exposes the root parser and compiles against Groovy as a `compileOnly` dependency. Its [build.gradle:23-35](../picocli-groovy/build.gradle#L23-L35) also adds Ivy to the Groovy compiler classpath to support scripts using `@Grab`.

<a id="groovy-setup"></a>
## Setup

Provide Groovy at script runtime and include the scripting adapter with picocli. Choose the `2` annotation/base-class pair for the updated lifecycle, and use [the documented custom-base-class mechanism](../picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java#L65-L80) when overriding parser creation or exception handling.

<a id="groovy-examples"></a>
## Examples

This compact script adapts the annotation's own [example](../picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java#L38-L59). The script base handles parsing, leaving the body to perform the requested repetitions.

```groovy
@picocli.CommandLine.Command(name = "repeat")
@picocli.groovy.PicocliScript2
import groovy.transform.Field
import picocli.CommandLine.Option

@Field
@Option(names = "-x", description = "Number of repetitions")
int count

count.times { println "hi" }
```

# 7. Terminal Integration

<a id="terminal-overview"></a>
## Overview

The `picocli.shell.jline2` and `picocli.shell.jline3` packages connect the command model to interactive line editing. The JLine 2 [PicocliJLineCompleter](../picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L17-L55) and JLine 3 [PicocliJLineCompleter](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L21-L63) implement different external interfaces, so choose the adapter that matches the host shell.

<a id="terminal-architecture"></a>
## Architecture

Both adapters delegate candidate selection to the core completion API. JLine 2 splits a buffer with its whitespace delimiter, whereas JLine 3 receives parsed words and wraps each returned string in a terminal candidate.

Evidence: [JLine 2 completion](../picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L42-L54) and [JLine 3 completion](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L48-L61).

```plantuml
@startuml
class "JLine 2 PicocliJLineCompleter" as J2
class "JLine 3 PicocliJLineCompleter" as J3
class AutoComplete
class "Model.CommandSpec" as Spec
J2 --> AutoComplete : complete(tokens, cursor)
J3 --> AutoComplete : complete(words, cursor)
AutoComplete --> Spec
@enduml
```

<a id="terminal-api"></a>
## API

| Adapter API | Inputs and output | Source |
|---|---|---|
| JLine 2 `PicocliJLineCompleter(CommandSpec spec)` | Requires non-null model | [24-27](../picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L24-L27) |
| JLine 2 `int complete(String buffer, int cursor, List<CharSequence> candidates)` | Populates candidates; returns insertion position or `-1` | [29-54](../picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L29-L54) |
| JLine 3 `PicocliJLineCompleter(CommandSpec spec)` | Requires non-null model | [28-31](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L28-L31) |
| JLine 3 `void complete(LineReader reader, ParsedLine line, List<Candidate> candidates)` | Populates JLine candidates from parsed input | [48-61](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L48-L61) |
| JLine 3 `PicocliCommands(CommandLine cmd)` | Adapts subcommands to the JLine command registry | [134-142](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L134-L142) |
| JLine 3 `SystemCompleter compileCompleters()` | Creates registry completion support | [154-161](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L154-L161) |

[PicocliCommands](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L244-L338) also exposes command descriptions, aliases, names, invocation, and execution through the registry contract. Its nested [factory and clear-screen command](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L65-L128) support terminal-aware construction.

<a id="terminal-dependencies"></a>
## Dependencies

The [JLine 2 module](../picocli-shell-jline2/build.gradle#L10-L13) exposes the root library and JLine 2. The [JLine 3 module](../picocli-shell-jline3/build.gradle#L15-L18) exposes the root library plus JLine reader and console artifacts; [dependencies.gradle](../dependencies.gradle#L23-L24) pins them to `2.14.6` and `3.29.0`, respectively.

<a id="terminal-setup"></a>
## Setup

Pass the same command model that defines the application's options and subcommands to the completer. Attach the adapter to your JLine reader; these adapters provide completion and registry behavior, not an automatically started terminal loop.

<a id="terminal-examples"></a>
## Examples

For a JLine 3 application, construct its completer from the parser's model. This example wires the adapter only; the host application still owns the reader loop and command execution.

```java
import picocli.CommandLine;
import picocli.shell.jline3.PicocliJLineCompleter;

public class CompletionSetup {
    public static PicocliJLineCompleter forCommand(Object command) {
        CommandLine parser = new CommandLine(command);
        return new PicocliJLineCompleter(parser.getCommandSpec());
    }
}
```

# 8. Spring Integration

<a id="spring-overview"></a>
## Overview

The `picocli.spring` package supplies [PicocliSpringFactory](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L9-L19), allowing commands and helpers created by picocli to use Spring dependency injection. The `picocli.spring.boot.autoconfigure` package supplies [PicocliAutoConfiguration](../picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L16-L32), which registers factory beans when their corresponding bean types are absent.

<a id="spring-architecture"></a>
## Architecture

The factory first tries to obtain a bean, then asks Spring to create one if lookup fails. If that path still fails, it logs an informational message and delegates to a fallback factory; inspect this [fallback flow](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L49-L66) when injection does not behave as expected.

```plantuml
@startuml
start
:create(clazz);
if (Context lookup succeeds?) then (yes)
  :Return existing bean;
else (no)
  if (Spring createBean succeeds?) then (yes)
    :Return created bean;
  else (no)
    :Log and call fallbackFactory.create(clazz);
  endif
endif
stop
@enduml
```

<a id="spring-api"></a>
## API

| Public signature | Parameters and result | Source |
|---|---|---|
| `PicocliSpringFactory(ApplicationContext applicationContext)` | Non-null context; uses picocli's default fallback factory | [31-33](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L31-L33) |
| `PicocliSpringFactory(ApplicationContext applicationContext, CommandLine.IFactory fallbackFactory)` | Non-null context and explicit fallback | [44-47](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L44-L47) |
| `<K> K create(Class<K> clazz) throws Exception` | Returns a context bean, autowired instance, or fallback-created object | [49-59](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L49-L59) |
| `IFactory picocliSpringFactory(ApplicationContext applicationContext)` | Primary bean conditional on missing `IFactory` | [20-25](../picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L20-L25) |
| `PicocliSpringFactory picocliSpringFactoryImpl(ApplicationContext applicationContext)` | Concrete factory bean conditional on its type being absent | [27-31](../picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L27-L31) |

<a id="spring-dependencies"></a>
## Dependencies

On Java 17 or newer, the [starter build](../picocli-spring-boot-starter/build.gradle#L10-L65) targets Java 17 and uses the configured Spring Boot `3.1.2`. On older supported build JDKs it targets Java 8 and selects Boot `2.7.12`; the root settings only include this module on Java 8 or newer.

<a id="spring-setup"></a>
## Setup

Use the starter when the application already runs in a Spring context, or pass its factory explicitly to the parser constructor. The configuration is conditional on the parser class being available and does not itself execute a command or call `System.exit`.

<a id="spring-examples"></a>
## Examples

This explicit integration accepts an annotated command object and a Spring context. It lets picocli use the factory for declaratively registered objects while the caller remains responsible for creating the top-level object it passes.

```java
import org.springframework.context.ApplicationContext;
import picocli.CommandLine;
import picocli.spring.PicocliSpringFactory;

public class SpringCommandRunner {
    public static int execute(ApplicationContext context,
                              Object command, String[] args) {
        CommandLine.IFactory factory = new PicocliSpringFactory(context);
        return new CommandLine(command, factory).execute(args);
    }
}
```

# 9. Examples and Tests

The [examples build](../picocli-examples/build.gradle#L13-L35) enables Groovy, Kotlin, Scala, and Java support to demonstrate usage beyond plain Java classes. Browse the examples by task: subcommands, default providers, converters, custom help, interactive input, localization, validation, completion, and programmatic models each have focused source directories.

| Location | Purpose and entry point |
|---|---|
| `picocli-examples/src/main/java/picocli/examples` | Java application patterns; begin with [Example.java](../picocli-examples/src/main/java/picocli/examples/Example.java#L27-L52) |
| `picocli-examples/annotation-processing` | Gradle and Maven processor setups; [Gradle dependency example](../picocli-examples/annotation-processing/example-gradle-project/build.gradle#L19-L22) |
| `picocli-examples/generate-man-pages` | Application documentation build examples; [Gradle setup](../picocli-examples/generate-man-pages/example-gradle-project/build.gradle#L32-L48) |
| `src/test/java/picocli` | Root parser regression tests |
| `src/test/resources` / `src/test/dejagnu.tests` | Fixtures and shell-completion test infrastructure |
| `picocli-tests-java8` | Additional Java 8 tests; [build.gradle](../picocli-tests-java8/build.gradle#L10-L15) |
| `picocli-tests-java9plus` | Newer-JDK regression tests; [build.gradle](../picocli-tests-java9plus/build.gradle#L10-L27) |
| `picocli-codegen-tests-java9plus` | Compiler-processing tests and test processors; [build.gradle](../picocli-codegen-tests-java9plus/build.gradle#L15-L29) |
| `picocli-tests-java567` | Separate legacy build reusing root sources and tests; [build.gradle](../picocli-tests-java567/build.gradle#L24-L35) |
| `picocli-tests-jpms-modules` | Separate modular application and integration-test build; [build.gradle](../picocli-tests-jpms-modules/build.gradle#L13-L39) |

The two separate compatibility builds are not included by the root [settings.gradle](../settings.gradle#L1-L26). Likewise, the root only includes Java 9+ suites when its build JDK satisfies that condition, so check `projects` before assuming a suite ran.

Run a focused adapter or generator test task when changing that boundary, then run broader tests to catch shared-model effects. These commands select included project test tasks without invoking publishing or release workflows.

```powershell
.\gradlew.bat :picocli-codegen:test
.\gradlew.bat :picocli-shell-jline3:test
.\gradlew.bat :picocli-spring-boot-starter:test
.\gradlew.bat test
```

# 10. Troubleshooting and Reference

### Build Diagnostics

If dependency versions appear inconsistent, compare [dependencies.gradle](../dependencies.gradle#L5-L31), the module build file, and the root [pom.xml](../pom.xml#L4-L9). The Gradle configuration is the source of the documented module graph and snapshot version.

If a Java 5 language-level setting causes `module-info.java` syntax errors in an IDE, follow the [descriptor's setup notes](../src/main/java9/module-info.java#L18-L26) and exclude the `java9` folder from that old-language source set. Do not mix the module descriptor into an ordinary Java 5 compilation.

The [root build](../build.gradle#L199-L213) skips its old JaCoCo setup on Java 11+ and enables the Security Manager test property only on Java 18 through 23. Treat legacy compatibility test failures separately from parser behavior, especially when comparing different build JDKs.

### Parsing Diagnostics

Use [ParameterException](../src/main/java/picocli/CommandLine.java#L18662-L18740) and its command context to report invalid input when calling the parse-only API. For the execution API, customize [IParameterExceptionHandler](../src/main/java/picocli/CommandLine.java#L1737-L1746) rather than assuming a surrounding catch block will receive every parse failure.

Distinguish model-definition problems from user-input failures and application exceptions. The source defines [InitializationException](../src/main/java/picocli/CommandLine.java#L18628-L18632), [ExecutionException](../src/main/java/picocli/CommandLine.java#L18637-L18652), and [TypeConversionException](../src/main/java/picocli/CommandLine.java#L18655-L18660), followed by specialized missing, unmatched, duplicate, and overwritten-argument exceptions.

### Completion Diagnostics

If standalone completion generation refuses to overwrite output, inspect the existing script before using `--force`. If candidates appear wrong in a terminal, verify the command model and cursor/token indices before changing the application parser contract.

### Extension Choices

Choose a converter for a new value type, a default-value provider for external defaults, a factory for dependency injection, and an execution strategy for cross-cutting command execution. These are separate contracts in the [core extension reference](#core-api), so use the smallest applicable hook rather than replacing the parser.

For custom help, start with the [Help rendering API](../src/main/java/picocli/CommandLine.java#L15581-L18477) and [UsageMessageSpec](../src/main/java/picocli/CommandLine.java#L7652-L8539). For model-driven tools, start with the programmatic API and the [compile-time processor](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L94-L175).

### Reference Sources

The upstream [user manual](https://picocli.info/) is linked from the core's [class documentation](../src/main/java/picocli/CommandLine.java#L55-L63). For this checkout's exact overloads and attributes, use the local line-anchored sources and the generated API inventory rather than assuming a different release's manual is identical.

The project includes [LICENSE](../LICENSE#L1-L9) and [NOTICE-DOCS](../NOTICE-DOCS#L1-L10). Consult those files when redistributing code or documentation, and keep licensing separate from application runtime configuration.
