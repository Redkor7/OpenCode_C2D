# Picocli Repository Guide

## Table of Contents

- [1. Project and Build](#1-project-and-build)
- [2. First Command](#2-first-command)
- [3. Core Parser](#3-core-parser)
- [4. Completion Tools](#4-completion-tools)
- [5. Code Generation](#5-code-generation)
- [6. Groovy Scripts](#6-groovy-scripts)
- [7. JLine Adapters](#7-jline-adapters)
- [8. Spring Integration](#8-spring-integration)
- [9. Testing and Troubleshooting](#9-testing-and-troubleshooting)

## 1. Project and Build

### Purpose and Reading Path

Picocli is a Java command-line parser with annotation and programmatic APIs. Start with the small command below, then read the core lifecycle before choosing optional integrations ([build.gradle:L25-L28](../build.gradle#L25-L28)).

The checkout's project version is `4.7.8-SNAPSHOT`. The Maven descriptor links to the [upstream project website](https://picocli.info), which provides broader project documentation beyond this source-oriented guide ([dependencies.gradle:L5-L13](../dependencies.gradle#L5-L13), [pom.xml:L10](../pom.xml#L10)).

### Modules and Source Boundaries

| Project or directory | Purpose | Boundary |
|---|---|---|
| Root `src/main/java/picocli` | Parse arguments, execute commands, render help, generate completion | Core library; Java platform implementation |
| `picocli-codegen` | Generate documentation and native-image configuration | Consumes command models or compiler metadata |
| `picocli-groovy` | Run annotated Groovy scripts | Groovy AST and script lifecycle adapter |
| `picocli-shell-jline2` | Interactive completion for JLine 2 | JLine 2 completer API |
| `picocli-shell-jline3` | Completion and command registry for JLine 3 | JLine reader and console APIs |
| `picocli-spring-boot-starter` | Construct command objects through Spring | Factory and Boot auto-configuration |
| `picocli-examples` | Demonstrate public library usage | Runnable application code |
| Java-specific test directories | Compatibility and integration testing | Separate JVM and build constraints |

The root settings enumerate included projects and their JVM gates. The legacy and JPMS test directories have their own build configurations, so directory presence alone does not imply root-build inclusion ([settings.gradle:L1-L26](../settings.gradle#L1-L26), [legacy build:L1](../picocli-tests-java567/build.gradle#L1), [JPMS build:L1](../picocli-tests-jpms-modules/build.gradle#L1)).

### Prerequisites and Build Commands

The Gradle wrapper downloads version `8.14`. Use a compatible JDK; JDK 17 follows the starter's Java 17 and Spring Boot 3 build branch ([wrapper:L1-L5](../gradle/wrapper/gradle-wrapper.properties#L1-L5), [starter build:L10-L26](../picocli-spring-boot-starter/build.gradle#L10-L26)).

Run the following commands at the repository root on Windows to inspect projects, test the parser, and produce the root JAR. These are instructions for a contributor, not evidence that the build has been run.

```powershell
.\gradlew.bat projects
.\gradlew.bat :test
.\gradlew.bat :jar
```

### Dependency and Configuration Map

The artifact group is `info.picocli`, and the root project name is `picocli`. Consumers of a locally published checkout can therefore use the following dependency; a snapshot must be available locally or in a configured repository ([build.gradle:L25-L28](../build.gradle#L25-L28), [settings.gradle:L1](../settings.gradle#L1), [version:L11](../dependencies.gradle#L11)).

```groovy
dependencies {
    implementation 'info.picocli:picocli:4.7.8-SNAPSHOT'
}
```

The root build applies shared dependencies, documentation tasks, publishing tasks, and release tasks from separate files. Make version changes in the shared dependency definitions rather than silently diverging module coordinates ([build.gradle:L3-L5](../build.gradle#L3-L5), [task scripts:L216-L228](../build.gradle#L216-L228)).

## 2. First Command

### A Runnable Greeting

The checked-in [Greet example:L23-L36](../picocli-examples/src/main/java/picocli/examples/Greet.java#L23-L36) shows the essential flow: declare an option, parse input, and invoke application behavior. This compact adaptation preserves its required user option and runnable execution.

```java
import picocli.CommandLine;
import picocli.CommandLine.Command;
import picocli.CommandLine.Option;
@Command(name = "Greet")
public class Greet implements Runnable {
    @Option(names = {"-u", "--user"}, required = true)
    String userName;
    public void run() {
        System.out.println("Hello, " + userName);
    }
    public static void main(String... args) {
        new CommandLine(new Greet()).execute(args);
    }
}
```

Supply `--user Ada` to bind the field before the runnable executes. Missing the required option causes a parse error and routes through the parser's input-error handler instead ([example:L26-L34](../picocli-examples/src/main/java/picocli/examples/Greet.java#L26-L34), [handler routing:L2169-L2180](../src/main/java/picocli/CommandLine.java#L2169-L2180)).

### Parse Versus Execute

Use [parseArgs(String... args)](../src/main/java/picocli/CommandLine.java#L1551) when the application should decide what to do with parsed input. Use [execute(String... args)](../src/main/java/picocli/CommandLine.java#L2169-L2190) when picocli should also invoke the execution strategy and return an exit code.

## 3. Core Parser

### Overview

#### Command Processing Responsibility

Package `picocli` contains [CommandLine](../src/main/java/picocli/CommandLine.java#L148), the facade for parsing, help, and execution, and [AutoComplete](../src/main/java/picocli/AutoComplete.java#L50-L65), the completion utility. The core is an embedded library, while optional modules adapt it to host environments.

### Architecture

#### Shared Model and Execution

The [CommandSpec](../src/main/java/picocli/CommandLine.java#L6251) model describes a command independently of a particular parse. Its [OptionSpec](../src/main/java/picocli/CommandLine.java#L9993) and [PositionalParamSpec](../src/main/java/picocli/CommandLine.java#L10280) distinguish named and positional inputs, while [ParseResult](../src/main/java/picocli/CommandLine.java#L12493) describes matched input.

The execution entry point clears earlier execution results, parses the current arguments, and calls the strategy. Separate exception handlers distinguish invalid input from failures during command execution ([execute:L2169-L2190](../src/main/java/picocli/CommandLine.java#L2169-L2190)).

```plantuml
@startuml
actor Caller
participant CommandLine
participant Strategy
participant Application
Caller -> CommandLine : execute(args)
CommandLine -> CommandLine : clearExecutionResults()
CommandLine -> CommandLine : parseArgs(args)
alt valid input
  CommandLine -> Strategy : execute(ParseResult)
  Strategy -> Application : invoke command
else invalid input
  CommandLine -> CommandLine : parameter exception handler
end
CommandLine --> Caller : exit code
@enduml
```

### API

#### Entry Points and Annotations

| Interface | Parameters | Result or purpose |
|---|---|---|
| [CommandLine(Object)](../src/main/java/picocli/CommandLine.java#L198) | Command object or supported model | New parser facade |
| [CommandLine(Object, IFactory)](../src/main/java/picocli/CommandLine.java#L223) | Command plus construction strategy | Factory-aware parser |
| [parseArgs(String...)](../src/main/java/picocli/CommandLine.java#L1551) | Argument tokens | ParseResult without automatic execution |
| [execute(String...)](../src/main/java/picocli/CommandLine.java#L2169-L2190) | Argument tokens | Integer exit code |
| [@Command](../src/main/java/picocli/CommandLine.java#L4547) | Command metadata | Naming, help, version, subcommands |
| [@Option](../src/main/java/picocli/CommandLine.java#L3710) | Named argument metadata | Option binding and constraints |
| [@Parameters](../src/main/java/picocli/CommandLine.java#L4170) | Positional metadata | Positional input binding |
| [@ArgGroup](../src/main/java/picocli/CommandLine.java#L4936) | Argument group metadata | Related argument constraints |

The default strategy is [RunLast](../src/main/java/picocli/CommandLine.java#L2423), with first-command and all-command alternatives documented at the execution API. Replace [IExecutionStrategy](../src/main/java/picocli/CommandLine.java#L1658) when an application needs extra work between parsing and invocation ([strategy choices:L2154-L2156](../src/main/java/picocli/CommandLine.java#L2154-L2156)).

#### Extension Contracts and Failures

| Contract | Why use it |
|---|---|
| [ITypeConverter](../src/main/java/picocli/CommandLine.java#L5005) | Convert application-specific value types |
| [IVersionProvider](../src/main/java/picocli/CommandLine.java#L5026) | Supply version text dynamically |
| [IDefaultValueProvider](../src/main/java/picocli/CommandLine.java#L5097) | Resolve defaults outside annotations |
| [IFactory](../src/main/java/picocli/CommandLine.java#L5594) | Integrate object construction |
| [IParameterConsumer](../src/main/java/picocli/CommandLine.java#L5148) | Customize parameter consumption |
| [IParameterPreprocessor](../src/main/java/picocli/CommandLine.java#L5222) | Preprocess parameter input |
| [IParameterExceptionHandler](../src/main/java/picocli/CommandLine.java#L1737) | Handle invalid command-line input |
| [IExecutionExceptionHandler](../src/main/java/picocli/CommandLine.java#L1773) | Handle application execution failures |
| [IExitCodeExceptionMapper](../src/main/java/picocli/CommandLine.java#L1230) | Map exceptions to application exit codes |
| [IExitCodeGenerator](../src/main/java/picocli/CommandLine.java#L1196) | Supply command-defined exit status |
| [IHelpFactory](../src/main/java/picocli/CommandLine.java#L5538) | Customize help creation |

### Dependencies

#### Runtime and Test Boundaries

The root production code uses Java platform APIs, and integrations add their own host libraries. Jansi, Groovy, JUnit, Hamcrest, system-rules, and parameterized-test dependencies are declared for testing in the root build, not as mandatory runtime requirements for every application ([build.gradle:L110-L118](../build.gradle#L110-L118)).

### Setup

#### Object Local Configuration

Declare command behavior with annotations or assemble the programmatic model. The greeting's required option is local to its command object, so it does not depend on a mandatory application configuration file ([Greet:L23-L27](../picocli-examples/src/main/java/picocli/examples/Greet.java#L23-L27)).

### Examples

#### Choosing a Usage Pattern

Use the greeting in chapter 2 for automatic invocation after parsing. For manual processing, inspect [ParseResultDemo](../picocli-examples/src/main/java/picocli/examples/parseresult/ParseResultDemo.java#L1); for runtime-defined command structure, inspect the [programmatic model example](../picocli-examples/src/main/java/picocli/examples/programmatic/Demo.java#L1).

## 4. Completion Tools

### Overview

#### Script and Candidate Generation

The core completion utility produces Bash scripts and interactive completion candidates. Choose script generation to distribute shell assets, or the candidate API when an interactive shell needs suggestions at its current cursor position ([AutoComplete:L50-L73](../src/main/java/picocli/AutoComplete.java#L50-L73), [candidate API:L892-L903](../src/main/java/picocli/AutoComplete.java#L892-L903)).

### Architecture

#### One Model Two Consumers

Both use cases consume command metadata rather than executing business logic. JLine adapters call the candidate API, while the standalone tool wraps its generation command in the parser facade ([JLine call:L48-L61](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L48-L61), [main:L73-L86](../src/main/java/picocli/AutoComplete.java#L73-L86)).

```plantuml
@startuml
[CommandSpec] --> [Bash generation]
[CommandSpec] --> [Candidate generation]
[Candidate generation] --> [JLine adapter]
@enduml
```

### API

#### Completion Entry Points

| Method | Input | Output |
|---|---|---|
| [main(String...)](../src/main/java/picocli/AutoComplete.java#L67-L86) | Generator CLI arguments, including command class name | Runs generation command |
| [bash(String, CommandLine)](../src/main/java/picocli/AutoComplete.java#L526) | Script name and parser | Script text |
| [bash(String, File, File, CommandLine)](../src/main/java/picocli/AutoComplete.java#L497) | Script name, output files, parser | Writes files; may throw IOException |
| [complete(CommandSpec, String[], int, int, int, List)](../src/main/java/picocli/AutoComplete.java#L892-L903) | Model, words, argument index, argument offset, cursor, candidate list | Integer completion position and populated candidates |

### Dependencies

#### Core Versus Shell Libraries

Script generation is part of the core package. Interactive host integration adds JLine through the adapter module, so script-only users need not configure a JLine reader ([core imports:L35-L48](../src/main/java/picocli/AutoComplete.java#L35-L48), [adapter imports:L3-L8](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L3-L8)).

### Setup

#### Classpath and Exit Behavior

Include both application and picocli classes on the generator classpath. The properties `picocli.autocomplete.systemExitOnSuccess` and `picocli.autocomplete.systemExitOnError` control JVM termination; absent or `false` values avoid termination ([tool help:L89-L121](../src/main/java/picocli/AutoComplete.java#L89-L121)).

### Examples

#### Generate a Bash Script

The tool's help embeds the following classpath pattern for Windows. Substitute the application's JAR and fully qualified annotated command class, then use `-h` to inspect available generator options ([embedded help:L67-L71](../src/main/java/picocli/AutoComplete.java#L67-L71), [example:L118-L121](../src/main/java/picocli/AutoComplete.java#L118-L121)).

```powershell
java -cp "myapp.jar;picocli-4.7.8-SNAPSHOT.jar" picocli.AutoComplete my.pkg.MyClass
```

## 5. Code Generation

### Overview

#### Build Time Tooling

The code-generation module turns command metadata into documentation and configuration files. Keep this tooling separate from normal application execution so code-generation concerns do not enter a command's business logic ([module description:L5-L21](../picocli-codegen/build.gradle#L5-L21)).

### Architecture

#### Compiler and Runtime Models

Package `picocli.codegen.annotation.processing` builds command models from compiler elements through [AbstractCommandSpecProcessor](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L94). Helpers such as [CompileTimeTypeInfo](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/CompileTimeTypeInfo.java#L40) represent compile-time types for those models.

Package `picocli.codegen.aot.graalvm.processor` supplies [NativeImageConfigGeneratorProcessor](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L16-L47). It registers reflection, resource, and proxy generators to produce configuration during annotation processing.

```plantuml
@startuml
[Annotated source] --> [AbstractCommandSpecProcessor]
[AbstractCommandSpecProcessor] --> [Command metadata]
[Command metadata] --> [Native-image generators]
[Command metadata] --> [Manpage generator]
@enduml
```

### API

#### Generator Package Reference

| Package | Components and purpose |
|---|---|
| `picocli.codegen.aot.graalvm` | [ReflectionConfigGenerator](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ReflectionConfigGenerator.java#L72), [ResourceConfigGenerator](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ResourceConfigGenerator.java#L40), [DynamicProxyConfigGenerator](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/DynamicProxyConfigGenerator.java#L44), and [JniConfigGenerator](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/JniConfigGenerator.java#L16) generate the corresponding configuration |
| `picocli.codegen.docgen.manpage` | [ManPageGenerator](../picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L45) generates command manpage sources |
| `picocli.codegen.util` | [Util](../picocli-codegen/src/main/java/picocli/codegen/util/Util.java#L12), [Assert](../picocli-codegen/src/main/java/picocli/codegen/util/Assert.java#L6), and [JulLogFormatter](../picocli-codegen/src/main/java/picocli/codegen/util/JulLogFormatter.java#L8) provide shared tooling helpers |

The processor's public `BASE_PATH` is `META-INF/native-image/picocli-generated/`. Its `project` option controls the project-specific relative output location, which helps keep generated metadata organized ([processor constants:L27-L37](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L27-L37)).

### Dependencies

#### Model and Rendering Dependencies

The module declares the root project as an API dependency to share command-model types. Its Asciidoctor task renders generated sources through manpage and HTML backends ([dependencies:L20-L22](../picocli-codegen/build.gradle#L20-L22), [rendering:L83-L93](../picocli-codegen/build.gradle#L83-L93)).

### Setup

#### Processor and Output Configuration

Start application-side processor configuration from the checked-in [simple Maven example](../picocli-examples/annotation-processing/example-maven-project-simple/pom.xml#L1). The module's own manpage task passes command class names and an output directory below its build directory, keeping generated documentation separate from source ([task:L62-L75](../picocli-codegen/build.gradle#L62-L75)).

### Examples

#### Generate and Render Manpages

Generate AsciiDoc sources before rendering them to publication formats. These tasks already encode the module's command class list and output layout, so they avoid duplicating that configuration in a separate script ([configured tasks:L62-L93](../picocli-codegen/build.gradle#L62-L93)).

```powershell
.\gradlew.bat :picocli-codegen:generateManpageAsciiDoc
.\gradlew.bat :picocli-codegen:asciidoctor
```

## 6. Groovy Scripts

### Overview

#### Script Lifecycle Support

Package `picocli.groovy` applies command parsing to Groovy scripts without putting parser plumbing in the script body. The documented [PicocliScript2 example:L38-L59](../picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java#L38-L59) uses field-backed options and a repetition loop.

### Architecture

#### Annotation and Base Classes

The annotation declares [PicocliScriptASTTransformation](../picocli-groovy/src/main/java/picocli/groovy/PicocliScriptASTTransformation.java#L45) as its AST transformation. Both [PicocliBaseScript](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java#L64) and [PicocliBaseScript2](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L79) remain in the module, so use the documentation matching an existing script's annotation.

```plantuml
@startuml
[Script annotation] --> [AST transformation]
[AST transformation] --> [Script base class]
[Script base class] --> [CommandLine]
[Script base class] --> [Application script body]
@enduml
```

### API

#### Custom Script Base

[PicocliScript2.value()](../picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java#L91-L97) accepts a base class and defaults to the second-generation script base. A local-variable annotation can instead use the variable's type as the base class, letting applications customize lifecycle behavior ([customization:L65-L80](../picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java#L65-L80)).

### Dependencies

#### Groovy Compiler Integration

The annotation is source-retained and uses Groovy's AST transformation mechanism. The checkout selects Groovy `2.4.21` in shared dependency definitions, so inspect that version before changing the compiler environment ([annotation:L91-L97](../picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java#L91-L97), [dependency:L18-L40](../dependencies.gradle#L18-L40)).

### Setup

#### Persisting Option State

Mark script options as fields with Groovy's field annotation. This follows the module's example and lets command processing target persistent script state rather than a local variable ([script fields:L40-L51](../picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java#L40-L51)).

### Examples

#### Repeated Greeting Script

The following adaptation keeps the option-driven repetition from the annotation's own example. The script body remains small because the selected base class handles the surrounding command lifecycle ([example:L38-L59](../picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java#L38-L59)).

```groovy
@PicocliScript2
import picocli.groovy.PicocliScript2
import picocli.CommandLine.Option
import groovy.transform.Field
@Option(names = "-x", description = "number of repetitions")
@Field int count
count.times {
    println "hi"
}
```

## 7. JLine Adapters

### Overview

#### Choosing a Shell Adapter

Packages `picocli.shell.jline2` and `picocli.shell.jline3` adapt core completion to different JLine contracts. Match the module to the shell's JLine generation to avoid mixing incompatible completer types ([JLine 2 imports:L3-L6](../picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L3-L6), [JLine 3 imports:L3-L8](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L3-L8)).

### Architecture

#### Candidate Flow and Filtering

The JLine 3 adapter extracts words and cursor state, calls core completion, and wraps returned strings as candidates. JLine handles final sorting and filtering, so the adapter intentionally returns possible matches rather than narrowing them itself ([completion contract:L33-L61](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L33-L61)).

```plantuml
@startuml
[Parsed shell line] --> [PicocliJLineCompleter]
[PicocliJLineCompleter] --> [AutoComplete.complete]
[AutoComplete.complete] --> [CommandSpec]
[PicocliJLineCompleter] --> [JLine candidate list]
@enduml
```

### API

#### Adapter and Registry Contracts

| Component | Input and output |
|---|---|
| [JLine 2 constructor](../picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L24-L27) | Non-null command specification |
| [JLine 2 complete(String, int, List)](../picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L29-L53) | Buffer and cursor; populates candidates and returns completion position or -1 |
| [JLine 3 constructor](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L24-L31) | Non-null command specification |
| [JLine 3 complete(LineReader, ParsedLine, List)](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L43-L61) | Reader and parsed line; fills candidates; returns void |
| [PicocliCommands(CommandLine)](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L134-L141) | Parser whose subcommands become registry commands |
| [hasCommand(String), compileCompleters()](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L144-L160) | Alias-aware lookup and assembled system completer |

### Dependencies

#### JLine Version Selection

Shared definitions select JLine 2 `2.14.6` and JLine 3 `3.29.0`. Reader and console artifacts are separate JLine 3 dependencies, matching the completion and command-registry use cases ([versions:L23-L24](../dependencies.gradle#L23-L24), [coordinates:L46-L48](../dependencies.gradle#L46-L48)).

### Setup

#### Command Model and Terminal

Build a completer from the application's command specification before attaching it to a reader. If enabling the bundled clear-screen command, use the terminal-aware [PicocliCommandsFactory](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L79-L127) and call its terminal setter.

### Examples

#### Constructing a JLine Completer

This helper constructs the JLine 3 adapter for an existing parser. It deliberately leaves terminal and reader ownership to the host shell, following the adapter's model-only constructor ([constructor:L24-L31](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L24-L31)).

```java
import picocli.CommandLine;
import picocli.shell.jline3.PicocliJLineCompleter;
class ShellCompletion {
    static PicocliJLineCompleter forCommand(CommandLine command) {
        return new PicocliJLineCompleter(command.getCommandSpec());
    }
}
```

## 8. Spring Integration

### Overview

#### Context Backed Object Creation

Package `picocli.spring` supplies [PicocliSpringFactory](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L19-L68) to create command objects through Spring. Package `picocli.spring.boot.autoconfigure` supplies [PicocliAutoConfiguration](../picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L16-L31), keeping Boot registration separate from bean creation.

### Architecture

#### Lookup Autowiring and Fallback

The factory tries context bean lookup, then Spring's autowired bean creation. If that path fails, it logs the fallback and delegates to another construction factory ([creation sequence:L49-L66](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L49-L66)).

```plantuml
@startuml
start
:Request object by class;
if (Context bean found?) then (yes)
  :Return context bean;
else (no)
  :Try Spring createBean;
  if (Creation fails?) then (yes)
    :Use fallback factory;
  endif
endif
stop
@enduml
```

### API

#### Factory and Bean Registration

The [constructors:L31-L46](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L31-L46) accept an application context and optionally a fallback factory. The public `<K> K create(Class<K> clazz) throws Exception` returns the created instance through the lookup sequence above ([create:L49-L66](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L49-L66)).

Boot auto-configuration declares a primary factory bean when an [IFactory](../src/main/java/picocli/CommandLine.java#L5594) is missing. It also declares a concrete Spring factory bean when that type is missing, so inspect both conditions before introducing custom factory beans ([bean methods:L20-L30](../picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L20-L30)).

### Dependencies

#### Java Dependent Boot Versions

On Java 17 and later, the starter selects shared Spring Boot `3.1.2` dependencies and compiles for Java 17. The alternate branch selects Boot `2.7.12` and Java 8 source/target compatibility ([starter build:L10-L66](../picocli-spring-boot-starter/build.gradle#L10-L66), [Boot version:L28](../dependencies.gradle#L28)).

### Setup

#### Wiring the Parser Factory

Pass the Spring-backed factory to the parser's factory-aware constructor when assembling commands manually. This preserves application-context construction instead of silently bypassing dependency injection ([core constructor:L223](../src/main/java/picocli/CommandLine.java#L223), [Spring constructor:L31-L46](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L31-L46)).

### Examples

#### Constructing an Injected Command

This helper accepts an existing application context and command class, then builds a factory-aware parser. The host application still owns context creation and shutdown, and can call the parser's execution method when ready ([factory:L31-L46](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L31-L46), [core constructor:L223](../src/main/java/picocli/CommandLine.java#L223)).

```java
import org.springframework.context.ApplicationContext;
import picocli.CommandLine;
import picocli.spring.PicocliSpringFactory;
class SpringCommand {
    static CommandLine create(ApplicationContext context, Class<?> type) {
        PicocliSpringFactory factory = new PicocliSpringFactory(context);
        return new CommandLine(type, factory);
    }
}
```

## 9. Testing and Troubleshooting

### Test Modules and Commands

Root settings include Java 8 tests and enable Java 9+ and codegen-specific tests only on suitable JVMs. JLine 3 and Spring inclusion are gated at Java 8; these project gates are distinct from the version requirements of the chosen Gradle distribution ([settings:L1-L26](../settings.gradle#L1-L26), [wrapper:L3](../gradle/wrapper/gradle-wrapper.properties#L3)).

Use targeted tasks while changing one module, then run the wider test task before integrating changes. The root build's Java plugins and settings provide the tasks and module names used below ([plugins:L69-L72](../build.gradle#L69-L72), [settings:L1-L10](../settings.gradle#L1-L10)).

```powershell
.\gradlew.bat :test
.\gradlew.bat :picocli-shell-jline3:test
.\gradlew.bat test
```

### Troubleshooting by Symptom

| Symptom | Check |
|---|---|
| A JVM-specific project is absent | Review the [settings gates:L8-L26](../settings.gradle#L8-L26) |
| Different machines resolve different Spring versions | Check the [Java-dependent branch:L43-L66](../picocli-spring-boot-starter/build.gradle#L43-L66) |
| Generator cannot load a command | Include application and picocli classes as in [tool help:L118-L121](../src/main/java/picocli/AutoComplete.java#L118-L121) |
| A command does not run | Check required options and [input-error routing:L2175-L2180](../src/main/java/picocli/CommandLine.java#L2175-L2180) |
| Clear-screen does not affect the shell | Provide a terminal to the [factory:L104-L127](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L104-L127) |
| Tests involving System.exit differ across JDKs | Inspect the [Java 18 through pre-24 security-manager guard:L207-L213](../build.gradle#L207-L213) |

### Documentation and Maintenance

The root build directs Javadocs to `build/docs/apidocs` and applies documentation tasks separately from publishing and release automation. Start changes in the responsible module, and use the small greeting as a behavioral baseline before investigating a larger integration ([Javadocs:L123-L126](../build.gradle#L123-L126), [task scripts:L216-L228](../build.gradle#L216-L228), [Greet:L23-L36](../picocli-examples/src/main/java/picocli/examples/Greet.java#L23-L36)).
