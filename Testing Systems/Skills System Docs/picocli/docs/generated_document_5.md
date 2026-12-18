# Picocli Developer Guide

## Table of Contents

- [1. Project Overview](#1-project-overview)
- [2. Getting Started](#2-getting-started)
- [3. Core Command Library](#3-core-command-library)
- [4. Completion Tools](#4-completion-tools)
- [5. Code Generation](#5-code-generation)
- [6. Groovy Integration](#6-groovy-integration)
- [7. JLine 2 Integration](#7-jline-2-integration)
- [8. JLine 3 Integration](#8-jline-3-integration)
- [9. Spring Boot Integration](#9-spring-boot-integration)
- [10. Examples and Tests](#10-examples-and-tests)
- [11. Troubleshooting and Maintenance](#11-troubleshooting-and-maintenance)

## 1. Project Overview

Picocli builds Java command-line applications from annotations or a programmatic command model. The core library parses arguments, binds typed values, renders usage help, and dispatches commands; it is not an HTTP server or a persistence layer.

This checkout identifies itself as **4.7.8-SNAPSHOT** in both [the version configuration](../dependencies.gradle#L5-L13) and [the core source](../src/main/java/picocli/CommandLine.java#L148-L151). The root [Maven POM](../pom.xml#L3-L9) instead declares `4.0.0-alpha-3`, so do not treat it as a current multi-module build descriptor.

### Repository Map

| Location | Responsibility and boundary |
|---|---|
| [Core sources](../src/main/java/picocli/CommandLine.java#L148-L175) | Package `picocli`; public parser, nested model and help APIs, with private interpreter machinery. |
| [Completion source](../src/main/java/picocli/AutoComplete.java#L53-L87) | Script generation and shared completion logic in the same core artifact. |
| [Codegen build](../picocli-codegen/build.gradle#L1-L22) | Optional model-based build tools; depends on core. |
| [Groovy build](../picocli-groovy/build.gradle#L1-L34) | Optional script integration; depends on core and the Groovy environment. |
| [JLine 2 build](../picocli-shell-jline2/build.gradle#L1-L14) | Completion bridge for JLine 2. |
| [JLine 3 build](../picocli-shell-jline3/build.gradle#L1-L19) | JLine 3 completion and command-registry bridge. |
| [Spring build](../picocli-spring-boot-starter/build.gradle#L1-L75) | Factory integration and Boot auto-configuration. |
| [Examples build](../picocli-examples/build.gradle#L1-L44) | Java, Groovy, Kotlin and Scala demonstrations, with extra example-only dependencies. |
| [Settings](../settings.gradle#L1-L26) | Included Gradle projects, including JDK-dependent test and integration modules. |

The core keeps its main implementation in one large source file with nested public types. Optional modules depend on this shared model rather than introducing a separate parser; add only the integration artifacts your application needs.

Official background is available at [picocli.info](https://picocli.info) and the [upstream repository](https://github.com/remkop/picocli). Source links in this guide are relative to its final location, `.opencode/generated_document.md`.

## 2. Getting Started

### Build Prerequisites

Use the checked-in Gradle wrapper, which selects [Gradle 8.14](../gradle/wrapper/gradle-wrapper.properties#L1-L5). A JDK 17 environment is a practical baseline for the full build because the Spring module selects Boot 3 on JDK 17 and later; this is distinct from the core library's older Java compatibility targets.

The root build [selects Java 8 source and target levels on Java 9+](../build.gradle#L69-L97), while the Spring module [switches to Java 17 on that JDK branch](../picocli-spring-boot-starter/build.gradle#L10-L29). Module inclusion also depends on the running JDK, as shown in [settings](../settings.gradle#L8-L26); build-tool requirements and artifact bytecode compatibility are not interchangeable.

Run these commands from the repository root in PowerShell to build and test. They describe the checked-in build tasks, not a claim that the build has been executed in your environment.

```powershell
.\gradlew.bat --version
.\gradlew.bat :test
.\gradlew.bat :jar
.\gradlew.bat :picocli-codegen:test
.\gradlew.bat test
```

### Application Dependency

The Gradle group is `info.picocli`, and the root project name is `picocli`. After making this snapshot available to your dependency resolver, use the following application dependency; do not assume the unpublished snapshot is available from Maven Central.

```groovy
dependencies {
    implementation 'info.picocli:picocli:4.7.8-SNAPSHOT'
}
```

See [artifact identity](../build.gradle#L25-L28), [project naming](../settings.gradle#L1-L6), and [the snapshot version](../dependencies.gradle#L5-L13). For a released application, select a published version deliberately instead of copying the stale root POM's version.

### First Annotated Command

The repository's [greeting example](../picocli-examples/src/main/java/picocli/examples/Greet.java#L16-L36) shows the essential flow: declare an option, implement command behavior, and pass arguments to the parser. This adapted, standalone version also returns the execution status to the process.

```java
import picocli.CommandLine;
import picocli.CommandLine.Command;
import picocli.CommandLine.Option;

@Command(name = "greet", mixinStandardHelpOptions = true)
public class Greet implements Runnable {
    @Option(names = {"-u", "--user"}, required = true,
            description = "The user name.")
    String userName;

    public void run() {
        System.out.println("Hello, " + userName);
    }

    public static void main(String[] args) {
        System.exit(new CommandLine(new Greet()).execute(args));
    }
}
```

Invoke it with `greet --user Ada` to bind the required name, or `greet --help` to display standard help. The [command annotation](../src/main/java/picocli/CommandLine.java#L4545-L4892) controls standard help options, and [execution](../src/main/java/picocli/CommandLine.java#L2169-L2195) returns an integer rather than terminating the JVM itself.

## 3. Core Command Library

### Overview

Package `picocli` exposes [CommandLine](../src/main/java/picocli/CommandLine.java#L177-L235) as the application entry point. Its constructors accept an annotated object, a command class, an annotated interface class, or a programmatic model; an optional factory supplies objects such as subcommands and converters.

Use the high-level execution path when you want help handling, dispatch and exit status in one call. Use the lower-level parse path when your application must inspect values before deciding whether to run business logic.

### Architecture

The constructor creates the interpreter, obtains a command model, applies model transformations, and validates the model. During parsing, the model and any annotated user object receive argument values; the execution strategy then decides which command to invoke.

```plantuml
@startuml
class CommandLine
class "Model.CommandSpec" as Spec
class "Model.OptionSpec" as Option
class "Model.PositionalParamSpec" as Positional
class "Model.ArgGroupSpec" as Group
class ParseResult
interface IFactory
interface IExecutionStrategy
CommandLine --> Spec
CommandLine --> IFactory
CommandLine --> IExecutionStrategy
Spec *-- Option
Spec *-- Positional
Spec *-- Group
CommandLine --> ParseResult : parseArgs
@enduml
```

The model is an in-memory object graph, not a database schema. [CommandSpec](../src/main/java/picocli/CommandLine.java#L6251-L7583) owns command metadata, [ParserSpec](../src/main/java/picocli/CommandLine.java#L8542-L8757) controls parsing, and [UsageMessageSpec](../src/main/java/picocli/CommandLine.java#L7652-L8539) controls help presentation.

### API

| Entry point | Inputs and result | Intended use |
|---|---|---|
| [CommandLine(Object)](../src/main/java/picocli/CommandLine.java#L177-L200) | Command object/model/class; creates an interpreter wrapper. | Default construction. |
| [CommandLine(Object, IFactory)](../src/main/java/picocli/CommandLine.java#L202-L235) | Command plus object factory. | Dependency-injection integration. |
| [ParseResult parseArgs(String... args)](../src/main/java/picocli/CommandLine.java#L1551-L1559) | Argument tokens; returns match details and binds values. | Parse without running the command. |
| [int execute(String... args)](../src/main/java/picocli/CommandLine.java#L2169-L2195) | Argument tokens; returns an exit code. | Normal application invocation. |
| [String getUsageMessage()](../src/main/java/picocli/CommandLine.java#L2778-L2790) | No arguments, or ANSI/color-scheme overload. | Capture generated help as text. |
| [registerConverter(Class&lt;K&gt;, ITypeConverter&lt;K&gt;)](../src/main/java/picocli/CommandLine.java#L3394-L3397) | Target type and converter; returns the command wrapper. | Register custom typed conversion. |
| [setOut(PrintWriter)](../src/main/java/picocli/CommandLine.java#L1297-L1303), [setErr(PrintWriter)](../src/main/java/picocli/CommandLine.java#L1325-L1331) | Output writer; returns the wrapper. | Redirect library output or test it. |

Annotations provide the declarative interface. [Option](../src/main/java/picocli/CommandLine.java#L3708-L4142) describes named arguments; [Parameters](../src/main/java/picocli/CommandLine.java#L4168-L4388) describes positional arguments; [Command](../src/main/java/picocli/CommandLine.java#L4545-L4892) describes command metadata and subcommands.

[Mixin](../src/main/java/picocli/CommandLine.java#L4469-L4476) shares argument definitions, while [ArgGroup](../src/main/java/picocli/CommandLine.java#L4934-L4966) groups related arguments. [ParentCommand](../src/main/java/picocli/CommandLine.java#L4421-L4423), [Spec](../src/main/java/picocli/CommandLine.java#L4490-L4508) and [Unmatched](../src/main/java/picocli/CommandLine.java#L4431-L4433) inject parent/model context or collect unmatched arguments.

The programmatic API uses [OptionSpec](../src/main/java/picocli/CommandLine.java#L9993-L10238), [PositionalParamSpec](../src/main/java/picocli/CommandLine.java#L10280-L10377) and [ArgGroupSpec](../src/main/java/picocli/CommandLine.java#L10393-L11061). Their builders let applications define argument structures at runtime without annotations, as the [dynamic-command demo](../picocli-examples/src/main/java/picocli/examples/programmatic/Demo.java#L8-L37) illustrates.

[ParseResult](../src/main/java/picocli/CommandLine.java#L12493-L13369) records matched arguments, subcommand results and group matches. [Help](../src/main/java/picocli/CommandLine.java#L15581-L18477) provides rendering, layouts, text tables, color schemes and ANSI text; use these APIs instead of duplicating argument metadata in a separate help system.

| Extension interface | Contract and purpose |
|---|---|
| [ITypeConverter&lt;K&gt;](../src/main/java/picocli/CommandLine.java#L5005-L5020) | Converts a string into a typed value, with conversion errors reported to parsing. |
| [IVersionProvider](../src/main/java/picocli/CommandLine.java#L5026-L5033) | Returns version strings for generated version help. |
| [IDefaultValueProvider](../src/main/java/picocli/CommandLine.java#L5097-L5109) | Returns a default value string for an argument, or no supplied default. |
| [IModelTransformer](../src/main/java/picocli/CommandLine.java#L5071-L5087) | Transforms the command model during initialization. |
| [IParameterConsumer](../src/main/java/picocli/CommandLine.java#L5148-L5174) | Consumes argument tokens with argument/model context. |
| [IParameterPreprocessor](../src/main/java/picocli/CommandLine.java#L5222-L5296) | Intercepts argument handling before normal parameter processing. |
| [INegatableOptionTransformer](../src/main/java/picocli/CommandLine.java#L5316-L5330) | Maps option names to negative forms and usage forms. |
| [IHelpFactory](../src/main/java/picocli/CommandLine.java#L5538-L5545), [IHelpSectionRenderer](../src/main/java/picocli/CommandLine.java#L15532-L15541) | Creates help objects and renders custom usage sections. |
| [IFactory](../src/main/java/picocli/CommandLine.java#L5594-L5603) | Creates an instance of a requested class, potentially throwing an exception. |
| [IExecutionStrategy](../src/main/java/picocli/CommandLine.java#L1658-L1669) | Executes a parse result and returns a process status. |
| [IParameterExceptionHandler](../src/main/java/picocli/CommandLine.java#L1737-L1746), [IExecutionExceptionHandler](../src/main/java/picocli/CommandLine.java#L1773-L1786) | Converts parse failures or command failures into an exit status. |
| [IExitCodeGenerator](../src/main/java/picocli/CommandLine.java#L1196-L1201), [IExitCodeExceptionMapper](../src/main/java/picocli/CommandLine.java#L1230-L1236) | Supplies a command status or maps an exception to a status. |

The source also retains deprecated parse/result-handler APIs for compatibility. Prefer the execution strategy and exception-handler interfaces above for new code; the complete extracted public declaration inventory, including overloads and nested types, is available in [api_evidence.json](tmp/api_evidence.json).

### Dependencies

The core source uses the Java platform without a mandatory third-party runtime dependency. Root build dependencies such as JUnit, Groovy, Jansi and system-rules are [test dependencies](../build.gradle#L110-L118), not evidence that every application must install those libraries.

### Setup

No application environment variable is required to construct the core parser. Configure behavior through annotations, model objects and setters; terminal-aware help also consults [ANSI settings](../src/main/java/picocli/CommandLine.java#L18028-L18040), while tracing reads [the `picocli.trace` system property](../src/main/java/picocli/CommandLine.java#L18523-L18562).

### Examples

Use a programmatic model when argument names come from runtime data. This adaptation of the [programmatic demo](../picocli-examples/src/main/java/picocli/examples/programmatic/Demo.java#L10-L36) parses an option and inspects its typed value without executing a command.

```java
import picocli.CommandLine;
import picocli.CommandLine.Model.CommandSpec;
import picocli.CommandLine.Model.OptionSpec;

public class ModelDemo {
    public static void main(String[] args) {
        CommandSpec spec = CommandSpec.create().name("dynamic");
        spec.addOption(OptionSpec.builder("--count")
                .type(Integer.class).build());
        CommandLine cli = new CommandLine(spec);
        cli.parseArgs("--count", "3");
        Integer count = spec.findOption("--count").getValue();
        System.out.println(count);
    }
}
```

The execution path separates input failures from command failures. The default [RunLast](../src/main/java/picocli/CommandLine.java#L2423-L2494) strategy selects the last specified command, while [RunFirst](../src/main/java/picocli/CommandLine.java#L2337-L2384) and [RunAll](../src/main/java/picocli/CommandLine.java#L2500-L2561) provide alternative dispatch policies.

```plantuml
@startuml
actor Caller
participant CommandLine
participant "IExecutionStrategy" as Strategy
participant Command
Caller -> CommandLine : execute(args)
CommandLine -> CommandLine : parseArgs(args)
alt invalid arguments
  CommandLine -> CommandLine : parameterExceptionHandler
else valid arguments
  CommandLine -> Strategy : execute(parseResult)
  Strategy -> Command : invoke selected command or show help
end
CommandLine --> Caller : integer exit code
@enduml
```

## 4. Completion Tools

### Overview

[AutoComplete](../src/main/java/picocli/AutoComplete.java#L53-L87) generates shell completion from the command model, so option and subcommand names remain aligned with parsing. Its shared candidate API also supports interactive Java shells without launching a separate process.

### Architecture

The standalone generator loads a command class through a factory and constructs its model. It then writes the completion script, optionally writing a sample launcher; the embedded subcommand instead writes the root command's script to its output writer.

```plantuml
@startuml
class AutoComplete
class "AutoComplete.GenerateCompletion" as Generate
class "Model.CommandSpec" as Spec
Generate --> AutoComplete : bash
AutoComplete --> Spec : inspect arguments and subcommands
@enduml
```

### API

[String bash(String, CommandLine)](../src/main/java/picocli/AutoComplete.java#L526-L542) returns a generated script, and [void bash(String, File, File, CommandLine)](../src/main/java/picocli/AutoComplete.java#L497-L518) writes script files. [int complete(CommandSpec, String[], int, int, int, List&lt;CharSequence&gt;)](../src/main/java/picocli/AutoComplete.java#L892-L957) fills candidates using the argument index, position within that argument, and cursor position, then returns the replacement position.

### Dependencies

Completion ships in the core artifact and consumes the same model as parsing. JLine support is separate; generating a shell script does not require either JLine integration artifact.

### Setup

The [generator CLI](../src/main/java/picocli/AutoComplete.java#L137-L195) accepts the command class plus `--factory`, `--name`, `--completionScript`, `--writeCommandScript` and `--force`. Put both the application and picocli on the classpath, and do not request overwrite unless you intend to replace existing files.

The generator's [exit-control properties](../src/main/java/picocli/AutoComplete.java#L88-L116) decide whether its main method terminates the JVM. These settings are specific to this tool, not a replacement for the general command execution API.

### Examples

After building the greeting application, generate its completion script with the standalone tool. This Windows classpath example assumes the named application and core JARs have been placed in the current directory.

```powershell
java -cp "myapp.jar;picocli-4.7.8-SNAPSHOT.jar" picocli.AutoComplete --name greet Greet
```

Alternatively, register [AutoComplete.GenerateCompletion](../src/main/java/picocli/AutoComplete.java#L210-L243) as a subcommand. Users can source its output in Bash/Zsh as documented in that class, keeping generation attached to the application's actual root command.

## 5. Code Generation

### Overview

The optional codegen artifact turns command models into native-image configuration and man-page source. It also exposes a compile-time model processor, allowing generators to inspect annotated Java elements during compilation instead of relying only on runtime reflection.

### Architecture

Package `picocli.codegen.annotation.processing` contains [AbstractCommandSpecProcessor](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L94-L187), with element/type metadata adapters supporting compile-time model construction. Package `picocli.codegen.aot.graalvm.processor` supplies [NativeImageConfigGeneratorProcessor](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L16-L47), which installs reflection, resource and proxy generators.

```plantuml
@startuml
class AbstractCommandSpecProcessor
class NativeImageConfigGeneratorProcessor
class "Model.CommandSpec" as Spec
class ReflectionConfigGenerator
class ResourceConfigGenerator
class DynamicProxyConfigGenerator
class ManPageGenerator
NativeImageConfigGeneratorProcessor ..> AbstractCommandSpecProcessor : processor hierarchy
AbstractCommandSpecProcessor --> Spec : compile-time model
Spec <-- ReflectionConfigGenerator
Spec <-- ResourceConfigGenerator
Spec <-- DynamicProxyConfigGenerator
Spec <-- ManPageGenerator
@enduml
```

Package `picocli.codegen.aot.graalvm` provides standalone configuration generators, including [JniConfigGenerator](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/JniConfigGenerator.java#L16-L69). Package `picocli.codegen.docgen.manpage` renders manual-page source, while `picocli.codegen.util` contains shared [model/factory utilities](../picocli-codegen/src/main/java/picocli/codegen/util/Util.java#L12-L35) rather than another command execution engine.

### API

| Public entry | Inputs and output |
|---|---|
| [ReflectionConfigGenerator.generateReflectionConfig(CommandSpec...)](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ReflectionConfigGenerator.java#L145-L157) | Command models to reflection JSON text; may throw an exception. |
| [ResourceConfigGenerator.generateResourceConfig(CommandSpec[], String[], String[])](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ResourceConfigGenerator.java#L108-L126) | Models, resource bundles and resource patterns to resource JSON. |
| [DynamicProxyConfigGenerator.generateProxyConfig(CommandSpec[], String[])](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/DynamicProxyConfigGenerator.java#L108-L122) | Models and interface names to proxy JSON. |
| [ManPageGenerator.writeSingleManPage(PrintWriter, CommandSpec)](../picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L409-L426) | Writes one model's manual-page content to a writer. |
| [ManPageGenerator.generateManPage(...)](../picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L246-L272) | Output/template directories, verbosity and models; returns the generated-file count. |

### Dependencies

The codegen artifact [depends on core](../picocli-codegen/build.gradle#L20-L22) and uses the Java annotation-processing API for compile-time generation. Its Gradle documentation tasks apply Asciidoctor to convert generated AsciiDoc into manpage and HTML outputs; those conversion tools are build concerns, not core parser dependencies.

### Setup

Place codegen on the annotation-processor path for compile-time generation. The registered processor is declared in [the processor service resource](../picocli-codegen/src/main/resources/META-INF/services/javax.annotation.processing.Processor#L1-L1).

The native-image processor writes under `META-INF/native-image/picocli-generated/`, with the `project` processor option controlling the relative project location. Its [supported options](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L16-L37) also cover verbosity and generator-specific resource, interface and disable settings.

### Examples

Use the existing Gradle task to generate manual-page source for the codegen tools. The [task configuration](../picocli-codegen/build.gradle#L63-L97) supplies model classes, output directories and conversion backends.

```powershell
.\gradlew.bat :picocli-codegen:generateManpageAsciiDoc
.\gradlew.bat :picocli-codegen:asciidoctor
```

For an application-specific generator setup, start from the checked-in [Gradle annotation-processing example](../picocli-examples/annotation-processing/example-gradle-project/build.gradle). Keep the processor configuration in the application's build rather than introducing a runtime dependency solely to run compile-time tooling.

## 6. Groovy Integration

### Overview

Package `picocli.groovy` adapts command execution to Groovy scripts. [PicocliScript2](../picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java#L91-L97) selects a base script, while [PicocliScriptASTTransformation](../picocli-groovy/src/main/java/picocli/groovy/PicocliScriptASTTransformation.java#L45-L77) performs the compile-time transformation.

### Architecture

[PicocliBaseScript2](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L79-L162) extends Groovy's script type and implements a callable command body. Its execution wrapper parses script arguments before invoking script behavior; older [PicocliBaseScript](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java#L64-L141) and [PicocliScript](../picocli-groovy/src/main/java/picocli/groovy/PicocliScript.java#L88-L96) variants remain available.

```plantuml
@startuml
class Script
class PicocliBaseScript2
class PicocliScriptASTTransformation
class CommandLine
Script <|-- PicocliBaseScript2
PicocliScriptASTTransformation --> PicocliBaseScript2 : selects/transforms base
PicocliBaseScript2 --> CommandLine : execute script arguments
@enduml
```

### API

[Object run()](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L156-L162) wraps script execution, [String[] getScriptArguments()](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L216-L218) exposes arguments, and [CommandLine createCommandLine()](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L294-L300) creates the parser wrapper. Parse/execution handler hooks return integer statuses and allow script-specific error handling.

### Dependencies

The module declares core as an API dependency and Groovy as compile-only. Its [build configuration](../picocli-groovy/build.gradle#L23-L41) adds Ivy to Groovy compilation to support scripts using dependency-grab annotations.

### Setup

Provide a Groovy runtime and the core/Groovy integration artifacts on the script classpath. Choose the script annotation and matching base-script generation intentionally; do not mix the legacy and newer execution hooks.

### Examples

The checked-in [simple script](../picocli-examples/src/main/groovy/picocli/examples/simple.groovy) and [checksum script](../picocli-examples/src/main/groovy/picocli/examples/checksumscript.groovy) demonstrate annotated script arguments. Build the module independently when changing the transformation, so failures remain separate from unrelated language examples.

```powershell
.\gradlew.bat :picocli-groovy:classes
.\gradlew.bat :picocli-groovy:test
```

## 7. JLine 2 Integration

### Overview

Package `picocli.shell.jline2` supplies [PicocliJLineCompleter](../picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L17-L55) for applications already using JLine 2. It adapts the command model's candidates to the older string-buffer completion contract.

### Architecture

The adapter tokenizes the buffer and delegates candidate selection to the core completion engine. It returns a replacement position to JLine rather than executing the command.

```plantuml
@startuml
class "JLine 2 ConsoleReader" as Reader
class PicocliJLineCompleter
class AutoComplete
Reader --> PicocliJLineCompleter : complete(buffer, cursor, candidates)
PicocliJLineCompleter --> AutoComplete : complete
@enduml
```

### API

The constructor takes a command specification. [int complete(String buffer, int cursor, List&lt;CharSequence&gt; candidates)](../picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L24-L54) appends suggestions and returns the completion start position.

### Dependencies

This artifact exports core and JLine 2 dependencies. The checked-in dependency catalog selects [JLine 2.14.6](../dependencies.gradle#L21-L24).

### Setup

Create the adapter from the model used by the shell's parser and register it with the JLine 2 reader. No module-specific environment variable is required by the adapter.

### Examples

The following application fragment creates the bridge for an existing command wrapper. Register this object with the JLine reader rather than maintaining a second list of option names.

```java
import picocli.CommandLine;
import picocli.shell.jline2.PicocliJLineCompleter;

public class CompletionSetup {
    public static PicocliJLineCompleter forCommand(CommandLine command) {
        return new PicocliJLineCompleter(command.getCommandSpec());
    }
}
```

## 8. JLine 3 Integration

### Overview

Package `picocli.shell.jline3` supports both candidate completion and JLine command-registry integration. [PicocliJLineCompleter](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L21-L63) bridges completion, while [PicocliCommands](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L44-L142) exposes a command hierarchy to JLine console infrastructure.

### Architecture

Completion consumes JLine's parsed line and emits candidate objects. The command registry exposes names, aliases, descriptions and execution; its nested factory can inject the terminal into the provided screen-clearing command.

```plantuml
@startuml
class "JLine 3 LineReader" as Reader
class PicocliJLineCompleter
class PicocliCommands
class CommandLine
Reader --> PicocliJLineCompleter
PicocliJLineCompleter --> CommandLine : command model
PicocliCommands --> CommandLine : execute / command metadata
@enduml
```

### API

[PicocliJLineCompleter(CommandSpec)](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L28-L31) selects the model, and [void complete(LineReader, ParsedLine, List&lt;Candidate&gt;)](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L48-L62) fills candidate objects. [PicocliCommands(CommandLine)](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L134-L142) wraps the hierarchy for the registry.

The registry's [command and execution methods](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L244-L338) provide descriptions, information, invocation, command names and aliases. The nested [PicocliCommandsFactory](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L104-L128) delegates ordinary object creation and accepts a terminal reference.

### Dependencies

The [module build](../picocli-shell-jline3/build.gradle#L10-L19) targets Java 8 and exports core, JLine reader and JLine console dependencies. The catalog selects [JLine 3.29.0](../dependencies.gradle#L23-L24).

### Setup

Use the JLine 3 adapter only with JLine 3 APIs, not the similarly named JLine 2 type. Share the application model with completion to keep candidate metadata consistent with parsing.

### Examples

This application fragment exposes a completion adapter from an existing parser wrapper. Full registry-driven shells can additionally wrap that parser in the command-registry class described above.

```java
import picocli.CommandLine;
import picocli.shell.jline3.PicocliJLineCompleter;

public class CompletionSetup {
    public static PicocliJLineCompleter forCommand(CommandLine command) {
        return new PicocliJLineCompleter(command.getCommandSpec());
    }
}
```

## 9. Spring Boot Integration

### Overview

Package `picocli.spring` supplies [PicocliSpringFactory](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L19-L68), allowing command-related objects to use Spring dependency injection. Package `picocli.spring.boot.autoconfigure` supplies [PicocliAutoConfiguration](../picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L16-L32), which registers factory beans conditionally.

### Architecture

Factory creation first looks for an existing bean and then asks the autowire-capable bean factory to create one. If both routes fail, the public creation method logs the failure and delegates to its fallback factory.

```plantuml
@startuml
start
:Request object from PicocliSpringFactory;
if (Existing Spring bean?) then (yes)
  :Return bean;
else (no)
  if (Spring can create bean?) then (yes)
    :Return autowired instance;
  else (no)
    :Log and use fallback factory;
  endif
endif
stop
@enduml
```

### API

[PicocliSpringFactory(ApplicationContext)](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L25-L33) uses the default picocli factory as fallback. The [two-argument constructor](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L35-L47) accepts a custom fallback; [create(Class&lt;K&gt;)](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L49-L66) returns the requested object or propagates a fallback exception.

The auto-configuration exposes factory beans only when their corresponding missing-bean conditions match. It is conditional on the core command wrapper being present and does not itself execute application commands.

### Dependencies

The [Spring module build](../picocli-spring-boot-starter/build.gradle#L45-L75) chooses Boot 3.1.2 on JDK 17+ through the shared catalog, and Boot 2.7.12 on the older branch. This makes its build and runtime requirements different from those of the standalone core.

### Setup

Boot registration metadata is provided for [the factories mechanism](../picocli-spring-boot-starter/src/main/resources/META-INF/spring.factories) and [auto-configuration imports](../picocli-spring-boot-starter/src/main/resources/META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports). Outside Boot, instantiate the factory explicitly with your application context.

### Examples

Pass the Spring factory into the core constructor so declaratively created subcommands can use injection. This application helper leaves context startup and process termination to the surrounding application.

```java
import org.springframework.context.ApplicationContext;
import picocli.CommandLine;
import picocli.spring.PicocliSpringFactory;

public class SpringCommandRunner {
    public static int run(ApplicationContext context,
                          Class<?> commandType, String[] args) {
        CommandLine cli = new CommandLine(commandType,
                new PicocliSpringFactory(context));
        return cli.execute(args);
    }
}
```

## 10. Examples and Tests

### Example Pathways

Start with the [greeting command](../picocli-examples/src/main/java/picocli/examples/Greet.java#L23-L35), then study the [programmatic demo](../picocli-examples/src/main/java/picocli/examples/programmatic/Demo.java#L8-L37) for runtime model construction. The examples module contains additional language source sets and build-only dependencies; these are teaching applications, not required parts of the core library.

| Example area | Learning goal |
|---|---|
| [Subcommands](../picocli-examples/src/main/java/picocli/examples/subcommands/SubcommandDemo.java) | Compose command hierarchies. |
| [Argument groups](../picocli-examples/src/main/java/picocli/examples/arggroup/MutuallyExclusiveOptionsDemo.java) | Express relationships between arguments. |
| [Parse results](../picocli-examples/src/main/java/picocli/examples/parseresult/ParseResultDemo.java) | Inspect parsed values and metadata. |
| [Interactive input](../picocli-examples/src/main/java/picocli/examples/interactive/PasswordDemo.java) | Prompt for values at the command line. |
| [Custom conversion](../picocli-examples/src/main/java/picocli/examples/typeconverter/InetSocketAddressConverterDemo.java) | Bind application-specific types. |
| [Execution errors](../picocli-examples/src/main/java/picocli/examples/exceptionhandler/ExecutionExceptionHandlerDemo.java) | Customize command failure handling. |
| [Localization](../picocli-examples/src/main/java/picocli/examples/i18n/localecontrol/LocaleControl.java) | Control localized usage metadata. |
| [Validation](../picocli-examples/src/main/java/picocli/examples/jsr380/beanvalidation/ValidatingExecutionStrategy.java) | Add bean validation through an execution strategy. |

### Compatibility Suites

The root tests live under `src/test`, and optional modules carry their own tests. [Settings](../settings.gradle#L1-L26) includes the Java 8 suite unconditionally and the Java 9+ and codegen Java 9+ suites only on Java 9-compatible runtimes.

The checkout also contains `picocli-tests-java567` and `picocli-tests-jpms-modules`, but neither is listed in the root settings file. Inspect their own build descriptors before running them separately; a directory's presence does not mean the root `test` task includes it.

Run targeted tests first when changing a module, then broaden the build. The following commands distinguish core tests from two optional integration suites.

```powershell
.\gradlew.bat :test
.\gradlew.bat :picocli-shell-jline3:test
.\gradlew.bat :picocli-spring-boot-starter:test
```

## 11. Troubleshooting and Maintenance

### Input and Execution Failures

Use [ParameterException](../src/main/java/picocli/CommandLine.java#L18662-L18740) and its subclasses to distinguish invalid input from an invalid command model. Missing arguments, unmatched tokens, conflicting groups and conversion problems have dedicated error paths; model definition problems use [InitializationException](../src/main/java/picocli/CommandLine.java#L18628-L18632).

Attach a parse exception handler for user-facing input errors and an execution exception handler for failures in command behavior. The [execute implementation](../src/main/java/picocli/CommandLine.java#L2169-L2195) routes these cases separately, so a single generic catch around application startup loses useful context.

### Terminal and Trace Settings

To investigate parser behavior, set the JVM property `picocli.trace` to `DEBUG`. To disable ANSI styling deliberately, set `picocli.ansi=false`; the [ANSI implementation](../src/main/java/picocli/CommandLine.java#L18028-L18040) and [tracer](../src/main/java/picocli/CommandLine.java#L18523-L18562) define these controls.

```powershell
java -Dpicocli.trace=DEBUG -Dpicocli.ansi=false -cp "myapp.jar;picocli-4.7.8-SNAPSHOT.jar" Greet --user Ada
```

### State and Output Isolation

Argument parsing updates model bindings and annotated objects, as documented by [the constructor contract](../src/main/java/picocli/CommandLine.java#L177-L217). For isolated requests or tests, create separate command objects and wrappers rather than assuming a shared mutable parser is safe for concurrent use.

Redirect library output through its configured writers when testing help or errors. Application code that writes directly to the system streams, such as the greeting example, needs separate capture or its own injected writer.

### Build and Documentation Issues

If dependency versions appear inconsistent, compare the [shared dependency catalog](../dependencies.gradle#L15-L63) with module-specific branches before updating anything. The Spring module's JDK-dependent Boot version and the stale root Maven POM are concrete reasons that a blanket version replacement can be misleading.

The root build [skips its legacy JaCoCo setup on Java 11+](../build.gradle#L199-L205) and [enables the security manager only on Java 18 through 23](../build.gradle#L207-L213). Keep these guards in mind when interpreting coverage availability or tests involving process termination.

The build configures Javadoc output under `build/docs/apidocs` and applies [documentation customization](../build.gradle#L123-L126) from the Gradle documentation script. Generate API documentation and core artifacts with the root tasks; codegen documentation conversion is described in [Section 5](#5-code-generation).

```powershell
.\gradlew.bat :javadoc
.\gradlew.bat :jar
```

### Source and License References

The project is licensed under [Apache License 2.0](../LICENSE), and [NOTICE-DOCS](../NOTICE-DOCS) records documentation notices. Preserve the relevant notices when redistributing source or generated documentation.

For deeper API work, follow the linked source ranges and the [extracted signature inventory](tmp/api_evidence.json). The inventory records public declarations and coordinates from Tree-sitter analysis, while this guide focuses on responsibilities, contracts and workflows rather than reproducing every setter.
