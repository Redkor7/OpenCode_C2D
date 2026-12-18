# Picocli Developer Guide

## Table of Contents

- [1. Project Overview](#1-project-overview)
- [2. Getting Started](#2-getting-started)
- [3. Core Command Library](#3-core-command-library)
- [4. Completion Generation](#4-completion-generation)
- [5. Code Generation Tools](#5-code-generation-tools)
- [6. Groovy Script Integration](#6-groovy-script-integration)
- [7. Interactive Shell Integration](#7-interactive-shell-integration)
- [8. Spring Dependency Injection](#8-spring-dependency-injection)
- [9. Examples and Testing](#9-examples-and-testing)
- [10. Troubleshooting and Reference](#10-troubleshooting-and-reference)

# 1. Project Overview

Picocli builds Java command-line applications from annotations or a programmatic model. It parses arguments, binds typed values, renders usage help, and dispatches commands; it is a library, not a network service.

This checkout identifies itself as **4.7.8-SNAPSHOT**, not a released dependency version. Check [dependencies.gradle](../dependencies.gradle#L4-L28) before choosing an artifact version, and consult the [upstream repository](https://github.com/remkop/picocli) for project context.

### Repository Organization

| Location | Responsibility |
|---|---|
| [Core build](../build.gradle#L25-L28) and [core package](../src/main/java/picocli/CommandLine.java#L147-L151) | Parser, annotations, command model, execution and help |
| [Completion tool](../src/main/java/picocli/AutoComplete.java#L50-L86) | Shell script generation and completion candidates |
| [Codegen module](../picocli-codegen/build.gradle#L5-L22) | Model-driven configuration and documentation generation |
| [Groovy lifecycle](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L79-L161) | Annotated scripts |
| [JLine 2 adapter](../picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L17-L45) | Legacy interactive completion |
| [JLine 3 registry](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L36-L44) | Interactive completion, descriptions and dispatch |
| [Spring factory](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L19-L67) | Dependency injection for command objects |
| [Gradle settings](../settings.gradle#L1-L26) | Included modules and JDK-dependent selection |

### Dependency Architecture

Optional adapters consume the core rather than adding framework dependencies to every command-line application. Keep a plain Java application on the core artifact unless it needs scripting, interactive terminals, code generation, or Spring object creation.

```plantuml
@startuml
[Application] --> [picocli core]
[Groovy adapter] --> [picocli core]
[JLine adapters] --> [picocli core]
[Spring starter] --> [picocli core]
[Codegen tools] --> [picocli core]
[Groovy adapter] --> [Groovy]
[JLine adapters] --> [JLine]
[Spring starter] --> [Spring Boot]
@enduml
```

The root [build configuration](../build.gradle#L69-L118) separates test libraries from production code. Optional dependencies and versions live in [dependencies.gradle](../dependencies.gradle#L15-L63).

# 2. Getting Started

### Build This Checkout

Run commands from the repository root in PowerShell. Use a JDK compatible with the checked-in Gradle 8.14 wrapper; JDK 17 is a practical starting point for the modern Spring branch, but this guide does not claim that a build has been executed.

```powershell
java -version
.\gradlew.bat --version
.\gradlew.bat :test
.\gradlew.bat :jar
```

The [wrapper configuration](../gradle/wrapper/gradle-wrapper.properties#L1-L5) pins Gradle 8.14. The [build](../build.gradle#L86-L94) contains legacy source-target branches, but those branches do not mean this wrapper can run on every historical JDK.

### Add the Library

For a published release, use the core coordinates shown below and select a release version deliberately. The snapshot value in this checkout describes local source and does not guarantee snapshot availability from Maven Central.

```xml
<dependency>
  <groupId>info.picocli</groupId>
  <artifactId>picocli</artifactId>
  <version>4.7.7</version>
</dependency>
```

The group and root artifact name come from [build.gradle](../build.gradle#L25-L28) and [settings.gradle](../settings.gradle#L1-L6). The previous published-version marker is [4.7.7](../dependencies.gradle#L7-L11).

### Run a First Command

Start with the checked-in [Greet example](../picocli-examples/src/main/java/picocli/examples/Greet.java#L16-L36), which requires a user name. The following self-contained adaptation adds standard help and propagates the returned exit code to the operating system.

```java
import picocli.CommandLine;
import picocli.CommandLine.Command;
import picocli.CommandLine.Option;

@Command(name = "greet", mixinStandardHelpOptions = true)
public class Greet implements Runnable {
    @Option(names = {"-u", "--user"}, required = true)
    String userName;

    public void run() {
        System.out.println("Hello, " + userName);
    }

    public static void main(String[] args) {
        System.exit(new CommandLine(new Greet()).execute(args));
    }
}
```

Compile the saved adaptation against the locally built core JAR. The Windows classpath separator is a semicolon; `--help` displays help without satisfying the required user option.

```powershell
javac -cp "build\libs\picocli-4.7.8-SNAPSHOT.jar" Greet.java
java -cp ".;build\libs\picocli-4.7.8-SNAPSHOT.jar" Greet --user Ada
java -cp ".;build\libs\picocli-4.7.8-SNAPSHOT.jar" Greet --help
```

# 3. Core Command Library

## Overview

The `picocli` package exposes [CommandLine](../src/main/java/picocli/CommandLine.java#L147-L223) as the application-facing facade and [AutoComplete](../src/main/java/picocli/AutoComplete.java#L50-L86) as the completion tool. Most parser, model, help, annotation, and extension types are nested inside the facade, so a single Java source file contains much of the public API.

## Architecture

Construct the facade with an annotated object or a model, then parse arguments or execute the command. The [execution implementation](../src/main/java/picocli/CommandLine.java#L2169-L2196) routes parse failures and application failures through separate handlers so applications can report them differently.

```plantuml
@startuml
actor Caller
participant CommandLine
participant "CommandSpec / parser" as Parser
participant "Execution strategy" as Strategy
participant "Runnable / Callable" as Command
Caller -> CommandLine: execute(args)
CommandLine -> Parser: parseArgs(args)
Parser --> CommandLine: ParseResult
CommandLine -> Strategy: execute(parseResult)
Strategy -> Command: run() / call()
Command --> Strategy: result
Strategy --> CommandLine: exit code
CommandLine --> Caller: int status
note over CommandLine
ParameterException and ExecutionException
use separate error handlers.
end note
@enduml
```

### Model and State

The [Model namespace](../src/main/java/picocli/CommandLine.java#L5998-L6036) provides metadata and value access rather than a database schema. Its [CommandSpec](../src/main/java/picocli/CommandLine.java#L6251-L6369) owns command structure, while [ParseResult](../src/main/java/picocli/CommandLine.java#L12493-L12531) represents a particular parse.

```plantuml
@startuml
class CommandSpec
class OptionSpec
class PositionalParamSpec
class ArgGroupSpec
class ParserSpec
class UsageMessageSpec
class ParseResult
CommandSpec "1" o-- "*" OptionSpec
CommandSpec "1" o-- "*" PositionalParamSpec
CommandSpec "1" o-- "*" ArgGroupSpec
CommandSpec "1" o-- "1" ParserSpec
CommandSpec "1" o-- "1" UsageMessageSpec
CommandSpec "1" o-- "*" CommandSpec : subcommands
ParseResult --> CommandSpec
@enduml
```

## API

The following entry points cover the common application lifecycle. Follow each source link for overloads, complete Javadoc, and less common configuration methods.

| Public signature or family | Parameters and result | Purpose |
|---|---|---|
| [CommandLine(Object command)](../src/main/java/picocli/CommandLine.java#L198-L223) | Annotated object, class, method, or model accepted by the constructor contract; creates facade | Initialize command metadata |
| [CommandLine(Object command, IFactory factory)](../src/main/java/picocli/CommandLine.java#L223-L240) | Command and object factory; creates facade | Customize object creation |
| [ParseResult parseArgs(String... args)](../src/main/java/picocli/CommandLine.java#L1551-L1556) | Tokens in; parse result out | Parse without application dispatch |
| [int execute(String... args)](../src/main/java/picocli/CommandLine.java#L2169-L2191) | Tokens in; exit status out | Parse, handle help, and execute |
| [CommandLine addSubcommand(String name, Object command)](../src/main/java/picocli/CommandLine.java#L356-L375) | Name and child; returns facade | Build a command hierarchy |
| [CommandLine setExecutionStrategy(IExecutionStrategy strategy)](../src/main/java/picocli/CommandLine.java#L1367-L1374) | Strategy in; returns facade | Replace dispatch policy |
| [void usage(PrintWriter writer)](../src/main/java/picocli/CommandLine.java#L2723-L2740) | Output writer; no return value | Render usage without executing |
| [CommandLine registerConverter(Class&lt;K&gt; cls, ITypeConverter&lt;K&gt; converter)](../src/main/java/picocli/CommandLine.java#L3394-L3400) | Target class and converter; returns facade | Bind custom value types |

### Annotation Reference

Use the declaration annotations to describe input where the command's fields or methods live. Use injected metadata and parent references when a subcommand needs context without rebuilding the model.

| Annotation | Role |
|---|---|
| [@Command](../src/main/java/picocli/CommandLine.java#L4547-L4557) | Name, description, subcommands, help/version and exit-code metadata |
| [@Option](../src/main/java/picocli/CommandLine.java#L3710-L3735) | Named options; names, arity, conversion and requiredness |
| [@Parameters](../src/main/java/picocli/CommandLine.java#L4170-L4195) | Positional parameters and index/arity rules |
| [@ArgGroup](../src/main/java/picocli/CommandLine.java#L4936-L4955) | Related argument groups and constraints |
| [@Mixin](../src/main/java/picocli/CommandLine.java#L4471-L4481) | Reusable annotated option sets |
| [@ParentCommand](../src/main/java/picocli/CommandLine.java#L4423-L4423) | Parent-command injection |
| [@Spec](../src/main/java/picocli/CommandLine.java#L4492-L4507) | Command model injection |
| [@Unmatched](../src/main/java/picocli/CommandLine.java#L4433-L4433) | Capture unmatched input |

### Programmatic Model Reference

Use model builders when command definitions come from code rather than annotated fields. [OptionSpec](../src/main/java/picocli/CommandLine.java#L9993-L10015), [PositionalParamSpec](../src/main/java/picocli/CommandLine.java#L10280-L10304), and [ArgGroupSpec](../src/main/java/picocli/CommandLine.java#L10393-L10465) describe inputs; [ParserSpec](../src/main/java/picocli/CommandLine.java#L8542-L8565) and [UsageMessageSpec](../src/main/java/picocli/CommandLine.java#L7652-L7680) separate parsing policy from presentation.

The model's [create()](../src/main/java/picocli/CommandLine.java#L6369-L6369), [addOption(OptionSpec)](../src/main/java/picocli/CommandLine.java#L6786-L6802), and [addPositional(PositionalParamSpec)](../src/main/java/picocli/CommandLine.java#L6857-L6868) methods assemble metadata. Read values through [matchedOptionValue(String, T)](../src/main/java/picocli/CommandLine.java#L12654-L12671) when no user object owns the parsed fields.

### Execution and Extension Reference

The default [RunLast strategy](../src/main/java/picocli/CommandLine.java#L2423-L2425) invokes the last selected command. The [execution contract](../src/main/java/picocli/CommandLine.java#L2110-L2167) also documents first/all-command strategies, command results, and exit-code mapping.

| Extension | Contract and use |
|---|---|
| [IExecutionStrategy](../src/main/java/picocli/CommandLine.java#L1658-L1670) | Execute a parse result and return an integer status |
| [IParameterExceptionHandler](../src/main/java/picocli/CommandLine.java#L1737-L1757) | Handle invalid user input separately from application failures |
| [IExecutionExceptionHandler](../src/main/java/picocli/CommandLine.java#L1773-L1792) | Handle exceptions from application execution |
| [IExitCodeGenerator](../src/main/java/picocli/CommandLine.java#L1196-L1206) and [IExitCodeExceptionMapper](../src/main/java/picocli/CommandLine.java#L1230-L1244) | Supply status values or map exceptions to status values |
| [ITypeConverter&lt;K&gt;](../src/main/java/picocli/CommandLine.java#L5005-L5014) | Convert a string to an application value |
| [IVersionProvider](../src/main/java/picocli/CommandLine.java#L5026-L5036) | Supply version strings |
| [IDefaultValueProvider](../src/main/java/picocli/CommandLine.java#L5097-L5115) | Supply defaults from application policy |
| [IParameterConsumer](../src/main/java/picocli/CommandLine.java#L5148-L5168) and [IParameterPreprocessor](../src/main/java/picocli/CommandLine.java#L5222-L5240) | Customize token consumption or preprocessing |
| [IModelTransformer](../src/main/java/picocli/CommandLine.java#L5071-L5085) | Transform command metadata |
| [INegatableOptionTransformer](../src/main/java/picocli/CommandLine.java#L5316-L5338) | Customize negated option names |
| [IFactory](../src/main/java/picocli/CommandLine.java#L5594-L5615) | Create commands and extension objects |
| [IHelpFactory](../src/main/java/picocli/CommandLine.java#L5538-L5549) and [IHelpSectionRenderer](../src/main/java/picocli/CommandLine.java#L15532-L15545) | Customize help construction and sections |

The [Help implementation](../src/main/java/picocli/CommandLine.java#L15581-L15615) provides styled usage output. Prefer writer and color configuration on the facade to application-wide output redirection when embedding commands.

## Dependencies

The core has no mandatory third-party runtime dependency in the inspected root build. Its [test dependencies](../build.gradle#L110-L118) support testing and terminal behavior rather than becoming required application services.

## Setup

Configure behavior through annotations, the facade, or the model before parsing. The [execute Javadoc](../src/main/java/picocli/CommandLine.java#L2143-L2156) shows enum-case policy, output writers, color schemes, and execution strategy configuration.

## Examples

This adapted programmatic example parses a flag without executing a command object. It uses the linked model builders and parse-result accessor to keep declaration and value retrieval separate.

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
        boolean verbose = result.matchedOptionValue("--verbose", false);
        System.out.println(verbose);
    }
}
```

# 4. Completion Generation

## Overview

[AutoComplete](../src/main/java/picocli/AutoComplete.java#L50-L86) generates shell completion scripts from the same model used for parsing. Its in-process API also supplies candidates to the interactive shell adapters, avoiding a separate handwritten option inventory.

## Architecture

The [tool implementation](../src/main/java/picocli/AutoComplete.java#L166-L194) loads a command class, creates it through a factory, and constructs the facade. It then derives the command name and checks output collisions before writing generated artifacts.

```plantuml
@startuml
start
:Load command class and factory;
:Construct CommandLine model;
:Choose script name and destination;
if (Output exists and force is false?) then (yes)
  :Return tool-specific collision status;
else (no)
  :Generate completion script;
endif
stop
@enduml
```

## API

| Signature | Inputs, return and use |
|---|---|
| [static void main(String... args)](../src/main/java/picocli/AutoComplete.java#L73-L86) | CLI arguments; launches the generator |
| [static String bash(String scriptName, CommandLine commandLine)](../src/main/java/picocli/AutoComplete.java#L526-L540) | Script name and model; returns script text |
| [static void bash(String scriptName, File out, File command, CommandLine commandLine)](../src/main/java/picocli/AutoComplete.java#L497-L513) | Output destinations and model; writes scripts and may throw IOException |
| [static int complete(CommandSpec spec, String[] args, int argIndex, int positionInArg, int cursor, List&lt;CharSequence&gt; candidates)](../src/main/java/picocli/AutoComplete.java#L892-L914) | Model, tokens and cursor state; fills candidates and returns completion position |
| [GenerateCompletion](../src/main/java/picocli/AutoComplete.java#L220-L240) | Built-in completion-generation subcommand |

## Dependencies

Completion ships in the core package and consumes the command model. The [JAR manifest](../build.gradle#L156-L165) names this tool as the main class.

## Setup

Place both the application command class and picocli on the generator's classpath. The [CLI options](../src/main/java/picocli/AutoComplete.java#L137-L162) include `--factory`, `--name`, `--completionScript`, `--writeCommandScript`, and `--force`.

The tool-specific [exit constants](../src/main/java/picocli/AutoComplete.java#L54-L63) range from success through input, collision, and execution errors. The [system-property checks](../src/main/java/picocli/AutoComplete.java#L84-L99) control whether the tool calls `System.exit`; do not assume those constants automatically become the process status.

## Examples

Generate completion metadata from the first-command adaptation after compiling it. The shell script is intended for a compatible shell; PowerShell here only launches the Java generator.

```powershell
java -cp ".;build\libs\picocli-4.7.8-SNAPSHOT.jar" picocli.AutoComplete --name greet Greet
```

# 5. Code Generation Tools

## Overview

The [codegen module](../picocli-codegen/build.gradle#L5-L22) turns command models into native-image configuration and manual pages. It also supplies compile-time model extraction so annotation processors can inspect commands without executing the application.

## Architecture

The [AbstractCommandSpecProcessor](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L94-L185) adapts annotation-processing elements into command metadata. The [NativeImageConfigGeneratorProcessor](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L16-L45) coordinates native-image outputs, while standalone generators accept runtime models.

```plantuml
@startuml
[Java annotated source] --> [AbstractCommandSpecProcessor]
[AbstractCommandSpecProcessor] --> [Compile-time CommandSpec]
[Compile-time CommandSpec] --> [Native-image processors]
[Runtime CommandSpec] --> [Reflection / proxy / resource generators]
[Runtime CommandSpec] --> [ManPageGenerator]
[Native-image processors] --> [Configuration files]
[ManPageGenerator] --> [AsciiDoc pages]
@enduml
```

## API

| Package and entry point | Responsibility and return |
|---|---|
| `picocli.codegen.annotation.processing`: [AbstractCommandSpecProcessor](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L94-L185) | Processor lifecycle, supported annotations and command extraction |
| Same package: [ITypeMetaData](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/ITypeMetaData.java#L14-L22) and [AnnotatedElementHolder](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AnnotatedElementHolder.java#L15-L51) | Type metadata and model getter/setter bridge for compiler elements |
| `picocli.codegen.aot.graalvm`: [generateReflectionConfig(CommandSpec... specs)](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ReflectionConfigGenerator.java#L151-L165) | Returns reflection configuration text; may throw Exception |
| Same package: [generateProxyConfig(CommandSpec[] specs, String[] interfaceClasses)](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/DynamicProxyConfigGenerator.java#L116-L135) | Returns dynamic-proxy configuration text |
| Same package: [generateResourceConfig(CommandSpec[] specs, String[] bundles, String[] resourceRegex)](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ResourceConfigGenerator.java#L117-L138) | Returns resource configuration text |
| Same package: [JniConfigGenerator](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/JniConfigGenerator.java#L16-L68) | CLI entry point for JNI configuration generation |
| `picocli.codegen.aot.graalvm.processor`: [NativeImageConfigGeneratorProcessor](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L16-L45) | Compiler-time generation and processor options |
| `picocli.codegen.docgen.manpage`: [writeSingleManPage(PrintWriter pw, CommandSpec spec)](../picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L415-L435) | Writes one manual page; no return value |
| `picocli.codegen.util`: [Util](../picocli-codegen/src/main/java/picocli/codegen/util/Util.java#L12-L30), [Assert](../picocli-codegen/src/main/java/picocli/codegen/util/Assert.java#L6-L22), [JulLogFormatter](../picocli-codegen/src/main/java/picocli/codegen/util/JulLogFormatter.java#L8-L18) | Shared model loading, validation and logging support |

## Dependencies

The [production dependency](../picocli-codegen/build.gradle#L20-L22) is the root project. Compiler APIs support annotation processing; Asciidoctor participates in [documentation tasks](../picocli-codegen/build.gradle#L62-L93), not ordinary core parsing.

## Setup

Add the codegen artifact to the tool or annotation-processor classpath for the workflow you choose. Read the processor's [supported options](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L16-L37) rather than assuming native-image configuration appears from a runtime dependency alone.

## Examples

Run the checked-in task to generate AsciiDoc for the tool commands themselves. The task [declares its output directory and command classes](../picocli-codegen/build.gradle#L62-L75), and Asciidoctor can render the generated files.

```powershell
.\gradlew.bat :picocli-codegen:generateManpageAsciiDoc
.\gradlew.bat :picocli-codegen:asciidoctor
```

# 6. Groovy Script Integration

## Overview

The `picocli.groovy` package adds annotated command-line parsing to Groovy scripts. Prefer the newer [PicocliBaseScript2 lifecycle](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L60-L79) when you need the same execution behavior as Java commands.

## Architecture

The [AST transformation](../picocli-groovy/src/main/java/picocli/groovy/PicocliScriptASTTransformation.java#L45-L64) operates during semantic analysis. The resulting script base delegates argument handling to the core before evaluating the script body, preventing normal execution when help or an input error should end the command.

```plantuml
@startuml
[Annotated Groovy script] --> [PicocliScriptASTTransformation]
[PicocliScriptASTTransformation] --> [PicocliBaseScript2]
[PicocliBaseScript2] --> [CommandLine.execute]
[CommandLine.execute] --> [Script call body]
@enduml
```

## API

The [run() implementation](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L156-L162) returns the post-execution result after core dispatch. Its [customization documentation](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L51-L73) identifies `beforeParseArgs` and `afterExecution` as lifecycle hooks.

| Public type or method | Purpose |
|---|---|
| [PicocliScript2](../picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java#L91-L104) | Select the newer script transformation |
| [PicocliBaseScript2.call()](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L91-L95) | Script body returning Object |
| [PicocliBaseScript2.createCommandLine()](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L294-L300) | Create the script's command facade |
| [PicocliBaseScript](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java#L64-L106) and [PicocliScript](../picocli-groovy/src/main/java/picocli/groovy/PicocliScript.java#L88-L101) | Legacy script API with its own execution behavior |

## Dependencies

This adapter depends on Groovy and the core command library. The shared [Groovy version declaration](../dependencies.gradle#L18-L20) pins 2.4.21 in this checkout.

## Setup

Keep the core, Groovy adapter, and Groovy runtime on the script classpath. Annotate script variables with Groovy's field annotation so the command model can bind option values before the body runs.

## Examples

The following follows the [script example in source](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L30-L46). The greeting option changes the value used by the body without writing a custom parser.

```groovy
@Command(name = "greet", mixinStandardHelpOptions = true)
@PicocliScript2
import picocli.groovy.PicocliScript2
import picocli.CommandLine.Command
import picocli.CommandLine.Option
import groovy.transform.Field

@Option(names = ['-g', '--greeting'])
@Field String greeting = 'Hello'

println "${greeting} world!"
```

# 7. Interactive Shell Integration

## Overview

The `picocli.shell.jline2` and `picocli.shell.jline3` packages adapt command metadata to different JLine APIs. Choose the adapter that matches the terminal stack; the two completer interfaces are not interchangeable.

## Architecture

Both adapters use the core completion mechanism to keep suggestions aligned with parser metadata. The JLine 3 [PicocliCommands registry](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L36-L44) additionally supplies command descriptions and dispatch integration.

```plantuml
@startuml
[JLine reader] --> [PicocliJLineCompleter]
[PicocliJLineCompleter] --> [AutoComplete.complete]
[AutoComplete.complete] --> [CommandSpec]
[JLine console] --> [PicocliCommands]
[PicocliCommands] --> [CommandLine]
@enduml
```

## API

| Signature | Inputs, output and role |
|---|---|
| JLine 2 [PicocliJLineCompleter(CommandSpec spec)](../picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L17-L45) | Model in; `complete(String buffer, int cursor, List<CharSequence> candidates)` returns insertion position |
| JLine 3 [PicocliJLineCompleter(CommandSpec spec)](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L21-L60) | Model in; `complete(LineReader, ParsedLine, List<Candidate>)` fills candidates |
| [PicocliCommands(CommandLine cmd)](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L134-L160) | Root facade in; registry of its subcommands |
| [compileCompleters()](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L154-L160) | Returns a SystemCompleter |
| [commandDescription / invoke / execute](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L244-L309) | Registry descriptions and command execution |
| [PicocliCommandsFactory](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L104-L127) | Chains factories and supplies a Terminal to ClearScreen |

## Dependencies

The JLine 3 module [exports the root project, reader and console dependencies](../picocli-shell-jline3/build.gradle#L10-L19). Shared versions distinguish [JLine 2.14.6 from JLine 3.29.0](../dependencies.gradle#L23-L24).

## Setup

Build the command hierarchy before constructing the registry, because its [constructor captures command names and aliases](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L134-L142). Applications using the clear-screen command must attach a terminal to the [terminal-aware factory](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L79-L127).

## Examples

This adapter factory returns a JLine 3 completer for an existing facade. Attach the returned object to the application's JLine reader configuration; it is not a complete shell application.

```java
import picocli.CommandLine;
import picocli.shell.jline3.PicocliJLineCompleter;

public class CompletionAdapter {
    public static PicocliJLineCompleter forCommand(CommandLine command) {
        return new PicocliJLineCompleter(command.getCommandSpec());
    }
}
```

# 8. Spring Dependency Injection

## Overview

The `picocli.spring` package supplies [PicocliSpringFactory](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L9-L23), allowing commands created by picocli to receive Spring dependencies. The `picocli.spring.boot.autoconfigure` package supplies [conditional factory beans](../picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L16-L31), not an application-specific command runner.

## Architecture

The [factory implementation](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L49-L67) first asks the context for a bean, then tries Spring bean creation. If that path fails, it logs the issue and delegates to its configured fallback.

```plantuml
@startuml
start
:Factory receives command class;
if (Context lookup succeeds?) then (yes)
  :Return bean;
else (no)
  if (Autowire-capable creation succeeds?) then (yes)
    :Return created bean;
  else (no)
    :Log and invoke fallback factory;
  endif
endif
stop
@enduml
```

## API

| Signature | Parameters and result |
|---|---|
| [PicocliSpringFactory(ApplicationContext applicationContext)](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L25-L33) | Non-null context; uses default picocli fallback |
| [PicocliSpringFactory(ApplicationContext applicationContext, IFactory fallbackFactory)](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L35-L47) | Non-null context and explicit fallback |
| [&lt;K&gt; K create(Class&lt;K&gt; clazz) throws Exception](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L49-L67) | Command/extension class; returns resolved or created instance |
| [PicocliAutoConfiguration.picocliSpringFactory(ApplicationContext)](../picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L20-L25) | Provides primary IFactory when that interface has no bean |
| [PicocliAutoConfiguration.picocliSpringFactoryImpl(ApplicationContext)](../picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L27-L31) | Provides concrete factory when that type has no bean |

## Dependencies

The [module build](../picocli-spring-boot-starter/build.gradle#L10-L65) selects Java 17 and Spring Boot 3.1.2 on its modern branch. Its older branch targets Java 8 and pins Spring Boot 2.7.12, so do not treat the shared version declaration as universal across build JDKs.

## Setup

Pass the Spring-backed factory into the command facade when picocli must instantiate subcommands or extension objects. Supply an existing root bean when root-command injection has already happened; auto-configuration alone does not choose which command the application should execute.

## Examples

This adapted launcher accepts an existing root object and context. It lets the application control startup while the factory supplies Spring-aware construction for objects the command model creates.

```java
import org.springframework.context.ApplicationContext;
import picocli.CommandLine;
import picocli.spring.PicocliSpringFactory;

public class SpringCommandLauncher {
    public static int execute(Object root, ApplicationContext context,
                              String[] args) {
        PicocliSpringFactory factory = new PicocliSpringFactory(context);
        return new CommandLine(root, factory).execute(args);
    }
}
```

# 9. Examples and Testing

### Example Learning Paths

Use the examples module to explore one behavior at a time before combining extensions. The checked-in samples keep command declarations near their execution entry points, making them useful regression references.

| Workflow | Source |
|---|---|
| First named option | [Greet](../picocli-examples/src/main/java/picocli/examples/Greet.java#L23-L35) |
| Nested commands | [SubcommandDemo](../picocli-examples/src/main/java/picocli/examples/subcommands/SubcommandDemo.java#L1-L30) |
| Programmatic declarations | [Demo](../picocli-examples/src/main/java/picocli/examples/programmatic/Demo.java#L1-L30) |
| Group validation | [MutuallyExclusiveOptionsDemo](../picocli-examples/src/main/java/picocli/examples/arggroup/MutuallyExclusiveOptionsDemo.java#L1-L30) |
| Custom defaults | [PropertiesDefaultProvider](../picocli-examples/src/main/java/picocli/examples/defaultprovider/PropertiesDefaultProvider.java#L1-L30) |
| Input-error handling | [ParameterExceptionHandlerDemo](../picocli-examples/src/main/java/picocli/examples/exceptionhandler/ParameterExceptionHandlerDemo.java#L1-L30) |
| Interactive values | [PasswordDemo](../picocli-examples/src/main/java/picocli/examples/interactive/PasswordDemo.java#L1-L30) |

### Test Suite Boundaries

The [settings file](../settings.gradle#L1-L26) includes examples, adapters, and Java-specific suites according to the active JDK. The Java 9+ and codegen Java 9+ modules are conditional, so a test task only covers modules included for that invocation.

The repository also contains [legacy Java 5/6/7](../picocli-tests-java567/build.gradle#L1-L25) and [JPMS test builds](../picocli-tests-jpms-modules/build.gradle#L1-L25). These directories are not included by the root settings shown above; inspect their own build configuration before treating them as part of the root test run.

### Targeted Verification Commands

Start with core tests when changing parsing or help behavior. Run the affected adapter suite as well when a change crosses a module boundary.

```powershell
.\gradlew.bat :test
.\gradlew.bat :picocli-codegen:test
.\gradlew.bat :picocli-shell-jline3:test
.\gradlew.bat :picocli-spring-boot-starter:test
.\gradlew.bat test
.\gradlew.bat :javadoc
```

The [Javadoc destination](../build.gradle#L123-L126) is `build/docs/apidocs`. The build also applies separate [documentation, publishing, and release scripts](../build.gradle#L216-L228); ordinary contributors should distinguish test/build tasks from publishing operations.

# 10. Troubleshooting and Reference

### Invalid Input and Failures

Use the [parse handler](../src/main/java/picocli/CommandLine.java#L2175-L2180) to customize invalid input messages and the [execution handler](../src/main/java/picocli/CommandLine.java#L2181-L2189) for application exceptions. Do not expect `execute` to throw ordinary application exceptions back to the caller: it converts handled failures to status values.

If a command only needs validation or inspection, call the [parse-only API](../src/main/java/picocli/CommandLine.java#L1551-L1556) instead of dispatching it. Parsing and execution have different failure contracts, so choose the entry point deliberately.

### Trace Parser Decisions

Set the JVM property `picocli.trace` to inspect parsing decisions while debugging. The [tracer initialization](../src/main/java/picocli/CommandLine.java#L18525-L18546) reads the property; the default trace level is WARN.

```powershell
java -Dpicocli.trace=DEBUG -cp ".;build\libs\picocli-4.7.8-SNAPSHOT.jar" Greet --user Ada
```

### Completion Output Collisions

If generation reports an existing command or completion script, choose another output location or deliberately opt into `--force`. The [collision checks](../src/main/java/picocli/AutoComplete.java#L181-L194) protect existing files, and the [CLI declaration](../src/main/java/picocli/AutoComplete.java#L150-L162) exposes the override.

### Build Compatibility Issues

Check the wrapper runtime before changing Java target flags to fix a build failure. Also check [conditional project inclusion](../settings.gradle#L8-L26) and the [Spring dependency branch](../picocli-spring-boot-starter/build.gradle#L43-L65), because the active JDK changes which projects and dependencies participate.

The [Security Manager compatibility branch](../build.gradle#L207-L213) handles Java 18 through 23 explicitly and excludes Java 24 from that flag. The [JaCoCo branch](../build.gradle#L199-L205) skips that coverage setup on Java 11+, so missing coverage output does not necessarily mean tests were skipped.

### Dependency and Source Reference

Use [dependencies.gradle](../dependencies.gradle#L15-L63) as the central version map instead of copying versions between modules. Important declarations include JUnit 4.13.2, JUnit 5.12.2, Groovy 2.4.21, the two JLine versions, and the modern Spring Boot version.

The core is especially convenient for source navigation because nested public APIs stay in [CommandLine.java](../src/main/java/picocli/CommandLine.java#L147-L151). For complete overload-level reference beyond the lifecycle tables here, generate Javadoc and inspect that source alongside the [completion implementation](../src/main/java/picocli/AutoComplete.java#L50-L86).

Review the repository [LICENSE](../LICENSE#L1-L20) before redistributing source or generated distributions. Keep changes to commands, adapters, and build tooling focused so the relevant test suite can verify each behavior independently.
