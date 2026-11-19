# Picocli Developer Guide

## Table of Contents

- [1. Project and Getting Started](#1-project-and-getting-started)
  - [Repository Map](#repository-map)
  - [Build Prerequisites](#build-prerequisites)
  - [First Annotated Command](#first-annotated-command)
- [2. Core Command Runtime](#2-core-command-runtime)
  - [Overview](#overview), [Architecture](#architecture), [API](#api), [Dependencies](#dependencies), [Setup](#setup), [Examples](#examples)
- [3. Completion Generation](#3-completion-generation)
  - [Overview](#overview-1), [Architecture](#architecture-1), [API](#api-1), [Dependencies](#dependencies-1), [Setup](#setup-1), [Examples](#examples-1)
- [4. Code Generation](#4-code-generation)
  - [Overview](#overview-2), [Architecture](#architecture-2), [API](#api-2), [Dependencies](#dependencies-2), [Setup](#setup-2), [Examples](#examples-2)
- [5. Groovy Scripts](#5-groovy-scripts)
  - [Overview](#overview-3), [Architecture](#architecture-3), [API](#api-3), [Dependencies](#dependencies-3), [Setup](#setup-3), [Examples](#examples-3)
- [6. JLine Shell Integration](#6-jline-shell-integration)
  - [Overview](#overview-4), [Architecture](#architecture-4), [API](#api-4), [Dependencies](#dependencies-4), [Setup](#setup-4), [Examples](#examples-4)
- [7. Spring Dependency Injection](#7-spring-dependency-injection)
  - [Overview](#overview-5), [Architecture](#architecture-5), [API](#api-5), [Dependencies](#dependencies-5), [Setup](#setup-5), [Examples](#examples-5)
- [8. Testing and Troubleshooting](#8-testing-and-troubleshooting)
  - [Contributor Test Workflows](#contributor-test-workflows)
  - [Common Failure Modes](#common-failure-modes)
  - [Extension Decision Guide](#extension-decision-guide)
  - [Further Source Reading](#further-source-reading)

# 1. Project and Getting Started

### Repository Map

Picocli turns command-line arguments into typed values and runs application commands. It supports annotations and a programmatic model, so an application can describe a fixed CLI or build one at runtime. The checked-out source declares version **4.7.8-SNAPSHOT**, not a published release guarantee ([CommandLine.java:L148-151](../src/main/java/picocli/CommandLine.java#L148-L151), [dependencies.gradle:L5-12](../dependencies.gradle#L5-L12)).

The root package `picocli` supplies the command runtime and completion support. Optional projects keep framework-specific code outside that core, so a plain Java command need not depend on Spring, Groovy or JLine. Gradle includes these projects through [settings.gradle:L1-26](../settings.gradle#L1-L26).

| Location | Responsibility | Entry points |
|---|---|---|
| `src/main/java/picocli` | Parsing, model, execution, help and completion | [CommandLine.java:L148-235](../src/main/java/picocli/CommandLine.java#L148-L235), [AutoComplete.java:L50-87](../src/main/java/picocli/AutoComplete.java#L50-L87) |
| `picocli-codegen` | Compile-time metadata, native-image configuration and man pages | [NativeImageConfigGeneratorProcessor.java:L16-48](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L16-L48) |
| `picocli-groovy` | Annotated Groovy scripts and script lifecycle | [PicocliBaseScript2.java:L18-79](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L18-L79) |
| `picocli-shell-jline2`, `picocli-shell-jline3` | Interactive completion and JLine command integration | [JLine 2 completer:L17-55](../picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L17-L55), [JLine 3 registry:L36-44](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L36-L44) |
| `picocli-spring-boot-starter` | Spring-aware command creation and auto-configuration | [PicocliSpringFactory.java:L9-19](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L9-L19) |
| `picocli-examples` | Runnable demonstrations and sample build integrations | [Greet.java:L16-36](../picocli-examples/src/main/java/picocli/examples/Greet.java#L16-L36) |
| Java-specific test projects | Compatibility, language-feature and module-system tests | [settings.gradle:L6-26](../settings.gradle#L6-L26) |

### Build Prerequisites

Use the checked-in Gradle wrapper to keep the build tool consistent with the repository. It selects Gradle **8.14** ([gradle-wrapper.properties:L1-5](../gradle/wrapper/gradle-wrapper.properties#L1-L5)). A JDK 17 installation is a practical choice for the main build and its Spring Boot 3 branch; older compatibility targets do not mean the current wrapper runs on Java 5.

The root build selects Java 5 source/target settings before Java 9, and Java 8 settings on Java 9 or later. Spring and JLine 3 enter the project graph on Java 8 or later, while the Java-9-specific test projects require Java 9 or later ([build.gradle:L69-96](../build.gradle#L69-L96), [settings.gradle:L8-26](../settings.gradle#L8-L26)). The Spring module has a further Java-17 switch, described in [Spring Setup](#setup-5).

Run these commands from the repository root in PowerShell to inspect the project graph and build the core JAR. Dependency downloads require access to the repositories declared in the build; no application server is needed ([build.gradle:L99-118](../build.gradle#L99-L118)).

```powershell
.\gradlew.bat --version
.\gradlew.bat projects
.\gradlew.bat :jar
.\gradlew.bat :test
```

### First Annotated Command

Start with the existing greeting example to see a complete input-to-execution path. Its required option supplies the name, and its runnable body prints the greeting ([Greet.java:L23-35](../picocli-examples/src/main/java/picocli/examples/Greet.java#L23-L35)). The following compact form uses the same API; add the imports shown when copying it into an application with picocli on its classpath.

```java
import picocli.CommandLine;
import picocli.CommandLine.Command;
import picocli.CommandLine.Option;

@Command(name = "Greet", header = "%n@|green Hello world demo|@")
class Greet implements Runnable {
    @Option(names = {"-u", "--user"}, required = true, description = "The user name.")
    String userName;

    public void run() {
        System.out.println("Hello, " + userName);
    }

    public static void main(String... args) {
        new CommandLine(new Greet()).execute(args);
    }
}
```

Pass `--user Alice` to supply the required value. This particular example does not enable standard help options; add the annotation setting `mixinStandardHelpOptions = true` when you want built-in help and version options ([CommandLine.java:L63-88](../src/main/java/picocli/CommandLine.java#L63-L88)).

# 2. Core Command Runtime

## Overview

The `picocli` package exposes [CommandLine](../src/main/java/picocli/CommandLine.java#L148-L235) as the main integration point. It builds a command model from annotations or accepts an existing model, then binds parsed values to the command object. This keeps CLI validation and help handling separate from the application's business logic.

Use the high-level [execute(String...)](../src/main/java/picocli/CommandLine.java#L2169-L2191) method for normal applications. Use [parseArgs(String...)](../src/main/java/picocli/CommandLine.java#L1551-L1554) when another framework owns execution and needs the parsed result without running a command.

## Architecture

The runtime owns a command specification, interpreter, factory, output writers and execution strategy. Construction creates the model, applies model transformations and validates the resulting specification ([CommandLine.java:L154-175](../src/main/java/picocli/CommandLine.java#L154-L175), [CommandLine.java:L227-244](../src/main/java/picocli/CommandLine.java#L227-L244)). The interpreter is an implementation detail rather than the application-facing extension point.

```plantuml
@startuml
class CommandLine
class "Model.CommandSpec" as Spec
class Interpreter
interface IFactory
interface IExecutionStrategy
class RunLast
class ParseResult
CommandLine *-- Spec
CommandLine *-- Interpreter
CommandLine --> IFactory
CommandLine --> IExecutionStrategy
RunLast ..|> IExecutionStrategy
Interpreter --> ParseResult
@enduml
```

The execution path first parses input and then invokes the configured strategy. Parse failures go to the parameter exception handler; execution failures go to the execution exception handler, with a fallback for unhandled errors ([CommandLine.java:L2169-2194](../src/main/java/picocli/CommandLine.java#L2169-L2194)). The default strategy runs the last selected command rather than every command in the hierarchy.

```plantuml
@startuml
actor Caller
participant CommandLine
participant "IExecutionStrategy (default RunLast)" as Strategy
participant "Application command" as App
Caller -> CommandLine: execute(args)
CommandLine -> CommandLine: clearExecutionResults()
CommandLine -> CommandLine: parseArgs(args)
alt parsing succeeds
  CommandLine -> Strategy: execute(parseResult)
  Strategy -> App: run() or call() when applicable
  Strategy --> CommandLine: exit code
else ParameterException
  CommandLine -> CommandLine: parameterExceptionHandler
end
CommandLine --> Caller: integer exit code
@enduml
```

## API

The table lists the main application-facing contracts rather than every nested member. Follow the source ranges for the complete declarations, annotation attributes and Javadoc contracts. These contracts allow applications to replace one phase without replacing the whole parser.

| Public contract | Inputs | Result and purpose | Source |
|---|---|---|---|
| `CommandLine(Object command)` | Annotated instance, class, method or model | Creates and validates the command runtime | [L177-200](../src/main/java/picocli/CommandLine.java#L177-L200) |
| `CommandLine(Object command, IFactory factory)` | Command and object factory | Uses the factory for declaratively registered objects | [L202-235](../src/main/java/picocli/CommandLine.java#L202-L235) |
| `ParseResult parseArgs(String... args)` | Argument tokens | Returns parse metadata and populates bindings; does not run business logic | [L1551-1554](../src/main/java/picocli/CommandLine.java#L1551-L1554) |
| `int execute(String... args)` | Argument tokens | Returns an exit code after parsing, help handling and execution | [L2150-2191](../src/main/java/picocli/CommandLine.java#L2150-L2191) |
| `CommandLine addSubcommand(String name, Object command)` | Name and command object | Returns this runtime for chaining | [L309-357](../src/main/java/picocli/CommandLine.java#L309-L357) |
| `<K> CommandLine registerConverter(Class<K>, ITypeConverter<K>)` | Target type and converter | Registers conversion and returns this runtime | [L3394-3400](../src/main/java/picocli/CommandLine.java#L3394-L3400) |
| `void usage(PrintWriter writer)` | Output writer | Renders the command's usage message | [L2723-2740](../src/main/java/picocli/CommandLine.java#L2723-L2740) |
| `IExecutionStrategy` | Parsed command result | Controls which command runs and returns an exit code | [L1658-1675](../src/main/java/picocli/CommandLine.java#L1658-L1675) |
| `ITypeConverter<K>` | A string value | Produces a typed value or throws a conversion exception | [L5005-5015](../src/main/java/picocli/CommandLine.java#L5005-L5015) |
| `IFactory` | Requested class | Creates an instance or propagates creation failure | [L5594-5606](../src/main/java/picocli/CommandLine.java#L5594-L5606) |

Annotations define different parts of the CLI rather than independent parsers. [Option](../src/main/java/picocli/CommandLine.java#L3710-L3725) describes named switches and their values, while [Parameters](../src/main/java/picocli/CommandLine.java#L4170-L4185) describes positional values. [Command](../src/main/java/picocli/CommandLine.java#L4547-L4565) supplies command-level metadata and subcommands.

Reuse common argument declarations with [Mixin](../src/main/java/picocli/CommandLine.java#L4471-L4478), inject parent state with [ParentCommand](../src/main/java/picocli/CommandLine.java#L4423-L4423), and obtain model access with [Spec](../src/main/java/picocli/CommandLine.java#L4492-L4505). Use [ArgGroup](../src/main/java/picocli/CommandLine.java#L4936-L4955) when arguments must satisfy group-level constraints. These mechanisms let a command hierarchy share options without duplicating every declaration.

The model holds argument definitions and relationships, not database entities. [CommandSpec](../src/main/java/picocli/CommandLine.java#L6251-L6369) is the command node; [OptionSpec](../src/main/java/picocli/CommandLine.java#L9993-L10025) and [PositionalParamSpec](../src/main/java/picocli/CommandLine.java#L10280-L10305) describe its inputs. [ParseResult](../src/main/java/picocli/CommandLine.java#L12493-L12530) records the parsing outcome, while [Help](../src/main/java/picocli/CommandLine.java#L15581-L15615) renders usage from command metadata.

```plantuml
@startuml
entity CommandSpec {
  command metadata
}
entity OptionSpec {
  option names
}
entity PositionalParamSpec {
  positional index
}
entity ParseResult {
  matched arguments
}
CommandSpec ||--o{ OptionSpec : owns
CommandSpec ||--o{ PositionalParamSpec : owns
CommandSpec ||--o{ CommandSpec : subcommands
ParseResult }o--|| CommandSpec : describes parse of
@enduml
```

## Dependencies

The core source imports Java platform APIs and its own nested types, so framework integrations are optional rather than runtime requirements of the parser ([CommandLine.java:L16-53](../src/main/java/picocli/CommandLine.java#L16-L53)). Root test dependencies include JUnit, Hamcrest, Groovy and Jansi, which serve the test suite rather than adding those frameworks to every application ([build.gradle:L110-118](../build.gradle#L110-L118)).

## Setup

Define a command object and pass it to the runtime; no service URL, database or environment file is part of this setup. Configure writers through [setOut](../src/main/java/picocli/CommandLine.java#L1297-L1305) and [setErr](../src/main/java/picocli/CommandLine.java#L1325-L1333) when embedding the parser in tests or a host application. Output redirection helps keep CLI diagnostics separate from application output.

Choose the execution policy explicitly when a hierarchy needs non-default behavior. The built-in alternatives are first-command, last-command and all-command execution, exposed through [setExecutionStrategy](../src/main/java/picocli/CommandLine.java#L1367-L1373) and described at [CommandLine.java:L2153-2156](../src/main/java/picocli/CommandLine.java#L2153-L2156). Set custom [parameter](../src/main/java/picocli/CommandLine.java#L1421-L1425) and [execution](../src/main/java/picocli/CommandLine.java#L1444-L1448) exception handlers to adapt diagnostics and exit behavior.

## Examples

Build the model directly when command names or options are only known at runtime. The repository's [programmatic Demo:L10-36](../picocli-examples/src/main/java/picocli/examples/programmatic/Demo.java#L10-L36) wraps runnable logic without annotation inspection and adds an option through a builder. This smaller variant keeps the same separation between a command model and its execution wrapper.

```java
import picocli.CommandLine;
import picocli.CommandLine.Model.CommandSpec;
import picocli.CommandLine.Model.OptionSpec;

class DynamicCommand {
    public static void main(String[] args) {
        CommandSpec spec = CommandSpec.wrapWithoutInspection(new Runnable() {
            public void run() {
                System.out.println("Running dynamic command");
            }
        }).name("dynamic");
        spec.addOption(OptionSpec.builder("--runtime-option").build());
        int exitCode = new CommandLine(spec).execute(args);
        System.exit(exitCode);
    }
}
```

# 3. Completion Generation

## Overview

[AutoComplete](../src/main/java/picocli/AutoComplete.java#L50-L87) turns a picocli command definition into shell completion support. It can write a Bash completion script or compute candidates for an interactive adapter. Both paths reuse the command model, so completion can reflect the same option and subcommand definitions as parsing.

## Architecture

The standalone generator loads the command class, creates it through a factory and builds a command runtime. It then resolves output names, checks for existing files and writes completion artifacts ([AutoComplete.java:L166-205](../src/main/java/picocli/AutoComplete.java#L166-L205)). This check prevents accidental overwrites unless the caller explicitly requests them.

```plantuml
@startuml
start
:Parse generator arguments;
:Load command class and factory;
:Create CommandLine model;
:Resolve output paths;
if (Output exists and force is false?) then (yes)
  :Return existing-file error;
else (no)
  :Write Bash completion;
  :Return success;
endif
stop
@enduml
```

## API

| Public signature | Parameters and return | Source |
|---|---|---|
| `static String bash(String scriptName, CommandLine commandLine)` | Command name and model wrapper; returns generated script text | [L526-542](../src/main/java/picocli/AutoComplete.java#L526-L542) |
| `static void bash(String scriptName, File out, File command, CommandLine commandLine)` | Writes completion and optional command script; may throw `IOException` | [L497-518](../src/main/java/picocli/AutoComplete.java#L497-L518) |
| `static int complete(CommandSpec spec, String[] args, int argIndex, int positionInArg, int cursor, List<CharSequence> candidates)` | Model and cursor context; appends candidates and returns an insertion position | [L892-957](../src/main/java/picocli/AutoComplete.java#L892-L957) |
| `static void main(String... args)` | Standalone generator CLI | [L67-87](../src/main/java/picocli/AutoComplete.java#L67-L87) |

## Dependencies

Completion generation lives in the core artifact and uses the runtime model. Interactive terminal integration is a separate concern handled by the JLine modules in [chapter 6](#6-jline-shell-integration). The standalone generator still needs the target command class and its creation dependencies on the classpath ([AutoComplete.java:L166-173](../src/main/java/picocli/AutoComplete.java#L166-L173)).

## Setup

Specify the fully qualified command class as the required positional argument. Optional flags select a factory, command name, output file, sample command script and overwrite behavior ([AutoComplete.java:L137-162](../src/main/java/picocli/AutoComplete.java#L137-L162)). The overwrite flag is `--force`; do not use it until you have checked the output path.

The generator defines status codes 0 through 4 for success, invalid input, existing command script, existing completion script and execution error. Its `main` method calls `System.exit` only when the corresponding `picocli.autocomplete.systemExitOnSuccess` or `picocli.autocomplete.systemExitOnError` property is enabled ([AutoComplete.java:L54-99](../src/main/java/picocli/AutoComplete.java#L54-L99)). Set these properties if a build script must observe the generator's status as the JVM process exit code.

## Examples

Ask the standalone tool for its options before generating files for your application. The following Windows classpath example assumes the core JAR and an application JAR containing `my.pkg.MyClass` are available; replace that class with your own annotated command ([AutoComplete.java:L118-121](../src/main/java/picocli/AutoComplete.java#L118-L121)).

```powershell
java -cp "build/libs/picocli-4.7.8-SNAPSHOT.jar" picocli.AutoComplete --help
java -Dpicocli.autocomplete.systemExitOnError=true -cp "myapp.jar;build/libs/picocli-4.7.8-SNAPSHOT.jar" picocli.AutoComplete -n myapp -o myapp_completion my.pkg.MyClass
```

# 4. Code Generation

## Overview

The `picocli-codegen` project derives build-time artifacts from command metadata. Its packages separate annotation processing, GraalVM configuration and man-page generation, so applications can use only the relevant tool. The module depends on the root runtime rather than embedding a second parser ([picocli-codegen/build.gradle:L1-22](../picocli-codegen/build.gradle#L1-L22)).

## Architecture

[AbstractCommandSpecProcessor](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L94-L175) builds command specifications from compiler elements. Metadata classes in `picocli.codegen.annotation.processing` represent types and extension providers during compilation, when runtime objects may not exist. This lets downstream generators work with a command model without treating compiler metadata as executable application logic.

[NativeImageConfigGeneratorProcessor](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L16-L48) composes reflection, resource and proxy generators. The adjacent `picocli.codegen.aot.graalvm` package also contains standalone reflection, resource, proxy and JNI configuration generators. These tools create metadata; they do not themselves compile a native executable.

```plantuml
@startuml
class AbstractCommandSpecProcessor
class AbstractCompositeGeneratorProcessor
class NativeImageConfigGeneratorProcessor
class ReflectConfigGen
class ResourceConfigGen
class ProxyConfigGen
AbstractCompositeGeneratorProcessor --|> AbstractCommandSpecProcessor
NativeImageConfigGeneratorProcessor --|> AbstractCompositeGeneratorProcessor
NativeImageConfigGeneratorProcessor *-- ReflectConfigGen
NativeImageConfigGeneratorProcessor *-- ResourceConfigGen
NativeImageConfigGeneratorProcessor *-- ProxyConfigGen
@enduml
```

## API

| Component or contract | Inputs and output | Source |
|---|---|---|
| `AbstractCommandSpecProcessor.process(Set<? extends TypeElement>, RoundEnvironment)` | Compiler annotations and round; processes command metadata | [L163-175](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L163-L175) |
| `NativeImageConfigGeneratorProcessor.init(ProcessingEnvironment)` | Compiler environment; initializes reflection, resource and proxy delegates | [L39-47](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L39-L47) |
| `ReflectionConfigGenerator` | Command metadata to reflection configuration | [L72-95](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ReflectionConfigGenerator.java#L72-L95) |
| `ResourceConfigGenerator` | Command resources to resource configuration | [L40-60](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ResourceConfigGenerator.java#L40-L60) |
| `DynamicProxyConfigGenerator` | Command interfaces to proxy configuration | [L44-65](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/DynamicProxyConfigGenerator.java#L44-L65) |
| `JniConfigGenerator` | JNI configuration generation support | [L16-40](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/JniConfigGenerator.java#L16-L40) |
| `ManPageGenerator.call()` | Current command hierarchy and generator configuration; returns status and may throw `IOException` | [L94-111](../picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L94-L111) |

## Dependencies

The annotation-processing implementation uses Java compiler APIs and the picocli model. The man-page generator translates command help metadata to AsciiDoc rather than requiring a terminal integration. Converting that AsciiDoc to roff man-page format is a further Asciidoctor step documented in the generator's own help ([ManPageGenerator.java:L63-70](../picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L63-L70)).

## Setup

Add codegen to the annotation-processor path when generating metadata during compilation. The existing [Gradle sample:L18-22](../picocli-examples/annotation-processing/example-gradle-project/build.gradle#L18-L22) uses published version 4.7.7 for both runtime and processor; keep those versions aligned. The native-image processor writes under `META-INF/native-image/picocli-generated/` and accepts the `project` processor option to refine the output location ([processor:L27-37](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L27-L37)).

Man-page generation supports `--outdir`, `--template-dir`, verbosity and a negatable force option. Templates preserve hand-written additions through include directives, and existing templates are protected unless overwrite is enabled ([ManPageGenerator.java:L122-151](../picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L122-L151)). Keep generated content and maintained templates in separate directories to preserve that workflow.

## Examples

Use the dependency arrangement from the repository's annotation-processing sample when integrating with an external Gradle application. This example selects the release already present in that sample, rather than assuming the source snapshot has been published ([sample build:L18-22](../picocli-examples/annotation-processing/example-gradle-project/build.gradle#L18-L22)).

```groovy
dependencies {
    implementation 'info.picocli:picocli:4.7.7'
    annotationProcessor 'info.picocli:picocli-codegen:4.7.7'
}
```

# 5. Groovy Scripts

## Overview

The `picocli.groovy` package adds argument parsing to script bodies. [PicocliBaseScript2](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L18-L79) delegates execution to the modern command runtime, so scripts share Java commands' help, subcommand and exit-code behavior. The older base-script variant remains in the source for compatibility.

## Architecture

The base script obtains a command runtime, invokes a pre-parse hook and executes it with the script arguments. Parsed values populate annotated fields before the script body runs, and an after-execution hook can adapt the result ([PicocliBaseScript2.java:L97-125](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L97-L125), [customization:L51-58](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L51-L58)). This lifecycle avoids manually parsing arguments at the top of every script.

```plantuml
@startuml
class "groovy.lang.Script" as Script
class PicocliBaseScript2
interface "Callable<Object>" as Callable
class CommandLine
PicocliBaseScript2 --|> Script
PicocliBaseScript2 ..|> Callable
PicocliBaseScript2 --> CommandLine : execute script arguments
@enduml
```

## API

| Public extension | Purpose | Source |
|---|---|---|
| `PicocliScript2` annotation | Selects the modern base-script integration and allows command annotations | [base-script contract:L23-26](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L23-L26) |
| `Object call()` | Abstract script body contract | [L91-95](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L91-L95) |
| `beforeParseArgs(CommandLine)` | Customizes parser and handlers before parsing | [L51-55](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L51-L55) |
| `afterExecution(CommandLine, int, Exception)` | Customizes post-execution behavior | [L56-58](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L56-L58) |

## Dependencies

The Gradle project exports the core runtime and declares Groovy as a compile-only dependency. The host script environment must therefore provide Groovy at runtime ([picocli-groovy/build.gradle:L25-29](../picocli-groovy/build.gradle#L25-L29)). This boundary keeps a script framework dependency out of the plain Java core.

## Setup

Use the modern script annotation and mark option variables as Groovy fields. The base-script Javadoc recommends this annotation over selecting the base class directly because it enables command annotations ([PicocliBaseScript2.java:L23-46](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L23-L46)). There is no module-specific service endpoint or environment-variable requirement in this workflow.

## Examples

The following script follows the example embedded in the base-script source. It changes the greeting through an option while leaving parsing and help handling to the integration ([PicocliBaseScript2.java:L28-46](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L28-L46)).

```groovy
@Command(name = 'greet', description = 'Says hello.', mixinStandardHelpOptions = true)
@PicocliScript2
import picocli.groovy.PicocliScript2
import picocli.CommandLine.Command
import picocli.CommandLine.Option
import groovy.transform.Field

@Option(names = ['-g', '--greeting'], description = 'Type of greeting')
@Field String greeting = 'Hello'

println "${greeting} world!"
```

# 6. JLine Shell Integration

## Overview

The `picocli.shell.jline2` and `picocli.shell.jline3` packages adapt a command specification to interactive completion. Their completers bridge different JLine interfaces, so choose the module matching the terminal library in the host application ([JLine 2:L17-55](../picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L17-L55), [JLine 3:L21-63](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L21-L63)). The host still owns terminal creation and the input loop.

## Architecture

Both adapters use core completion logic rather than maintaining a second option parser. JLine 3 also exposes [PicocliCommands](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L36-L44), which implements a command registry and creates completion and description data for JLine. Its optional clear-screen command receives a terminal through a specialized factory.

```plantuml
@startuml
class "JLine 2 PicocliJLineCompleter" as J2
class "JLine 3 PicocliJLineCompleter" as J3
class AutoComplete
class "Model.CommandSpec" as Spec
class PicocliCommands
interface CommandRegistry
J2 --> AutoComplete
J3 --> AutoComplete
J2 --> Spec
J3 --> Spec
PicocliCommands ..|> CommandRegistry
@enduml
```

## API

| Contract | Inputs and result | Source |
|---|---|---|
| JLine 2 `PicocliJLineCompleter(CommandSpec)` | Model for the completion adapter | [L24-27](../picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L24-L27) |
| JLine 2 `int complete(String buffer, int cursor, List<CharSequence> candidates)` | Buffer and cursor; adds candidates and returns insertion position | [L42-54](../picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L42-L54) |
| JLine 3 `PicocliJLineCompleter(CommandSpec)` | Model for the completion adapter | [L28-31](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L28-L31) |
| JLine 3 `void complete(LineReader, ParsedLine, List<Candidate>)` | Parsed line and reader context; appends JLine candidates | [L48-62](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L48-L62) |
| `PicocliCommands(CommandLine)` | Root command; registers its subcommand names and aliases | [L134-142](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L134-L142) |
| `SystemCompleter compileCompleters()` | Builds a completer for registered command names | [L154-160](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L154-L160) |

## Dependencies

The JLine 2 project exports the core runtime and JLine 2. The JLine 3 project exports core, JLine reader and console components; shared versions are 2.14.6 and 3.29.0 respectively ([JLine 2 build:L10-13](../picocli-shell-jline2/build.gradle#L10-L13), [JLine 3 build:L15-18](../picocli-shell-jline3/build.gradle#L15-L18), [dependencies.gradle:L23-24](../dependencies.gradle#L23-L24)). The root settings exclude the JLine 3 project on a build JVM below Java 8.

## Setup

Create your command model before constructing a completer, then attach that completer to the matching JLine reader. If you register the clear-screen command, build the runtime with [PicocliCommandsFactory](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L79-L127) and call its terminal setter. The factory can delegate creation of other classes to another factory, which makes terminal integration compatible with dependency injection.

## Examples

This factory setup follows the source's clear-screen integration pattern. Supply an existing JLine terminal from the host application before executing the command; terminal creation and the read loop are deliberately outside this fragment ([PicocliCommands.java:L48-61](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L48-L61)).

```java
import org.jline.terminal.Terminal;
import picocli.CommandLine;
import picocli.shell.jline3.PicocliCommands;

class ShellSetup {
    static CommandLine create(Object command, Terminal terminal) {
        PicocliCommands.PicocliCommandsFactory factory =
                new PicocliCommands.PicocliCommandsFactory();
        factory.setTerminal(terminal);
        return new CommandLine(command, factory);
    }
}
```

# 7. Spring Dependency Injection

## Overview

The `picocli.spring` package supplies [PicocliSpringFactory](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L9-L19), an implementation of the runtime's object factory contract. Use it when commands, subcommands or converters need Spring-managed collaborators. The `picocli.spring.boot.autoconfigure` package adds conditional factory beans rather than defining application commands for you.

## Architecture

The factory first looks up an existing bean by class. If lookup fails, it asks Spring's autowire-capable bean factory to create one, and falls back to the configured picocli factory if that also fails ([PicocliSpringFactory.java:L49-67](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L49-L67)). This preserves ordinary command creation while allowing dependency injection where available.

```plantuml
@startuml
participant Caller
participant PicocliSpringFactory as Factory
participant ApplicationContext as Context
participant "Fallback IFactory" as Fallback
Caller -> Factory: create(clazz)
Factory -> Context: getBean(clazz)
alt no bean / lookup exception
  Factory -> Context: getAutowireCapableBeanFactory().createBean(clazz)
  alt creation exception
    Factory -> Fallback: create(clazz)
  end
end
Factory --> Caller: instance or propagated fallback exception
@enduml
```

## API

| Public contract | Parameters and result | Source |
|---|---|---|
| `PicocliSpringFactory(ApplicationContext)` | Non-null context; uses the default picocli fallback | [L25-33](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L25-L33) |
| `PicocliSpringFactory(ApplicationContext, IFactory)` | Non-null context and fallback factory | [L35-47](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L35-L47) |
| `<K> K create(Class<K> clazz) throws Exception` | Requested type; returns a bean or created object | [L49-59](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L49-L59) |
| `PicocliAutoConfiguration.picocliSpringFactory(ApplicationContext)` | Conditional primary `IFactory` bean | [L16-25](../picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L16-L25) |
| `PicocliAutoConfiguration.picocliSpringFactoryImpl(ApplicationContext)` | Conditional concrete factory bean | [L27-31](../picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L27-L31) |

## Dependencies

The starter exports the root runtime and selects Spring Boot dependencies according to the build JDK. On Java 17 or later it uses the shared Boot 3.1.2 setting; otherwise it uses Boot 2.7.12 ([starter build:L43-66](../picocli-spring-boot-starter/build.gradle#L43-L66), [dependencies.gradle:L28-28](../dependencies.gradle#L28-L28)). This conditional build behavior is important when reproducing a contributor's dependency graph.

## Setup

Pass the factory explicitly when constructing a runtime outside auto-configuration. In Boot, the configuration activates when the core command class is present, and missing-bean conditions allow an application-provided factory to take precedence ([PicocliAutoConfiguration.java:L16-31](../picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L16-L31)). Auto-configuration does not itself supply your command invocation or business logic.

The module targets Java 17 on a build JDK of at least 17 and Java 8 otherwise. Treat this override separately from the root project's compatibility settings ([starter build:L10-26](../picocli-spring-boot-starter/build.gradle#L10-L26)). No custom environment-variable configuration is required by the two factory classes described here.

## Examples

Use a Spring-aware factory when a host already owns an application context. The following fragment accepts the root command instance and delegates creation of declaratively registered child objects to Spring ([factory:L25-59](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L25-L59), [runtime constructor:L202-225](../src/main/java/picocli/CommandLine.java#L202-L225)).

```java
import org.springframework.context.ApplicationContext;
import picocli.CommandLine;
import picocli.spring.PicocliSpringFactory;

class SpringCommandRunner {
    static int run(ApplicationContext context, Object command, String[] args) {
        PicocliSpringFactory factory = new PicocliSpringFactory(context);
        return new CommandLine(command, factory).execute(args);
    }
}
```

# 8. Testing and Troubleshooting

### Contributor Test Workflows

Run focused module tests while changing an integration, then use the wider build for cross-module checks. The Java-8 and Java-9-specific projects isolate tests that cannot run under every language level; JPMS and Java-5/6/7 test directories also exist, but are not unconditional includes in the root settings ([settings.gradle:L1-26](../settings.gradle#L1-L26)). Check the project graph before invoking a test project under a different JDK.

```powershell
.\gradlew.bat :test
.\gradlew.bat :picocli-codegen:test
.\gradlew.bat :picocli-groovy:test
.\gradlew.bat :picocli-shell-jline2:test :picocli-shell-jline3:test
.\gradlew.bat :picocli-spring-boot-starter:test
.\gradlew.bat build
```

The build enables Error Prone on Java 17 or later and skips its JaCoCo integration on Java 11 or later. It also enables the Security Manager property for tests on Java 18 through 23, but deliberately avoids that option on Java 24 and later ([build.gradle:L73-83](../build.gradle#L73-L83), [build.gradle:L199-213](../build.gradle#L199-L213)). These branches explain why diagnostics and test behavior can differ across JDKs.

### Common Failure Modes

| Symptom | Likely boundary | Action and source |
|---|---|---|
| Required option missing or invalid input | Parser validation | Use the parameter exception handler and inspect generated usage; [execute:L2173-2180](../src/main/java/picocli/CommandLine.java#L2173-L2180) |
| Parsing succeeds but business logic does not run | Parse-only API or command selection | Use execution instead of parse-only calls, and check the selected execution strategy; [execution contract:L2153-2156](../src/main/java/picocli/CommandLine.java#L2153-L2156) |
| Application failure needs custom diagnostics | Execution exception handling | Install an execution exception handler; [L2181-2190](../src/main/java/picocli/CommandLine.java#L2181-L2190) |
| Completion generator cannot load command class | Generator classpath and factory | Include the application class and its dependencies; [AutoComplete:L166-173](../src/main/java/picocli/AutoComplete.java#L166-L173) |
| Completion output already exists | Protected output files | Choose another path or intentionally enable force; [AutoComplete:L188-203](../src/main/java/picocli/AutoComplete.java#L188-L203) |
| Generator error is not reflected in process status | Optional process-exit properties | Enable the generator's error exit property; [AutoComplete:L84-99](../src/main/java/picocli/AutoComplete.java#L84-L99) |
| Spring command uses fallback construction | Bean lookup or autowiring failure | Inspect the factory's logged exception and context configuration; [factory:L49-66](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L49-L66) |
| Clear-screen command has no terminal | Shell factory wiring | Supply a terminal through the specialized factory; [registry:L104-127](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L104-L127) |
| Man-page templates would be overwritten | Template protection | Keep templates separate and inspect force settings; [generator:L128-150](../picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L128-L150) |

### Extension Decision Guide

Choose an extension at the boundary that owns the behavior you need to change. A converter changes value interpretation, a factory changes object creation, and an execution strategy changes command dispatch. Keeping these concerns separate makes custom integration code easier to test against the public contracts in [Core API](#api).

| Requirement | Prefer | Why |
|---|---|---|
| Runtime-defined CLI structure | Command model builders | Avoids fabricating annotated classes at runtime |
| Custom value type | Type converter | Reuses parser validation and binding |
| Dependency-injected subcommands | Custom factory or Spring factory | Centralizes object construction |
| Parent plus child execution | Execution strategy | Changes dispatch without changing argument declarations |
| Framework-owned execution | Parse-only API | Returns metadata without running application commands |
| Interactive candidates | Matching JLine adapter | Converts core candidates into the host terminal's contract |
| Native-image metadata | Annotation-processing codegen | Generates build inputs from command definitions |

### Further Source Reading

Read the [official picocli manual](https://picocli.info/) for the full annotation and usage-help reference. The core Javadoc points to that manual and also contains runnable examples, making [CommandLine.java:L55-147](../src/main/java/picocli/CommandLine.java#L55-L147) a useful starting point when working without generated API HTML. For a small end-to-end example, return to [Greet.java:L23-35](../picocli-examples/src/main/java/picocli/examples/Greet.java#L23-L35); for dynamic models, follow [programmatic Demo:L10-36](../picocli-examples/src/main/java/picocli/examples/programmatic/Demo.java#L10-L36).
