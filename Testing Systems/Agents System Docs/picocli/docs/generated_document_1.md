# Picocli repository documentation

## Table of contents

- [1. Purpose and repository map](#1-purpose-and-repository-map)
- [2. Getting started](#2-getting-started)
- [3. Core command model, parsing, execution, and help](#3-core-command-model-parsing-execution-and-help)
  - [Overview](#overview)
  - [Architecture](#architecture)
  - [Public API](#public-api)
  - [Dependencies](#dependencies)
  - [Configuration](#configuration)
  - [Usage Examples](#usage-examples)
- [4. Completion generation and runtime candidates](#4-completion-generation-and-runtime-candidates)
  - [Overview](#overview-1)
  - [Architecture](#architecture-1)
  - [Public API](#public-api-1)
  - [Dependencies](#dependencies-1)
  - [Configuration](#configuration-1)
  - [Usage Examples](#usage-examples-1)
- [5. Code generation and annotation processing](#5-code-generation-and-annotation-processing)
  - [Overview](#overview-2)
  - [Architecture](#architecture-2)
  - [Public API](#public-api-2)
  - [Dependencies](#dependencies-2)
  - [Configuration](#configuration-2)
  - [Usage Examples](#usage-examples-2)
- [6. Groovy script integration](#6-groovy-script-integration)
  - [Overview](#overview-3)
  - [Architecture](#architecture-3)
  - [Public API](#public-api-3)
  - [Dependencies](#dependencies-3)
  - [Configuration](#configuration-3)
  - [Usage Examples](#usage-examples-3)
- [7. JLine 2 completion](#7-jline-2-completion)
  - [Overview](#overview-4)
  - [Architecture](#architecture-4)
  - [Public API](#public-api-4)
  - [Dependencies](#dependencies-4)
  - [Configuration](#configuration-4)
  - [Usage Examples](#usage-examples-4)
- [8. JLine 3 completion and command registry](#8-jline-3-completion-and-command-registry)
  - [Overview](#overview-5)
  - [Architecture](#architecture-5)
  - [Public API](#public-api-5)
  - [Dependencies](#dependencies-5)
  - [Configuration](#configuration-5)
  - [Usage Examples](#usage-examples-5)
- [9. Spring dependency injection and Boot configuration](#9-spring-dependency-injection-and-boot-configuration)
  - [Overview](#overview-6)
  - [Architecture](#architecture-6)
  - [Public API](#public-api-6)
  - [Dependencies](#dependencies-6)
  - [Configuration](#configuration-6)
  - [Usage Examples](#usage-examples-6)
- [10. Examples and application workflows](#10-examples-and-application-workflows)
  - [Overview](#overview-7)
  - [Architecture](#architecture-7)
  - [Public API](#public-api-7)
  - [Dependencies](#dependencies-7)
  - [Configuration](#configuration-7)
  - [Usage Examples](#usage-examples-7)
- [11. Build, tests, configuration, and maintenance](#11-build-tests-configuration-and-maintenance)
- [12. Troubleshooting and advanced integration](#12-troubleshooting-and-advanced-integration)

# 1. Purpose and repository map

Picocli is an embedded Java command-line parser, not a network service. Applications define commands with annotations or construct a model programmatically; picocli converts argument strings into typed values, prints usage and version help, dispatches subcommands, and offers completion. The core package `picocli` contains `CommandLine` ([src/main/java/picocli/CommandLine.java:L148-19329](../src/main/java/picocli/CommandLine.java#L148-L19329)) and `AutoComplete` ([src/main/java/picocli/AutoComplete.java:L53-1052](../src/main/java/picocli/AutoComplete.java#L53-L1052)). Optional modules adapt this model to build-time generators, Groovy scripts, JLine terminals, and Spring object creation.

The checked-out Gradle version is **4.7.8-SNAPSHOT**, also present in the core version constant. Do not treat this as a published-release installation coordinate. The root Maven descriptor instead declares **4.0.0-alpha-3**; it is not the authoritative version of this Gradle checkout. Evidence: [dependencies.gradle:L4-13](../dependencies.gradle#L4-L13), [src/main/java/picocli/CommandLine.java:L148-151](../src/main/java/picocli/CommandLine.java#L148-L151), [pom.xml:L1-31](../pom.xml#L1-L31).

| Area | Responsibility |
|---|---|
| `src/main/java/picocli` | Runtime parser, public nested APIs, help rendering, completion |
| `src/main/java9` | JPMS module descriptor |
| `src/test` | Core parser, model, help, completion, and regression tests |
| `picocli-codegen` | Annotation processing, native-image configuration, AsciiDoc man pages |
| `picocli-groovy` | Script annotations, base classes, and AST transformation |
| `picocli-shell-jline2`, `picocli-shell-jline3` | Interactive completion adapters; JLine 3 command registry |
| `picocli-spring-boot-starter` | Spring factory and conditional Boot beans |
| `picocli-examples` | Java, Groovy, Kotlin, Scala and integration examples |
| `picocli-tests-java567`, `picocli-tests-java8`, `picocli-tests-java9plus` | JDK-specific test projects |
| `picocli-codegen-tests-java9plus` | Compiler/model tests and processor fixtures |
| `picocli-tests-jpms-modules` | Modular application and integration-test fixture projects |
| `gradle`, `gradlew`, `gradlew.bat` | Wrapper, documentation, coverage, publication, release configuration |
| `.github/workflows` | Build and security analysis workflows |

The exact file inventory and the required depth-5 toolkit structure are saved in `tmp/repository_structure.json`. The toolkit returns a directory-oriented view and skips large files; the separate file inventory retains source paths. Directory presence does not imply root-build inclusion: [settings.gradle:L1-26](../settings.gradle#L1-L26) is the definitive inclusion list.

The architecture is a library with a shared command model and adapter modules. There is no HTTP gateway, database schema, daemon, or required external service in the runtime entry points examined.

```plantuml
@startuml
package "runtime picocli" {\n class CommandLine\n class AutoComplete\n}\npackage "optional adapters" {\n [codegen]\n [groovy]\n [jline2]\n [jline3]\n [spring]\n}\nAutoComplete --> CommandLine\n[codegen] --> CommandLine\n[groovy] --> CommandLine\n[jline2] --> AutoComplete\n[jline3] --> AutoComplete\n[spring] --> CommandLine
@enduml
```

Start with Chapter 2, then the core lifecycle in Chapter 3; consult optional modules only when your application uses them. Licensing is Apache License 2.0: [LICENSE:L1-201](../LICENSE#L1-L201).

# 2. Getting started

Use a JDK and the supplied Gradle wrapper. This checkout pins Gradle 8.14 ([gradle/wrapper/gradle-wrapper.properties:L1-5](../gradle/wrapper/gradle-wrapper.properties#L1-L5)). For the current full build, JDK 17 is a practical starting point: the build applies Error Prone on 17+, and the Spring module selects Spring Boot 3 on 17+. Historical Java 5 source compatibility in the build is not a promise that this wrapper runs on Java 5. See Chapter 11 for the distinction between build JVM and bytecode targets.

From the repository root, build the runtime JAR on Windows:

```powershell
.\gradlew.bat :jar
```

Or use the Unix wrapper:

```bash
./gradlew :jar
```

These are instructions, not claims that a build was run during documentation generation. The core can be used as source or as a library dependency ([build.gradle:L25-28](../build.gradle#L25-L28)). A consumer should choose an actually published version rather than assume this SNAPSHOT is available. The dependency identity is `info.picocli:picocli`; optional artifacts follow their subproject names.

The repository's minimal annotated example has a required user option and implements the command body as a runnable:

Source example: [picocli-examples/src/main/java/picocli/examples/Greet.java:L18-36](../picocli-examples/src/main/java/picocli/examples/Greet.java#L18-L36).

```java
import picocli.CommandLine;

import static picocli.CommandLine.Command;
import static picocli.CommandLine.Option;

@Command(name = "Greet", header = "%n@|green Hello world demo|@")
public class Greet implements Runnable {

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


Compile and run the checked-in example against the locally built runtime; these commands deliberately place example class files inside `.opencode`:

```powershell
New-Item -ItemType Directory -Force .opencode/tmp/example-classes
javac -cp build/libs/picocli-4.7.8-SNAPSHOT.jar -d .opencode/tmp/example-classes picocli-examples/src/main/java/picocli/examples/Greet.java
java -cp "build/libs/picocli-4.7.8-SNAPSHOT.jar;.opencode/tmp/example-classes" picocli.examples.Greet --user Ada
```

The command prints the greeting using the value populated during parsing. The sample does not propagate the returned exit code to the operating system; an application's process entry point can explicitly pass it to `System.exit`, as the core execution examples show ([src/main/java/picocli/CommandLine.java:L2140-2167](../src/main/java/picocli/CommandLine.java#L2140-L2167)).

Use the execution API for normal applications. Use the parse-only API when application code must own help checks, validation flow, and exception handling; these two paths are intentionally different (Chapter 3).

# 3. Core command model, parsing, execution, and help

## Overview

`CommandLine` ([src/main/java/picocli/CommandLine.java:L148-19329](../src/main/java/picocli/CommandLine.java#L148-L19329)) is the facade. It owns a model, private interpreter, factory, output/error writers, handlers, and execution result. Construction accepts an annotated instance, command class/interface, reflective method, or command model; annotations are translated into the same representation used by the programmatic API ([src/main/java/picocli/CommandLine.java:L177-235](../src/main/java/picocli/CommandLine.java#L177-L235)).

The runtime package `picocli` deliberately keeps most types nested in a single source file. Treat nested model, help, result, strategy, and exception types as public API, but the interpreter, annotation extraction helpers, and converter registry as implementation details. The source organization favors source embedding over many independent runtime modules.

Feature hierarchy:

* Definition: `CommandLine.Command` ([src/main/java/picocli/CommandLine.java:L4545-4892](../src/main/java/picocli/CommandLine.java#L4545-L4892)), `CommandLine.Option` ([src/main/java/picocli/CommandLine.java:L3708-4142](../src/main/java/picocli/CommandLine.java#L3708-L4142)), `CommandLine.Parameters` ([src/main/java/picocli/CommandLine.java:L4168-4388](../src/main/java/picocli/CommandLine.java#L4168-L4388)); method commands, aliases, parent-command injection, unmatched-argument binding, mixins, and argument groups.
* Model: `CommandLine.Model.CommandSpec` ([src/main/java/picocli/CommandLine.java:L6251-7583](../src/main/java/picocli/CommandLine.java#L6251-L7583)), option and positional specifications, group specifications, parser settings, usage-message settings, and resource-bundle messages.
* Parsing: `CommandLine.parseArgs` ([src/main/java/picocli/CommandLine.java:L1551-1554](../src/main/java/picocli/CommandLine.java#L1551-L1554)) creates a result and populates command bindings. Options support arity, conversion, collections/maps, splitting, negation, defaults, interactive input, and completion candidates through annotation/model properties.
* Execution: `CommandLine.execute` ([src/main/java/picocli/CommandLine.java:L2169-2191](../src/main/java/picocli/CommandLine.java#L2169-L2191)) adds help processing, strategy dispatch, error handlers and exit-code mapping.
* Presentation: `CommandLine.Help` ([src/main/java/picocli/CommandLine.java:L15581-18477](../src/main/java/picocli/CommandLine.java#L15581-L18477)) renders usage with configurable sections, layouts, ANSI text, colors, and localized messages.

## Architecture

The constructor creates and validates the model, attaches it to the facade, recursively applies model transformations, and enables unmatched arguments when bindings exist ([src/main/java/picocli/CommandLine.java:L227-245](../src/main/java/picocli/CommandLine.java#L227-L245)). This is a facade plus model/builders, strategy objects for execution, and a factory interface for instantiation—not a remote service pipeline.

```plantuml
@startuml
class CommandLine\nclass "Model.CommandSpec" as Spec\nclass "Model.OptionSpec" as Option\nclass "Model.PositionalParamSpec" as Position\nclass "ParseResult" as Result\ninterface IFactory\ninterface IExecutionStrategy\nclass Help\nCommandLine *-- Spec\nSpec o-- Option\nSpec o-- Position\nSpec o-- Spec : subcommands\nCommandLine --> IFactory\nCommandLine --> Result\nCommandLine --> IExecutionStrategy\nHelp --> Spec
@enduml
```


Data relationships are in-memory. A command model owns options, positional parameters, subcommands, and group specifications; parse results record matches and a subcommand result. User bindings expose the converted values to the command object. There is no persistence step.

```plantuml
@startuml
entity CommandSpec {\n command name\n user object\n}\nentity ArgSpec {\n type\n arity\n default value\n}\nentity ParseResult {\n matched arguments\n subcommand result\n}\nCommandSpec ||--o{ ArgSpec : defines\nCommandSpec ||--o{ CommandSpec : subcommands\nParseResult }o--|| CommandSpec : parsed\nParseResult ||--o| ParseResult : subcommand
@enduml
```


The actual execution entry point clears old execution results, parses, dispatches the configured strategy, routes parse and execution exceptions to different handlers, and maps unhandled failures to command-specific exit codes ([src/main/java/picocli/CommandLine.java:L2169-2196](../src/main/java/picocli/CommandLine.java#L2169-L2196)).

```plantuml
@startuml
actor Caller\nparticipant CommandLine\nparticipant Interpreter\nparticipant Strategy\nparticipant Command\nCaller -> CommandLine : execute(args)\nCommandLine -> CommandLine : clearExecutionResults()\nCommandLine -> Interpreter : parseArgs(args)\nInterpreter --> CommandLine : ParseResult\nalt valid input\n CommandLine -> Strategy : execute(result)\n Strategy -> Strategy : help/version check\n opt execution required\n  Strategy -> Command : invoke selected command\n end\n Strategy --> CommandLine : exit code\nelse ParameterException\n CommandLine -> CommandLine : parameter exception handler\nelse ExecutionException\n CommandLine -> CommandLine : execution exception handler\nend\nCommandLine --> Caller : int exit code
@enduml
```


Mutable state includes model bindings, parse results, writers, and execution results. Do not infer immutability or parallel-call safety from the facade. For independent sessions, construct independently configured command objects rather than share mutable bindings. This follows the state ownership in [src/main/java/picocli/CommandLine.java:L150-175](../src/main/java/picocli/CommandLine.java#L150-L175) and the per-execution reset above; it is guidance, not a benchmarked concurrency guarantee.

## Public API

| Entry point | Inputs and outputs | When to use |
|---|---|---|
| `CommandLine.CommandLine` ([src/main/java/picocli/CommandLine.java:L198-200](../src/main/java/picocli/CommandLine.java#L198-L200)) | Command object/model; optional factory overload. Creates an interpreter facade; invalid definitions raise initialization errors. | Start an application |
| `CommandLine.parseArgs` ([src/main/java/picocli/CommandLine.java:L1551-1554](../src/main/java/picocli/CommandLine.java#L1551-L1554)) | `String... args` → parse result; invalid input raises parameter exceptions. | Populate state without executing |
| `CommandLine.execute` ([src/main/java/picocli/CommandLine.java:L2169-2191](../src/main/java/picocli/CommandLine.java#L2169-L2191)) | `String... args` → integer exit code. | Normal CLI lifecycle |
| `CommandLine.addSubcommand` ([src/main/java/picocli/CommandLine.java:L305-307](../src/main/java/picocli/CommandLine.java#L305-L307)) | Command object, with overloads for explicit names/aliases → same facade. | Build a command tree |
| `CommandLine.registerConverter` ([src/main/java/picocli/CommandLine.java:L3394-3400](../src/main/java/picocli/CommandLine.java#L3394-L3400)) | Target class and converter → same facade. | Add typed conversion |
| `CommandLine.getCommandSpec` ([src/main/java/picocli/CommandLine.java:L266-266](../src/main/java/picocli/CommandLine.java#L266-L266)) | No arguments → attached command model. | Inspect or configure the model |

Customization contracts include `CommandLine.IFactory` ([src/main/java/picocli/CommandLine.java:L5594-5603](../src/main/java/picocli/CommandLine.java#L5594-L5603)), `CommandLine.ITypeConverter` ([src/main/java/picocli/CommandLine.java:L5005-5020](../src/main/java/picocli/CommandLine.java#L5005-L5020)), `CommandLine.IDefaultValueProvider` ([src/main/java/picocli/CommandLine.java:L5097-5109](../src/main/java/picocli/CommandLine.java#L5097-L5109)), `CommandLine.IVersionProvider` ([src/main/java/picocli/CommandLine.java:L5026-5033](../src/main/java/picocli/CommandLine.java#L5026-L5033)), `CommandLine.IModelTransformer` ([src/main/java/picocli/CommandLine.java:L5071-5087](../src/main/java/picocli/CommandLine.java#L5071-L5087)), `CommandLine.IParameterConsumer` ([src/main/java/picocli/CommandLine.java:L5148-5174](../src/main/java/picocli/CommandLine.java#L5148-L5174)), `CommandLine.IParameterPreprocessor` ([src/main/java/picocli/CommandLine.java:L5222-5296](../src/main/java/picocli/CommandLine.java#L5222-L5296)), `CommandLine.IExecutionStrategy` ([src/main/java/picocli/CommandLine.java:L1658-1669](../src/main/java/picocli/CommandLine.java#L1658-L1669)), and separate parameter/execution exception handlers. Help has a factory and section/option/parameter renderers. These are explicit extension interfaces, not an automatically discovered plugin registry.

The default strategy is `CommandLine.RunLast` ([src/main/java/picocli/CommandLine.java:L2423-2494](../src/main/java/picocli/CommandLine.java#L2423-L2494)); `CommandLine.RunFirst` ([src/main/java/picocli/CommandLine.java:L2337-2384](../src/main/java/picocli/CommandLine.java#L2337-L2384)) and `CommandLine.RunAll` ([src/main/java/picocli/CommandLine.java:L2500-2561](../src/main/java/picocli/CommandLine.java#L2500-L2561)) change dispatch order. Process termination belongs to the caller, not to the return value of the execution method.

For complete declared public signatures, parameters, returns, defaults and exception contracts, expand the source-indexed reference below.
<details>
<summary>Core declared public API reference</summary>


The following reference is extracted from public declarations in this checkout. Signatures give parameter names, types, return types, annotation defaults, and declared exceptions. Contract text is taken from source Javadoc; where absent, the linked implementation is authoritative. Inherited members are documented with their declaring type, not repeated. Deprecated declarations remain visible for migration.

**CommandLine** — [src/main/java/picocli/CommandLine.java:L148-19329](../src/main/java/picocli/CommandLine.java#L148-L19329)

CommandLine interpreter that uses reflection to initialize an annotated user object with values obtained from the command line arguments.

| Declaration | Contract and source |
|---|---|
| `public class CommandLine` | CommandLine interpreter that uses reflection to initialize an annotated user object with values obtained from the command line arguments. [src/main/java/picocli/CommandLine.java:L148-19329](../src/main/java/picocli/CommandLine.java#L148-L19329) |
| `public static final String VERSION = "4.7.8-SNAPSHOT";` | This is picocli version . [src/main/java/picocli/CommandLine.java:L151-151](../src/main/java/picocli/CommandLine.java#L151-L151) |
| `public CommandLine(Object command)` | Constructs a new CommandLine interpreter with the specified object (which may be an annotated user object or a CommandSpec) and a default factory. param: command an annotated user object or a CommandSpec object to initialize from the command line arguments; throws: InitializationException if the specified command object does not have a Command, Option or Parameters annotation [src/main/java/picocli/CommandLine.java:L198-200](../src/main/java/picocli/CommandLine.java#L198-L200) |
| `public CommandLine(Object command, IFactory factory)` | Constructs a new CommandLine interpreter with the specified object (which may be an annotated user object or a CommandSpec) and object factory. param: command an annotated user object or a CommandSpec object to initialize from the command line arguments; param: factory the factory used to create instances of subcommands, converters, etc., that are registered declaratively with annotation attributes; throws: InitializationException if the specified command object does not have a Command, Option or Parameters annotation [src/main/java/picocli/CommandLine.java:L223-225](../src/main/java/picocli/CommandLine.java#L223-L225) |
| `public CommandSpec getCommandSpec()` | Returns the CommandSpec model that this CommandLine was constructed with. return: the CommandSpec model [src/main/java/picocli/CommandLine.java:L266-266](../src/main/java/picocli/CommandLine.java#L266-L266) |
| `public CommandLine addMixin(String name, Object mixin)` | Adds the options and positional parameters in the specified mixin to this command. param: name the name by which the mixin object may later be retrieved; param: mixin an annotated user object or a CommandSpec object whose options and positional parameters to add to this command; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L278-281](../src/main/java/picocli/CommandLine.java#L278-L281) |
| `public Map<String, Object> getMixins()` | Returns a map of user objects whose options and positional parameters were added to ("mixed in" with) this command. return: a new Map containing the user objects mixed in with this command. If CommandSpec objects without user objects were programmatically added, use the underlying model directly. [src/main/java/picocli/CommandLine.java:L288-293](../src/main/java/picocli/CommandLine.java#L288-L293) |
| `public CommandLine addSubcommand(Object command)` | Registers a subcommand with the name obtained from the @Command(name = "...") annotation attribute of the specified command. param: command the object to initialize with command line arguments following the subcommand name. This may be a Class that has a; return: this CommandLine object, to allow method chaining; throws: InitializationException if no name could be found for the specified subcommand, or if another subcommand was already registered under the same name, or if one of the aliases of the specified subcommand was already used by another subcommand. [src/main/java/picocli/CommandLine.java:L305-307](../src/main/java/picocli/CommandLine.java#L305-L307) |
| `public CommandLine addSubcommand(String name, Object command)` | Registers a subcommand with the specified name. param: name the string to recognize on the command line as a subcommand. If null, the name of the specified subcommand is used; if this is also null, the first alias is used.; param: command the object to initialize with command line arguments following the subcommand name. This may be a Class that has a; return: this CommandLine object, to allow method chaining; throws: InitializationException if the specified name is null, and no alternative name could be found, or if another subcommand was already registered under the same name, or if one of the aliases of the specified subcommand was already used by another subcommand. [src/main/java/picocli/CommandLine.java:L356-358](../src/main/java/picocli/CommandLine.java#L356-L358) |
| `public CommandLine addSubcommand(String name, Object command, String... aliases)` | Registers a subcommand with the specified name and all specified aliases. param: name the string to recognize on the command line as a subcommand. If null, the name of the specified subcommand is used; if this is also null, the first alias is used.; param: command the object to initialize with command line arguments following the subcommand name. This may be a Class that has a; param: aliases zero or more alias names that are also recognized on the command line as this subcommand; return: this CommandLine object, to allow method chaining; throws: InitializationException if the specified name is null, and no alternative name could be found, or if another subcommand was already registered under the same name, or if one of the aliases of the specified subcommand was already used by another subcommand. [src/main/java/picocli/CommandLine.java:L375-380](../src/main/java/picocli/CommandLine.java#L375-L380) |
| `public Map<String, CommandLine> getSubcommands()` | Returns a map with the subcommands Object) registered on this instance. return: a map with the registered subcommands [src/main/java/picocli/CommandLine.java:L385-387](../src/main/java/picocli/CommandLine.java#L385-L387) |
| `public CommandLine getParent()` | Returns the command that this is a subcommand of, or null if this is a top-level command. return: the command that this is a subcommand of, or null if this is a top-level command [src/main/java/picocli/CommandLine.java:L395-398](../src/main/java/picocli/CommandLine.java#L395-L398) |
| `@SuppressWarnings("unchecked") public <T> T getCommand()` | Returns the annotated user object that this CommandLine instance was constructed with. param: the type of the variable that the return value is being assigned to; return: the annotated object that this CommandLine instance was constructed with [src/main/java/picocli/CommandLine.java:L405-408](../src/main/java/picocli/CommandLine.java#L405-L408) |
| `public IFactory getFactory()` | Returns the factory that this CommandLine was constructed with. return: the factory that this CommandLine was constructed with, never null [src/main/java/picocli/CommandLine.java:L413-413](../src/main/java/picocli/CommandLine.java#L413-L413) |
| `public boolean isUsageHelpRequested()` | Returns true if an option annotated with Option#usageHelp() was specified on the command line. return: whether the parser encountered an option annotated with Option#usageHelp(). [src/main/java/picocli/CommandLine.java:L418-418](../src/main/java/picocli/CommandLine.java#L418-L418) |
| `public boolean isVersionHelpRequested()` | Returns true if an option annotated with Option#versionHelp() was specified on the command line. return: whether the parser encountered an option annotated with Option#versionHelp(). [src/main/java/picocli/CommandLine.java:L423-423](../src/main/java/picocli/CommandLine.java#L423-L423) |
| `public Help getHelp()` | Returns a new Help object created by the IHelpFactory with the CommandSpec and ColorScheme of this command. [src/main/java/picocli/CommandLine.java:L431-433](../src/main/java/picocli/CommandLine.java#L431-L433) |
| `public IHelpFactory getHelpFactory()` | Returns the IHelpFactory that is used to construct the usage help message. [src/main/java/picocli/CommandLine.java:L438-440](../src/main/java/picocli/CommandLine.java#L438-L440) |
| `public CommandLine setHelpFactory(IHelpFactory helpFactory)` | Sets a new IHelpFactory to customize the usage help message. param: helpFactory the new help factory. Must be non-null.; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L451-457](../src/main/java/picocli/CommandLine.java#L451-L457) |
| `public List<String> getHelpSectionKeys()` | Returns the section keys in the order that the usage help message should render the sections. [src/main/java/picocli/CommandLine.java:L483-483](../src/main/java/picocli/CommandLine.java#L483-L483) |
| `public CommandLine setHelpSectionKeys(List<String> keys)` | Sets the section keys in the order that the usage help message should render the sections. [src/main/java/picocli/CommandLine.java:L495-501](../src/main/java/picocli/CommandLine.java#L495-L501) |
| `public Map<String, IHelpSectionRenderer> getHelpSectionMap()` | Returns the map of section keys and renderers used to construct the usage help message. [src/main/java/picocli/CommandLine.java:L514-514](../src/main/java/picocli/CommandLine.java#L514-L514) |
| `public CommandLine setHelpSectionMap(Map<String, IHelpSectionRenderer> map)` | Sets the map of section keys and renderers used to construct the usage help message. [src/main/java/picocli/CommandLine.java:L526-532](../src/main/java/picocli/CommandLine.java#L526-L532) |
| `public boolean isAdjustLineBreaksForWideCJKCharacters()` | Returns whether line breaks should take wide Chinese, Japanese and Korean characters into account for line-breaking purposes. return: true if wide Chinese, Japanese and Korean characters are counted as double the size of other characters for line-breaking purposes [src/main/java/picocli/CommandLine.java:L537-537](../src/main/java/picocli/CommandLine.java#L537-L537) |
| `public CommandLine setAdjustLineBreaksForWideCJKCharacters(boolean adjustForWideChars)` | Sets whether line breaks should take wide Chinese, Japanese and Korean characters into account, and returns this UsageMessageSpec. param: adjustForWideChars if true, wide Chinese, Japanese and Korean characters are counted as double the size of other characters for line-breaking purposes [src/main/java/picocli/CommandLine.java:L545-551](../src/main/java/picocli/CommandLine.java#L545-L551) |
| `public boolean isToggleBooleanFlags()` | Returns whether the value of boolean flag options should be "toggled" when the option is matched. return: true the value of boolean flag options should be "toggled" when the option is matched, false otherwise [src/main/java/picocli/CommandLine.java:L562-564](../src/main/java/picocli/CommandLine.java#L562-L564) |
| `public CommandLine setToggleBooleanFlags(boolean newValue)` | Sets whether the value of boolean flag options should be "toggled" when the option is matched. param: newValue the new setting; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L576-582](../src/main/java/picocli/CommandLine.java#L576-L582) |
| `public boolean isInterpolateVariables()` | Returns whether variables should be interpolated in String values. [src/main/java/picocli/CommandLine.java:L586-586](../src/main/java/picocli/CommandLine.java#L586-L586) |
| `public CommandLine setInterpolateVariables(boolean interpolate)` | Sets whether variables should be interpolated in String values. [src/main/java/picocli/CommandLine.java:L593-599](../src/main/java/picocli/CommandLine.java#L593-L599) |
| `public boolean isOverwrittenOptionsAllowed()` | Returns whether options for single-value fields can be specified multiple times on the command line. return: true if options for single-value fields can be specified multiple times on the command line, false otherwise [src/main/java/picocli/CommandLine.java:L607-609](../src/main/java/picocli/CommandLine.java#L607-L609) |
| `public CommandLine setOverwrittenOptionsAllowed(boolean newValue)` | Sets whether options for single-value fields can be specified multiple times on the command line without a OverwrittenOptionException being thrown. param: newValue the new setting; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L621-627](../src/main/java/picocli/CommandLine.java#L621-L627) |
| `public boolean isPosixClusteredShortOptionsAllowed()` | Returns whether the parser accepts clustered short options. return: true if short options like -x -v -f SomeFile can be clustered together like -xvfSomeFile, false otherwise [src/main/java/picocli/CommandLine.java:L632-632](../src/main/java/picocli/CommandLine.java#L632-L632) |
| `public CommandLine setPosixClusteredShortOptionsAllowed(boolean newValue)` | Sets whether short options like -x -v -f SomeFile can be clustered together like -xvfSomeFile. param: newValue the new setting; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L643-649](../src/main/java/picocli/CommandLine.java#L643-L649) |
| `public boolean isCaseInsensitiveEnumValuesAllowed()` | Returns whether the parser should ignore case when converting arguments to enum values. return: true if enum values can be specified that don't match the toString() value of the enum constant, false otherwise; e.g., for an option of type java.time.DayOfWeek , values MonDaY, monday and MONDAY are all recognized if true. [src/main/java/picocli/CommandLine.java:L656-656](../src/main/java/picocli/CommandLine.java#L656-L656) |
| `public CommandLine setCaseInsensitiveEnumValuesAllowed(boolean newValue)` | Sets whether the parser should ignore case when converting arguments to enum values. param: newValue the new setting; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L669-675](../src/main/java/picocli/CommandLine.java#L669-L675) |
| `public boolean isTrimQuotes()` | Returns whether the parser should trim quotes from command line arguments. return: true if the parser should trim quotes from command line arguments before processing them, false otherwise; [src/main/java/picocli/CommandLine.java:L691-691](../src/main/java/picocli/CommandLine.java#L691-L691) |
| `public CommandLine setTrimQuotes(boolean newValue)` | Sets whether the parser should trim quotes from command line arguments before processing them. param: newValue the new setting; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L714-720](../src/main/java/picocli/CommandLine.java#L714-L720) |
| `@Deprecated public boolean isSplitQuotedStrings()` | Returns whether the parser is allowed to split quoted Strings or not. deprecated: Most applications should not change the default. The rare application that does need to split parameter values without respecting quotes should use ParserSpec#splitQuotedStrings(boolean).; return: true if the parser is allowed to split quoted Strings, false otherwise; [src/main/java/picocli/CommandLine.java:L737-737](../src/main/java/picocli/CommandLine.java#L737-L737) |
| `@Deprecated public CommandLine setSplitQuotedStrings(boolean newValue)` | Sets whether the parser is allowed to split quoted Strings. deprecated: Most applications should not change the default. The rare application that does need to split parameter values without respecting quotes should use ParserSpec#splitQuotedStrings(boolean).; param: newValue the new setting; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L760-766](../src/main/java/picocli/CommandLine.java#L760-L766) |
| `public String getEndOfOptionsDelimiter()` | Returns the end-of-options delimiter that signals that the remaining command line arguments should be treated as positional parameters. return: the end-of-options delimiter. The default is "--". [src/main/java/picocli/CommandLine.java:L771-771](../src/main/java/picocli/CommandLine.java#L771-L771) |
| `public CommandLine setEndOfOptionsDelimiter(String delimiter)` | Sets the end-of-options delimiter that signals that the remaining command line arguments should be treated as positional parameters. param: delimiter the end-of-options delimiter; must not be null. The default is "--".; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L777-783](../src/main/java/picocli/CommandLine.java#L777-L783) |
| `public boolean isSubcommandsCaseInsensitive()` | Returns whether upper case and lower case should be ignored when matching subcommands. return: true if subcommands can be matched when they differ only in case from the getCommandName() value of a registered one, false otherwise. For example, if true, for a subcommand with name help, inputs like help, HeLp and HELP are all recognized. [src/main/java/picocli/CommandLine.java:L789-789](../src/main/java/picocli/CommandLine.java#L789-L789) |
| `public CommandLine setSubcommandsCaseInsensitive(boolean newValue)` | Sets whether upper case and lower case should be ignored when matching subcommands. param: newValue the new setting; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L801-807](../src/main/java/picocli/CommandLine.java#L801-L807) |
| `public boolean isOptionsCaseInsensitive()` | Returns whether upper case and lower case should be ignored when matching option names. return: true if options can be matched when they differ only in case from the names() value of a registered one, false otherwise; For example, if true, for an option with name -h, inputs like -h, -H are both recognized. [src/main/java/picocli/CommandLine.java:L813-813](../src/main/java/picocli/CommandLine.java#L813-L813) |
| `public CommandLine setOptionsCaseInsensitive(boolean newValue)` | Sets whether upper case and lower case should be ignored when matching option names. param: newValue the new setting; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L828-834](../src/main/java/picocli/CommandLine.java#L828-L834) |
| `public boolean isAbbreviatedSubcommandsAllowed()` | Returns whether abbreviation of subcommands should be allowed when matching subcommands. return: true if subcommands can be matched when they are abbreviations of the getCommandName() value of a registered one, false otherwise. For example, if true, for a subcommand with name helpCommand, inputs like h, h-c and hC are all recognized. [src/main/java/picocli/CommandLine.java:L840-842](../src/main/java/picocli/CommandLine.java#L840-L842) |
| `public CommandLine setAbbreviatedSubcommandsAllowed(boolean newValue)` | Sets whether abbreviated subcommands should be matched. param: newValue the new setting; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L854-860](../src/main/java/picocli/CommandLine.java#L854-L860) |
| `public boolean isAbbreviatedOptionsAllowed()` | Returns whether abbreviation of option names should be allowed when matching options. return: true if options can be matched when they are abbreviations of the names() value of a registered one, false otherwise. For example, if true, for a subcommand with name --helpMe, inputs like --h, --h-m and --hM are all recognized. [src/main/java/picocli/CommandLine.java:L866-868](../src/main/java/picocli/CommandLine.java#L866-L868) |
| `public CommandLine setAbbreviatedOptionsAllowed(boolean newValue)` | Sets whether abbreviated option names should be matched. param: newValue the new setting; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L880-886](../src/main/java/picocli/CommandLine.java#L880-L886) |
| `public IDefaultValueProvider getDefaultValueProvider()` | Returns the default value provider for the command, or null if none has been set. return: the default value provider for this command, or null [src/main/java/picocli/CommandLine.java:L895-897](../src/main/java/picocli/CommandLine.java#L895-L897) |
| `public CommandLine setDefaultValueProvider(IDefaultValueProvider newValue)` | Sets a default value provider for the command and sub-commands The specified setting will be registered with this CommandLine and the full hierarchy of its sub-commands and nested sub-subcommands at the moment this method is called . param: newValue the default value provider to use; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L908-914](../src/main/java/picocli/CommandLine.java#L908-L914) |
| `public boolean isStopAtPositional()` | Returns whether the parser interprets the first positional parameter as "end of options" so the remaining arguments are all treated as positional parameters. return: true if all values following the first positional parameter should be treated as positional parameters, false otherwise [src/main/java/picocli/CommandLine.java:L921-923](../src/main/java/picocli/CommandLine.java#L921-L923) |
| `public CommandLine setStopAtPositional(boolean newValue)` | Sets whether the parser interprets the first positional parameter as "end of options" so the remaining arguments are all treated as positional parameters. param: newValue true if all values following the first positional parameter should be treated as positional parameters, false otherwise; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L935-941](../src/main/java/picocli/CommandLine.java#L935-L941) |
| `public boolean isStopAtUnmatched()` | Returns whether the parser should stop interpreting options and positional parameters as soon as it encounters an unmatched option. return: true when an unmatched option should result in the remaining command line arguments to be added to the unmatchedArguments list [src/main/java/picocli/CommandLine.java:L952-954](../src/main/java/picocli/CommandLine.java#L952-L954) |
| `public CommandLine setStopAtUnmatched(boolean newValue)` | Sets whether the parser should stop interpreting options and positional parameters as soon as it encounters an unmatched option. param: newValue true when an unmatched option should result in the remaining command line arguments to be added to the unmatchedArguments list; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L970-977](../src/main/java/picocli/CommandLine.java#L970-L977) |
| `public boolean isAllowSubcommandsAsOptionParameters()` | Returns whether options can have parameter values that match subcommand names or aliases, or whether such values should be rejected with a missing parameter exception. return: true when options can have parameter values that match subcommand names or aliases, false when such values should be rejected with a missing parameter exception [src/main/java/picocli/CommandLine.java:L985-987](../src/main/java/picocli/CommandLine.java#L985-L987) |
| `public CommandLine setAllowSubcommandsAsOptionParameters(boolean newValue)` | Sets whether options can have parameter values that match subcommand names or aliases, or whether such values should be rejected with a missing parameter exception. param: newValue the new setting. When true, options can have parameter values that match subcommand names or aliases, when false, such values are rejected with a missing parameter exception; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L1000-1006](../src/main/java/picocli/CommandLine.java#L1000-L1006) |
| `public boolean isAllowOptionsAsOptionParameters()` | Returns whether options can have parameter values that match the name of an option in this command, or whether such values should be rejected with a missing parameter exception. return: true when options can have parameter values that match the name of an option in this command, false when such values should be rejected with a missing parameter exception [src/main/java/picocli/CommandLine.java:L1016-1018](../src/main/java/picocli/CommandLine.java#L1016-L1018) |
| `public CommandLine setAllowOptionsAsOptionParameters(boolean newValue)` | Sets whether options can have parameter values that match the name of an option in this command, or whether such values should be rejected with a missing parameter exception. param: newValue the new setting. When true, options can have parameter values that match the name of an option in this command, when false, such values are rejected with a missing parameter exception; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L1036-1042](../src/main/java/picocli/CommandLine.java#L1036-L1042) |
| `public boolean isUnmatchedOptionsAllowedAsOptionParameters()` | Returns whether options can have parameter values that resemble an option, or whether such values should be rejected as unknown options. return: true when options can have parameter values that resemble an option, false when such values should be rejected as unknown options [src/main/java/picocli/CommandLine.java:L1052-1054](../src/main/java/picocli/CommandLine.java#L1052-L1054) |
| `public CommandLine setUnmatchedOptionsAllowedAsOptionParameters(boolean newValue)` | Sets whether options can have parameter values that resemble an option, or whether such values should be rejected as unknown options. param: newValue the new setting. When true, options can have parameter values that resemble an option, when false, such values are rejected as unknown options; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L1070-1076](../src/main/java/picocli/CommandLine.java#L1070-L1076) |
| `public boolean isUnmatchedOptionsArePositionalParams()` | Returns whether arguments on the command line that resemble an option should be treated as positional parameters. return: true arguments on the command line that resemble an option should be treated as positional parameters, false otherwise [src/main/java/picocli/CommandLine.java:L1083-1085](../src/main/java/picocli/CommandLine.java#L1083-L1085) |
| `public CommandLine setUnmatchedOptionsArePositionalParams(boolean newValue)` | Sets whether arguments on the command line that resemble an option should be treated as positional parameters. param: newValue the new setting. When true, arguments on the command line that resemble an option should be treated as positional parameters.; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L1099-1105](../src/main/java/picocli/CommandLine.java#L1099-L1105) |
| `public boolean isUnmatchedArgumentsAllowed()` | Returns whether the end user may specify arguments on the command line that are not matched to any option or parameter fields. return: true if the end use may specify unmatched arguments on the command line, false otherwise [src/main/java/picocli/CommandLine.java:L1114-1116](../src/main/java/picocli/CommandLine.java#L1114-L1116) |
| `public CommandLine setUnmatchedArgumentsAllowed(boolean newValue)` | Sets whether the end user may specify unmatched arguments on the command line without a UnmatchedArgumentException being thrown. param: newValue the new setting. When true, the last unmatched arguments are available via the #getUnmatchedArguments() method.; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L1129-1135](../src/main/java/picocli/CommandLine.java#L1129-L1135) |
| `public List<String> getUnmatchedArguments()` | Returns the list of unmatched command line arguments, if any. return: the list of unmatched command line arguments or an empty list [src/main/java/picocli/CommandLine.java:L1142-1144](../src/main/java/picocli/CommandLine.java#L1142-L1144) |

**CommandLine.ExitCode** — [src/main/java/picocli/CommandLine.java:L1167-1177](../src/main/java/picocli/CommandLine.java#L1167-L1177)

Defines some exit codes used by picocli as default return values from the execute and executeHelpRequest methods.

| Declaration | Contract and source |
|---|---|
| `public static final class ExitCode` | Defines some exit codes used by picocli as default return values from the execute and executeHelpRequest methods. [src/main/java/picocli/CommandLine.java:L1167-1177](../src/main/java/picocli/CommandLine.java#L1167-L1177) |
| `public static final int OK = 0;` | Return value from the execute and executeHelpRequest methods signifying successful termination. [src/main/java/picocli/CommandLine.java:L1171-1171](../src/main/java/picocli/CommandLine.java#L1171-L1171) |
| `public static final int SOFTWARE = 1;` | Return value from the execute method signifying internal software error: an exception occurred when invoking the Runnable, Callable or Method user object of a command. [src/main/java/picocli/CommandLine.java:L1173-1173](../src/main/java/picocli/CommandLine.java#L1173-L1173) |
| `public static final int USAGE = 2;` | Return value from the execute method signifying command line usage error: user input for the command was incorrect, e.g., the wrong number of arguments, a bad flag, a bad syntax in a parameter, or whatever. [src/main/java/picocli/CommandLine.java:L1175-1175](../src/main/java/picocli/CommandLine.java#L1175-L1175) |

**CommandLine.IExitCodeGenerator** — [src/main/java/picocli/CommandLine.java:L1196-1201](../src/main/java/picocli/CommandLine.java#L1196-L1201)

@Command-annotated classes can implement this interface to specify an exit code that will be returned from the execute method when the command is successfully invoked.

| Declaration | Contract and source |
|---|---|
| `public interface IExitCodeGenerator` | @Command-annotated classes can implement this interface to specify an exit code that will be returned from the execute method when the command is successfully invoked. [src/main/java/picocli/CommandLine.java:L1196-1201](../src/main/java/picocli/CommandLine.java#L1196-L1201) |
| `int getExitCode();` | Returns the exit code that should be returned from the execute method. return: the exit code [src/main/java/picocli/CommandLine.java:L1200-1200](../src/main/java/picocli/CommandLine.java#L1200-L1200) |

**CommandLine.IExitCodeExceptionMapper** — [src/main/java/picocli/CommandLine.java:L1230-1236](../src/main/java/picocli/CommandLine.java#L1230-L1236)

Interface that provides the appropriate exit code that will be returned from the execute method for an exception that occurred during parsing or while invoking the command's Runnable, Callable, or Method.

| Declaration | Contract and source |
|---|---|
| `public interface IExitCodeExceptionMapper` | Interface that provides the appropriate exit code that will be returned from the execute method for an exception that occurred during parsing or while invoking the command's Runnable, Callable, or Method. [src/main/java/picocli/CommandLine.java:L1230-1236](../src/main/java/picocli/CommandLine.java#L1230-L1236) |
| `int getExitCode(Throwable exception);` | Returns the exit code that should be returned from the execute method. param: exception the exception that occurred during parsing or while invoking the command's Runnable, Callable, or Method.; return: the exit code [src/main/java/picocli/CommandLine.java:L1235-1235](../src/main/java/picocli/CommandLine.java#L1235-L1235) |
| `public Help.ColorScheme getColorScheme()` | Returns the color scheme to use when printing help. [src/main/java/picocli/CommandLine.java:L1255-1255](../src/main/java/picocli/CommandLine.java#L1255-L1255) |
| `public CommandLine setColorScheme(Help.ColorScheme colorScheme)` | Sets the color scheme to use when printing help. param: colorScheme the new color scheme [src/main/java/picocli/CommandLine.java:L1269-1273](../src/main/java/picocli/CommandLine.java#L1269-L1273) |
| `public PrintWriter getOut()` | Returns the writer used when printing user-requested usage help or version help during command execution. [src/main/java/picocli/CommandLine.java:L1282-1285](../src/main/java/picocli/CommandLine.java#L1282-L1285) |
| `public CommandLine setOut(PrintWriter out)` | Sets the writer to use when printing user-requested usage help or version help during command execution. param: out the new PrintWriter to use; return: this CommandLine for method chaining [src/main/java/picocli/CommandLine.java:L1297-1301](../src/main/java/picocli/CommandLine.java#L1297-L1301) |
| `public PrintWriter getErr()` | Returns the writer to use when printing diagnostic (error) messages during command execution. [src/main/java/picocli/CommandLine.java:L1309-1312](../src/main/java/picocli/CommandLine.java#L1309-L1312) |
| `public CommandLine setErr(PrintWriter err)` | Sets the writer to use when printing diagnostic (error) messages during command execution. param: err the new PrintWriter to use; return: this CommandLine for method chaining [src/main/java/picocli/CommandLine.java:L1325-1329](../src/main/java/picocli/CommandLine.java#L1325-L1329) |
| `public IExitCodeExceptionMapper getExitCodeExceptionMapper()` | Returns the mapper that was set by the application to map from exceptions to exit codes, for use by the execute method. return: the mapper that was set, or null if none was set [src/main/java/picocli/CommandLine.java:L1335-1335](../src/main/java/picocli/CommandLine.java#L1335-L1335) |
| `public CommandLine setExitCodeExceptionMapper(IExitCodeExceptionMapper exitCodeExceptionMapper)` | Sets the mapper used by the execute method to map exceptions to exit codes. param: exitCodeExceptionMapper the new value; return: this CommandLine for method chaining [src/main/java/picocli/CommandLine.java:L1345-1349](../src/main/java/picocli/CommandLine.java#L1345-L1349) |
| `public IExecutionStrategy getExecutionStrategy()` | Returns the execution strategy used by the execute method to invoke the business logic on the user objects of this command and/or the user-specified subcommand(s). return: the execution strategy to run the user-specified command [src/main/java/picocli/CommandLine.java:L1356-1356](../src/main/java/picocli/CommandLine.java#L1356-L1356) |
| `public CommandLine setExecutionStrategy(IExecutionStrategy executionStrategy)` | Sets the execution strategy that the execute method should use to invoke the business logic on the user objects of this command and/or the user-specified subcommand(s). param: executionStrategy the new execution strategy to run the user-specified command; return: this CommandLine for method chaining [src/main/java/picocli/CommandLine.java:L1367-1371](../src/main/java/picocli/CommandLine.java#L1367-L1371) |
| `public IParameterExceptionHandler getParameterExceptionHandler()` | Returns the handler for dealing with invalid user input when the command is executed. return: the handler for dealing with invalid user input [src/main/java/picocli/CommandLine.java:L1409-1409](../src/main/java/picocli/CommandLine.java#L1409-L1409) |
| `public CommandLine setParameterExceptionHandler(IParameterExceptionHandler parameterExceptionHandler)` | Sets the handler for dealing with invalid user input when the command is executed. param: parameterExceptionHandler the new handler for dealing with invalid user input; return: this CommandLine for method chaining [src/main/java/picocli/CommandLine.java:L1421-1425](../src/main/java/picocli/CommandLine.java#L1421-L1425) |
| `public IExecutionExceptionHandler getExecutionExceptionHandler()` | Returns the handler for dealing with exceptions that occurred in the Callable, Runnable or Method user object of a command when the command was executed. return: the handler for dealing with exceptions that occurred in the business logic when the execute method was invoked. [src/main/java/picocli/CommandLine.java:L1432-1432](../src/main/java/picocli/CommandLine.java#L1432-L1432) |
| `public CommandLine setExecutionExceptionHandler(IExecutionExceptionHandler executionExceptionHandler)` | Sets a custom handler for dealing with exceptions that occurred in the Callable, Runnable or Method user object of a command when the command was executed via the execute method. param: executionExceptionHandler the handler for dealing with exceptions that occurred in the business logic when the execute method was invoked.; return: this CommandLine for method chaining [src/main/java/picocli/CommandLine.java:L1444-1448](../src/main/java/picocli/CommandLine.java#L1444-L1448) |
| `public static <T> T populateCommand(T command, String... args)` | Convenience method that initializes the specified annotated object from the specified command line arguments. param: command the object to initialize. This object contains fields annotated with; param: args the command line arguments to parse; param: the type of the annotated object; return: the specified annotated object; throws: InitializationException if the specified command object does not have a Command, Option or Parameters annotation; throws: ParameterException if the specified command line arguments are invalid [src/main/java/picocli/CommandLine.java:L1474-1478](../src/main/java/picocli/CommandLine.java#L1474-L1478) |
| `public static <T> T populateSpec(Class<T> spec, String... args)` | Convenience method that derives the command specification from the specified interface class, and returns an instance of the specified interface. param: spec the interface that defines the command specification. This object contains getter methods annotated with; param: args the command line arguments to parse; param: the type of the annotated object; return: an instance of the specified annotated interface; throws: InitializationException if the specified command object does not have a Command, Option or Parameters annotation; throws: ParameterException if the specified command line arguments are invalid [src/main/java/picocli/CommandLine.java:L1507-1511](../src/main/java/picocli/CommandLine.java#L1507-L1511) |
| `@Deprecated public List<CommandLine> parse(String... args)` | Expands any @-files in the specified command line arguments, then parses the arguments and returns a list of CommandLine objects representing the top-level command and any subcommands (if any) that were recognized and initialized during the parsing process. param: args the command line arguments to parse; return: a list with the top-level command and any subcommands initialized by this method; throws: ParameterException if the specified command line arguments are invalid; use ParameterException#getCommandLine() to get the command or subcommand whose user input was invalid; deprecated: use #parseArgs(String...) instead [src/main/java/picocli/CommandLine.java:L1533-1535](../src/main/java/picocli/CommandLine.java#L1533-L1535) |
| `public ParseResult parseArgs(String... args)` | Expands any @-files in the specified command line arguments, then parses the arguments and returns a ParseResult with the options, positional parameters, and subcommands (if any) that were recognized and initialized during the parsing process. param: args the command line arguments to parse; return: a list with the top-level command and any subcommands initialized by this method; throws: ParameterException if the specified command line arguments are invalid; use ParameterException#getCommandLine() to get the command or subcommand whose user input was invalid [src/main/java/picocli/CommandLine.java:L1551-1554](../src/main/java/picocli/CommandLine.java#L1551-L1554) |
| `public ParseResult getParseResult()` |  [src/main/java/picocli/CommandLine.java:L1555-1555](../src/main/java/picocli/CommandLine.java#L1555-L1555) |
| `@SuppressWarnings("unchecked") public <T> T getExecutionResult()` | Returns the result of calling the user object Callable or invoking the user object Method after parsing the user input, or null if this command has not been executed or if this CommandLine is for a subcommand that was not specified by the end user on the command line. param: type of the result value; return: the result of the user object Callable or Method (may be null), or null if this (sub)command was not executed [src/main/java/picocli/CommandLine.java:L1566-1566](../src/main/java/picocli/CommandLine.java#L1566-L1566) |
| `public void setExecutionResult(Object result)` | Sets the result of calling the business logic on the command's user object. param: result the business logic result, may be null [src/main/java/picocli/CommandLine.java:L1574-1574](../src/main/java/picocli/CommandLine.java#L1574-L1574) |
| `public void clearExecutionResults()` | Clears the execution result of a previous invocation from this CommandLine and all subcommands. [src/main/java/picocli/CommandLine.java:L1578-1581](../src/main/java/picocli/CommandLine.java#L1578-L1581) |

**CommandLine.IParseResultHandler** — [src/main/java/picocli/CommandLine.java:L1596-1609](../src/main/java/picocli/CommandLine.java#L1596-L1609)

Represents a function that can process a List of CommandLine objects resulting from successfully parsing the command line arguments.

| Declaration | Contract and source |
|---|---|
| `@Deprecated public interface IParseResultHandler` | Represents a function that can process a List of CommandLine objects resulting from successfully parsing the command line arguments. deprecated: Use IExecutionStrategy instead. [src/main/java/picocli/CommandLine.java:L1596-1609](../src/main/java/picocli/CommandLine.java#L1596-L1609) |
| `List<Object> handleParseResult(List<CommandLine> parsedCommands, PrintStream out, Help.Ansi ansi) throws ExecutionException;` | Processes a List of CommandLine objects resulting from successfully parsing the command line arguments and optionally returns a list of results. param: parsedCommands the CommandLine objects that resulted from successfully parsing the command line arguments; param: out the PrintStream to print help to if requested; param: ansi for printing help messages using ANSI styles and colors; return: a list of results, or an empty list if there are no results; throws: ParameterException if a help command was invoked for an unknown subcommand. Any ParameterExceptions thrown from this method are treated as if this exception was thrown during parsing and passed to the IExceptionHandler; throws: ExecutionException if a problem occurred while processing the parse results; use ExecutionException#getCommandLine() to get the command or subcommand where processing failed [src/main/java/picocli/CommandLine.java:L1608-1608](../src/main/java/picocli/CommandLine.java#L1608-L1608) |

**CommandLine.IParseResultHandler2** — [src/main/java/picocli/CommandLine.java:L1630-1640](../src/main/java/picocli/CommandLine.java#L1630-L1640)

Represents a function that can process the ParseResult object resulting from successfully parsing the command line arguments.

| Declaration | Contract and source |
|---|---|
| `@Deprecated public interface IParseResultHandler2<R>` | Represents a function that can process the ParseResult object resulting from successfully parsing the command line arguments. param: the return type of this handler; deprecated: use IExecutionStrategy instead, see #execute(String...) [src/main/java/picocli/CommandLine.java:L1630-1640](../src/main/java/picocli/CommandLine.java#L1630-L1640) |
| `R handleParseResult(ParseResult parseResult) throws ExecutionException;` | Processes the ParseResult object resulting from successfully parsing the command line arguments and returns a return value. param: parseResult the ParseResult that resulted from successfully parsing the command line arguments; throws: ParameterException if a help command was invoked for an unknown subcommand. Any ParameterExceptions thrown from this method are treated as if this exception was thrown during parsing and passed to the IExceptionHandler2; throws: ExecutionException if a problem occurred while processing the parse results; use ExecutionException#getCommandLine() to get the command or subcommand where processing failed [src/main/java/picocli/CommandLine.java:L1639-1639](../src/main/java/picocli/CommandLine.java#L1639-L1639) |

**CommandLine.IExecutionStrategy** — [src/main/java/picocli/CommandLine.java:L1658-1669](../src/main/java/picocli/CommandLine.java#L1658-L1669)

Implementations are responsible for "executing" the user input and returning an exit code.

| Declaration | Contract and source |
|---|---|
| `public interface IExecutionStrategy` | Implementations are responsible for "executing" the user input and returning an exit code. [src/main/java/picocli/CommandLine.java:L1658-1669](../src/main/java/picocli/CommandLine.java#L1658-L1669) |
| `int execute(ParseResult parseResult) throws ExecutionException, ParameterException;` | "Executes" the user input and returns an exit code. param: parseResult the parse result from which to select one or more CommandSpec instances to execute.; return: an exit code; throws: ParameterException if the invoked method on the CommandSpec's user object threw a ParameterException to signify invalid user input.; throws: ExecutionException if any problem occurred while executing the command. Any exceptions (other than ParameterException) should be wrapped in a ExecutionException and not thrown as is. [src/main/java/picocli/CommandLine.java:L1668-1668](../src/main/java/picocli/CommandLine.java#L1668-L1668) |

**CommandLine.IExceptionHandler** — [src/main/java/picocli/CommandLine.java:L1682-1693](../src/main/java/picocli/CommandLine.java#L1682-L1693)

Represents a function that can handle a ParameterException that occurred while parsing the command line arguments.

| Declaration | Contract and source |
|---|---|
| `@Deprecated public interface IExceptionHandler` | Represents a function that can handle a ParameterException that occurred while parsing the command line arguments. deprecated: see #execute(String...), IParameterExceptionHandler and IExecutionExceptionHandler [src/main/java/picocli/CommandLine.java:L1682-1693](../src/main/java/picocli/CommandLine.java#L1682-L1693) |
| `List<Object> handleException(ParameterException ex, PrintStream out, Help.Ansi ansi, String... args);` | Handles a ParameterException that occurred while parsing the command line arguments and optionally returns a list of results. param: ex the ParameterException describing the problem that occurred while parsing the command line arguments, and the CommandLine representing the command or subcommand whose input was invalid; param: out the PrintStream to print help to if requested; param: ansi for printing help messages using ANSI styles and colors; param: args the command line arguments that could not be parsed; return: a list of results, or an empty list if there are no results [src/main/java/picocli/CommandLine.java:L1692-1692](../src/main/java/picocli/CommandLine.java#L1692-L1692) |

**CommandLine.IExceptionHandler2** — [src/main/java/picocli/CommandLine.java:L1707-1724](../src/main/java/picocli/CommandLine.java#L1707-L1724)

Classes implementing this interface know how to handle ParameterExceptions (usually from invalid user input) and ExecutionExceptions that occurred while executing the Runnable or Callable command.

| Declaration | Contract and source |
|---|---|
| `@Deprecated public interface IExceptionHandler2<R>` | Classes implementing this interface know how to handle ParameterExceptions (usually from invalid user input) and ExecutionExceptions that occurred while executing the Runnable or Callable command. param: the return type of this handler; deprecated: see #execute(String...), IParameterExceptionHandler and IExecutionExceptionHandler [src/main/java/picocli/CommandLine.java:L1707-1724](../src/main/java/picocli/CommandLine.java#L1707-L1724) |
| `R handleParseException(ParameterException ex, String[] args);` | Handles a ParameterException that occurred while parsing the command line arguments and optionally returns a list of results. param: ex the ParameterException describing the problem that occurred while parsing the command line arguments, and the CommandLine representing the command or subcommand whose input was invalid; param: args the command line arguments that could not be parsed; return: an object resulting from handling the exception [src/main/java/picocli/CommandLine.java:L1715-1715](../src/main/java/picocli/CommandLine.java#L1715-L1715) |
| `R handleExecutionException(ExecutionException ex, ParseResult parseResult);` | Handles a ExecutionException that occurred while executing the Runnable or Callable command and optionally returns a list of results. param: ex the ExecutionException describing the problem that occurred while executing the Runnable or Callable command, and the CommandLine representing the command or subcommand that was being executed; param: parseResult the result of parsing the command line arguments; return: an object resulting from handling the exception [src/main/java/picocli/CommandLine.java:L1723-1723](../src/main/java/picocli/CommandLine.java#L1723-L1723) |

**CommandLine.IParameterExceptionHandler** — [src/main/java/picocli/CommandLine.java:L1737-1746](../src/main/java/picocli/CommandLine.java#L1737-L1746)

Classes implementing this interface know how to handle ParameterExceptions (usually from invalid user input).

| Declaration | Contract and source |
|---|---|
| `public interface IParameterExceptionHandler` | Classes implementing this interface know how to handle ParameterExceptions (usually from invalid user input). [src/main/java/picocli/CommandLine.java:L1737-1746](../src/main/java/picocli/CommandLine.java#L1737-L1746) |
| `int handleParseException(ParameterException ex, String[] args) throws Exception;` | Handles a ParameterException that occurred while parsing the command line arguments and returns an exit code suitable for returning from #execute(String...). param: ex the ParameterException describing the problem that occurred while parsing the command line arguments, and the CommandLine representing the command or subcommand whose input was invalid; param: args the command line arguments that could not be parsed; return: an exit code [src/main/java/picocli/CommandLine.java:L1745-1745](../src/main/java/picocli/CommandLine.java#L1745-L1745) |

**CommandLine.IExecutionExceptionHandler** — [src/main/java/picocli/CommandLine.java:L1773-1786](../src/main/java/picocli/CommandLine.java#L1773-L1786)

Classes implementing this interface know how to handle Exceptions that occurred while executing the Runnable, Callable or Method user object of the command.

| Declaration | Contract and source |
|---|---|
| `public interface IExecutionExceptionHandler` | Classes implementing this interface know how to handle Exceptions that occurred while executing the Runnable, Callable or Method user object of the command. [src/main/java/picocli/CommandLine.java:L1773-1786](../src/main/java/picocli/CommandLine.java#L1773-L1786) |
| `int handleExecutionException(Exception ex, CommandLine commandLine, ParseResult fullParseResult) throws Exception;` | Handles an Exception that occurred while executing the Runnable or Callable command and returns an exit code suitable for returning from #execute(String...). param: ex the Exception thrown by the Runnable, Callable or Method user object of the command; param: commandLine the CommandLine representing the command or subcommand where the exception occurred; param: fullParseResult the result of parsing the command line arguments. This is the ParseResult of the top-level command . Note that if the exception occurred in a subcommand, you may want to inspect the ParseResult of the subcommand that threw the exception, which can be obtained by calling commandLine.getParseResult() on the CommandLine object passed to this method.; return: an exit code [src/main/java/picocli/CommandLine.java:L1785-1785](../src/main/java/picocli/CommandLine.java#L1785-L1785) |

**CommandLine.AbstractHandler** — [src/main/java/picocli/CommandLine.java:L1803-1872](../src/main/java/picocli/CommandLine.java#L1803-L1872)

Abstract superclass for IParseResultHandler2 and IExceptionHandler2 implementations.

| Declaration | Contract and source |
|---|---|
| `@Deprecated public static abstract class AbstractHandler<R, T extends AbstractHandler<R, T>>` | Abstract superclass for IParseResultHandler2 and IExceptionHandler2 implementations. param: the return type of this handler; param: The type of the handler subclass; for fluent API method chaining; deprecated: see #execute(String...) [src/main/java/picocli/CommandLine.java:L1803-1872](../src/main/java/picocli/CommandLine.java#L1803-L1872) |
| `public PrintStream out()` | Returns the stream to print command output to. [src/main/java/picocli/CommandLine.java:L1814-1814](../src/main/java/picocli/CommandLine.java#L1814-L1814) |
| `public PrintStream err()` | Returns the stream to print diagnostic messages to. [src/main/java/picocli/CommandLine.java:L1818-1818](../src/main/java/picocli/CommandLine.java#L1818-L1818) |
| `@Deprecated public Help.Ansi ansi()` | Returns the ANSI style to use. deprecated: use #colorScheme() instead [src/main/java/picocli/CommandLine.java:L1821-1821](../src/main/java/picocli/CommandLine.java#L1821-L1821) |
| `public Help.ColorScheme colorScheme()` | Returns the ColorScheme to use. [src/main/java/picocli/CommandLine.java:L1824-1824](../src/main/java/picocli/CommandLine.java#L1824-L1824) |
| `public Integer exitCode()` | Returns the exit code to use as the termination status, or null (the default) if the handler should not call System#exit(int) after processing completes. [src/main/java/picocli/CommandLine.java:L1828-1828](../src/main/java/picocli/CommandLine.java#L1828-L1828) |
| `public boolean hasExitCode()` | Returns true if an exit code was set with #andExit(int), or false (the default) if the handler should not call System#exit(int) after processing completes. [src/main/java/picocli/CommandLine.java:L1831-1831](../src/main/java/picocli/CommandLine.java#L1831-L1831) |
| `@Deprecated public T useOut(PrintStream out)` | Sets the stream to print command output to. deprecated: use CommandLine#setOut(PrintWriter) and CommandLine#execute(String...) instead [src/main/java/picocli/CommandLine.java:L1861-1861](../src/main/java/picocli/CommandLine.java#L1861-L1861) |
| `@Deprecated public T useErr(PrintStream err)` | Sets the stream to print diagnostic messages to. deprecated: use CommandLine#setErr(PrintWriter) and CommandLine#execute(String...) instead [src/main/java/picocli/CommandLine.java:L1864-1864](../src/main/java/picocli/CommandLine.java#L1864-L1864) |
| `@Deprecated public T useAnsi(Help.Ansi ansi)` | Sets the ANSI style to use and resets the color scheme to the default. deprecated: use CommandLine#setColorScheme(Help.ColorScheme) and CommandLine#execute(String...) instead [src/main/java/picocli/CommandLine.java:L1868-1868](../src/main/java/picocli/CommandLine.java#L1868-L1868) |
| `@Deprecated public T andExit(int exitCode)` | Indicates that the handler should call System#exit(int) after processing completes and sets the exit code to use as the termination status. deprecated: use CommandLine#execute(String...) instead, and call System.exit() in the application. [src/main/java/picocli/CommandLine.java:L1871-1871](../src/main/java/picocli/CommandLine.java#L1871-L1871) |

**CommandLine.DefaultExceptionHandler** — [src/main/java/picocli/CommandLine.java:L1886-1919](../src/main/java/picocli/CommandLine.java#L1886-L1919)

Default exception handler that handles invalid user input by printing the exception message, followed by the usage message for the command or subcommand whose input was invalid.

| Declaration | Contract and source |
|---|---|
| `@Deprecated public static class DefaultExceptionHandler<R> extends AbstractHandler<R, DefaultExceptionHandler<R>> implements IExceptionHandler, IExceptionHandler2<R>` | Default exception handler that handles invalid user input by printing the exception message, followed by the usage message for the command or subcommand whose input was invalid. deprecated: see #execute(String...), #getParameterExceptionHandler() and #getExecutionExceptionHandler() [src/main/java/picocli/CommandLine.java:L1886-1919](../src/main/java/picocli/CommandLine.java#L1886-L1919) |
| `public List<Object> handleException(ParameterException ex, PrintStream out, Help.Ansi ansi, String... args)` |  [src/main/java/picocli/CommandLine.java:L1887-1888](../src/main/java/picocli/CommandLine.java#L1887-L1888) |
| `public R handleParseException(ParameterException ex, String[] args)` | Prints the message of the specified exception, followed by the usage message for the command or subcommand whose input was invalid, to the stream returned by #err(). param: ex the ParameterException describing the problem that occurred while parsing the command line arguments, and the CommandLine representing the command or subcommand whose input was invalid; param: args the command line arguments that could not be parsed; return: the empty list [src/main/java/picocli/CommandLine.java:L1897-1898](../src/main/java/picocli/CommandLine.java#L1897-L1898) |
| `public R handleExecutionException(ExecutionException ex, ParseResult parseResult)` | This implementation always simply rethrows the specified exception. param: ex the ExecutionException describing the problem that occurred while executing the Runnable or Callable command; param: parseResult the result of parsing the command line arguments; return: nothing: this method always rethrows the specified exception; throws: ExecutionException always rethrows the specified exception [src/main/java/picocli/CommandLine.java:L1916-1916](../src/main/java/picocli/CommandLine.java#L1916-L1916) |
| `public static DefaultExceptionHandler<List<Object>> defaultExceptionHandler()` | Convenience method that returns new DefaultExceptionHandler >(). [src/main/java/picocli/CommandLine.java:L1921-1921](../src/main/java/picocli/CommandLine.java#L1921-L1921) |
| `@Deprecated public static boolean printHelpIfRequested(List<CommandLine> parsedCommands, PrintStream out, Help.Ansi ansi)` | @deprecated use #printHelpIfRequested(ParseResult) instead deprecated: use #printHelpIfRequested(ParseResult) instead [src/main/java/picocli/CommandLine.java:L1925-1927](../src/main/java/picocli/CommandLine.java#L1925-L1927) |
| `public static boolean printHelpIfRequested(ParseResult parseResult)` | Delegates to #executeHelpRequest(ParseResult). param: parseResult contains the CommandLine objects found during parsing; check these to see if help was requested; return: true if help was printed, false otherwise [src/main/java/picocli/CommandLine.java:L1933-1935](../src/main/java/picocli/CommandLine.java#L1933-L1935) |
| `@Deprecated public static boolean printHelpIfRequested(List<CommandLine> parsedCommands, PrintStream out, PrintStream err, Help.Ansi ansi)` | Delegates to the implementation of #executeHelpRequest(ParseResult). deprecated: use #executeHelpRequest(ParseResult) instead; param: parsedCommands the list of CommandLine objects to check if help was requested; param: out the PrintStream to print help to if requested; param: err the error string to print diagnostic messages to, in addition to the output from the exception handler; param: ansi for printing help messages using ANSI styles and colors; return: true if help was printed, false otherwise [src/main/java/picocli/CommandLine.java:L1945-1947](../src/main/java/picocli/CommandLine.java#L1945-L1947) |
| `@Deprecated public static boolean printHelpIfRequested(List<CommandLine> parsedCommands, PrintStream out, PrintStream err, Help.ColorScheme colorScheme)` | Delegates to the implementation of #executeHelpRequest(ParseResult). deprecated: use #executeHelpRequest(ParseResult) instead; param: parsedCommands the list of CommandLine objects to check if help was requested; param: out the PrintStream to print help to if requested; param: err the error string to print diagnostic messages to, in addition to the output from the exception handler; param: colorScheme for printing help messages using ANSI styles and colors; return: true if help was printed, false otherwise [src/main/java/picocli/CommandLine.java:L1957-1961](../src/main/java/picocli/CommandLine.java#L1957-L1961) |
| `public static Integer executeHelpRequest(ParseResult parseResult)` | Helper method that may be useful when processing the ParseResult that results from successfully parsing command line arguments. param: parseResult contains the CommandLine objects found during parsing; check these to see if help was requested; return: CommandSpec#exitCodeOnUsageHelp() if usage help was requested, CommandSpec#exitCodeOnVersionHelp() if version help was requested, and null otherwise [src/main/java/picocli/CommandLine.java:L1986-1988](../src/main/java/picocli/CommandLine.java#L1986-L1988) |
| `public int execute(String... args)` | Convenience method to allow command line application authors to avoid some boilerplate code in their application. param: args the command line arguments to parse; return: the exit code [src/main/java/picocli/CommandLine.java:L2169-2191](../src/main/java/picocli/CommandLine.java#L2169-L2191) |

**CommandLine.AbstractParseResultHandler** — [src/main/java/picocli/CommandLine.java:L2253-2331](../src/main/java/picocli/CommandLine.java#L2253-L2331)

Command line parse result handler that returns a value.

| Declaration | Contract and source |
|---|---|
| `@Deprecated public abstract static class AbstractParseResultHandler<R> extends AbstractHandler<R, AbstractParseResultHandler<R>> implements IParseResultHandler2<R>, IExecutionStrategy` | Command line parse result handler that returns a value. deprecated: see #execute(String...), #getExecutionStrategy(), #getParameterExceptionHandler(), #getExecutionExceptionHandler() [src/main/java/picocli/CommandLine.java:L2253-2331](../src/main/java/picocli/CommandLine.java#L2253-L2331) |
| `public R handleParseResult(ParseResult parseResult) throws ExecutionException` | Prints help if requested, and otherwise calls #handle(CommandLine.ParseResult). param: parseResult the ParseResult that resulted from successfully parsing the command line arguments; return: the result of processing parse results; throws: ParameterException if the HelpCommand was invoked for an unknown subcommand. Any ParameterExceptions thrown from this method are treated as if this exception was thrown during parsing and passed to the IExceptionHandler2; throws: ExecutionException if a problem occurred while processing the parse results; client code can use ExecutionException#getCommandLine() to get the command or subcommand where processing failed [src/main/java/picocli/CommandLine.java:L2264-2269](../src/main/java/picocli/CommandLine.java#L2264-L2269) |
| `public int execute(ParseResult parseResult) throws ExecutionException` |  [src/main/java/picocli/CommandLine.java:L2271-2281](../src/main/java/picocli/CommandLine.java#L2271-L2281) |

**CommandLine.RunFirst** — [src/main/java/picocli/CommandLine.java:L2337-2384](../src/main/java/picocli/CommandLine.java#L2337-L2384)

Command line execution strategy that prints help if requested, and otherwise executes the top-level Runnable or Callable command.

| Declaration | Contract and source |
|---|---|
| `public static class RunFirst extends AbstractParseResultHandler<List<Object>> implements IParseResultHandler` | Command line execution strategy that prints help if requested, and otherwise executes the top-level Runnable or Callable command. [src/main/java/picocli/CommandLine.java:L2337-2384](../src/main/java/picocli/CommandLine.java#L2337-L2384) |
| `public int execute(ParseResult parseResult) throws ExecutionException` | {@inheritDoc} [src/main/java/picocli/CommandLine.java:L2339-2339](../src/main/java/picocli/CommandLine.java#L2339-L2339) |
| `public List<Object> handleParseResult(List<CommandLine> parsedCommands, PrintStream out, Help.Ansi ansi)` | Prints help if requested, and otherwise executes the top-level Runnable or Callable command. param: parsedCommands the CommandLine objects that resulted from successfully parsing the command line arguments; param: out the PrintStream to print help to if requested; param: ansi for printing help messages using ANSI styles and colors; return: an empty list if help was requested, or a list containing a single element: the result of calling the Callable, or a null element if the top-level command was a Runnable; throws: ParameterException if the HelpCommand was invoked for an unknown subcommand. Any ParameterExceptions thrown from this method are treated as if this exception was thrown during parsing and passed to the IExceptionHandler; throws: ExecutionException if a problem occurred while processing the parse results; use ExecutionException#getCommandLine() to get the command or subcommand where processing failed [src/main/java/picocli/CommandLine.java:L2356-2359](../src/main/java/picocli/CommandLine.java#L2356-L2359) |

**CommandLine.RunLast** — [src/main/java/picocli/CommandLine.java:L2423-2494](../src/main/java/picocli/CommandLine.java#L2423-L2494)

Command line execution strategy that prints help if requested, and otherwise executes the most specific Runnable or Callable subcommand.

| Declaration | Contract and source |
|---|---|
| `public static class RunLast extends AbstractParseResultHandler<List<Object>> implements IParseResultHandler` | Command line execution strategy that prints help if requested, and otherwise executes the most specific Runnable or Callable subcommand. [src/main/java/picocli/CommandLine.java:L2423-2494](../src/main/java/picocli/CommandLine.java#L2423-L2494) |
| `public int execute(ParseResult parseResult) throws ExecutionException` | {@inheritDoc} [src/main/java/picocli/CommandLine.java:L2425-2425](../src/main/java/picocli/CommandLine.java#L2425-L2425) |
| `public List<Object> handleParseResult(List<CommandLine> parsedCommands, PrintStream out, Help.Ansi ansi)` | Prints help if requested, and otherwise executes the most specific Runnable or Callable subcommand. param: parsedCommands the CommandLine objects that resulted from successfully parsing the command line arguments; param: out the PrintStream to print help to if requested; param: ansi for printing help messages using ANSI styles and colors; return: an empty list if help was requested, or a list containing a single element: the result of calling the Callable, or a null element if the last (sub)command was a Runnable; throws: ParameterException if the HelpCommand was invoked for an unknown subcommand. Any ParameterExceptions thrown from this method are treated as if this exception was thrown during parsing and passed to the IExceptionHandler; throws: ExecutionException if a problem occurred while processing the parse results; use ExecutionException#getCommandLine() to get the command or subcommand where processing failed [src/main/java/picocli/CommandLine.java:L2444-2447](../src/main/java/picocli/CommandLine.java#L2444-L2447) |

**CommandLine.RunAll** — [src/main/java/picocli/CommandLine.java:L2500-2561](../src/main/java/picocli/CommandLine.java#L2500-L2561)

Command line execution strategy that prints help if requested, and otherwise executes the top-level command and all subcommands as Runnable, Callable or Method.

| Declaration | Contract and source |
|---|---|
| `public static class RunAll extends AbstractParseResultHandler<List<Object>> implements IParseResultHandler` | Command line execution strategy that prints help if requested, and otherwise executes the top-level command and all subcommands as Runnable, Callable or Method. [src/main/java/picocli/CommandLine.java:L2500-2561](../src/main/java/picocli/CommandLine.java#L2500-L2561) |
| `public int execute(ParseResult parseResult) throws ExecutionException` | {@inheritDoc} [src/main/java/picocli/CommandLine.java:L2502-2502](../src/main/java/picocli/CommandLine.java#L2502-L2502) |
| `public List<Object> handleParseResult(List<CommandLine> parsedCommands, PrintStream out, Help.Ansi ansi)` | Prints help if requested, and otherwise executes the top-level command and all subcommands as Runnable, Callable or Method. param: parsedCommands the CommandLine objects that resulted from successfully parsing the command line arguments; param: out the PrintStream to print help to if requested; param: ansi for printing help messages using ANSI styles and colors; return: an empty list if help was requested, or a list containing the result of executing all commands: the return values from calling the Callable commands, null elements for commands that implement Runnable; throws: ParameterException if the HelpCommand was invoked for an unknown subcommand. Any ParameterExceptions thrown from this method are treated as if this exception was thrown during parsing and passed to the IExceptionHandler; throws: ExecutionException if a problem occurred while processing the parse results; use ExecutionException#getCommandLine() to get the command or subcommand where processing failed [src/main/java/picocli/CommandLine.java:L2520-2527](../src/main/java/picocli/CommandLine.java#L2520-L2527) |
| `@Deprecated public List<Object> parseWithHandler(IParseResultHandler handler, PrintStream out, String... args)` | @deprecated use #execute(String...) and #getExecutionResult() instead deprecated: use #execute(String...) and #getExecutionResult() instead [src/main/java/picocli/CommandLine.java:L2566-2568](../src/main/java/picocli/CommandLine.java#L2566-L2568) |
| `@Deprecated public <R> R parseWithHandler(IParseResultHandler2<R> handler, String[] args)` | Returns the result of calling IExceptionHandler2, String...) with a new DefaultExceptionHandler in addition to the specified parse result handler and the specified command line arguments. param: the return type of this handler; param: handler the function that will handle the result of successfully parsing the command line arguments; param: args the command line arguments; return: an object resulting from handling the parse result or the exception that occurred while parsing the input; throws: ExecutionException if the command line arguments were parsed successfully but a problem occurred while processing the parse results; use ExecutionException#getCommandLine() to get the command or subcommand where processing failed; deprecated: use #execute(String...) and #getExecutionResult() instead [src/main/java/picocli/CommandLine.java:L2606-2608](../src/main/java/picocli/CommandLine.java#L2606-L2608) |
| `@Deprecated public List<Object> parseWithHandlers(IParseResultHandler handler, PrintStream out, Help.Ansi ansi, IExceptionHandler exceptionHandler, String... args)` | @deprecated use #execute(String...) and #getExecutionResult() instead deprecated: use #execute(String...) and #getExecutionResult() instead [src/main/java/picocli/CommandLine.java:L2613-2621](../src/main/java/picocli/CommandLine.java#L2613-L2621) |
| `@Deprecated public <R> R parseWithHandlers(IParseResultHandler2<R> handler, IExceptionHandler2<R> exceptionHandler, String... args)` | Tries to parse the specified command line arguments, and if successful, delegates the processing of the resulting ParseResult object to the specified handler. param: handler the function that will handle the result of successfully parsing the command line arguments; param: exceptionHandler the function that can handle the ParameterException thrown when the command line arguments are invalid; param: args the command line arguments; return: an object resulting from handling the parse result or the exception that occurred while parsing the input; throws: ExecutionException if the command line arguments were parsed successfully but a problem occurred while processing the parse result ParseResult object; use ExecutionException#getCommandLine() to get the command or subcommand where processing failed; param: the return type of the result handler and exception handler; deprecated: use #execute(String...) and #getExecutionResult() instead [src/main/java/picocli/CommandLine.java:L2667-2678](../src/main/java/picocli/CommandLine.java#L2667-L2678) |
| `public static void usage(Object command, PrintStream out)` | Equivalent to new CommandLine(command).usage(out). param: command the object annotated with Command, Option and Parameters; param: out the print stream to print the help message to; throws: IllegalArgumentException if the specified command object does not have a Command, Option or Parameters annotation [src/main/java/picocli/CommandLine.java:L2690-2692](../src/main/java/picocli/CommandLine.java#L2690-L2692) |
| `public static void usage(Object command, PrintStream out, Help.Ansi ansi)` | Equivalent to new CommandLine(command).usage(out, ansi). param: command the object annotated with Command, Option and Parameters; param: out the print stream to print the help message to; param: ansi whether the usage message should contain ANSI escape codes or not; throws: IllegalArgumentException if the specified command object does not have a Command, Option or Parameters annotation [src/main/java/picocli/CommandLine.java:L2702-2704](../src/main/java/picocli/CommandLine.java#L2702-L2704) |
| `public static void usage(Object command, PrintStream out, Help.ColorScheme colorScheme)` | Equivalent to new CommandLine(command).usage(out, colorScheme). param: command the object annotated with Command, Option and Parameters; param: out the print stream to print the help message to; param: colorScheme the ColorScheme defining the styles for options, parameters and commands when ANSI is enabled; throws: IllegalArgumentException if the specified command object does not have a Command, Option or Parameters annotation [src/main/java/picocli/CommandLine.java:L2714-2716](../src/main/java/picocli/CommandLine.java#L2714-L2716) |
| `public void usage(PrintStream out)` | Delegates to Help.ColorScheme) with the configured color scheme. param: out the printStream to print to [src/main/java/picocli/CommandLine.java:L2723-2723](../src/main/java/picocli/CommandLine.java#L2723-L2723) |
| `public void usage(PrintWriter writer)` | Delegates to Help.ColorScheme) with the configured color scheme. param: writer the PrintWriter to print to [src/main/java/picocli/CommandLine.java:L2729-2729](../src/main/java/picocli/CommandLine.java#L2729-L2729) |
| `public void usage(PrintStream out, Help.Ansi ansi)` | Delegates to Help.ColorScheme) with the default color scheme. param: out the printStream to print to; param: ansi whether the usage message should include ANSI escape codes or not [src/main/java/picocli/CommandLine.java:L2737-2737](../src/main/java/picocli/CommandLine.java#L2737-L2737) |
| `public void usage(PrintWriter writer, Help.Ansi ansi)` | Similar to Help.Ansi) but with the specified PrintWriter instead of a PrintStream. [src/main/java/picocli/CommandLine.java:L2740-2740](../src/main/java/picocli/CommandLine.java#L2740-L2740) |
| `public void usage(PrintStream out, Help.ColorScheme colorScheme)` | Prints a usage help message for the annotated command class to the specified PrintStream. param: out the PrintStream to print the usage help message to; param: colorScheme the ColorScheme defining the styles for options, parameters and commands when ANSI is enabled [src/main/java/picocli/CommandLine.java:L2766-2769](../src/main/java/picocli/CommandLine.java#L2766-L2769) |
| `public void usage(PrintWriter writer, Help.ColorScheme colorScheme)` | Similar to Help.ColorScheme), but with the specified PrintWriter instead of a PrintStream. [src/main/java/picocli/CommandLine.java:L2772-2775](../src/main/java/picocli/CommandLine.java#L2772-L2775) |
| `public String getUsageMessage()` | Similar to #usage(PrintStream), but returns the usage help message as a String instead of printing it to the PrintStream. [src/main/java/picocli/CommandLine.java:L2778-2780](../src/main/java/picocli/CommandLine.java#L2778-L2780) |
| `public String getUsageMessage(Help.Ansi ansi)` | Similar to Help.Ansi), but returns the usage help message as a String instead of printing it to the PrintStream. [src/main/java/picocli/CommandLine.java:L2783-2785](../src/main/java/picocli/CommandLine.java#L2783-L2785) |
| `public String getUsageMessage(Help.ColorScheme colorScheme)` | Similar to Help.ColorScheme), but returns the usage help message as a String instead of printing it to the PrintStream. [src/main/java/picocli/CommandLine.java:L2788-2790](../src/main/java/picocli/CommandLine.java#L2788-L2790) |
| `public void printVersionHelp(PrintStream out)` | Delegates to Help.Ansi) with the ANSI setting of the configured color scheme. param: out the printStream to print to [src/main/java/picocli/CommandLine.java:L2806-2806](../src/main/java/picocli/CommandLine.java#L2806-L2806) |
| `public void printVersionHelp(PrintStream out, Help.Ansi ansi)` | Prints version information from the Command#version() annotation to the specified PrintStream. param: out the printStream to print to; param: ansi whether the usage message should include ANSI escape codes or not [src/main/java/picocli/CommandLine.java:L2819-2824](../src/main/java/picocli/CommandLine.java#L2819-L2824) |
| `public void printVersionHelp(PrintStream out, Help.Ansi ansi, Object... params)` | Prints version information from the Command#version() annotation to the specified PrintStream. param: out the printStream to print to; param: ansi whether the usage message should include ANSI escape codes or not; param: params Arguments referenced by the format specifiers in the version strings [src/main/java/picocli/CommandLine.java:L2838-2843](../src/main/java/picocli/CommandLine.java#L2838-L2843) |
| `public void printVersionHelp(PrintWriter out)` | Delegates to Help.Ansi, Object...) with the ANSI setting of the configured color scheme. param: out the PrintWriter to print to [src/main/java/picocli/CommandLine.java:L2848-2848](../src/main/java/picocli/CommandLine.java#L2848-L2848) |
| `public void printVersionHelp(PrintWriter out, Help.Ansi ansi, Object... params)` | Prints version information from the Command#version() annotation to the specified PrintWriter. param: out the PrintWriter to print to; param: ansi whether the usage message should include ANSI escape codes or not; param: params Arguments referenced by the format specifiers in the version strings [src/main/java/picocli/CommandLine.java:L2861-2866](../src/main/java/picocli/CommandLine.java#L2861-L2866) |
| `@Deprecated public static <C extends Callable<T>, T> T call(C callable, String... args)` | Equivalent to new CommandLine(callable).execute(args), except for the return value. param: callable the command to call when parsing succeeds.; param: args the command line arguments to parse; param: the annotated object must implement Callable; param: the return type of the most specific command (must implement Callable); throws: InitializationException if the specified command object does not have a Command, Option or Parameters annotation; throws: ExecutionException if the Callable throws an exception; return: null if an error occurred while parsing the command line options, or if help was requested and printed. Otherwise returns the result of calling the Callable; deprecated: use #execute(String...) and #getExecutionResult() instead [src/main/java/picocli/CommandLine.java:L2881-2885](../src/main/java/picocli/CommandLine.java#L2881-L2885) |
| `@Deprecated public static <C extends Callable<T>, T> T call(C callable, PrintStream out, String... args)` | Delegates to PrintStream, PrintStream, Help.Ansi, String...) with System.err for diagnostic error messages and Help.Ansi#AUTO. param: callable the command to call when parsing succeeds.; param: out the printStream to print the usage help message to when the user requested help; param: args the command line arguments to parse; param: the annotated object must implement Callable; param: the return type of the most specific command (must implement Callable); throws: InitializationException if the specified command object does not have a Command, Option or Parameters annotation; throws: ExecutionException if the Callable throws an exception; return: null if an error occurred while parsing the command line options, or if help was requested and printed. Otherwise returns the result of calling the Callable; deprecated: use #execute(String...) and #getExecutionResult() instead [src/main/java/picocli/CommandLine.java:L2901-2903](../src/main/java/picocli/CommandLine.java#L2901-L2903) |
| `@Deprecated public static <C extends Callable<T>, T> T call(C callable, PrintStream out, Help.Ansi ansi, String... args)` | Delegates to PrintStream, PrintStream, Help.Ansi, String...) with System.err for diagnostic error messages. param: callable the command to call when parsing succeeds.; param: out the printStream to print the usage help message to when the user requested help; param: ansi the ANSI style to use; param: args the command line arguments to parse; param: the annotated object must implement Callable; param: the return type of the most specific command (must implement Callable); throws: InitializationException if the specified command object does not have a Command, Option or Parameters annotation; throws: ExecutionException if the Callable throws an exception; return: null if an error occurred while parsing the command line options, or if help was requested and printed. Otherwise returns the result of calling the Callable; deprecated: use #execute(String...) and #getExecutionResult() instead [src/main/java/picocli/CommandLine.java:L2918-2920](../src/main/java/picocli/CommandLine.java#L2918-L2920) |
| `@Deprecated public static <C extends Callable<T>, T> T call(C callable, PrintStream out, PrintStream err, Help.Ansi ansi, String... args)` | Convenience method to allow command line application authors to avoid some boilerplate code in their application. param: callable the command to call when parsing succeeds.; param: out the printStream to print the usage help message to when the user requested help; param: err the printStream to print diagnostic messages to; param: ansi including whether the usage message should include ANSI escape codes or not; param: args the command line arguments to parse; param: the annotated object must implement Callable; param: the return type of the specified Callable; throws: InitializationException if the specified command object does not have a Command, Option or Parameters annotation; throws: ExecutionException if the Callable throws an exception; return: null if an error occurred while parsing the command line options, or if help was requested and printed. Otherwise returns the result of calling the Callable; deprecated: use #execute(String...) and #getExecutionResult() instead [src/main/java/picocli/CommandLine.java:L2950-2954](../src/main/java/picocli/CommandLine.java#L2950-L2954) |
| `@Deprecated public static <C extends Callable<T>, T> T call(Class<C> callableClass, IFactory factory, String... args)` | Equivalent to new CommandLine(callableClass, factory).execute(args), except for the return value. param: callableClass class of the command to call when parsing succeeds.; param: factory the factory responsible for instantiating the specified callable class and potentially inject other components; param: args the command line arguments to parse; param: the annotated class must implement Callable; param: the return type of the most specific command (must implement Callable); throws: InitializationException if the specified class cannot be instantiated by the factory, or does not have a Command, Option or Parameters annotation; throws: ExecutionException if the Callable throws an exception; return: null if an error occurred while parsing the command line options, or if help was requested and printed. Otherwise returns the result of calling the Callable; deprecated: use #execute(String...) and #getExecutionResult() instead [src/main/java/picocli/CommandLine.java:L2969-2973](../src/main/java/picocli/CommandLine.java#L2969-L2973) |
| `@Deprecated public static <C extends Callable<T>, T> T call(Class<C> callableClass, IFactory factory, PrintStream out, String... args)` | Delegates to IFactory, PrintStream, PrintStream, Help.Ansi, String...) with System.err for diagnostic error messages, and Help.Ansi#AUTO. param: callableClass class of the command to call when parsing succeeds.; param: factory the factory responsible for instantiating the specified callable class and potentially injecting other components; param: out the printStream to print the usage help message to when the user requested help; param: args the command line arguments to parse; param: the annotated class must implement Callable; param: the return type of the most specific command (must implement Callable); throws: InitializationException if the specified class cannot be instantiated by the factory, or does not have a Command, Option or Parameters annotation; throws: ExecutionException if the Callable throws an exception; return: null if an error occurred while parsing the command line options, or if help was requested and printed. Otherwise returns the result of calling the Callable; deprecated: use #execute(String...) and #getExecutionResult() instead [src/main/java/picocli/CommandLine.java:L2989-2991](../src/main/java/picocli/CommandLine.java#L2989-L2991) |
| `@Deprecated public static <C extends Callable<T>, T> T call(Class<C> callableClass, IFactory factory, PrintStream out, Help.Ansi ansi, String... args)` | Delegates to IFactory, PrintStream, PrintStream, Help.Ansi, String...) with System.err for diagnostic error messages. param: callableClass class of the command to call when parsing succeeds.; param: factory the factory responsible for instantiating the specified callable class and potentially injecting other components; param: out the printStream to print the usage help message to when the user requested help; param: ansi the ANSI style to use; param: args the command line arguments to parse; param: the annotated class must implement Callable; param: the return type of the most specific command (must implement Callable); throws: InitializationException if the specified class cannot be instantiated by the factory, or does not have a Command, Option or Parameters annotation; throws: ExecutionException if the Callable throws an exception; return: null if an error occurred while parsing the command line options, or if help was requested and printed. Otherwise returns the result of calling the Callable; deprecated: use #execute(String...) and #getExecutionResult() instead [src/main/java/picocli/CommandLine.java:L3008-3010](../src/main/java/picocli/CommandLine.java#L3008-L3010) |
| `@Deprecated public static <C extends Callable<T>, T> T call(Class<C> callableClass, IFactory factory, PrintStream out, PrintStream err, Help.Ansi ansi, String... args)` | Convenience method to allow command line application authors to avoid some boilerplate code in their application. param: callableClass class of the command to call when parsing succeeds.; param: factory the factory responsible for instantiating the specified callable class and potentially injecting other components; param: out the printStream to print the usage help message to when the user requested help; param: err the printStream to print diagnostic messages to; param: ansi the ANSI style to use; param: args the command line arguments to parse; param: the annotated class must implement Callable; param: the return type of the most specific command (must implement Callable); throws: InitializationException if the specified class cannot be instantiated by the factory, or does not have a Command, Option or Parameters annotation; throws: ExecutionException if the Callable throws an exception; return: null if an error occurred while parsing the command line options, or if help was requested and printed. Otherwise returns the result of calling the Callable; deprecated: use #execute(String...) and #getExecutionResult() instead [src/main/java/picocli/CommandLine.java:L3045-3049](../src/main/java/picocli/CommandLine.java#L3045-L3049) |
| `@Deprecated public static <R extends Runnable> void run(R runnable, String... args)` | Equivalent to new CommandLine(runnable).execute(args). param: runnable the command to run when parsing succeeds.; param: args the command line arguments to parse; param: the annotated object must implement Runnable; throws: InitializationException if the specified command object does not have a Command, Option or Parameters annotation; throws: ExecutionException if the Runnable throws an exception; deprecated: use #execute(String...) instead [src/main/java/picocli/CommandLine.java:L3066-3068](../src/main/java/picocli/CommandLine.java#L3066-L3068) |
| `@Deprecated public static <R extends Runnable> void run(R runnable, PrintStream out, String... args)` | Delegates to PrintStream, PrintStream, Help.Ansi, String...) with System.err for diagnostic error messages and Help.Ansi#AUTO. param: runnable the command to run when parsing succeeds.; param: out the printStream to print the usage help message to when the user requested help; param: args the command line arguments to parse; param: the annotated object must implement Runnable; throws: InitializationException if the specified command object does not have a Command, Option or Parameters annotation; throws: ExecutionException if the Runnable throws an exception; deprecated: use #execute(String...) instead [src/main/java/picocli/CommandLine.java:L3080-3082](../src/main/java/picocli/CommandLine.java#L3080-L3082) |
| `@Deprecated public static <R extends Runnable> void run(R runnable, PrintStream out, Help.Ansi ansi, String... args)` | Delegates to PrintStream, PrintStream, Help.Ansi, String...) with System.err for diagnostic error messages. param: runnable the command to run when parsing succeeds.; param: out the printStream to print the usage help message to when the user requested help; param: ansi whether the usage message should include ANSI escape codes or not; param: args the command line arguments to parse; param: the annotated object must implement Runnable; throws: InitializationException if the specified command object does not have a Command, Option or Parameters annotation; throws: ExecutionException if the Runnable throws an exception; deprecated: use #execute(String...) instead [src/main/java/picocli/CommandLine.java:L3095-3097](../src/main/java/picocli/CommandLine.java#L3095-L3097) |
| `@Deprecated public static <R extends Runnable> void run(R runnable, PrintStream out, PrintStream err, Help.Ansi ansi, String... args)` | Convenience method to allow command line application authors to avoid some boilerplate code in their application. param: runnable the command to run when parsing succeeds.; param: out the printStream to print the usage help message to when the user requested help; param: err the printStream to print diagnostic messages to; param: ansi whether the usage message should include ANSI escape codes or not; param: args the command line arguments to parse; param: the annotated object must implement Runnable; throws: InitializationException if the specified command object does not have a Command, Option or Parameters annotation; throws: ExecutionException if the Runnable throws an exception; deprecated: use #execute(String...) instead [src/main/java/picocli/CommandLine.java:L3128-3131](../src/main/java/picocli/CommandLine.java#L3128-L3131) |
| `@Deprecated public static <R extends Runnable> void run(Class<R> runnableClass, IFactory factory, String... args)` | Equivalent to new CommandLine(runnableClass, factory).execute(args). param: runnableClass class of the command to run when parsing succeeds.; param: factory the factory responsible for instantiating the specified Runnable class and potentially injecting other components; param: args the command line arguments to parse; param: the annotated class must implement Runnable; throws: InitializationException if the specified class cannot be instantiated by the factory, or does not have a Command, Option or Parameters annotation; throws: ExecutionException if the Runnable throws an exception; deprecated: use #execute(String...) instead [src/main/java/picocli/CommandLine.java:L3144-3146](../src/main/java/picocli/CommandLine.java#L3144-L3146) |
| `@Deprecated public static <R extends Runnable> void run(Class<R> runnableClass, IFactory factory, PrintStream out, String... args)` | Delegates to IFactory, PrintStream, PrintStream, Help.Ansi, String...) with System.err for diagnostic error messages, and Help.Ansi#AUTO. param: runnableClass class of the command to run when parsing succeeds.; param: factory the factory responsible for instantiating the specified Runnable class and potentially injecting other components; param: out the printStream to print the usage help message to when the user requested help; param: args the command line arguments to parse; param: the annotated class must implement Runnable; throws: InitializationException if the specified class cannot be instantiated by the factory, or does not have a Command, Option or Parameters annotation; throws: ExecutionException if the Runnable throws an exception; deprecated: use #execute(String...) instead [src/main/java/picocli/CommandLine.java:L3163-3165](../src/main/java/picocli/CommandLine.java#L3163-L3165) |
| `@Deprecated public static <R extends Runnable> void run(Class<R> runnableClass, IFactory factory, PrintStream out, Help.Ansi ansi, String... args)` | Delegates to IFactory, PrintStream, PrintStream, Help.Ansi, String...) with System.err for diagnostic error messages. param: runnableClass class of the command to run when parsing succeeds.; param: factory the factory responsible for instantiating the specified Runnable class and potentially injecting other components; param: out the printStream to print the usage help message to when the user requested help; param: ansi whether the usage message should include ANSI escape codes or not; param: args the command line arguments to parse; param: the annotated class must implement Runnable; throws: InitializationException if the specified class cannot be instantiated by the factory, or does not have a Command, Option or Parameters annotation; throws: ExecutionException if the Runnable throws an exception; deprecated: use #execute(String...) instead [src/main/java/picocli/CommandLine.java:L3183-3185](../src/main/java/picocli/CommandLine.java#L3183-L3185) |
| `@Deprecated public static <R extends Runnable> void run(Class<R> runnableClass, IFactory factory, PrintStream out, PrintStream err, Help.Ansi ansi, String... args)` | Convenience method to allow command line application authors to avoid some boilerplate code in their application. param: runnableClass class of the command to run when parsing succeeds.; param: factory the factory responsible for instantiating the specified Runnable class and potentially injecting other components; param: out the printStream to print the usage help message to when the user requested help; param: err the printStream to print diagnostic messages to; param: ansi whether the usage message should include ANSI escape codes or not; param: args the command line arguments to parse; param: the annotated class must implement Runnable; deprecated: use #execute(String...) instead [src/main/java/picocli/CommandLine.java:L3219-3222](../src/main/java/picocli/CommandLine.java#L3219-L3222) |
| `@Deprecated public static Object invoke(String methodName, Class<?> cls, String... args)` | Delegates to Class, PrintStream, PrintStream, Help.Ansi, String...) with System.out for requested usage help messages, System.err for diagnostic error messages, and Help.Ansi#AUTO. param: methodName the; param: cls the class where the; param: args the command line arguments to parse; throws: InitializationException if the specified method does not have a Command annotation, or if the specified class contains multiple; throws: ExecutionException if the Runnable throws an exception; deprecated: use #execute(String...) and #getExecutionResult() instead [src/main/java/picocli/CommandLine.java:L3239-3241](../src/main/java/picocli/CommandLine.java#L3239-L3241) |
| `@Deprecated public static Object invoke(String methodName, Class<?> cls, PrintStream out, String... args)` | Delegates to Class, PrintStream, PrintStream, Help.Ansi, String...) with the specified stream for requested usage help messages, System.err for diagnostic error messages, and Help.Ansi#AUTO. param: methodName the; param: cls the class where the; param: out the printstream to print requested help message to; param: args the command line arguments to parse; throws: InitializationException if the specified method does not have a Command annotation, or if the specified class contains multiple; throws: ExecutionException if the Runnable throws an exception; deprecated: use #execute(String...) and #getExecutionResult() instead [src/main/java/picocli/CommandLine.java:L3258-3260](../src/main/java/picocli/CommandLine.java#L3258-L3260) |
| `@Deprecated public static Object invoke(String methodName, Class<?> cls, PrintStream out, Help.Ansi ansi, String... args)` | Delegates to Class, PrintStream, PrintStream, Help.Ansi, String...) with the specified stream for requested usage help messages, System.err for diagnostic error messages, and the specified Ansi mode. param: methodName the; param: cls the class where the; param: out the printstream to print requested help message to; param: ansi whether the usage message should include ANSI escape codes or not; param: args the command line arguments to parse; throws: InitializationException if the specified method does not have a Command annotation, or if the specified class contains multiple; throws: ExecutionException if the Runnable throws an exception; deprecated: use #execute(String...) and #getExecutionResult() instead [src/main/java/picocli/CommandLine.java:L3278-3280](../src/main/java/picocli/CommandLine.java#L3278-L3280) |
| `@Deprecated public static Object invoke(String methodName, Class<?> cls, PrintStream out, PrintStream err, Help.Ansi ansi, String... args)` | Convenience method to allow command line application authors to avoid some boilerplate code in their application. param: methodName the; param: cls the class where the; param: out the printStream to print the usage help message to when the user requested help; param: err the printStream to print diagnostic messages to; param: ansi whether the usage message should include ANSI escape codes or not; param: args the command line arguments to parse; throws: InitializationException if the specified method does not have a Command annotation, or if the specified class contains multiple; throws: ExecutionException if the method throws an exception; deprecated: use #execute(String...) and #getExecutionResult() instead [src/main/java/picocli/CommandLine.java:L3309-3316](../src/main/java/picocli/CommandLine.java#L3309-L3316) |
| `public static List<Method> getCommandMethods(Class<?> cls, String methodName)` | Helper to get methods of a class annotated with @Command via reflection, optionally filtered by method name (not @Command.name). param: cls the class to search for methods annotated with; param: methodName if not null, return only methods whose method name (not; return: the matching command methods, or an empty list [src/main/java/picocli/CommandLine.java:L3327-3329](../src/main/java/picocli/CommandLine.java#L3327-L3329) |
| `public <K> CommandLine registerConverter(Class<K> cls, ITypeConverter<K> converter)` | Registers the specified type converter for the specified class. param: cls the target class to convert parameter string values to; param: converter the class capable of converting string values to the specified target type; param: the target type; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L3394-3400](../src/main/java/picocli/CommandLine.java#L3394-L3400) |
| `public String getSeparator()` | Returns the String that separates option names from option values when parsing command line options. return: the String the parser uses to separate option names from option values [src/main/java/picocli/CommandLine.java:L3405-3405](../src/main/java/picocli/CommandLine.java#L3405-L3405) |
| `public CommandLine setSeparator(String separator)` | Sets the String the parser uses to separate option names from option values to the specified value. param: separator the String that separates option names from option values; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L3416-3422](../src/main/java/picocli/CommandLine.java#L3416-L3422) |
| `public ResourceBundle getResourceBundle()` | Returns the ResourceBundle of this command or null if no resource bundle is set. [src/main/java/picocli/CommandLine.java:L3428-3428](../src/main/java/picocli/CommandLine.java#L3428-L3428) |
| `public CommandLine setResourceBundle(ResourceBundle bundle)` | Sets the ResourceBundle containing usage help message strings. param: bundle the ResourceBundle containing usage help message strings; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L3440-3446](../src/main/java/picocli/CommandLine.java#L3440-L3446) |
| `public int getUsageHelpWidth()` | Returns the maximum width of the usage help message. [src/main/java/picocli/CommandLine.java:L3450-3450](../src/main/java/picocli/CommandLine.java#L3450-L3450) |
| `public CommandLine setUsageHelpWidth(int width)` | Sets the maximum width of the usage help message. param: width the maximum width of the usage help message; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L3460-3466](../src/main/java/picocli/CommandLine.java#L3460-L3466) |
| `public int getUsageHelpLongOptionsMaxWidth()` | Returns the maximum usage help long options column max width to the specified value. [src/main/java/picocli/CommandLine.java:L3474-3474](../src/main/java/picocli/CommandLine.java#L3474-L3474) |
| `public CommandLine setUsageHelpLongOptionsMaxWidth(int columnWidth)` | Returns the maximum usage help long options column max width to the specified value. param: columnWidth the new maximum usage help long options column max width. Must be 20 or greater.; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L3488-3494](../src/main/java/picocli/CommandLine.java#L3488-L3494) |
| `public boolean isUsageHelpAutoWidth()` | Returns whether picocli should attempt to detect the terminal size and adjust the usage help message width to take the full terminal width. [src/main/java/picocli/CommandLine.java:L3502-3502](../src/main/java/picocli/CommandLine.java#L3502-L3502) |
| `public CommandLine setUsageHelpAutoWidth(boolean detectTerminalSize)` | Sets whether picocli should attempt to detect the terminal size and adjust the usage help message width to take the full terminal width. param: detectTerminalSize whether picocli should attempt to detect the terminal size; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L3514-3520](../src/main/java/picocli/CommandLine.java#L3514-L3520) |
| `public String getCommandName()` | Returns the command name (also called program name) displayed in the usage help synopsis. return: the command name (also called program name) displayed in the usage [src/main/java/picocli/CommandLine.java:L3526-3526](../src/main/java/picocli/CommandLine.java#L3526-L3526) |
| `public CommandLine setCommandName(String commandName)` | Sets the command name (also called program name) displayed in the usage help synopsis to the specified value. param: commandName command name (also called program name) displayed in the usage help synopsis; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L3535-3538](../src/main/java/picocli/CommandLine.java#L3535-L3538) |
| `public boolean isExpandAtFiles()` | Returns whether arguments starting with '@' should be treated as the path to an argument file and its contents should be expanded into separate arguments for each line in the specified file. return: whether "argument files" or [src/main/java/picocli/CommandLine.java:L3546-3546](../src/main/java/picocli/CommandLine.java#L3546-L3546) |
| `public CommandLine setExpandAtFiles(boolean expandAtFiles)` | Sets whether arguments starting with '@' should be treated as the path to an argument file and its contents should be expanded into separate arguments for each line in the specified file. param: expandAtFiles whether "argument files" or; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L3554-3557](../src/main/java/picocli/CommandLine.java#L3554-L3557) |
| `public Character getAtFileCommentChar()` | Returns the character that starts a single-line comment or null if all content of argument files should be interpreted as arguments (without comments). return: the character that starts a single-line comment or null. The default is '#'. [src/main/java/picocli/CommandLine.java:L3565-3565](../src/main/java/picocli/CommandLine.java#L3565-L3565) |
| `public CommandLine setAtFileCommentChar(Character atFileCommentChar)` | Sets the character that starts a single-line comment or null if all content of argument files should be interpreted as arguments (without comments). param: atFileCommentChar the character that starts a single-line comment or null. The default is '#'.; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L3574-3580](../src/main/java/picocli/CommandLine.java#L3574-L3580) |
| `public boolean isUseSimplifiedAtFiles()` | Returns whether to use a simplified argument file format that is compatible with JCommander. return: whether to use a simplified argument file format. The default is false. [src/main/java/picocli/CommandLine.java:L3589-3589](../src/main/java/picocli/CommandLine.java#L3589-L3589) |
| `public CommandLine setUseSimplifiedAtFiles(boolean simplifiedAtFiles)` | Sets whether to use a simplified argument file format that is compatible with JCommander. param: simplifiedAtFiles whether to use a simplified argument file format. The default is false.; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L3599-3605](../src/main/java/picocli/CommandLine.java#L3599-L3605) |
| `public INegatableOptionTransformer getNegatableOptionTransformer()` | Returns the INegatableOptionTransformer used to create the negative form of negatable options. return: the INegatableOptionTransformer used to create negative option names. [src/main/java/picocli/CommandLine.java:L3612-3612](../src/main/java/picocli/CommandLine.java#L3612-L3612) |
| `public CommandLine setNegatableOptionTransformer(INegatableOptionTransformer transformer)` | Sets the INegatableOptionTransformer used to create the negative form of negatable options. param: transformer the INegatableOptionTransformer used to create negative option names.; return: this CommandLine object, to allow method chaining [src/main/java/picocli/CommandLine.java:L3627-3633](../src/main/java/picocli/CommandLine.java#L3627-L3633) |

**CommandLine.ScopeType** — [src/main/java/picocli/CommandLine.java:L3672-3677](../src/main/java/picocli/CommandLine.java#L3672-L3677)

Specifies the scope of the element.

| Declaration | Contract and source |
|---|---|
| `public enum ScopeType` | Specifies the scope of the element. [src/main/java/picocli/CommandLine.java:L3672-3677](../src/main/java/picocli/CommandLine.java#L3672-L3677) |

**CommandLine.Option** — [src/main/java/picocli/CommandLine.java:L3708-4142](../src/main/java/picocli/CommandLine.java#L3708-L4142)

Annotate fields in your class with @Option and picocli will initialize these fields when matching arguments are specified on the command line.

| Declaration | Contract and source |
|---|---|
| `@Retention(RetentionPolicy.RUNTIME) @Target({ElementType.FIELD, ElementType.METHOD, ElementType.PARAMETER}) public @interface Option` | Annotate fields in your class with @Option and picocli will initialize these fields when matching arguments are specified on the command line. [src/main/java/picocli/CommandLine.java:L3708-4142](../src/main/java/picocli/CommandLine.java#L3708-L4142) |
| `public static final String NULL_VALUE = ArgSpec.NULL_VALUE;` | Special value that can be used in some annotation attributes to designate null. [src/main/java/picocli/CommandLine.java:L3716-3716](../src/main/java/picocli/CommandLine.java#L3716-L3716) |
| `String[] names();` | One or more option names. return: one or more option names [src/main/java/picocli/CommandLine.java:L3759-3759](../src/main/java/picocli/CommandLine.java#L3759-L3759) |
| `boolean required() default false;` | Indicates whether this option is required. return: whether this option is required [src/main/java/picocli/CommandLine.java:L3769-3769](../src/main/java/picocli/CommandLine.java#L3769-L3769) |
| `boolean help() default false;` | This should rarely be used: the recommended attributes are usageHelp and versionHelp. return: whether this option disables validation of the other arguments [src/main/java/picocli/CommandLine.java:L3798-3798](../src/main/java/picocli/CommandLine.java#L3798-L3798) |
| `boolean usageHelp() default false;` | Set usageHelp=true for the --help option that triggers display of the usage help message. return: whether this option allows the user to request usage help [src/main/java/picocli/CommandLine.java:L3822-3822](../src/main/java/picocli/CommandLine.java#L3822-L3822) |
| `boolean versionHelp() default false;` | Set versionHelp=true for the --version option that triggers display of the version information. return: whether this option allows the user to request version information [src/main/java/picocli/CommandLine.java:L3846-3846](../src/main/java/picocli/CommandLine.java#L3846-L3846) |
| `String[] description() default {};` | Description of this option, used when generating the usage documentation. return: the description of this option [src/main/java/picocli/CommandLine.java:L3862-3862](../src/main/java/picocli/CommandLine.java#L3862-L3862) |
| `String arity() default "";` | Specifies the minimum number of required parameters and the maximum number of accepted parameters. return: how many arguments this option requires [src/main/java/picocli/CommandLine.java:L3903-3903](../src/main/java/picocli/CommandLine.java#L3903-L3903) |
| `String paramLabel() default "";` | Specify a paramLabel for the option parameter to be used in the usage help message. return: name of the option parameter used in the usage help message [src/main/java/picocli/CommandLine.java:L3921-3921](../src/main/java/picocli/CommandLine.java#L3921-L3921) |
| `boolean hideParamSyntax() default false;` | Returns whether usage syntax decorations around the paramLabel should be suppressed. [src/main/java/picocli/CommandLine.java:L3929-3929](../src/main/java/picocli/CommandLine.java#L3929-L3929) |
| `Class<?>[] type() default {};` | Optionally specify a type to control exactly what Class the option parameter should be converted to. return: the type(s) to convert the raw String values [src/main/java/picocli/CommandLine.java:L3958-3958](../src/main/java/picocli/CommandLine.java#L3958-L3958) |
| `Class<? extends ITypeConverter<?>>[] converter() default {};` | Optionally specify one or more ITypeConverter classes to use to convert the command line argument into a strongly typed value (or key-value pair for map fields). return: the type converter(s) to use to convert String values to strongly typed values for this field [src/main/java/picocli/CommandLine.java:L3970-3970](../src/main/java/picocli/CommandLine.java#L3970-L3970) |
| `String split() default "";` | Specify a regular expression to use to split option parameter values before applying them to the field. return: a regular expression to split option parameter values or "" if the value should not be split [src/main/java/picocli/CommandLine.java:L3979-3979](../src/main/java/picocli/CommandLine.java#L3979-L3979) |
| `String splitSynopsisLabel() default "";` | Specify the string to display for the split regular expression in the usage help synopsis. [src/main/java/picocli/CommandLine.java:L3984-3984](../src/main/java/picocli/CommandLine.java#L3984-L3984) |
| `boolean hidden() default false;` | Set hidden=true if this option should not be included in the usage help message. return: whether this option should be excluded from the usage documentation [src/main/java/picocli/CommandLine.java:L3990-3990](../src/main/java/picocli/CommandLine.java#L3990-L3990) |
| `String defaultValue() default "__no_default_value__";` | Returns the default value of this option, before splitting and type conversion. return: a String that (after type conversion) will be used as the value for this option if the option was not specified on the command line [src/main/java/picocli/CommandLine.java:L3999-3999](../src/main/java/picocli/CommandLine.java#L3999-L3999) |
| `Help.Visibility showDefaultValue() default Help.Visibility.ON_DEMAND;` | Use this attribute to control for a specific option whether its default value should be shown in the usage help message. return: whether this option's default value should be shown in the usage help message [src/main/java/picocli/CommandLine.java:L4009-4009](../src/main/java/picocli/CommandLine.java#L4009-L4009) |
| `Class<? extends Iterable<String>> completionCandidates() default NoCompletionCandidates.class;` | Use this attribute to specify an Iterable class that generates completion candidates for this option. return: a class whose instances can iterate over the completion candidates for this option [src/main/java/picocli/CommandLine.java:L4026-4026](../src/main/java/picocli/CommandLine.java#L4026-L4026) |
| `boolean interactive() default false;` | Set interactive=true to make this option prompt the end user for a value (like a password). return: whether this option prompts the end user for a value to be entered on the command line [src/main/java/picocli/CommandLine.java:L4044-4044](../src/main/java/picocli/CommandLine.java#L4044-L4044) |
| `boolean echo() default false;` | Use this attribute to control whether user input for an interactive option is echoed to the console or not. return: whether the user input for an interactive option should be echoed to the console or not [src/main/java/picocli/CommandLine.java:L4052-4052](../src/main/java/picocli/CommandLine.java#L4052-L4052) |
| `String prompt() default "";` | Use this attribute to customize the text displayed to the end user for an interactive option when asking for user input. return: the text to display to the end user for an interactive option when asking for user input [src/main/java/picocli/CommandLine.java:L4060-4060](../src/main/java/picocli/CommandLine.java#L4060-L4060) |
| `String descriptionKey() default "";` | ResourceBundle key for this option. [src/main/java/picocli/CommandLine.java:L4067-4067](../src/main/java/picocli/CommandLine.java#L4067-L4067) |
| `int order() default -1;` | When @Command(sortOptions = false) is specified, this attribute can be used to control the order in which options are listed in the usage help message. return: the position in the options list at which this option should be shown. Options with a lower number are shown before options with a higher number. Gaps are allowed. [src/main/java/picocli/CommandLine.java:L4075-4075](../src/main/java/picocli/CommandLine.java#L4075-L4075) |
| `boolean negatable() default false;` | (Only for boolean options): set this to automatically add a negative version for this boolean option. [src/main/java/picocli/CommandLine.java:L4090-4090](../src/main/java/picocli/CommandLine.java#L4090-L4090) |
| `ScopeType scope() default ScopeType.LOCAL;` | Determines on which command(s) this option exists: on this command only (the default), or whether this is a "global" option that is applied to this command and all subcommands, sub-subcommands, etc. [src/main/java/picocli/CommandLine.java:L4096-4096](../src/main/java/picocli/CommandLine.java#L4096-L4096) |
| `String fallbackValue() default "";` | For options with an optional parameter (for example, arity = "0..1"), this value is assigned to the annotated element if the option is specified on the command line without an option parameter. [src/main/java/picocli/CommandLine.java:L4117-4117](../src/main/java/picocli/CommandLine.java#L4117-L4117) |
| `String mapFallbackValue() default ArgSpec.UNSPECIFIED;` | For options of type Map, setting the mapFallbackValue to any value allows end user to specify key-only parameters for this option. [src/main/java/picocli/CommandLine.java:L4129-4129](../src/main/java/picocli/CommandLine.java#L4129-L4129) |
| `Class<? extends IParameterConsumer> parameterConsumer() default NullParameterConsumer.class;` | Optionally specify a custom IParameterConsumer to temporarily suspend picocli's parsing logic and process one or more command line arguments in a custom manner. [src/main/java/picocli/CommandLine.java:L4136-4136](../src/main/java/picocli/CommandLine.java#L4136-L4136) |
| `Class<? extends IParameterPreprocessor> preprocessor() default NoOpParameterPreprocessor.class;` | Returns the preprocessor for this option. [src/main/java/picocli/CommandLine.java:L4141-4141](../src/main/java/picocli/CommandLine.java#L4141-L4141) |

**CommandLine.Parameters** — [src/main/java/picocli/CommandLine.java:L4168-4388](../src/main/java/picocli/CommandLine.java#L4168-L4388)

Fields annotated with @Parameters will be initialized with positional parameters.

| Declaration | Contract and source |
|---|---|
| `@Retention(RetentionPolicy.RUNTIME) @Target({ElementType.FIELD, ElementType.METHOD, ElementType.PARAMETER}) public @interface Parameters` | Fields annotated with @Parameters will be initialized with positional parameters. [src/main/java/picocli/CommandLine.java:L4168-4388](../src/main/java/picocli/CommandLine.java#L4168-L4388) |
| `public static final String NULL_VALUE = ArgSpec.NULL_VALUE;` | Special value that can be used in some annotation attributes to designate null. [src/main/java/picocli/CommandLine.java:L4175-4175](../src/main/java/picocli/CommandLine.java#L4175-L4175) |
| `String index() default "";` | Specify an index ("0", or "1", etc.) to pick which of the command line arguments should be assigned to this field. return: an index or range specifying which of the command line arguments should be assigned to this field [src/main/java/picocli/CommandLine.java:L4181-4181](../src/main/java/picocli/CommandLine.java#L4181-L4181) |
| `String[] description() default {};` | Description of the parameter(s), used when generating the usage documentation. return: the description of the parameter(s) [src/main/java/picocli/CommandLine.java:L4196-4196](../src/main/java/picocli/CommandLine.java#L4196-L4196) |
| `String arity() default "";` | Specifies the minimum number of required parameters and the maximum number of accepted parameters. return: the range of minimum and maximum parameters accepted by this command [src/main/java/picocli/CommandLine.java:L4209-4209](../src/main/java/picocli/CommandLine.java#L4209-L4209) |
| `String paramLabel() default "";` | Specify a paramLabel for the parameter to be used in the usage help message. return: name of the positional parameter used in the usage help message [src/main/java/picocli/CommandLine.java:L4224-4224](../src/main/java/picocli/CommandLine.java#L4224-L4224) |
| `boolean hideParamSyntax() default false;` | Returns whether usage syntax decorations around the paramLabel should be suppressed. [src/main/java/picocli/CommandLine.java:L4230-4230](../src/main/java/picocli/CommandLine.java#L4230-L4230) |
| `Class<?>[] type() default {};` | Optionally specify a type to control exactly what Class the positional parameter should be converted to. return: the type(s) to convert the raw String values [src/main/java/picocli/CommandLine.java:L4260-4260](../src/main/java/picocli/CommandLine.java#L4260-L4260) |
| `Class<? extends ITypeConverter<?>>[] converter() default {};` | Optionally specify one or more ITypeConverter classes to use to convert the command line argument into a strongly typed value (or key-value pair for map fields). return: the type converter(s) to use to convert String values to strongly typed values for this field [src/main/java/picocli/CommandLine.java:L4272-4272](../src/main/java/picocli/CommandLine.java#L4272-L4272) |
| `String split() default "";` | Specify a regular expression to use to split positional parameter values before applying them to the field. return: a regular expression to split operand values or "" if the value should not be split [src/main/java/picocli/CommandLine.java:L4281-4281](../src/main/java/picocli/CommandLine.java#L4281-L4281) |
| `String splitSynopsisLabel() default "";` | Specify a string to show the split option parameter values in usage [src/main/java/picocli/CommandLine.java:L4287-4287](../src/main/java/picocli/CommandLine.java#L4287-L4287) |
| `boolean hidden() default false;` | Set hidden=true if this parameter should not be included in the usage message. return: whether this parameter should be excluded from the usage message [src/main/java/picocli/CommandLine.java:L4293-4293](../src/main/java/picocli/CommandLine.java#L4293-L4293) |
| `String defaultValue() default "__no_default_value__";` | Returns the default value of this positional parameter, before splitting and type conversion. return: a String that (after type conversion) will be used as the value for this positional parameter if no value was specified on the command line [src/main/java/picocli/CommandLine.java:L4301-4301](../src/main/java/picocli/CommandLine.java#L4301-L4301) |
| `Help.Visibility showDefaultValue() default Help.Visibility.ON_DEMAND;` | Use this attribute to control for a specific positional parameter whether its default value should be shown in the usage help message. return: whether this positional parameter's default value should be shown in the usage help message [src/main/java/picocli/CommandLine.java:L4311-4311](../src/main/java/picocli/CommandLine.java#L4311-L4311) |
| `Class<? extends Iterable<String>> completionCandidates() default NoCompletionCandidates.class;` | Use this attribute to specify an Iterable class that generates completion candidates for this positional parameter. return: a class whose instances can iterate over the completion candidates for this positional parameter [src/main/java/picocli/CommandLine.java:L4323-4323](../src/main/java/picocli/CommandLine.java#L4323-L4323) |
| `boolean interactive() default false;` | Set interactive=true if this positional parameter will prompt the end user for a value (like a password). return: whether this positional parameter prompts the end user for a value to be entered on the command line [src/main/java/picocli/CommandLine.java:L4334-4334](../src/main/java/picocli/CommandLine.java#L4334-L4334) |
| `boolean echo() default false;` | Use this attribute to control whether user input for an interactive positional parameter is echoed to the console or not. return: whether the user input for an interactive positional parameter should be echoed to the console or not [src/main/java/picocli/CommandLine.java:L4342-4342](../src/main/java/picocli/CommandLine.java#L4342-L4342) |
| `String prompt() default "";` | Use this attribute to customize the text displayed to the end user for an interactive positional parameter when asking for user input. return: the text to display to the end user for an interactive positional parameter when asking for user input [src/main/java/picocli/CommandLine.java:L4351-4351](../src/main/java/picocli/CommandLine.java#L4351-L4351) |
| `String descriptionKey() default "";` | ResourceBundle key for this option. [src/main/java/picocli/CommandLine.java:L4359-4359](../src/main/java/picocli/CommandLine.java#L4359-L4359) |
| `ScopeType scope() default ScopeType.LOCAL;` | Determines on which command(s) this positional parameter exists: on this command only (the default), or whether this is a "global" parameter that is applied to this command and all subcommands, sub-subcommands, etc. [src/main/java/picocli/CommandLine.java:L4365-4365](../src/main/java/picocli/CommandLine.java#L4365-L4365) |
| `Class<? extends IParameterConsumer> parameterConsumer() default NullParameterConsumer.class;` | Optionally specify a custom IParameterConsumer to temporarily suspend picocli's parsing logic and process one or more command line arguments in a custom manner. [src/main/java/picocli/CommandLine.java:L4370-4370](../src/main/java/picocli/CommandLine.java#L4370-L4370) |
| `String mapFallbackValue() default ArgSpec.UNSPECIFIED;` | For positional parameters of type Map, setting the mapFallbackValue to any value allows end user to specify key-only parameters for this parameter. [src/main/java/picocli/CommandLine.java:L4382-4382](../src/main/java/picocli/CommandLine.java#L4382-L4382) |
| `Class<? extends IParameterPreprocessor> preprocessor() default NoOpParameterPreprocessor.class;` | Returns the preprocessor for this positional parameter. [src/main/java/picocli/CommandLine.java:L4387-4387](../src/main/java/picocli/CommandLine.java#L4387-L4387) |

**CommandLine.ParentCommand** — [src/main/java/picocli/CommandLine.java:L4421-4423](../src/main/java/picocli/CommandLine.java#L4421-L4423)

Fields annotated with @ParentCommand will be initialized with the parent command of the current subcommand.

| Declaration | Contract and source |
|---|---|
| `@Retention(RetentionPolicy.RUNTIME) @Target(ElementType.FIELD) public @interface ParentCommand` | Fields annotated with @ParentCommand will be initialized with the parent command of the current subcommand. [src/main/java/picocli/CommandLine.java:L4421-4423](../src/main/java/picocli/CommandLine.java#L4421-L4423) |

**CommandLine.Unmatched** — [src/main/java/picocli/CommandLine.java:L4431-4433](../src/main/java/picocli/CommandLine.java#L4431-L4433)

Fields annotated with @Unmatched will be initialized with the list of unmatched command line arguments, if any.

| Declaration | Contract and source |
|---|---|
| `@Retention(RetentionPolicy.RUNTIME) @Target(ElementType.FIELD) public @interface Unmatched` | Fields annotated with @Unmatched will be initialized with the list of unmatched command line arguments, if any. [src/main/java/picocli/CommandLine.java:L4431-4433](../src/main/java/picocli/CommandLine.java#L4431-L4433) |

**CommandLine.Mixin** — [src/main/java/picocli/CommandLine.java:L4469-4476](../src/main/java/picocli/CommandLine.java#L4469-L4476)

Fields annotated with @Mixin are "expanded" into the current command: @Option and @Parameters in the mixin class are added to the options and positional parameters of this command.

| Declaration | Contract and source |
|---|---|
| `@Retention(RetentionPolicy.RUNTIME) @Target({ElementType.FIELD, ElementType.PARAMETER}) public @interface Mixin` | Fields annotated with @Mixin are "expanded" into the current command: @Option and @Parameters in the mixin class are added to the options and positional parameters of this command. [src/main/java/picocli/CommandLine.java:L4469-4476](../src/main/java/picocli/CommandLine.java#L4469-L4476) |
| `String name() default "";` | Optionally specify a name that the mixin object can be retrieved with from the CommandSpec. return: a String to register the mixin object with, or an empty String if the name of the annotated field should be used [src/main/java/picocli/CommandLine.java:L4475-4475](../src/main/java/picocli/CommandLine.java#L4475-L4475) |

**CommandLine.Spec** — [src/main/java/picocli/CommandLine.java:L4490-4508](../src/main/java/picocli/CommandLine.java#L4490-L4508)

Fields annotated with @Spec will be initialized with the CommandSpec for the command the field is part of.

| Declaration | Contract and source |
|---|---|
| `@Retention(RetentionPolicy.RUNTIME) @Target({ElementType.FIELD, ElementType.METHOD}) public @interface Spec` | Fields annotated with @Spec will be initialized with the CommandSpec for the command the field is part of. [src/main/java/picocli/CommandLine.java:L4490-4508](../src/main/java/picocli/CommandLine.java#L4490-L4508) |

**CommandLine.Spec.Target** — [src/main/java/picocli/CommandLine.java:L4495-4501](../src/main/java/picocli/CommandLine.java#L4495-L4501)

Identifies what kind of CommandSpec should be injected.

| Declaration | Contract and source |
|---|---|
| `enum Target` | Identifies what kind of CommandSpec should be injected. [src/main/java/picocli/CommandLine.java:L4495-4501](../src/main/java/picocli/CommandLine.java#L4495-L4501) |
| `Target value() default Target.SELF;` | Whether to inject the CommandSpec of this command (the default) or the CommandSpec of the "mixee" command that receives the options and other command elements defined here. [src/main/java/picocli/CommandLine.java:L4507-4507](../src/main/java/picocli/CommandLine.java#L4507-L4507) |

**CommandLine.Command** — [src/main/java/picocli/CommandLine.java:L4545-4892](../src/main/java/picocli/CommandLine.java#L4545-L4892)

Annotate your class with @Command when you want more control over the format of the generated help message.

| Declaration | Contract and source |
|---|---|
| `@Retention(RetentionPolicy.RUNTIME) @Target({ElementType.TYPE, ElementType.LOCAL_VARIABLE, ElementType.FIELD, ElementType.PACKAGE, ElementType.METHOD}) public @interface Command` | Annotate your class with @Command when you want more control over the format of the generated help message. [src/main/java/picocli/CommandLine.java:L4545-4892](../src/main/java/picocli/CommandLine.java#L4545-L4892) |
| `String name() default CommandSpec.DEFAULT_COMMAND_NAME;` | Program name to show in the synopsis. return: the program name to show in the synopsis [src/main/java/picocli/CommandLine.java:L4554-4554](../src/main/java/picocli/CommandLine.java#L4554-L4554) |
| `String[] aliases() default {};` | Alternative command names by which this subcommand is recognized on the command line. return: one or more alternative command names [src/main/java/picocli/CommandLine.java:L4559-4559](../src/main/java/picocli/CommandLine.java#L4559-L4559) |
| `Class<?>[] subcommands() default {};` | A list of classes to instantiate and register as subcommands. return: the declaratively registered subcommands of this command, or an empty array if none [src/main/java/picocli/CommandLine.java:L4593-4593](../src/main/java/picocli/CommandLine.java#L4593-L4593) |
| `boolean subcommandsRepeatable() default false;` | Returns whether the subcommands of this command are repeatable, that is, whether such subcommands can occur multiple times and may be followed by sibling commands instead of only by child commands of the subcommand. [src/main/java/picocli/CommandLine.java:L4598-4598](../src/main/java/picocli/CommandLine.java#L4598-L4598) |
| `boolean addMethodSubcommands() default true;` | Specify whether methods annotated with @Command should be registered as subcommands of their enclosing @Command class. return: whether methods annotated with [src/main/java/picocli/CommandLine.java:L4630-4630](../src/main/java/picocli/CommandLine.java#L4630-L4630) |
| `String separator() default "=";` | String that separates options from option parameters. return: the string that separates options from option parameters, used both when parsing and when generating usage help [src/main/java/picocli/CommandLine.java:L4635-4635](../src/main/java/picocli/CommandLine.java#L4635-L4635) |
| `String[] version() default {};` | Version information for this command, to print to the console when the user specifies an option to request version help. return: a string or an array of strings with version information about this command (each string in the array is displayed on a separate line). [src/main/java/picocli/CommandLine.java:L4646-4646](../src/main/java/picocli/CommandLine.java#L4646-L4646) |
| `Class<? extends IVersionProvider> versionProvider() default NoVersionProvider.class;` | Class that can provide version information dynamically at runtime. return: a Class that can provide version information dynamically at runtime [src/main/java/picocli/CommandLine.java:L4652-4652](../src/main/java/picocli/CommandLine.java#L4652-L4652) |
| `boolean mixinStandardHelpOptions() default false;` | Adds the standard -h and --help usageHelp options and -V and --version versionHelp options to the options of this command. return: whether the auto-help mixin should be added to this command [src/main/java/picocli/CommandLine.java:L4665-4665](../src/main/java/picocli/CommandLine.java#L4665-L4665) |
| `boolean helpCommand() default false;` | Set this attribute to true if this subcommand is a help command, and required options and positional parameters of the parent command should not be validated. return: true if this subcommand is a help command and picocli should not check for missing required options and positional parameters on the parent command [src/main/java/picocli/CommandLine.java:L4674-4674](../src/main/java/picocli/CommandLine.java#L4674-L4674) |
| `String headerHeading() default "";` | Set the heading preceding the header section. return: the heading preceding the header section [src/main/java/picocli/CommandLine.java:L4681-4681](../src/main/java/picocli/CommandLine.java#L4681-L4681) |
| `String[] header() default {};` | Optional summary description of the command, shown before the synopsis. return: summary description of the command [src/main/java/picocli/CommandLine.java:L4688-4688](../src/main/java/picocli/CommandLine.java#L4688-L4688) |
| `String synopsisHeading() default "Usage: ";` | Set the heading preceding the synopsis text. return: the heading preceding the synopsis text [src/main/java/picocli/CommandLine.java:L4694-4694](../src/main/java/picocli/CommandLine.java#L4694-L4694) |
| `boolean abbreviateSynopsis() default false;` | Specify true to generate an abbreviated synopsis like " [OPTIONS] [PARAMETERS...] [COMMAND]". return: whether the synopsis should be abbreviated [src/main/java/picocli/CommandLine.java:L4701-4701](../src/main/java/picocli/CommandLine.java#L4701-L4701) |
| `String[] customSynopsis() default {};` | Specify one or more custom synopsis lines to display instead of an auto-generated synopsis. return: custom synopsis text to replace the auto-generated synopsis [src/main/java/picocli/CommandLine.java:L4707-4707](../src/main/java/picocli/CommandLine.java#L4707-L4707) |
| `String synopsisSubcommandLabel() default "[COMMAND]";` | Specify the String to show in the synopsis for the subcommands of this command. [src/main/java/picocli/CommandLine.java:L4714-4714](../src/main/java/picocli/CommandLine.java#L4714-L4714) |
| `String descriptionHeading() default "";` | Set the heading preceding the description section. return: the heading preceding the description section [src/main/java/picocli/CommandLine.java:L4720-4720](../src/main/java/picocli/CommandLine.java#L4720-L4720) |
| `String[] description() default {};` | Optional text to display between the synopsis line(s) and the list of options. return: description of this command [src/main/java/picocli/CommandLine.java:L4726-4726](../src/main/java/picocli/CommandLine.java#L4726-L4726) |
| `String parameterListHeading() default "";` | Set the heading preceding the parameters list. return: the heading preceding the parameters list [src/main/java/picocli/CommandLine.java:L4732-4732](../src/main/java/picocli/CommandLine.java#L4732-L4732) |
| `String optionListHeading() default "";` | Set the heading preceding the options list. return: the heading preceding the options list [src/main/java/picocli/CommandLine.java:L4738-4738](../src/main/java/picocli/CommandLine.java#L4738-L4738) |
| `boolean sortOptions() default true;` | Specify false to show Options in declaration order in the option list of the usage help message (or to sort options by their order index if set). return: whether options should be shown in alphabetic order. [src/main/java/picocli/CommandLine.java:L4744-4744](../src/main/java/picocli/CommandLine.java#L4744-L4744) |
| `boolean sortSynopsis() default true;` | Specify false to show options in declaration order in the synopsis of the usage help message (or to sort options by their order index if set). return: whether options in the synopsis should be shown in alphabetic order. [src/main/java/picocli/CommandLine.java:L4751-4751](../src/main/java/picocli/CommandLine.java#L4751-L4751) |
| `char requiredOptionMarker() default ' ';` | Prefix required options with this character in the options list. return: the character to show in the options list to mark required options [src/main/java/picocli/CommandLine.java:L4756-4756](../src/main/java/picocli/CommandLine.java#L4756-L4756) |
| `Class<? extends IDefaultValueProvider> defaultValueProvider() default NoDefaultProvider.class;` | Class that can provide default values dynamically at runtime. return: a Class that can provide default values dynamically at runtime [src/main/java/picocli/CommandLine.java:L4767-4767](../src/main/java/picocli/CommandLine.java#L4767-L4767) |
| `boolean showDefaultValues() default false;` | Specify true to show default values in the description column of the options list (except for boolean options). return: whether the default values for options and parameters should be shown in the description column [src/main/java/picocli/CommandLine.java:L4774-4774](../src/main/java/picocli/CommandLine.java#L4774-L4774) |
| `boolean showAtFileInUsageHelp() default false;` | Specify true to show a [@ ...] entry in the synopsis and parameter list of the usage help message. [src/main/java/picocli/CommandLine.java:L4780-4780](../src/main/java/picocli/CommandLine.java#L4780-L4780) |
| `boolean showEndOfOptionsDelimiterInUsageHelp() default false;` | Specify true to show a [--] "End of options" entry in the synopsis and option list of the usage help message. [src/main/java/picocli/CommandLine.java:L4785-4785](../src/main/java/picocli/CommandLine.java#L4785-L4785) |
| `String commandListHeading() default "Commands:%n";` | Set the heading preceding the subcommands list. return: the heading preceding the subcommands list [src/main/java/picocli/CommandLine.java:L4791-4791](../src/main/java/picocli/CommandLine.java#L4791-L4791) |
| `String footerHeading() default "";` | Set the heading preceding the footer section. return: the heading preceding the footer section [src/main/java/picocli/CommandLine.java:L4797-4797](../src/main/java/picocli/CommandLine.java#L4797-L4797) |
| `String[] footer() default {};` | Optional text to display after the list of options. return: text to display after the list of options [src/main/java/picocli/CommandLine.java:L4803-4803](../src/main/java/picocli/CommandLine.java#L4803-L4803) |
| `boolean hidden() default false;` | Set hidden=true if this command should not be included in the list of commands in the usage help of the parent command. return: whether this command should be excluded from the usage message [src/main/java/picocli/CommandLine.java:L4810-4810](../src/main/java/picocli/CommandLine.java#L4810-L4810) |
| `String resourceBundle() default "";` | Set the base name of the ResourceBundle to find option and positional parameters descriptions, as well as usage help message sections and section headings. return: the base name of the ResourceBundle for usage help strings [src/main/java/picocli/CommandLine.java:L4821-4821](../src/main/java/picocli/CommandLine.java#L4821-L4821) |
| `int usageHelpWidth() default 80;` | Set the usage help message width. [src/main/java/picocli/CommandLine.java:L4827-4827](../src/main/java/picocli/CommandLine.java#L4827-L4827) |
| `boolean usageHelpAutoWidth() default false;` | If true, picocli will attempt to detect the terminal width and adjust the usage help message accordingly. [src/main/java/picocli/CommandLine.java:L4835-4835](../src/main/java/picocli/CommandLine.java#L4835-L4835) |
| `int exitCodeOnSuccess() default ExitCode.OK;` | Exit code for successful termination. [src/main/java/picocli/CommandLine.java:L4840-4840](../src/main/java/picocli/CommandLine.java#L4840-L4840) |
| `int exitCodeOnUsageHelp() default ExitCode.OK;` | Exit code for successful termination after printing usage help on user request. [src/main/java/picocli/CommandLine.java:L4845-4845](../src/main/java/picocli/CommandLine.java#L4845-L4845) |
| `int exitCodeOnVersionHelp() default ExitCode.OK;` | Exit code for successful termination after printing version help on user request. [src/main/java/picocli/CommandLine.java:L4850-4850](../src/main/java/picocli/CommandLine.java#L4850-L4850) |
| `int exitCodeOnInvalidInput() default ExitCode.USAGE;` | Exit code for command line usage error. [src/main/java/picocli/CommandLine.java:L4855-4855](../src/main/java/picocli/CommandLine.java#L4855-L4855) |
| `int exitCodeOnExecutionException() default ExitCode.SOFTWARE;` | Exit code signifying that an exception occurred when invoking the Runnable, Callable or Method user object of a command. [src/main/java/picocli/CommandLine.java:L4861-4861](../src/main/java/picocli/CommandLine.java#L4861-L4861) |
| `String exitCodeListHeading() default "";` | Set the heading preceding the exit codes section, may contain "%n" line separators. [src/main/java/picocli/CommandLine.java:L4866-4866](../src/main/java/picocli/CommandLine.java#L4866-L4866) |
| `String[] exitCodeList() default {};` | Set the values to be displayed in the exit codes section as a list of "key:value" pairs: keys are exit codes, values are descriptions. [src/main/java/picocli/CommandLine.java:L4878-4878](../src/main/java/picocli/CommandLine.java#L4878-L4878) |
| `ScopeType scope() default ScopeType.LOCAL;` | Returns whether subcommands inherit their attributes from this parent command. [src/main/java/picocli/CommandLine.java:L4882-4882](../src/main/java/picocli/CommandLine.java#L4882-L4882) |
| `Class<? extends IModelTransformer> modelTransformer() default NoOpModelTransformer.class;` | Returns the model transformer for this command. [src/main/java/picocli/CommandLine.java:L4886-4886](../src/main/java/picocli/CommandLine.java#L4886-L4886) |
| `Class<? extends IParameterPreprocessor> preprocessor() default NoOpParameterPreprocessor.class;` | Returns the preprocessor for this command. [src/main/java/picocli/CommandLine.java:L4891-4891](../src/main/java/picocli/CommandLine.java#L4891-L4891) |

**CommandLine.ArgGroup** — [src/main/java/picocli/CommandLine.java:L4934-4966](../src/main/java/picocli/CommandLine.java#L4934-L4966)

A Command may define one or more ArgGroups: a group of options, positional parameters or a mixture of the two.

| Declaration | Contract and source |
|---|---|
| `@Retention(RetentionPolicy.RUNTIME) @Target({ElementType.FIELD, ElementType.METHOD, ElementType.PARAMETER}) public @interface ArgGroup` | A Command may define one or more ArgGroups: a group of options, positional parameters or a mixture of the two. [src/main/java/picocli/CommandLine.java:L4934-4966](../src/main/java/picocli/CommandLine.java#L4934-L4966) |
| `String heading() default "__no_heading__";` | The heading of this group, used when generating the usage documentation. [src/main/java/picocli/CommandLine.java:L4940-4940](../src/main/java/picocli/CommandLine.java#L4940-L4940) |
| `String headingKey() default "__no_heading_key__";` | ResourceBundle key for this group's usage help message section heading. [src/main/java/picocli/CommandLine.java:L4945-4945](../src/main/java/picocli/CommandLine.java#L4945-L4945) |
| `boolean exclusive() default true;` | Determines whether this is a mutually exclusive group; true by default. [src/main/java/picocli/CommandLine.java:L4948-4948](../src/main/java/picocli/CommandLine.java#L4948-L4948) |
| `String multiplicity() default "0..1";` | Determines how often this group can be specified on the command line; "0..1" (optional) by default. [src/main/java/picocli/CommandLine.java:L4954-4954](../src/main/java/picocli/CommandLine.java#L4954-L4954) |
| `boolean validate() default true;` | Determines whether picocli should validate the rules of this group (true by default). [src/main/java/picocli/CommandLine.java:L4961-4961](../src/main/java/picocli/CommandLine.java#L4961-L4961) |
| `int order() default -1;` | Determines the position in the options list in the usage help message at which this group should be shown. [src/main/java/picocli/CommandLine.java:L4965-4965](../src/main/java/picocli/CommandLine.java#L4965-L4965) |

**CommandLine.ITypeConverter** — [src/main/java/picocli/CommandLine.java:L5005-5020](../src/main/java/picocli/CommandLine.java#L5005-L5020)

When parsing command line arguments and initializing fields annotated with @Option or @Parameters, String values can be converted to any type for which a ITypeConverter is registered.

| Declaration | Contract and source |
|---|---|
| `public interface ITypeConverter<K>` | When parsing command line arguments and initializing fields annotated with @Option or @Parameters, String values can be converted to any type for which a ITypeConverter is registered. param: the type of the object that is the result of the conversion [src/main/java/picocli/CommandLine.java:L5005-5020](../src/main/java/picocli/CommandLine.java#L5005-L5020) |
| `K convert(String value) throws Exception;` | Converts the specified command line argument value to some domain object. param: value the command line argument String value; return: the resulting domain object; throws: Exception an exception detailing what went wrong during the conversion. Any exception thrown from this method will be caught and shown to the end user. An example error message shown to the end user could look something like this: Invalid value for option '--some-option': cannot convert 'xxxinvalidinput' to SomeType (java.lang.IllegalArgumentException: Invalid format: must be 'x:y:z' but was 'xxxinvalidinput'); throws: TypeConversionException throw this exception to have more control over the error message that is shown to the end user when type conversion fails. An example message shown to the user could look like this: Invalid value for option '--some-option': Invalid format: must be 'x:y:z' but was 'xxxinvalidinput' [src/main/java/picocli/CommandLine.java:L5019-5019](../src/main/java/picocli/CommandLine.java#L5019-L5019) |

**CommandLine.IVersionProvider** — [src/main/java/picocli/CommandLine.java:L5026-5033](../src/main/java/picocli/CommandLine.java#L5026-L5033)

Provides version information for a command.

| Declaration | Contract and source |
|---|---|
| `public interface IVersionProvider` | Provides version information for a command. [src/main/java/picocli/CommandLine.java:L5026-5033](../src/main/java/picocli/CommandLine.java#L5026-L5033) |
| `String[] getVersion() throws Exception;` | Returns version information for a command. return: version information (each string in the array is displayed on a separate line); throws: Exception an exception detailing what went wrong when obtaining version information [src/main/java/picocli/CommandLine.java:L5032-5032](../src/main/java/picocli/CommandLine.java#L5032-L5032) |

**CommandLine.UseDefaultConverter** — [src/main/java/picocli/CommandLine.java:L5048-5054](../src/main/java/picocli/CommandLine.java#L5048-L5054)

Converter that can be used to signal to picocli that it should use the default converter.

| Declaration | Contract and source |
|---|---|
| `public static final class UseDefaultConverter implements ITypeConverter<Object>` | Converter that can be used to signal to picocli that it should use the default converter. [src/main/java/picocli/CommandLine.java:L5048-5054](../src/main/java/picocli/CommandLine.java#L5048-L5054) |
| `public Object convert(String value) throws Exception` | Always throws UnsupportedOperationException. throws: UnsupportedOperationException always [src/main/java/picocli/CommandLine.java:L5051-5053](../src/main/java/picocli/CommandLine.java#L5051-L5053) |

**CommandLine.IModelTransformer** — [src/main/java/picocli/CommandLine.java:L5071-5087](../src/main/java/picocli/CommandLine.java#L5071-L5087)

Provides a way to modify how the command model is built.

| Declaration | Contract and source |
|---|---|
| `public interface IModelTransformer` | Provides a way to modify how the command model is built. [src/main/java/picocli/CommandLine.java:L5071-5087](../src/main/java/picocli/CommandLine.java#L5071-L5087) |
| `CommandSpec transform(CommandSpec commandSpec);` | Given an original CommandSpec, return the object that should be used instead. return: the CommandSpec to use instead of the specified one [src/main/java/picocli/CommandLine.java:L5086-5086](../src/main/java/picocli/CommandLine.java#L5086-L5086) |

**CommandLine.IDefaultValueProvider** — [src/main/java/picocli/CommandLine.java:L5097-5109](../src/main/java/picocli/CommandLine.java#L5097-L5109)

Provides default value for a command.

| Declaration | Contract and source |
|---|---|
| `public interface IDefaultValueProvider` | Provides default value for a command. [src/main/java/picocli/CommandLine.java:L5097-5109](../src/main/java/picocli/CommandLine.java#L5097-L5109) |
| `String defaultValue(ArgSpec argSpec) throws Exception;` | Returns the default value for an option or positional parameter or null. param: argSpec the option or positional parameter, never null; return: the default value for the option or positional parameter, or null if this provider has no default value for the specified option or positional parameter; throws: Exception when there was a problem obtaining the default value [src/main/java/picocli/CommandLine.java:L5108-5108](../src/main/java/picocli/CommandLine.java#L5108-L5108) |

**CommandLine.IParameterConsumer** — [src/main/java/picocli/CommandLine.java:L5148-5174](../src/main/java/picocli/CommandLine.java#L5148-L5174)

Options or positional parameters can be assigned a IParameterConsumer that implements custom logic to process the parameters for this option or this position.

| Declaration | Contract and source |
|---|---|
| `public interface IParameterConsumer` | Options or positional parameters can be assigned a IParameterConsumer that implements custom logic to process the parameters for this option or this position. [src/main/java/picocli/CommandLine.java:L5148-5174](../src/main/java/picocli/CommandLine.java#L5148-L5174) |
| `void consumeParameters(Stack<String> args, ArgSpec argSpec, CommandSpec commandSpec);` | Consumes as many of the specified command line arguments as needed by popping them off the specified Stack. param: args the command line arguments; param: argSpec the option or positional parameter for which to consume command line arguments; param: commandSpec the command that the option or positional parameter belongs to; throws: ParameterException if the user input is invalid [src/main/java/picocli/CommandLine.java:L5173-5173](../src/main/java/picocli/CommandLine.java#L5173-L5173) |

**CommandLine.IParameterPreprocessor** — [src/main/java/picocli/CommandLine.java:L5222-5296](../src/main/java/picocli/CommandLine.java#L5222-L5296)

Options, positional parameters and commands can be assigned a IParameterPreprocessor that implements custom logic to preprocess the parameters for this option, position or command.

| Declaration | Contract and source |
|---|---|
| `public interface IParameterPreprocessor` | Options, positional parameters and commands can be assigned a IParameterPreprocessor that implements custom logic to preprocess the parameters for this option, position or command. [src/main/java/picocli/CommandLine.java:L5222-5296](../src/main/java/picocli/CommandLine.java#L5222-L5296) |
| `boolean preprocess(Stack<String> args, CommandSpec commandSpec, ArgSpec argSpec, Map<String, Object> info);` | Called when either the command, option or positional parameter that has this preprocessor configured was recognized by the picocli parser. param: args the remaining command line arguments that follow the matched argument (the matched argument is not on the stack anymore); param: commandSpec the command or subcommand that was matched (if the specified argSpec is null), or the command that the matched option or positional parameter belongs to; param: argSpec the option or positional parameter for which to pre-process command line arguments (may be null when this method is called for a subcommand that was matched); param: info a map containing additional information on the current parser state, including whether the option parameter was attached to the option name with a '=' separator, whether quotes have already been stripped off the option, etc. Implementations may modify this map to communicate back to the picocli parser. Supported values: Supported values in the info Map key valid values type separator '' (empty string): attached without separator, ' ' (space): not attached, (any other string): option name was attached to option param with specified separator java.lang.String negated true: the option or positional parameter is a negated option/parameter, false: the option or positional parameter is not a negated option/parameter java.lang.Boolean unquoted true: quotes surrounding the value have already been stripped off, false: quotes surrounding the value have not yet been stripped off java.lang.Boolean versionHelpRequested true: version help was requested, false: version help was not requested java.lang.Boolean usageHelpRequested true: usage help was requested, false: usage help was not requested java.lang.Boolean; return: true if the preprocessor consumed the parameter and picocli should skip further processing of the stack for this option or positional parameter; false if picocli should continue processing the stack for this option or positional parameter; throws: ParameterException if the user input is invalid [src/main/java/picocli/CommandLine.java:L5295-5295](../src/main/java/picocli/CommandLine.java#L5295-L5295) |

**CommandLine.INegatableOptionTransformer** — [src/main/java/picocli/CommandLine.java:L5316-5330](../src/main/java/picocli/CommandLine.java#L5316-L5330)

Determines the option name transformation of negatable boolean options.

| Declaration | Contract and source |
|---|---|
| `public interface INegatableOptionTransformer` | Determines the option name transformation of negatable boolean options. [src/main/java/picocli/CommandLine.java:L5316-5330](../src/main/java/picocli/CommandLine.java#L5316-L5330) |
| `String makeNegative(String optionName, CommandSpec cmd);` | Returns the negative form of the specified option name for the parser to recognize when parsing command line arguments. param: optionName the option name to create a negative form for, for example --force; param: cmd the command that the option is part of; return: the negative form of the specified option name, for example --no-force [src/main/java/picocli/CommandLine.java:L5322-5322](../src/main/java/picocli/CommandLine.java#L5322-L5322) |
| `String makeSynopsis(String optionName, CommandSpec cmd);` | Returns the documentation string to show in the synopsis and usage help message for the specified option. param: optionName the option name to create a documentation string for, for example --force, or -XX:+; param: cmd the command that the option is part of; return: the documentation string for the negatable option, for example --[no-]force, or -XX:(+\|-) [src/main/java/picocli/CommandLine.java:L5329-5329](../src/main/java/picocli/CommandLine.java#L5329-L5329) |

**CommandLine.RegexTransformer** — [src/main/java/picocli/CommandLine.java:L5342-5532](../src/main/java/picocli/CommandLine.java#L5342-L5532)

A regular expression-based option name transformation for negatable options.

| Declaration | Contract and source |
|---|---|
| `public static class RegexTransformer implements INegatableOptionTransformer` | A regular expression-based option name transformation for negatable options. [src/main/java/picocli/CommandLine.java:L5342-5532](../src/main/java/picocli/CommandLine.java#L5342-L5532) |
| `public static RegexTransformer createDefault()` | Returns the RegexTransformer used by default for negatable options. [src/main/java/picocli/CommandLine.java:L5387-5395](../src/main/java/picocli/CommandLine.java#L5387-L5395) |
| `public static RegexTransformer createCaseInsensitive()` | Returns the RegexTransformer for case-insensitive negatable options. [src/main/java/picocli/CommandLine.java:L5434-5442](../src/main/java/picocli/CommandLine.java#L5434-L5442) |
| `public String makeNegative(String optionName, CommandSpec cmd)` | {@inheritDoc} [src/main/java/picocli/CommandLine.java:L5445-5451](../src/main/java/picocli/CommandLine.java#L5445-L5451) |
| `public String makeSynopsis(String optionName, CommandSpec cmd)` | {@inheritDoc} [src/main/java/picocli/CommandLine.java:L5454-5460](../src/main/java/picocli/CommandLine.java#L5454-L5460) |
| `public String toString()` |  [src/main/java/picocli/CommandLine.java:L5462-5464](../src/main/java/picocli/CommandLine.java#L5462-L5464) |

**CommandLine.RegexTransformer.Builder** — [src/main/java/picocli/CommandLine.java:L5468-5531](../src/main/java/picocli/CommandLine.java#L5468-L5531)

Builder for creating RegexTransformer objects.

| Declaration | Contract and source |
|---|---|
| `public static class Builder` | Builder for creating RegexTransformer objects. [src/main/java/picocli/CommandLine.java:L5468-5531](../src/main/java/picocli/CommandLine.java#L5468-L5531) |
| `public Builder()` | Constructs an empty builder. [src/main/java/picocli/CommandLine.java:L5472-5472](../src/main/java/picocli/CommandLine.java#L5472-L5472) |
| `public Builder(RegexTransformer old)` | Constructs a builder populated with the values from the specified RegexTransformer. [src/main/java/picocli/CommandLine.java:L5474-5477](../src/main/java/picocli/CommandLine.java#L5474-L5477) |
| `public RegexTransformer.Builder addPattern(String regex, String negativeReplacement, String synopsisReplacement)` | Adds the specified negative replacement and synopsis replacement for the specified regular expression. param: regex regular expression to match an option name; param: negativeReplacement the replacement to use to generate a CommandLine.Model.CommandSpec) negative name when the option name matches; param: synopsisReplacement the replacement to use to generate a CommandLine.Model.CommandSpec) documentation string when the option name matches; return: this RegexTransformer for method chaining [src/main/java/picocli/CommandLine.java:L5508-5513](../src/main/java/picocli/CommandLine.java#L5508-L5513) |
| `public RegexTransformer.Builder removePattern(String regex)` | Removes the negative replacement and synopsis replacement for the specified regular expression. param: regex regular expression to remove; return: this RegexTransformer for method chaining [src/main/java/picocli/CommandLine.java:L5519-5528](../src/main/java/picocli/CommandLine.java#L5519-L5528) |
| `public RegexTransformer build()` |  [src/main/java/picocli/CommandLine.java:L5530-5530](../src/main/java/picocli/CommandLine.java#L5530-L5530) |

**CommandLine.IHelpFactory** — [src/main/java/picocli/CommandLine.java:L5538-5545](../src/main/java/picocli/CommandLine.java#L5538-L5545)

Creates the Help instance used to render the usage help message.

| Declaration | Contract and source |
|---|---|
| `public interface IHelpFactory` | Creates the Help instance used to render the usage help message. [src/main/java/picocli/CommandLine.java:L5538-5545](../src/main/java/picocli/CommandLine.java#L5538-L5545) |
| `Help create(CommandSpec commandSpec, Help.ColorScheme colorScheme);` | Returns a Help instance to assist in rendering the usage help message param: commandSpec the command to create usage help for; param: colorScheme the color scheme to use when rendering usage help; return: a Help instance [src/main/java/picocli/CommandLine.java:L5544-5544](../src/main/java/picocli/CommandLine.java#L5544-L5544) |

**CommandLine.IFactory** — [src/main/java/picocli/CommandLine.java:L5594-5603](../src/main/java/picocli/CommandLine.java#L5594-L5603)

Factory for instantiating classes that are registered declaratively with annotation attributes, like Command#subcommands(), Option#converter(), Parameters#converter() and Command#versionProvider().

| Declaration | Contract and source |
|---|---|
| `public interface IFactory` | Factory for instantiating classes that are registered declaratively with annotation attributes, like Command#subcommands(), Option#converter(), Parameters#converter() and Command#versionProvider(). [src/main/java/picocli/CommandLine.java:L5594-5603](../src/main/java/picocli/CommandLine.java#L5594-L5603) |
| `<K> K create(Class<K> cls) throws Exception;` | Returns an instance of the specified class. param: cls the class of the object to return; param: the type of the object to return; return: the instance; throws: Exception an exception detailing what went wrong when creating or obtaining the instance [src/main/java/picocli/CommandLine.java:L5602-5602](../src/main/java/picocli/CommandLine.java#L5602-L5602) |
| `public static IFactory defaultFactory()` | Returns the default IFactory implementation used if no factory was specified in the CommandLine constructor. [src/main/java/picocli/CommandLine.java:L5621-5621](../src/main/java/picocli/CommandLine.java#L5621-L5621) |

**CommandLine.Range** — [src/main/java/picocli/CommandLine.java:L5703-5963](../src/main/java/picocli/CommandLine.java#L5703-L5963)

Describes the number of parameters required and accepted by an option or a positional parameter.

| Declaration | Contract and source |
|---|---|
| `public static class Range implements Comparable<Range>` | Describes the number of parameters required and accepted by an option or a positional parameter. [src/main/java/picocli/CommandLine.java:L5703-5963](../src/main/java/picocli/CommandLine.java#L5703-L5963) |
| `@Deprecated public final int min;` | @deprecated use #min() instead deprecated: use #min() instead [src/main/java/picocli/CommandLine.java:L5705-5705](../src/main/java/picocli/CommandLine.java#L5705-L5705) |
| `@Deprecated public final int max;` | @deprecated use #max() instead deprecated: use #max() instead [src/main/java/picocli/CommandLine.java:L5707-5707](../src/main/java/picocli/CommandLine.java#L5707-L5707) |
| `@Deprecated public final boolean isVariable;` | @deprecated use #isVariable() instead deprecated: use #isVariable() instead [src/main/java/picocli/CommandLine.java:L5709-5709](../src/main/java/picocli/CommandLine.java#L5709-L5709) |
| `public Range(int min, int max, boolean variable, boolean unspecified, String originalValue)` | Constructs a new Range object with the specified parameters. param: min minimum number of required parameters; param: max maximum number of allowed parameters (or Integer.MAX_VALUE if variable); param: variable true if any number or parameters is allowed, false otherwise; param: unspecified true if no arity was specified on the option/parameter (value is based on type); param: originalValue the original value that was specified on the option or parameter [src/main/java/picocli/CommandLine.java:L5722-5737](../src/main/java/picocli/CommandLine.java#L5722-L5737) |
| `public static Range optionArity(Field field)` | Returns a new Range based on the Option#arity() annotation on the specified field, or the field type's default arity if no arity was specified. param: field the field whose Option annotation to inspect; return: a new Range based on the Option arity annotation on the specified field [src/main/java/picocli/CommandLine.java:L5742-5742](../src/main/java/picocli/CommandLine.java#L5742-L5742) |
| `public static Range parameterArity(Field field)` | Returns a new Range based on the Parameters#arity() annotation on the specified field, or the field type's default arity if no arity was specified. param: field the field whose Parameters annotation to inspect; return: a new Range based on the Parameters arity annotation on the specified field [src/main/java/picocli/CommandLine.java:L5752-5752](../src/main/java/picocli/CommandLine.java#L5752-L5752) |
| `public static Range parameterIndex(Field field)` | Returns a new Range based on the Parameters#index() annotation on the specified field. param: field the field whose Parameters annotation to inspect; return: a new Range based on the Parameters index annotation on the specified field [src/main/java/picocli/CommandLine.java:L5765-5765](../src/main/java/picocli/CommandLine.java#L5765-L5765) |
| `public static Range defaultArity(Field field)` | Returns the default arity Range: for interactive options/positional parameters, this is 0; for options this is effectively "0..1" for booleans and 1 for other types, for parameters booleans have arity 1, arrays or Collections have arity "0..*", and other types have arity 1. param: field the field whose default arity to return; return: a new Range indicating the default arity of the specified field [src/main/java/picocli/CommandLine.java:L5796-5796](../src/main/java/picocli/CommandLine.java#L5796-L5796) |
| `@Deprecated public static Range defaultArity(Class<?> type)` | Returns the default arity Range for options: booleans have arity 0, other types have arity 1. param: type the type whose default arity to return; return: a new Range indicating the default arity of the specified type; deprecated: use #defaultArity(Field) instead [src/main/java/picocli/CommandLine.java:L5814-5816](../src/main/java/picocli/CommandLine.java#L5814-L5816) |
| `public static Range valueOf(String range)` | Leniently parses the specified String as a Range value and return the result. param: range the value range string to parse; return: a new Range value [src/main/java/picocli/CommandLine.java:L5839-5858](../src/main/java/picocli/CommandLine.java#L5839-L5858) |
| `public Range min(int newMin)` | Returns a new Range object with the min value replaced by the specified value. param: newMin the min value of the returned Range object; return: a new Range object with the specified min value [src/main/java/picocli/CommandLine.java:L5871-5871](../src/main/java/picocli/CommandLine.java#L5871-L5871) |
| `public Range max(int newMax)` | Returns a new Range object with the max value replaced by the specified value. param: newMax the max value of the returned Range object; return: a new Range object with the specified max value [src/main/java/picocli/CommandLine.java:L5877-5877](../src/main/java/picocli/CommandLine.java#L5877-L5877) |
| `public Range unspecified(boolean unspecified)` | Returns a new Range object with the isUnspecified value replaced by the specified value. param: unspecified the unspecified value of the returned Range object; return: a new Range object with the specified unspecified value [src/main/java/picocli/CommandLine.java:L5882-5882](../src/main/java/picocli/CommandLine.java#L5882-L5882) |
| `public boolean isUnspecified()` | Returns true if this Range is a default value, false if the user specified this value. [src/main/java/picocli/CommandLine.java:L5885-5885](../src/main/java/picocli/CommandLine.java#L5885-L5885) |
| `public boolean isUnresolved()` | Returns true if this range contains a relative index like "1+", or variables that have not been expanded yet, false if this Range does not contain any variables or relative indices. [src/main/java/picocli/CommandLine.java:L5889-5889](../src/main/java/picocli/CommandLine.java#L5889-L5889) |
| `public boolean isRelative()` | Returns true if this Range contains a relative index like "1+", or false if this Range does not contain any relative indices. [src/main/java/picocli/CommandLine.java:L5893-5893](../src/main/java/picocli/CommandLine.java#L5893-L5893) |
| `public String originalValue()` | Returns the original String value that this range was constructed with. [src/main/java/picocli/CommandLine.java:L5904-5904](../src/main/java/picocli/CommandLine.java#L5904-L5904) |
| `public int min()` | Returns the lower bound of this range (inclusive). [src/main/java/picocli/CommandLine.java:L5907-5907](../src/main/java/picocli/CommandLine.java#L5907-L5907) |
| `public int max()` | Returns the upper bound of this range (inclusive), or Integer.MAX_VALUE if this range has no upper bound. [src/main/java/picocli/CommandLine.java:L5910-5910](../src/main/java/picocli/CommandLine.java#L5910-L5910) |
| `public boolean isVariable()` | Returns true if this range has no fixed upper bound. [src/main/java/picocli/CommandLine.java:L5913-5913](../src/main/java/picocli/CommandLine.java#L5913-L5913) |
| `public boolean contains(int value)` | Returns true if this Range includes the specified value, false otherwise. param: value the value to check; return: true if the specified value is not less than the minimum and not greater than the maximum of this Range [src/main/java/picocli/CommandLine.java:L5920-5920](../src/main/java/picocli/CommandLine.java#L5920-L5920) |
| `public boolean equals(Object object)` |  [src/main/java/picocli/CommandLine.java:L5922-5926](../src/main/java/picocli/CommandLine.java#L5922-L5926) |
| `public int hashCode()` |  [src/main/java/picocli/CommandLine.java:L5927-5929](../src/main/java/picocli/CommandLine.java#L5927-L5929) |
| `public String toString()` |  [src/main/java/picocli/CommandLine.java:L5930-5937](../src/main/java/picocli/CommandLine.java#L5930-L5937) |
| `public int compareTo(Range other)` |  [src/main/java/picocli/CommandLine.java:L5943-5957](../src/main/java/picocli/CommandLine.java#L5943-L5957) |

**CommandLine.Model** — [src/main/java/picocli/CommandLine.java:L5998-12489](../src/main/java/picocli/CommandLine.java#L5998-L12489)

This class provides a namespace for classes and interfaces that model concepts and attributes of command line interfaces in picocli.

| Declaration | Contract and source |
|---|---|
| `public static final class Model` | This class provides a namespace for classes and interfaces that model concepts and attributes of command line interfaces in picocli. [src/main/java/picocli/CommandLine.java:L5998-12489](../src/main/java/picocli/CommandLine.java#L5998-L12489) |

**CommandLine.Model.IScope** — [src/main/java/picocli/CommandLine.java:L6007-6007](../src/main/java/picocli/CommandLine.java#L6007-L6007)

The scope of a getter/setter binding is the context where the current value should be gotten from or set to.

| Declaration | Contract and source |
|---|---|
| `public interface IScope extends IGetter, ISetter` | The scope of a getter/setter binding is the context where the current value should be gotten from or set to. [src/main/java/picocli/CommandLine.java:L6007-6007](../src/main/java/picocli/CommandLine.java#L6007-L6007) |

**CommandLine.Model.IScoped** — [src/main/java/picocli/CommandLine.java:L6012-6017](../src/main/java/picocli/CommandLine.java#L6012-L6017)

This interface provides access to an IScope instance.

| Declaration | Contract and source |
|---|---|
| `public interface IScoped` | This interface provides access to an IScope instance. [src/main/java/picocli/CommandLine.java:L6012-6017](../src/main/java/picocli/CommandLine.java#L6012-L6017) |
| `IScope getScope();` | Get the IScope instance. return: IScope instance [src/main/java/picocli/CommandLine.java:L6016-6016](../src/main/java/picocli/CommandLine.java#L6016-L6016) |

**CommandLine.Model.IGetter** — [src/main/java/picocli/CommandLine.java:L6024-6030](../src/main/java/picocli/CommandLine.java#L6024-L6030)

Customizable getter for obtaining the current value of an option or positional parameter.

| Declaration | Contract and source |
|---|---|
| `public interface IGetter` | Customizable getter for obtaining the current value of an option or positional parameter. [src/main/java/picocli/CommandLine.java:L6024-6030](../src/main/java/picocli/CommandLine.java#L6024-L6030) |
| `<T> T get() throws Exception;` | Returns the current value of the binding. throws: PicocliException if a problem occurred while obtaining the current value; throws: Exception internally, picocli call sites will catch any exceptions thrown from here and rethrow them wrapped in a PicocliException [src/main/java/picocli/CommandLine.java:L6029-6029](../src/main/java/picocli/CommandLine.java#L6029-L6029) |

**CommandLine.Model.ISetter** — [src/main/java/picocli/CommandLine.java:L6036-6045](../src/main/java/picocli/CommandLine.java#L6036-L6045)

Customizable setter for modifying the value of an option or positional parameter.

| Declaration | Contract and source |
|---|---|
| `public interface ISetter` | Customizable setter for modifying the value of an option or positional parameter. [src/main/java/picocli/CommandLine.java:L6036-6045](../src/main/java/picocli/CommandLine.java#L6036-L6045) |
| `<T> T set(T value) throws Exception;` | Sets the new value of the option or positional parameter. param: value the new value of the option or positional parameter; param: type of the value; return: the previous value of the binding (if supported by this binding); throws: PicocliException if a problem occurred while setting the new value; throws: Exception internally, picocli call sites will catch any exceptions thrown from here and rethrow them wrapped in a PicocliException [src/main/java/picocli/CommandLine.java:L6044-6044](../src/main/java/picocli/CommandLine.java#L6044-L6044) |

**CommandLine.Model.CommandSpec** — [src/main/java/picocli/CommandLine.java:L6251-7583](../src/main/java/picocli/CommandLine.java#L6251-L7583)

The CommandSpec class models a command specification, including the options, positional parameters and subcommands supported by the command, as well as attributes for the version help message and the usage help message of the command.

| Declaration | Contract and source |
|---|---|
| `public static class CommandSpec` | The CommandSpec class models a command specification, including the options, positional parameters and subcommands supported by the command, as well as attributes for the version help message and the usage help message of the command. [src/main/java/picocli/CommandLine.java:L6251-7583](../src/main/java/picocli/CommandLine.java#L6251-L7583) |
| `public static final String DEFAULT_COMMAND_NAME = "<main class>";` | Constant String holding the default program name: " " . [src/main/java/picocli/CommandLine.java:L6254-6254](../src/main/java/picocli/CommandLine.java#L6254-L6254) |
| `public static CommandSpec create()` | Creates and returns a new CommandSpec without any associated user object. [src/main/java/picocli/CommandLine.java:L6369-6369](../src/main/java/picocli/CommandLine.java#L6369-L6369) |
| `public static CommandSpec wrapWithoutInspection(Object userObject)` | Creates and returns a new CommandSpec with the specified associated user object. param: userObject the associated user object. May be any object, may be null. [src/main/java/picocli/CommandLine.java:L6375-6375](../src/main/java/picocli/CommandLine.java#L6375-L6375) |
| `public static CommandSpec wrapWithoutInspection(Object userObject, IFactory factory)` | Creates and returns a new CommandSpec with the specified associated user object. param: userObject the associated user object. May be any object, may be null.; param: factory the factory used to create instances of subcommands, converters, etc., that are registered declaratively with annotation attributes [src/main/java/picocli/CommandLine.java:L6383-6383](../src/main/java/picocli/CommandLine.java#L6383-L6383) |
| `public static CommandSpec forAnnotatedObject(Object userObject)` | Creates and returns a new CommandSpec initialized from the specified associated user object. param: userObject the user object annotated with Command, Option and/or Parameters annotations.; throws: InitializationException if the specified object has no picocli annotations or has invalid annotations [src/main/java/picocli/CommandLine.java:L6390-6390](../src/main/java/picocli/CommandLine.java#L6390-L6390) |
| `public static CommandSpec forAnnotatedObject(Object userObject, IFactory factory)` | Creates and returns a new CommandSpec initialized from the specified associated user object. param: userObject the user object annotated with Command, Option and/or Parameters annotations.; param: factory the factory used to create instances of subcommands, converters, etc., that are registered declaratively with annotation attributes; throws: InitializationException if the specified object has no picocli annotations or has invalid annotations [src/main/java/picocli/CommandLine.java:L6398-6398](../src/main/java/picocli/CommandLine.java#L6398-L6398) |
| `public static CommandSpec forAnnotatedObjectLenient(Object userObject)` | Creates and returns a new CommandSpec initialized from the specified associated user object. param: userObject the user object annotated with Command, Option and/or Parameters annotations.; throws: InitializationException if the specified object has invalid annotations [src/main/java/picocli/CommandLine.java:L6405-6405](../src/main/java/picocli/CommandLine.java#L6405-L6405) |
| `public static CommandSpec forAnnotatedObjectLenient(Object userObject, IFactory factory)` | Creates and returns a new CommandSpec initialized from the specified associated user object. param: userObject the user object annotated with Command, Option and/or Parameters annotations.; param: factory the factory used to create instances of subcommands, converters, etc., that are registered declaratively with annotation attributes; throws: InitializationException if the specified object has invalid annotations [src/main/java/picocli/CommandLine.java:L6413-6413](../src/main/java/picocli/CommandLine.java#L6413-L6413) |
| `public Object userObject()` | Returns the user object associated with this command. [src/main/java/picocli/CommandLine.java:L6447-6447](../src/main/java/picocli/CommandLine.java#L6447-L6447) |
| `public CommandLine commandLine()` | Returns the CommandLine constructed with this CommandSpec model. [src/main/java/picocli/CommandLine.java:L6450-6450](../src/main/java/picocli/CommandLine.java#L6450-L6450) |
| `public ParserSpec parser()` | Returns the parser specification for this command. [src/main/java/picocli/CommandLine.java:L6465-6465](../src/main/java/picocli/CommandLine.java#L6465-L6465) |
| `public CommandSpec parser(ParserSpec settings)` | Initializes the parser specification for this command from the specified settings and returns this commandSpec. [src/main/java/picocli/CommandLine.java:L6467-6467](../src/main/java/picocli/CommandLine.java#L6467-L6467) |
| `public UsageMessageSpec usageMessage()` | Returns the usage help message specification for this command. [src/main/java/picocli/CommandLine.java:L6470-6470](../src/main/java/picocli/CommandLine.java#L6470-L6470) |
| `public CommandSpec usageMessage(UsageMessageSpec settings)` | Initializes the usageMessage specification for this command from the specified settings and returns this commandSpec. [src/main/java/picocli/CommandLine.java:L6472-6472](../src/main/java/picocli/CommandLine.java#L6472-L6472) |
| `public boolean subcommandsCaseInsensitive()` | Returns whether the subcommands are case-insensitive. [src/main/java/picocli/CommandLine.java:L6476-6476](../src/main/java/picocli/CommandLine.java#L6476-L6476) |
| `public CommandSpec subcommandsCaseInsensitive(boolean caseInsensitiveSubcommands)` | Sets the case-insensitivity of subcommands. [src/main/java/picocli/CommandLine.java:L6479-6484](../src/main/java/picocli/CommandLine.java#L6479-L6484) |
| `public boolean optionsCaseInsensitive()` | Returns whether the options are case-insensitive. [src/main/java/picocli/CommandLine.java:L6488-6488](../src/main/java/picocli/CommandLine.java#L6488-L6488) |
| `public CommandSpec optionsCaseInsensitive(boolean caseInsensitiveOptions)` | Sets the case-insensitivity of options. [src/main/java/picocli/CommandLine.java:L6494-6505](../src/main/java/picocli/CommandLine.java#L6494-L6505) |
| `public String resourceBundleBaseName()` | Returns the resource bundle base name for this command. return: the resource bundle base name from the UsageMessageSpec#messages() [src/main/java/picocli/CommandLine.java:L6510-6510](../src/main/java/picocli/CommandLine.java#L6510-L6510) |
| `public CommandSpec resourceBundleBaseName(String resourceBundleBaseName)` | Initializes the resource bundle for this command: sets the UsageMessageSpec.messages to a Messages object created from this command spec and the specified bundle, and then sets the ArgSpec.messages of all options and positional parameters in this command to the same Messages instance. param: resourceBundleBaseName the base name of the ResourceBundle to set, may be null; return: this commandSpec [src/main/java/picocli/CommandLine.java:L6520-6524](../src/main/java/picocli/CommandLine.java#L6520-L6524) |
| `public ResourceBundle resourceBundle()` | Returns the resource bundle for this command. return: the resource bundle from the UsageMessageSpec#messages() [src/main/java/picocli/CommandLine.java:L6528-6528](../src/main/java/picocli/CommandLine.java#L6528-L6528) |
| `public CommandSpec resourceBundle(ResourceBundle bundle)` | Initializes the resource bundle for this command: sets the UsageMessageSpec.messages to a Messages object created from this command spec and the specified bundle, and then sets the ArgSpec.messages of all options and positional parameters in this command to the same Messages instance. param: bundle the ResourceBundle to set, may be null; return: this commandSpec [src/main/java/picocli/CommandLine.java:L6537-6540](../src/main/java/picocli/CommandLine.java#L6537-L6540) |
| `public Map<String, CommandLine> subcommands()` | Returns a read-only view of the subcommand map. [src/main/java/picocli/CommandLine.java:L6552-6552](../src/main/java/picocli/CommandLine.java#L6552-L6552) |
| `public CommandSpec addSubcommand(String name, CommandSpec subcommand)` | Adds the specified subcommand with the specified name. param: name subcommand name - the preferred subcommand name to register the subcommand under. If null, the name of the specified subcommand is used; if this is also null, the first alias is used. When this String is encountered in the command line arguments, the subcommand is invoked.; param: subcommand describes the subcommand to envoke when the name is encountered on the command line; return: this CommandSpec object for method chaining; throws: InitializationException if the specified name is null, and no alternative name could be found, or if another subcommand was already registered under the same name, or if one of the aliases of the specified subcommand was already used by another subcommand. [src/main/java/picocli/CommandLine.java:L6566-6568](../src/main/java/picocli/CommandLine.java#L6566-L6568) |
| `public CommandSpec addSubcommand(String name, CommandLine subCommandLine)` | Adds the specified subcommand with the specified name. param: name subcommand name - the preferred subcommand name to register the subcommand under. If null, the name of the specified subcommand is used; if this is also null, the first alias is used. When this String is encountered in the command line arguments, the subcommand is invoked.; param: subCommandLine the subcommand to envoke when the name is encountered on the command line; return: this CommandSpec object for method chaining; throws: InitializationException if the specified name is null, and no alternative name could be found, or if another subcommand was already registered under the same name, or if one of the aliases of the specified subcommand was already used by another subcommand. [src/main/java/picocli/CommandLine.java:L6582-6613](../src/main/java/picocli/CommandLine.java#L6582-L6613) |
| `public CommandLine removeSubcommand(String name)` | Removes the subcommand with the specified name or alias from this CommandSpec and returns the CommandLine instance that was associated with the specified name, or null of the specified name was not associated with a subcommand. param: name name or alias of the subcommand to remove; may be abbreviated or case-insensitive; return: the removed CommandLine instance or null [src/main/java/picocli/CommandLine.java:L6659-6680](../src/main/java/picocli/CommandLine.java#L6659-L6680) |
| `public boolean isAddMethodSubcommands()` | Returns whether method commands should be added as subcommands. [src/main/java/picocli/CommandLine.java:L6711-6711](../src/main/java/picocli/CommandLine.java#L6711-L6711) |
| `public CommandSpec setAddMethodSubcommands(Boolean addMethodSubcommands)` | Sets whether method commands should be added as subcommands. [src/main/java/picocli/CommandLine.java:L6714-6714](../src/main/java/picocli/CommandLine.java#L6714-L6714) |
| `public boolean interpolateVariables()` | Returns whether variables should be interpolated in String values. [src/main/java/picocli/CommandLine.java:L6718-6718](../src/main/java/picocli/CommandLine.java#L6718-L6718) |
| `public CommandSpec interpolateVariables(Boolean interpolate)` | Sets whether variables should be interpolated in String values. [src/main/java/picocli/CommandLine.java:L6721-6721](../src/main/java/picocli/CommandLine.java#L6721-L6721) |
| `public CommandSpec addMethodSubcommands()` | Reflects on the class of the user object and registers any command methods (class methods annotated with @Command) as subcommands. return: this CommandSpec object for method chaining [src/main/java/picocli/CommandLine.java:L6731-6731](../src/main/java/picocli/CommandLine.java#L6731-L6731) |
| `public CommandSpec addMethodSubcommands(IFactory factory)` | Reflects on the class of the user object and registers any command methods (class methods annotated with @Command) as subcommands. param: factory the factory used to create instances of subcommands, converters, etc., that are registered declaratively with annotation attributes; return: this CommandSpec object for method chaining [src/main/java/picocli/CommandLine.java:L6740-6749](../src/main/java/picocli/CommandLine.java#L6740-L6749) |
| `public CommandSpec parent()` | Returns the parent command of this subcommand, or null if this is a top-level command. [src/main/java/picocli/CommandLine.java:L6759-6759](../src/main/java/picocli/CommandLine.java#L6759-L6759) |
| `public CommandSpec root()` | Returns the root command: the top-level command of the hierarchy, never null. [src/main/java/picocli/CommandLine.java:L6763-6763](../src/main/java/picocli/CommandLine.java#L6763-L6763) |
| `public CommandSpec parent(CommandSpec parent)` | Sets the parent command of this subcommand. return: this CommandSpec for method chaining [src/main/java/picocli/CommandLine.java:L6767-6771](../src/main/java/picocli/CommandLine.java#L6767-L6771) |
| `public CommandSpec add(ArgSpec arg)` | Adds the specified option spec or positional parameter spec to the list of configured arguments to expect. param: arg the option spec or positional parameter spec to add; return: this CommandSpec for method chaining [src/main/java/picocli/CommandLine.java:L6776-6776](../src/main/java/picocli/CommandLine.java#L6776-L6776) |
| `public CommandSpec addOption(OptionSpec option)` | Adds the specified option spec to the list of configured arguments to expect. param: option the option spec to add; return: this CommandSpec for method chaining; throws: DuplicateOptionAnnotationsException if any of the names of the specified option is the same as the name of another option [src/main/java/picocli/CommandLine.java:L6786-6814](../src/main/java/picocli/CommandLine.java#L6786-L6814) |
| `public CommandSpec addPositional(PositionalParamSpec positional)` | Adds the specified positional parameter spec to the list of configured arguments to expect. param: positional the positional parameter spec to add; return: this CommandSpec for method chaining [src/main/java/picocli/CommandLine.java:L6857-6872](../src/main/java/picocli/CommandLine.java#L6857-L6872) |
| `public CommandSpec remove(ArgSpec arg)` | (INCUBATING) Removes the specified option spec or positional parameter spec from the list of configured arguments to expect. param: arg the option spec or positional parameter spec to remove; return: this CommandSpec for method chaining; throws: UnsupportedOperationException if the specified ArgSpec is part of a ArgGroupSpec; throws: NoSuchElementException if the specified ArgSpec is not part of this CommandSpec [src/main/java/picocli/CommandLine.java:L6915-6934](../src/main/java/picocli/CommandLine.java#L6915-L6934) |
| `public CommandSpec addArgGroup(ArgGroupSpec group)` | Adds the specified argument group to the groups in this command. param: group the group spec to add; return: this CommandSpec for method chaining; throws: InitializationException if the specified group or one of its ancestors has already been added [src/main/java/picocli/CommandLine.java:L6955-6957](../src/main/java/picocli/CommandLine.java#L6955-L6957) |
| `public CommandSpec addMixin(String name, CommandSpec mixin, IAnnotatedElement annotatedElement)` | Adds the specified mixin CommandSpec object to the map of mixins for this command. param: name the name that can be used to later retrieve the mixin; param: mixin the mixin whose options and positional parameters and other attributes to add to this command; param: annotatedElement the '@Mixin'-annotated program element; return: this CommandSpec for method chaining [src/main/java/picocli/CommandLine.java:L7019-7023](../src/main/java/picocli/CommandLine.java#L7019-L7023) |
| `public CommandSpec addMixin(String name, CommandSpec mixin)` | Adds the specified mixin CommandSpec object to the map of mixins for this command. param: name the name that can be used to later retrieve the mixin; param: mixin the mixin whose options and positional parameters and other attributes to add to this command; return: this CommandSpec for method chaining [src/main/java/picocli/CommandLine.java:L7029-7055](../src/main/java/picocli/CommandLine.java#L7029-L7055) |
| `public CommandSpec addUnmatchedArgsBinding(UnmatchedArgsBinding spec)` | Adds the specified UnmatchedArgsBinding to the list of model objects to capture unmatched arguments for this command. param: spec the unmatched arguments binding to capture unmatched arguments; return: this CommandSpec for method chaining [src/main/java/picocli/CommandLine.java:L7077-7077](../src/main/java/picocli/CommandLine.java#L7077-L7077) |
| `public CommandSpec addSpecElement(IAnnotatedElement spec)` | Adds the specified {@literal @Spec}-annotated program element to the list of elements for this command. return: this CommandSpec for method chaining [src/main/java/picocli/CommandLine.java:L7082-7082](../src/main/java/picocli/CommandLine.java#L7082-L7082) |
| `public CommandSpec addParentCommandElement(IAnnotatedElement spec)` | Adds the specified {@literal @ParentCommand}-annotated program element to the list of elements for this command. return: this CommandSpec for method chaining [src/main/java/picocli/CommandLine.java:L7086-7086](../src/main/java/picocli/CommandLine.java#L7086-L7086) |
| `public Map<String, CommandSpec> mixins()` | Returns a map of the mixin names to mixin CommandSpec objects configured for this command. return: an immutable map of mixins added to this command. [src/main/java/picocli/CommandLine.java:L7099-7099](../src/main/java/picocli/CommandLine.java#L7099-L7099) |
| `public Map<String, IAnnotatedElement> mixinAnnotatedElements()` | Returns a map of the mixin names to mixin IAnnotatedElement objects for this command. return: an immutable map of '@Mixin'-annotated elements added to this command. [src/main/java/picocli/CommandLine.java:L7105-7105](../src/main/java/picocli/CommandLine.java#L7105-L7105) |
| `public List<OptionSpec> options()` | Returns the list of options configured for this command. return: an immutable list of options that this command recognizes. [src/main/java/picocli/CommandLine.java:L7109-7109](../src/main/java/picocli/CommandLine.java#L7109-L7109) |
| `public List<PositionalParamSpec> positionalParameters()` | Returns the list of positional parameters configured for this command. return: an immutable list of positional parameters that this command recognizes. [src/main/java/picocli/CommandLine.java:L7113-7113](../src/main/java/picocli/CommandLine.java#L7113-L7113) |
| `public List<ArgGroupSpec> argGroups()` | Returns the argument groups in this command. return: an immutable list of groups of options and positional parameters in this command [src/main/java/picocli/CommandLine.java:L7118-7118](../src/main/java/picocli/CommandLine.java#L7118-L7118) |
| `public Map<String, OptionSpec> optionsMap()` | Returns a map of the option names to option spec objects configured for this command. return: an immutable map of options that this command recognizes. [src/main/java/picocli/CommandLine.java:L7122-7122](../src/main/java/picocli/CommandLine.java#L7122-L7122) |
| `public Map<String, OptionSpec> negatedOptionsMap()` | Returns a map of the negated option names to option spec objects configured for this command. return: an immutable map of negatable options that this command recognizes. [src/main/java/picocli/CommandLine.java:L7127-7127](../src/main/java/picocli/CommandLine.java#L7127-L7127) |
| `public Map<Character, OptionSpec> posixOptionsMap()` | Returns a map of the short (single character) option names to option spec objects configured for this command. return: an immutable map of options that this command recognizes. [src/main/java/picocli/CommandLine.java:L7131-7131](../src/main/java/picocli/CommandLine.java#L7131-L7131) |
| `public List<ArgSpec> requiredArgs()` | Returns the list of required options and positional parameters configured for this command. return: an immutable list of the required options and positional parameters for this command. [src/main/java/picocli/CommandLine.java:L7136-7136](../src/main/java/picocli/CommandLine.java#L7136-L7136) |
| `public List<UnmatchedArgsBinding> unmatchedArgsBindings()` | Returns the list of UnmatchedArgumentsBindings configured for this command; each UnmatchedArgsBinding captures the arguments that could not be matched to any options or positional parameters. [src/main/java/picocli/CommandLine.java:L7140-7140](../src/main/java/picocli/CommandLine.java#L7140-L7140) |
| `public List<IAnnotatedElement> specElements()` | Returns the list of program elements annotated with {@literal @Spec} configured for this command. [src/main/java/picocli/CommandLine.java:L7144-7144](../src/main/java/picocli/CommandLine.java#L7144-L7144) |
| `public List<IAnnotatedElement> parentCommandElements()` | Returns the list of program elements annotated with {@literal @ParentCommand} configured for this command. [src/main/java/picocli/CommandLine.java:L7147-7147](../src/main/java/picocli/CommandLine.java#L7147-L7147) |
| `public String name()` | Returns name of this command. [src/main/java/picocli/CommandLine.java:L7152-7152](../src/main/java/picocli/CommandLine.java#L7152-L7152) |
| `public String[] aliases()` | Returns the alias command names of this subcommand. [src/main/java/picocli/CommandLine.java:L7156-7156](../src/main/java/picocli/CommandLine.java#L7156-L7156) |
| `public Set<String> names()` | Returns all names of this command, including #name() and #aliases(). [src/main/java/picocli/CommandLine.java:L7160-7165](../src/main/java/picocli/CommandLine.java#L7160-L7165) |
| `public List<ArgSpec> args()` | Returns the list of all options and positional parameters configured for this command. return: an immutable list of all options and positional parameters for this command. [src/main/java/picocli/CommandLine.java:L7169-7169](../src/main/java/picocli/CommandLine.java#L7169-L7169) |
| `public String qualifiedName()` | Returns the String to use as the program name in the synopsis line of the help message: this command's name, preceded by the qualified name of the parent command, if any, separated by a space. return: #DEFAULT_COMMAND_NAME by default, initialized from Command#name() and the parent command if defined. [src/main/java/picocli/CommandLine.java:L7200-7200](../src/main/java/picocli/CommandLine.java#L7200-L7200) |
| `public String qualifiedName(String separator)` | Returns this command's fully qualified name, which is its name, preceded by the qualified name of the parent command, if this command has a parent command. return: #DEFAULT_COMMAND_NAME by default, initialized from Command#name() and the parent command if any.; param: separator the string to put between the names of the commands in the hierarchy [src/main/java/picocli/CommandLine.java:L7205-7209](../src/main/java/picocli/CommandLine.java#L7205-L7209) |
| `public String[] version()` | Returns version information for this command, to print to the console when the user specifies an option to request version help. return: the version strings generated by the version provider if one is set, otherwise the version literals [src/main/java/picocli/CommandLine.java:L7214-7224](../src/main/java/picocli/CommandLine.java#L7214-L7224) |
| `public IVersionProvider versionProvider()` | Returns the version provider for this command, to generate the #version() strings. return: the version provider or null if the version strings should be returned from the version literals. [src/main/java/picocli/CommandLine.java:L7228-7228](../src/main/java/picocli/CommandLine.java#L7228-L7228) |
| `public boolean helpCommand()` | Returns whether this subcommand is a help command, and required options and positional parameters of the parent command should not be validated. return: true if this subcommand is a help command and picocli should not check for missing required options and positional parameters on the parent command [src/main/java/picocli/CommandLine.java:L7235-7235](../src/main/java/picocli/CommandLine.java#L7235-L7235) |
| `public int exitCodeOnSuccess()` | Returns exit code for successful termination. [src/main/java/picocli/CommandLine.java:L7240-7240](../src/main/java/picocli/CommandLine.java#L7240-L7240) |
| `public int exitCodeOnUsageHelp()` | Returns exit code for successful termination after printing usage help on user request. [src/main/java/picocli/CommandLine.java:L7244-7244](../src/main/java/picocli/CommandLine.java#L7244-L7244) |
| `public int exitCodeOnVersionHelp()` | Returns exit code for successful termination after printing version help on user request. [src/main/java/picocli/CommandLine.java:L7248-7248](../src/main/java/picocli/CommandLine.java#L7248-L7248) |
| `public int exitCodeOnInvalidInput()` | Returns exit code for command line usage error. [src/main/java/picocli/CommandLine.java:L7252-7252](../src/main/java/picocli/CommandLine.java#L7252-L7252) |
| `public int exitCodeOnExecutionException()` | Returns exit code signifying that an exception occurred when invoking the Runnable, Callable or Method user object of a command. [src/main/java/picocli/CommandLine.java:L7257-7257](../src/main/java/picocli/CommandLine.java#L7257-L7257) |
| `public INegatableOptionTransformer negatableOptionTransformer()` | Returns the INegatableOptionTransformer used to create the negative form of negatable options. [src/main/java/picocli/CommandLine.java:L7261-7261](../src/main/java/picocli/CommandLine.java#L7261-L7261) |
| `public boolean mixinStandardHelpOptions()` | Returns true if the standard help options have been mixed in with this command, false otherwise. [src/main/java/picocli/CommandLine.java:L7264-7264](../src/main/java/picocli/CommandLine.java#L7264-L7264) |
| `public boolean subcommandsRepeatable()` | Returns whether the subcommands of this command are repeatable, that is, whether such subcommands can occur multiple times and may be followed by sibling commands instead of just child commands. [src/main/java/picocli/CommandLine.java:L7270-7270](../src/main/java/picocli/CommandLine.java#L7270-L7270) |
| `public String toString()` | Returns a string representation of this command, used in error messages and trace messages. [src/main/java/picocli/CommandLine.java:L7273-7273](../src/main/java/picocli/CommandLine.java#L7273-L7273) |
| `public CommandSpec name(String name)` | Sets the String to use as the program name in the synopsis line of the help message. return: this CommandSpec for method chaining [src/main/java/picocli/CommandLine.java:L7277-7277](../src/main/java/picocli/CommandLine.java#L7277-L7277) |
| `public CommandSpec aliases(String... aliases)` | Sets the alternative names by which this subcommand is recognized on the command line. return: this CommandSpec for method chaining [src/main/java/picocli/CommandLine.java:L7282-7299](../src/main/java/picocli/CommandLine.java#L7282-L7299) |
| `public IDefaultValueProvider defaultValueProvider()` | Returns the default value provider for this command. return: the default value provider or null [src/main/java/picocli/CommandLine.java:L7304-7304](../src/main/java/picocli/CommandLine.java#L7304-L7304) |
| `public CommandSpec defaultValueProvider(IDefaultValueProvider defaultValueProvider)` | Sets default value provider for this command. param: defaultValueProvider the default value provider to use, or null.; return: this CommandSpec for method chaining [src/main/java/picocli/CommandLine.java:L7310-7310](../src/main/java/picocli/CommandLine.java#L7310-L7310) |
| `public CommandSpec version(String... version)` | Sets version information literals for this command, to print to the console when the user specifies an option to request version help. return: this CommandSpec for method chaining [src/main/java/picocli/CommandLine.java:L7315-7315](../src/main/java/picocli/CommandLine.java#L7315-L7315) |
| `public CommandSpec versionProvider(IVersionProvider versionProvider)` | Sets version provider for this command, to generate the #version() strings. param: versionProvider the version provider to use to generate the version strings, or null if the version literals should be used.; return: this CommandSpec for method chaining [src/main/java/picocli/CommandLine.java:L7320-7320](../src/main/java/picocli/CommandLine.java#L7320-L7320) |
| `public CommandSpec helpCommand(boolean newValue)` | Sets whether this is a help command and required parameter checking should be suspended. return: this CommandSpec for method chaining [src/main/java/picocli/CommandLine.java:L7325-7325](../src/main/java/picocli/CommandLine.java#L7325-L7325) |
| `public CommandSpec exitCodeOnSuccess(int newValue)` | Sets exit code for successful termination. [src/main/java/picocli/CommandLine.java:L7330-7330](../src/main/java/picocli/CommandLine.java#L7330-L7330) |
| `public CommandSpec exitCodeOnUsageHelp(int newValue)` | Sets exit code for successful termination after printing usage help on user request. [src/main/java/picocli/CommandLine.java:L7334-7334](../src/main/java/picocli/CommandLine.java#L7334-L7334) |
| `public CommandSpec exitCodeOnVersionHelp(int newValue)` | Sets exit code for successful termination after printing version help on user request. [src/main/java/picocli/CommandLine.java:L7338-7338](../src/main/java/picocli/CommandLine.java#L7338-L7338) |
| `public CommandSpec exitCodeOnInvalidInput(int newValue)` | Sets exit code for command line usage error. [src/main/java/picocli/CommandLine.java:L7342-7342](../src/main/java/picocli/CommandLine.java#L7342-L7342) |
| `public CommandSpec exitCodeOnExecutionException(int newValue)` | Sets exit code signifying that an exception occurred when invoking the Runnable, Callable or Method user object of a command. [src/main/java/picocli/CommandLine.java:L7347-7347](../src/main/java/picocli/CommandLine.java#L7347-L7347) |
| `public boolean inherited()` | Returns whether this command is inherited from a parent command. [src/main/java/picocli/CommandLine.java:L7352-7352](../src/main/java/picocli/CommandLine.java#L7352-L7352) |
| `public ScopeType scopeType()` | Returns the scope of this argument; is it local, or inherited (it applies to this command as well as all sub- and sub-subcommands). return: whether this argument applies to all descendent subcommands of the command where it is defined [src/main/java/picocli/CommandLine.java:L7356-7356](../src/main/java/picocli/CommandLine.java#L7356-L7356) |
| `public CommandSpec scopeType(ScopeType scopeType)` | Sets the scope of where this argument applies: only this command, or also all sub (and sub-sub) commands, and returns this builder. [src/main/java/picocli/CommandLine.java:L7359-7368](../src/main/java/picocli/CommandLine.java#L7359-L7368) |
| `public IModelTransformer modelTransformer()` | Returns the model transformer for this CommandSpec instance. [src/main/java/picocli/CommandLine.java:L7372-7372](../src/main/java/picocli/CommandLine.java#L7372-L7372) |
| `public CommandSpec modelTransformer(IModelTransformer modelTransformer)` | Sets the model transformer for this CommandSpec instance. [src/main/java/picocli/CommandLine.java:L7376-7376](../src/main/java/picocli/CommandLine.java#L7376-L7376) |
| `public IParameterPreprocessor preprocessor()` | Returns the preprocessor for this CommandSpec instance. [src/main/java/picocli/CommandLine.java:L7380-7380](../src/main/java/picocli/CommandLine.java#L7380-L7380) |
| `public CommandSpec preprocessor(IParameterPreprocessor preprocessor)` | Sets the preprocessor for this CommandSpec instance. [src/main/java/picocli/CommandLine.java:L7384-7384](../src/main/java/picocli/CommandLine.java#L7384-L7384) |
| `public CommandSpec negatableOptionTransformer(INegatableOptionTransformer newValue)` | Sets the INegatableOptionTransformer used to create the negative form of negatable options. [src/main/java/picocli/CommandLine.java:L7392-7398](../src/main/java/picocli/CommandLine.java#L7392-L7398) |
| `public CommandSpec mixinStandardHelpOptions(boolean newValue)` | Sets whether the standard help options should be mixed in with this command. return: this CommandSpec for method chaining [src/main/java/picocli/CommandLine.java:L7403-7434](../src/main/java/picocli/CommandLine.java#L7403-L7434) |
| `public CommandSpec subcommandsRepeatable(boolean subcommandsRepeatable)` | Sets whether the subcommands of this command are repeatable, that is, whether such subcommands can occur multiple times and may be followed by sibling commands instead of just child commands. [src/main/java/picocli/CommandLine.java:L7439-7439](../src/main/java/picocli/CommandLine.java#L7439-L7439) |
| `public CommandSpec withToString(String newValue)` | Sets the string representation of this command, used in error messages and trace messages. param: newValue the string representation; return: this CommandSpec for method chaining [src/main/java/picocli/CommandLine.java:L7444-7444](../src/main/java/picocli/CommandLine.java#L7444-L7444) |
| `public void updateCommandAttributes(Command cmd, IFactory factory)` | Updates the following attributes from the specified @Command annotation: aliases, parser separator, command name, version, help command, version provider, default provider and usage message spec. param: cmd the; param: factory factory used to instantiate classes [src/main/java/picocli/CommandLine.java:L7454-7479](../src/main/java/picocli/CommandLine.java#L7454-L7479) |
| `public OptionSpec findOption(char shortName)` | Returns the option with the specified short name, or null if no option with that name is defined for this command. [src/main/java/picocli/CommandLine.java:L7520-7520](../src/main/java/picocli/CommandLine.java#L7520-L7520) |
| `public OptionSpec findOption(String name)` | Returns the option with the specified name, or null if no option with that name is defined for this command. param: name used to search the options. May include option name prefix characters or not. [src/main/java/picocli/CommandLine.java:L7523-7523](../src/main/java/picocli/CommandLine.java#L7523-L7523) |

**CommandLine.Model.UsageMessageSpec** — [src/main/java/picocli/CommandLine.java:L7652-8539](../src/main/java/picocli/CommandLine.java#L7652-L8539)

Models the usage help message specification and can be used to customize the usage help message.

| Declaration | Contract and source |
|---|---|
| `public static class UsageMessageSpec` | Models the usage help message specification and can be used to customize the usage help message. [src/main/java/picocli/CommandLine.java:L7652-8539](../src/main/java/picocli/CommandLine.java#L7652-L8539) |
| `public static final String SECTION_KEY_HEADER_HEADING = "headerHeading";` | Section key to control the section renderer for the Header Heading section. [src/main/java/picocli/CommandLine.java:L7657-7657](../src/main/java/picocli/CommandLine.java#L7657-L7657) |
| `public static final String SECTION_KEY_HEADER = "header";` | Section key to control the section renderer for the Header section. [src/main/java/picocli/CommandLine.java:L7662-7662](../src/main/java/picocli/CommandLine.java#L7662-L7662) |
| `public static final String SECTION_KEY_SYNOPSIS_HEADING = "synopsisHeading";` | Section key to control the section renderer for the Synopsis Heading section. [src/main/java/picocli/CommandLine.java:L7667-7667](../src/main/java/picocli/CommandLine.java#L7667-L7667) |
| `public static final String SECTION_KEY_SYNOPSIS = "synopsis";` | Section key to control the section renderer for the Synopsis section. [src/main/java/picocli/CommandLine.java:L7672-7672](../src/main/java/picocli/CommandLine.java#L7672-L7672) |
| `public static final String SECTION_KEY_DESCRIPTION_HEADING = "descriptionHeading";` | Section key to control the section renderer for the Description Heading section. [src/main/java/picocli/CommandLine.java:L7677-7677](../src/main/java/picocli/CommandLine.java#L7677-L7677) |
| `public static final String SECTION_KEY_DESCRIPTION = "description";` | Section key to control the section renderer for the Description section. [src/main/java/picocli/CommandLine.java:L7682-7682](../src/main/java/picocli/CommandLine.java#L7682-L7682) |
| `public static final String SECTION_KEY_PARAMETER_LIST_HEADING = "parameterListHeading";` | Section key to control the section renderer for the Parameter List Heading section. [src/main/java/picocli/CommandLine.java:L7687-7687](../src/main/java/picocli/CommandLine.java#L7687-L7687) |
| `public static final String SECTION_KEY_AT_FILE_PARAMETER = "atFileParameterList";` | Section key to control the section renderer for the @-file parameter list section. [src/main/java/picocli/CommandLine.java:L7692-7692](../src/main/java/picocli/CommandLine.java#L7692-L7692) |
| `public static final String SECTION_KEY_PARAMETER_LIST = "parameterList";` | Section key to control the section renderer for the Parameter List section. [src/main/java/picocli/CommandLine.java:L7697-7697](../src/main/java/picocli/CommandLine.java#L7697-L7697) |
| `public static final String SECTION_KEY_OPTION_LIST_HEADING = "optionListHeading";` | Section key to control the section renderer for the Option List Heading section. [src/main/java/picocli/CommandLine.java:L7702-7702](../src/main/java/picocli/CommandLine.java#L7702-L7702) |
| `public static final String SECTION_KEY_OPTION_LIST = "optionList";` | Section key to control the section renderer for the Option List section. [src/main/java/picocli/CommandLine.java:L7707-7707](../src/main/java/picocli/CommandLine.java#L7707-L7707) |
| `public static final String SECTION_KEY_END_OF_OPTIONS = "endOfOptionsList";` | Section key to control the section renderer for the -- End of Options list section. [src/main/java/picocli/CommandLine.java:L7712-7712](../src/main/java/picocli/CommandLine.java#L7712-L7712) |
| `public static final String SECTION_KEY_COMMAND_LIST_HEADING = "commandListHeading";` | Section key to control the section renderer for the Subcommand List Heading section. [src/main/java/picocli/CommandLine.java:L7717-7717](../src/main/java/picocli/CommandLine.java#L7717-L7717) |
| `public static final String SECTION_KEY_COMMAND_LIST = "commandList";` | Section key to control the section renderer for the Subcommand List section. [src/main/java/picocli/CommandLine.java:L7722-7722](../src/main/java/picocli/CommandLine.java#L7722-L7722) |
| `public static final String SECTION_KEY_EXIT_CODE_LIST_HEADING = "exitCodeListHeading";` | Section key to control the section renderer for the Exit Code List Heading section. [src/main/java/picocli/CommandLine.java:L7727-7727](../src/main/java/picocli/CommandLine.java#L7727-L7727) |
| `public static final String SECTION_KEY_EXIT_CODE_LIST = "exitCodeList";` | Section key to control the section renderer for the Exit Code List section. [src/main/java/picocli/CommandLine.java:L7732-7732](../src/main/java/picocli/CommandLine.java#L7732-L7732) |
| `public static final String SECTION_KEY_FOOTER_HEADING = "footerHeading";` | Section key to control the section renderer for the Footer Heading section. [src/main/java/picocli/CommandLine.java:L7737-7737](../src/main/java/picocli/CommandLine.java#L7737-L7737) |
| `public static final String SECTION_KEY_FOOTER = "footer";` | Section key to control the section renderer for the Footer section. [src/main/java/picocli/CommandLine.java:L7742-7742](../src/main/java/picocli/CommandLine.java#L7742-L7742) |
| `public final static int DEFAULT_USAGE_WIDTH = 80;` | Constant holding the default usage message width: . [src/main/java/picocli/CommandLine.java:L7745-7745](../src/main/java/picocli/CommandLine.java#L7745-L7745) |
| `public UsageMessageSpec()` |  [src/main/java/picocli/CommandLine.java:L7852-7852](../src/main/java/picocli/CommandLine.java#L7852-L7852) |
| `public UsageMessageSpec width(int newValue)` | Sets the maximum usage help message width to the specified value. param: newValue the new maximum usage help message width. Must be 55 or greater.; return: this UsageMessageSpec for method chaining; throws: IllegalArgumentException if the specified width is less than 55 [src/main/java/picocli/CommandLine.java:L7861-7866](../src/main/java/picocli/CommandLine.java#L7861-L7866) |
| `public UsageMessageSpec longOptionsMaxWidth(int newValue)` | Sets the maximum usage help long options column max width to the specified value. param: newValue the new maximum usage help long options column max width. Must be 20 or greater, otherwise the new value will be ignored.; return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L7873-7882](../src/main/java/picocli/CommandLine.java#L7873-L7882) |
| `public int width()` | Returns the maximum usage help message width. return: the maximum usage help message width. Never returns less than 55. [src/main/java/picocli/CommandLine.java:L7978-7978](../src/main/java/picocli/CommandLine.java#L7978-L7978) |
| `public int longOptionsMaxWidth()` | Returns the maximum usage help long options column max width to the specified value. return: the new maximum usage help long options column max width. Always 20 or greater. [src/main/java/picocli/CommandLine.java:L7984-7984](../src/main/java/picocli/CommandLine.java#L7984-L7984) |
| `public boolean autoWidth()` | Returns whether picocli should attempt to detect the terminal size and adjust the usage help message width to take the full terminal width. [src/main/java/picocli/CommandLine.java:L7992-7992](../src/main/java/picocli/CommandLine.java#L7992-L7992) |
| `public UsageMessageSpec autoWidth(boolean detectTerminalSize)` | Sets whether picocli should attempt to detect the terminal size and adjust the usage help message width to take the full terminal width. param: detectTerminalSize whether picocli should attempt to detect the terminal size [src/main/java/picocli/CommandLine.java:L7999-7999](../src/main/java/picocli/CommandLine.java#L7999-L7999) |
| `public List<String> sectionKeys()` | Returns the section keys in the order that the usage help message should render the sections. [src/main/java/picocli/CommandLine.java:L8091-8091](../src/main/java/picocli/CommandLine.java#L8091-L8091) |
| `public UsageMessageSpec sectionKeys(List<String> keys)` | Sets the section keys in the order that the usage help message should render the sections. [src/main/java/picocli/CommandLine.java:L8098-8098](../src/main/java/picocli/CommandLine.java#L8098-L8098) |
| `public Map<String, IHelpSectionRenderer> sectionMap()` | Returns the map of section keys and renderers used to construct the usage help message. [src/main/java/picocli/CommandLine.java:L8108-8108](../src/main/java/picocli/CommandLine.java#L8108-L8108) |
| `public UsageMessageSpec sectionMap(Map<String, IHelpSectionRenderer> map)` | Sets the map of section keys and renderers used to construct the usage help message to a copy of the specified map. param: map the mapping of section keys to their renderers, must be non-null.; return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L8118-8118](../src/main/java/picocli/CommandLine.java#L8118-L8118) |
| `public IHelpFactory helpFactory()` | Returns the IHelpFactory that is used to construct the usage help message. [src/main/java/picocli/CommandLine.java:L8124-8129](../src/main/java/picocli/CommandLine.java#L8124-L8129) |
| `public UsageMessageSpec helpFactory(IHelpFactory helpFactory)` | Sets a new IHelpFactory to customize the usage help message. param: helpFactory the new help factory. Must be non-null.; return: this UsageMessageSpec object, to allow method chaining [src/main/java/picocli/CommandLine.java:L8135-8138](../src/main/java/picocli/CommandLine.java#L8135-L8138) |
| `public String headerHeading()` | Returns the optional heading preceding the header section. [src/main/java/picocli/CommandLine.java:L8152-8152](../src/main/java/picocli/CommandLine.java#L8152-L8152) |
| `public String[] header()` | Returns the optional header lines displayed at the top of the help message. [src/main/java/picocli/CommandLine.java:L8158-8158](../src/main/java/picocli/CommandLine.java#L8158-L8158) |
| `public String synopsisHeading()` | Returns the optional heading preceding the synopsis. [src/main/java/picocli/CommandLine.java:L8161-8161](../src/main/java/picocli/CommandLine.java#L8161-L8161) |
| `public String synopsisSubcommandLabel()` | Returns the String representing the subcommands in the synopsis. [src/main/java/picocli/CommandLine.java:L8165-8165](../src/main/java/picocli/CommandLine.java#L8165-L8165) |
| `public double synopsisAutoIndentThreshold()` | Returns the fraction of the usage help #width() that is the threshold up to which the 2nd line and subsequent lines of a multi-line synopsis should be aligned to the end of the command name. [src/main/java/picocli/CommandLine.java:L8173-8173](../src/main/java/picocli/CommandLine.java#L8173-L8173) |
| `public int synopsisIndent()` | Returns the indentation to use on the 2nd line and subsequent lines of a multi-line synopsis when the length of the synopsis heading and the fully qualified command name exceed the #width() times the #synopsisAutoIndentThreshold(), -1 by default. [src/main/java/picocli/CommandLine.java:L8180-8180](../src/main/java/picocli/CommandLine.java#L8180-L8180) |
| `public boolean abbreviateSynopsis()` | Returns whether the synopsis line(s) should show an abbreviated synopsis without detailed option names. [src/main/java/picocli/CommandLine.java:L8183-8183](../src/main/java/picocli/CommandLine.java#L8183-L8183) |
| `public String[] customSynopsis()` | Returns the optional custom synopsis lines to use instead of the auto-generated synopsis. [src/main/java/picocli/CommandLine.java:L8189-8189](../src/main/java/picocli/CommandLine.java#L8189-L8189) |
| `public String descriptionHeading()` | Returns the optional heading preceding the description section. [src/main/java/picocli/CommandLine.java:L8192-8192](../src/main/java/picocli/CommandLine.java#L8192-L8192) |
| `public String[] description()` | Returns the optional text lines to use as the description of the help message, displayed between the synopsis and the options list. [src/main/java/picocli/CommandLine.java:L8198-8198](../src/main/java/picocli/CommandLine.java#L8198-L8198) |
| `public String parameterListHeading()` | Returns the optional heading preceding the parameter list. [src/main/java/picocli/CommandLine.java:L8201-8201](../src/main/java/picocli/CommandLine.java#L8201-L8201) |
| `public String optionListHeading()` | Returns the optional heading preceding the options list. [src/main/java/picocli/CommandLine.java:L8204-8204](../src/main/java/picocli/CommandLine.java#L8204-L8204) |
| `public boolean sortOptions()` | Returns whether the options list in the usage help message should be sorted alphabetically. [src/main/java/picocli/CommandLine.java:L8207-8207](../src/main/java/picocli/CommandLine.java#L8207-L8207) |
| `public boolean sortSynopsis()` | Returns whether the options in the synopsis should be sorted alphabetically. [src/main/java/picocli/CommandLine.java:L8211-8211](../src/main/java/picocli/CommandLine.java#L8211-L8211) |
| `public char requiredOptionMarker()` | Returns the character used to prefix required options in the options list. [src/main/java/picocli/CommandLine.java:L8214-8214](../src/main/java/picocli/CommandLine.java#L8214-L8214) |
| `public boolean showDefaultValues()` | Returns whether the options list in the usage help message should show default values for all non-boolean options. [src/main/java/picocli/CommandLine.java:L8217-8217](../src/main/java/picocli/CommandLine.java#L8217-L8217) |
| `public boolean showAtFileInUsageHelp()` | Sets whether to show a [@ ...] entry in the synopsis and parameter list of the usage help message. [src/main/java/picocli/CommandLine.java:L8222-8222](../src/main/java/picocli/CommandLine.java#L8222-L8222) |
| `public boolean showEndOfOptionsDelimiterInUsageHelp()` | Sets whether to show a [--] (End of Options) entry in the synopsis and options list of the usage help message. [src/main/java/picocli/CommandLine.java:L8226-8226](../src/main/java/picocli/CommandLine.java#L8226-L8226) |
| `public boolean hidden()` | Returns whether this command should be hidden from the usage help message of the parent command. return: true if this command should not appear in the usage help message of the parent command [src/main/java/picocli/CommandLine.java:L8231-8231](../src/main/java/picocli/CommandLine.java#L8231-L8231) |
| `public String commandListHeading()` | Returns the optional heading preceding the subcommand list. [src/main/java/picocli/CommandLine.java:L8234-8234](../src/main/java/picocli/CommandLine.java#L8234-L8234) |
| `public String exitCodeListHeading()` | Returns the optional heading preceding the exit codes section, may contain "%n" line separators. [src/main/java/picocli/CommandLine.java:L8237-8237](../src/main/java/picocli/CommandLine.java#L8237-L8237) |
| `public Map<String, String> exitCodeList()` | Returns an unmodifiable map with values to be displayed in the exit codes section: keys are exit codes, values are descriptions. return: an unmodifiable map with values to be displayed in the exit codes section, or an empty map if no exit codes are registered. [src/main/java/picocli/CommandLine.java:L8251-8256](../src/main/java/picocli/CommandLine.java#L8251-L8256) |
| `public static Map<String, String> keyValuesMap(String... entries)` | Creates and returns a Map that contains an entry for each specified String that is in "key:value" format. param: entries the strings to process; values that are not in "key:value" format are ignored; return: a Map with an entry for each line, preserving the input order [src/main/java/picocli/CommandLine.java:L8262-8274](../src/main/java/picocli/CommandLine.java#L8262-L8274) |
| `public String footerHeading()` | Returns the optional heading preceding the footer section. [src/main/java/picocli/CommandLine.java:L8277-8277](../src/main/java/picocli/CommandLine.java#L8277-L8277) |
| `public String[] footer()` | Returns the optional footer text lines displayed at the bottom of the help message. [src/main/java/picocli/CommandLine.java:L8283-8283](../src/main/java/picocli/CommandLine.java#L8283-L8283) |
| `public UsageMessageSpec headerHeading(String headerHeading)` | Sets the heading preceding the header section. return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L8287-8287](../src/main/java/picocli/CommandLine.java#L8287-L8287) |
| `public UsageMessageSpec header(String... header)` | Sets the optional header lines displayed at the top of the help message. return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L8292-8292](../src/main/java/picocli/CommandLine.java#L8292-L8292) |
| `public UsageMessageSpec synopsisHeading(String newValue)` | Sets the optional heading preceding the synopsis. return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L8296-8296](../src/main/java/picocli/CommandLine.java#L8296-L8296) |
| `public UsageMessageSpec synopsisSubcommandLabel(String newValue)` | Sets the String representing the subcommands in the synopsis. return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L8301-8301](../src/main/java/picocli/CommandLine.java#L8301-L8301) |
| `public UsageMessageSpec synopsisAutoIndentThreshold(double newValue)` | Sets the fraction of the usage help #width() that is the threshold up to which the 2nd line and subsequent lines of a multi-line synopsis should be aligned to the end of the command name. param: newValue the new threshold value. Must be a value between 0.0 and 0.9, inclusive; return: this UsageMessageSpec for method chaining; throws: IllegalArgumentException if the specified value is less than 0.0 or greater than 0.9 [src/main/java/picocli/CommandLine.java:L8312-8318](../src/main/java/picocli/CommandLine.java#L8312-L8318) |
| `public UsageMessageSpec synopsisIndent(int newValue)` | Sets the indentation to use on the 2nd line and subsequent lines of a multi-line synopsis when the length of the synopsis heading and the fully qualified command name exceed the #synopsisAutoIndentThreshold() fraction of the #width(), -1 by default. return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L8326-8326](../src/main/java/picocli/CommandLine.java#L8326-L8326) |
| `public UsageMessageSpec abbreviateSynopsis(boolean newValue)` | Sets whether the synopsis line(s) should show an abbreviated synopsis without detailed option names. return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L8330-8330](../src/main/java/picocli/CommandLine.java#L8330-L8330) |
| `public UsageMessageSpec customSynopsis(String... customSynopsis)` | Sets the optional custom synopsis lines to use instead of the auto-generated synopsis. return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L8334-8334](../src/main/java/picocli/CommandLine.java#L8334-L8334) |
| `public UsageMessageSpec descriptionHeading(String newValue)` | Sets the heading preceding the description section. return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L8338-8338](../src/main/java/picocli/CommandLine.java#L8338-L8338) |
| `public UsageMessageSpec description(String... description)` | Sets the optional text lines to use as the description of the help message, displayed between the synopsis and the options list. return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L8343-8343](../src/main/java/picocli/CommandLine.java#L8343-L8343) |
| `public UsageMessageSpec parameterListHeading(String newValue)` | Sets the optional heading preceding the parameter list. return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L8347-8347](../src/main/java/picocli/CommandLine.java#L8347-L8347) |
| `public UsageMessageSpec optionListHeading(String newValue)` | Sets the heading preceding the options list. return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L8351-8351](../src/main/java/picocli/CommandLine.java#L8351-L8351) |
| `public UsageMessageSpec sortOptions(boolean newValue)` | Sets whether the options list in the usage help message should be sorted alphabetically. return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L8355-8355](../src/main/java/picocli/CommandLine.java#L8355-L8355) |
| `public UsageMessageSpec sortSynopsis(boolean newValue)` | Sets whether the options in the synopsis should be sorted alphabetically. return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L8360-8360](../src/main/java/picocli/CommandLine.java#L8360-L8360) |
| `public UsageMessageSpec requiredOptionMarker(char newValue)` | Sets the character used to prefix required options in the options list. return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L8364-8364](../src/main/java/picocli/CommandLine.java#L8364-L8364) |
| `public UsageMessageSpec showDefaultValues(boolean newValue)` | Sets whether the options list in the usage help message should show default values for all non-boolean options. return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L8368-8368](../src/main/java/picocli/CommandLine.java#L8368-L8368) |
| `public UsageMessageSpec showAtFileInUsageHelp(boolean newValue)` | Sets whether to show a [@ ...] entry in the synopsis and parameter list of the usage help message. return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L8375-8375](../src/main/java/picocli/CommandLine.java#L8375-L8375) |
| `public UsageMessageSpec showEndOfOptionsDelimiterInUsageHelp(boolean newValue)` | Sets whether to show a [--] (End of Options) entry in the synopsis and options list of the usage help message. return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L8381-8381](../src/main/java/picocli/CommandLine.java#L8381-L8381) |
| `public UsageMessageSpec hidden(boolean value)` | Set the hidden flag on this command to control whether to show or hide it in the help usage text of the parent command. param: value enable or disable the hidden flag; return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L8388-8388](../src/main/java/picocli/CommandLine.java#L8388-L8388) |
| `public UsageMessageSpec commandListHeading(String newValue)` | Sets the optional heading preceding the subcommand list. return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L8392-8392](../src/main/java/picocli/CommandLine.java#L8392-L8392) |
| `public UsageMessageSpec exitCodeListHeading(String newValue)` | Sets the optional heading preceding the exit codes section, may contain "%n" line separators. [src/main/java/picocli/CommandLine.java:L8396-8396](../src/main/java/picocli/CommandLine.java#L8396-L8396) |
| `public UsageMessageSpec exitCodeList(Map<String, String> newValue)` | Sets the values to be displayed in the exit codes section: keys are exit codes, values are descriptions. param: newValue a map with values to be displayed in the exit codes section [src/main/java/picocli/CommandLine.java:L8409-8409](../src/main/java/picocli/CommandLine.java#L8409-L8409) |
| `public UsageMessageSpec footerHeading(String newValue)` | Sets the optional heading preceding the footer section. return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L8413-8413](../src/main/java/picocli/CommandLine.java#L8413-L8413) |
| `public UsageMessageSpec footer(String... footer)` | Sets the optional footer text lines displayed at the bottom of the help message. return: this UsageMessageSpec for method chaining [src/main/java/picocli/CommandLine.java:L8417-8417](../src/main/java/picocli/CommandLine.java#L8417-L8417) |
| `public Messages messages()` | Returns the Messages for this usage help message specification, or null. return: the Messages object that encapsulates this command's resource bundle [src/main/java/picocli/CommandLine.java:L8421-8421](../src/main/java/picocli/CommandLine.java#L8421-L8421) |
| `public UsageMessageSpec messages(Messages msgs)` | Sets the Messages for this usageMessage specification, and returns this UsageMessageSpec. param: msgs the new Messages value that encapsulates this command's resource bundle, may be null [src/main/java/picocli/CommandLine.java:L8425-8425](../src/main/java/picocli/CommandLine.java#L8425-L8425) |
| `public boolean adjustLineBreaksForWideCJKCharacters()` | Returns whether line breaks should take wide Chinese, Japanese and Korean characters into account for line-breaking purposes. return: true if wide Chinese, Japanese and Korean characters are counted as double the size of other characters for line-breaking purposes [src/main/java/picocli/CommandLine.java:L8430-8430](../src/main/java/picocli/CommandLine.java#L8430-L8430) |
| `public UsageMessageSpec adjustLineBreaksForWideCJKCharacters(boolean adjustForWideChars)` | Sets whether line breaks should take wide Chinese, Japanese and Korean characters into account, and returns this UsageMessageSpec. param: adjustForWideChars if true, wide Chinese, Japanese and Korean characters are counted as double the size of other characters for line-breaking purposes [src/main/java/picocli/CommandLine.java:L8434-8434](../src/main/java/picocli/CommandLine.java#L8434-L8434) |

**CommandLine.Model.ParserSpec** — [src/main/java/picocli/CommandLine.java:L8542-8757](../src/main/java/picocli/CommandLine.java#L8542-L8757)

Models parser configuration specification.

| Declaration | Contract and source |
|---|---|
| `public static class ParserSpec` | Models parser configuration specification. [src/main/java/picocli/CommandLine.java:L8542-8757](../src/main/java/picocli/CommandLine.java#L8542-L8757) |
| `public String separator()` | Returns the String to use as the separator between options and option parameters. [src/main/java/picocli/CommandLine.java:L8573-8573](../src/main/java/picocli/CommandLine.java#L8573-L8573) |
| `public boolean stopAtUnmatched()` | @see CommandLine#isStopAtUnmatched() [src/main/java/picocli/CommandLine.java:L8576-8576](../src/main/java/picocli/CommandLine.java#L8576-L8576) |
| `public boolean stopAtPositional()` | @see CommandLine#isStopAtPositional() [src/main/java/picocli/CommandLine.java:L8578-8578](../src/main/java/picocli/CommandLine.java#L8578-L8578) |
| `public String endOfOptionsDelimiter()` | @see CommandLine#getEndOfOptionsDelimiter() [src/main/java/picocli/CommandLine.java:L8581-8581](../src/main/java/picocli/CommandLine.java#L8581-L8581) |
| `public boolean toggleBooleanFlags()` | @see CommandLine#isToggleBooleanFlags() [src/main/java/picocli/CommandLine.java:L8583-8583](../src/main/java/picocli/CommandLine.java#L8583-L8583) |
| `public boolean overwrittenOptionsAllowed()` | @see CommandLine#isOverwrittenOptionsAllowed() [src/main/java/picocli/CommandLine.java:L8585-8585](../src/main/java/picocli/CommandLine.java#L8585-L8585) |
| `public boolean unmatchedArgumentsAllowed()` | @see CommandLine#isUnmatchedArgumentsAllowed() [src/main/java/picocli/CommandLine.java:L8587-8587](../src/main/java/picocli/CommandLine.java#L8587-L8587) |
| `public boolean abbreviatedSubcommandsAllowed()` | @see CommandLine#isAbbreviatedSubcommandsAllowed() [src/main/java/picocli/CommandLine.java:L8589-8589](../src/main/java/picocli/CommandLine.java#L8589-L8589) |
| `public boolean abbreviatedOptionsAllowed()` | @see CommandLine#isAbbreviatedOptionsAllowed() [src/main/java/picocli/CommandLine.java:L8591-8591](../src/main/java/picocli/CommandLine.java#L8591-L8591) |
| `public boolean expandAtFiles()` | @see CommandLine#isExpandAtFiles() [src/main/java/picocli/CommandLine.java:L8593-8593](../src/main/java/picocli/CommandLine.java#L8593-L8593) |
| `public Character atFileCommentChar()` | @see CommandLine#getAtFileCommentChar() [src/main/java/picocli/CommandLine.java:L8596-8596](../src/main/java/picocli/CommandLine.java#L8596-L8596) |
| `public boolean useSimplifiedAtFiles()` | @see CommandLine#isUseSimplifiedAtFiles() [src/main/java/picocli/CommandLine.java:L8599-8605](../src/main/java/picocli/CommandLine.java#L8599-L8605) |
| `public boolean posixClusteredShortOptionsAllowed()` | @see CommandLine#isPosixClusteredShortOptionsAllowed() [src/main/java/picocli/CommandLine.java:L8607-8607](../src/main/java/picocli/CommandLine.java#L8607-L8607) |
| `public boolean caseInsensitiveEnumValuesAllowed()` | @see CommandLine#isCaseInsensitiveEnumValuesAllowed() [src/main/java/picocli/CommandLine.java:L8610-8610](../src/main/java/picocli/CommandLine.java#L8610-L8610) |
| `public boolean trimQuotes()` | @see CommandLine#isTrimQuotes() [src/main/java/picocli/CommandLine.java:L8613-8613](../src/main/java/picocli/CommandLine.java#L8613-L8613) |
| `public boolean splitQuotedStrings()` | @see CommandLine#isSplitQuotedStrings() [src/main/java/picocli/CommandLine.java:L8616-8616](../src/main/java/picocli/CommandLine.java#L8616-L8616) |
| `public boolean unmatchedOptionsArePositionalParams()` | @see CommandLine#isUnmatchedOptionsArePositionalParams() [src/main/java/picocli/CommandLine.java:L8618-8618](../src/main/java/picocli/CommandLine.java#L8618-L8618) |
| `public boolean unmatchedOptionsAllowedAsOptionParameters()` | @see CommandLine#isUnmatchedOptionsAllowedAsOptionParameters() [src/main/java/picocli/CommandLine.java:L8622-8622](../src/main/java/picocli/CommandLine.java#L8622-L8622) |
| `public boolean allowSubcommandsAsOptionParameters()` | @see CommandLine#isAllowSubcommandsAsOptionParameters() [src/main/java/picocli/CommandLine.java:L8626-8626](../src/main/java/picocli/CommandLine.java#L8626-L8626) |
| `public boolean allowOptionsAsOptionParameters()` | @see CommandLine#isAllowOptionsAsOptionParameters() [src/main/java/picocli/CommandLine.java:L8630-8630](../src/main/java/picocli/CommandLine.java#L8630-L8630) |
| `public boolean limitSplit()` | Returns true if arguments should be split first before any further processing and the number of parts resulting from the split is limited to the max arity of the argument. [src/main/java/picocli/CommandLine.java:L8634-8634](../src/main/java/picocli/CommandLine.java#L8634-L8634) |
| `public boolean aritySatisfiedByAttachedOptionParam()` | Returns true if options with attached arguments should not consume subsequent arguments and should not validate arity. [src/main/java/picocli/CommandLine.java:L8636-8636](../src/main/java/picocli/CommandLine.java#L8636-L8636) |
| `public boolean collectErrors()` | Returns true if exceptions during parsing should be collected instead of thrown. [src/main/java/picocli/CommandLine.java:L8640-8640](../src/main/java/picocli/CommandLine.java#L8640-L8640) |
| `public ParserSpec separator(String separator)` | Sets the String to use as the separator between options and option parameters. return: this ParserSpec for method chaining [src/main/java/picocli/CommandLine.java:L8644-8644](../src/main/java/picocli/CommandLine.java#L8644-L8644) |
| `public ParserSpec stopAtUnmatched(boolean stopAtUnmatched)` | @see CommandLine#setStopAtUnmatched(boolean) [src/main/java/picocli/CommandLine.java:L8646-8646](../src/main/java/picocli/CommandLine.java#L8646-L8646) |
| `public ParserSpec stopAtPositional(boolean stopAtPositional)` | @see CommandLine#setStopAtPositional(boolean) [src/main/java/picocli/CommandLine.java:L8648-8648](../src/main/java/picocli/CommandLine.java#L8648-L8648) |
| `public ParserSpec endOfOptionsDelimiter(String delimiter)` | @see CommandLine#setEndOfOptionsDelimiter(String) [src/main/java/picocli/CommandLine.java:L8651-8651](../src/main/java/picocli/CommandLine.java#L8651-L8651) |
| `public ParserSpec toggleBooleanFlags(boolean toggleBooleanFlags)` | @see CommandLine#setToggleBooleanFlags(boolean) [src/main/java/picocli/CommandLine.java:L8653-8653](../src/main/java/picocli/CommandLine.java#L8653-L8653) |
| `public ParserSpec overwrittenOptionsAllowed(boolean overwrittenOptionsAllowed)` | @see CommandLine#setOverwrittenOptionsAllowed(boolean) [src/main/java/picocli/CommandLine.java:L8655-8655](../src/main/java/picocli/CommandLine.java#L8655-L8655) |
| `public ParserSpec unmatchedArgumentsAllowed(boolean unmatchedArgumentsAllowed)` | @see CommandLine#setUnmatchedArgumentsAllowed(boolean) [src/main/java/picocli/CommandLine.java:L8657-8657](../src/main/java/picocli/CommandLine.java#L8657-L8657) |
| `public ParserSpec abbreviatedSubcommandsAllowed(boolean abbreviatedSubcommandsAllowed)` | @see CommandLine#setAbbreviatedSubcommandsAllowed(boolean) [src/main/java/picocli/CommandLine.java:L8659-8659](../src/main/java/picocli/CommandLine.java#L8659-L8659) |
| `public ParserSpec abbreviatedOptionsAllowed(boolean abbreviatedOptionsAllowed)` | @see CommandLine#setAbbreviatedOptionsAllowed(boolean) [src/main/java/picocli/CommandLine.java:L8661-8661](../src/main/java/picocli/CommandLine.java#L8661-L8661) |
| `public ParserSpec expandAtFiles(boolean expandAtFiles)` | @see CommandLine#setExpandAtFiles(boolean) [src/main/java/picocli/CommandLine.java:L8663-8663](../src/main/java/picocli/CommandLine.java#L8663-L8663) |
| `public ParserSpec atFileCommentChar(Character atFileCommentChar)` | @see CommandLine#setAtFileCommentChar(Character) [src/main/java/picocli/CommandLine.java:L8666-8666](../src/main/java/picocli/CommandLine.java#L8666-L8666) |
| `public ParserSpec useSimplifiedAtFiles(boolean useSimplifiedAtFiles)` | @see CommandLine#setUseSimplifiedAtFiles(boolean) [src/main/java/picocli/CommandLine.java:L8669-8669](../src/main/java/picocli/CommandLine.java#L8669-L8669) |
| `public ParserSpec posixClusteredShortOptionsAllowed(boolean posixClusteredShortOptionsAllowed)` | @see CommandLine#setPosixClusteredShortOptionsAllowed(boolean) [src/main/java/picocli/CommandLine.java:L8671-8671](../src/main/java/picocli/CommandLine.java#L8671-L8671) |
| `public ParserSpec caseInsensitiveEnumValuesAllowed(boolean caseInsensitiveEnumValuesAllowed)` | @see CommandLine#setCaseInsensitiveEnumValuesAllowed(boolean) [src/main/java/picocli/CommandLine.java:L8674-8674](../src/main/java/picocli/CommandLine.java#L8674-L8674) |
| `public ParserSpec trimQuotes(boolean trimQuotes)` | @see CommandLine#setTrimQuotes(boolean) [src/main/java/picocli/CommandLine.java:L8677-8677](../src/main/java/picocli/CommandLine.java#L8677-L8677) |
| `public ParserSpec splitQuotedStrings(boolean splitQuotedStrings)` | @see CommandLine#setSplitQuotedStrings(boolean) [src/main/java/picocli/CommandLine.java:L8680-8680](../src/main/java/picocli/CommandLine.java#L8680-L8680) |
| `public ParserSpec unmatchedOptionsAllowedAsOptionParameters(boolean unmatchedOptionsAllowedAsOptionParameters)` | @see CommandLine#setUnmatchedOptionsAllowedAsOptionParameters(boolean) [src/main/java/picocli/CommandLine.java:L8684-8684](../src/main/java/picocli/CommandLine.java#L8684-L8684) |
| `public ParserSpec unmatchedOptionsArePositionalParams(boolean unmatchedOptionsArePositionalParams)` | @see CommandLine#setUnmatchedOptionsArePositionalParams(boolean) [src/main/java/picocli/CommandLine.java:L8686-8686](../src/main/java/picocli/CommandLine.java#L8686-L8686) |
| `public ParserSpec allowSubcommandsAsOptionParameters(boolean allowSubcommandsAsOptionParameters)` | @see CommandLine#setAllowSubcommandsAsOptionParameters(boolean) [src/main/java/picocli/CommandLine.java:L8690-8690](../src/main/java/picocli/CommandLine.java#L8690-L8690) |
| `public ParserSpec allowOptionsAsOptionParameters(boolean allowOptionsAsOptionParameters)` | @see CommandLine#setAllowOptionsAsOptionParameters(boolean) [src/main/java/picocli/CommandLine.java:L8694-8694](../src/main/java/picocli/CommandLine.java#L8694-L8694) |
| `public ParserSpec collectErrors(boolean collectErrors)` | Sets whether exceptions during parsing should be collected instead of thrown. [src/main/java/picocli/CommandLine.java:L8698-8698](../src/main/java/picocli/CommandLine.java#L8698-L8698) |
| `public ParserSpec aritySatisfiedByAttachedOptionParam(boolean newValue)` | Returns true if options with attached arguments should not consume subsequent arguments and should not validate arity. [src/main/java/picocli/CommandLine.java:L8701-8701](../src/main/java/picocli/CommandLine.java#L8701-L8701) |
| `public ParserSpec limitSplit(boolean limitSplit)` | Sets whether arguments should be split first before any further processing. [src/main/java/picocli/CommandLine.java:L8705-8705](../src/main/java/picocli/CommandLine.java#L8705-L8705) |
| `public String toString()` |  [src/main/java/picocli/CommandLine.java:L8715-8730](../src/main/java/picocli/CommandLine.java#L8715-L8730) |

**CommandLine.Model.ArgSpec** — [src/main/java/picocli/CommandLine.java:L8761-9951](../src/main/java/picocli/CommandLine.java#L8761-L9951)

Models the shared attributes of OptionSpec and PositionalParamSpec.

| Declaration | Contract and source |
|---|---|
| `public abstract static class ArgSpec` | Models the shared attributes of OptionSpec and PositionalParamSpec. [src/main/java/picocli/CommandLine.java:L8761-9951](../src/main/java/picocli/CommandLine.java#L8761-L9951) |
| `public boolean originallyRequired()` | Returns the original value of the option's required attribute, regardless of whether the option is used in an exclusive group or not. [src/main/java/picocli/CommandLine.java:L8913-8915](../src/main/java/picocli/CommandLine.java#L8913-L8915) |
| `public boolean required()` | Returns whether this is a required option or positional parameter without a default value. [src/main/java/picocli/CommandLine.java:L8920-8923](../src/main/java/picocli/CommandLine.java#L8920-L8923) |
| `public boolean interactive()` | Returns whether this option will prompt the user to enter a value on the command line. [src/main/java/picocli/CommandLine.java:L8927-8927](../src/main/java/picocli/CommandLine.java#L8927-L8927) |
| `public boolean echo()` | Returns whether the user input is echoed to the console or not for an interactive option or positional parameter when asking for user input. [src/main/java/picocli/CommandLine.java:L8932-8932](../src/main/java/picocli/CommandLine.java#L8932-L8932) |
| `public String prompt()` | Returns the text displayed to the end user for an interactive option or positional parameter when asking for user input. [src/main/java/picocli/CommandLine.java:L8937-8937](../src/main/java/picocli/CommandLine.java#L8937-L8937) |
| `public String[] description()` | Returns the description of this option or positional parameter, after all variables have been rendered, including the ${DEFAULT-VALUE} and ${COMPLETION-CANDIDATES} variables. [src/main/java/picocli/CommandLine.java:L8952-8969](../src/main/java/picocli/CommandLine.java#L8952-L8969) |
| `public String descriptionKey()` | Returns the description key of this arg spec, used to get the description from a resource bundle. [src/main/java/picocli/CommandLine.java:L8982-8982](../src/main/java/picocli/CommandLine.java#L8982-L8982) |
| `@Deprecated public String[] renderedDescription()` | @deprecated Use #description() instead deprecated: Use #description() instead [src/main/java/picocli/CommandLine.java:L9017-9017](../src/main/java/picocli/CommandLine.java#L9017-L9017) |
| `public Range arity()` | Returns how many arguments this option or positional parameter requires. [src/main/java/picocli/CommandLine.java:L9021-9021](../src/main/java/picocli/CommandLine.java#L9021-L9021) |
| `public String paramLabel()` | Returns the name of the option or positional parameter used in the usage help message. [src/main/java/picocli/CommandLine.java:L9026-9026](../src/main/java/picocli/CommandLine.java#L9026-L9026) |
| `public boolean hideParamSyntax()` | Returns whether usage syntax decorations around the paramLabel should be suppressed. [src/main/java/picocli/CommandLine.java:L9032-9032](../src/main/java/picocli/CommandLine.java#L9032-L9032) |
| `public Class<?>[] auxiliaryTypes()` | Returns auxiliary type information used when the #type() is a generic type like Collection, Map or Optional; returns the concrete type when #type() is an abstract class, otherwise, returns the same as #type(). [src/main/java/picocli/CommandLine.java:L9038-9038](../src/main/java/picocli/CommandLine.java#L9038-L9038) |
| `public ITypeConverter<?>[] converters()` | Returns one or more type converters to use to convert the command line argument into a strongly typed value (or key-value pair for map fields). [src/main/java/picocli/CommandLine.java:L9044-9044](../src/main/java/picocli/CommandLine.java#L9044-L9044) |
| `public String splitRegex()` | Returns a regular expression to split option parameter values or "" if the value should not be split. [src/main/java/picocli/CommandLine.java:L9048-9048](../src/main/java/picocli/CommandLine.java#L9048-L9048) |
| `public String splitRegexSynopsisLabel()` | Returns a regular expression to split option parameter for usage information. [src/main/java/picocli/CommandLine.java:L9055-9055](../src/main/java/picocli/CommandLine.java#L9055-L9055) |
| `public boolean hidden()` | Returns whether this option should be excluded from the usage message. [src/main/java/picocli/CommandLine.java:L9059-9059](../src/main/java/picocli/CommandLine.java#L9059-L9059) |
| `public boolean inherited()` | Returns whether this option is inherited from a parent command. [src/main/java/picocli/CommandLine.java:L9064-9064](../src/main/java/picocli/CommandLine.java#L9064-L9064) |
| `public ArgSpec root()` | Returns the root option or positional parameter (on the parent command), if this option or positional parameter was inherited; or null if it was not. [src/main/java/picocli/CommandLine.java:L9070-9070](../src/main/java/picocli/CommandLine.java#L9070-L9070) |
| `public Class<?> type()` | Returns the type to convert the option or positional parameter to before setting the value. [src/main/java/picocli/CommandLine.java:L9075-9075](../src/main/java/picocli/CommandLine.java#L9075-L9075) |
| `public ITypeInfo typeInfo()` | Returns the ITypeInfo that can be used both at compile time (by annotation processors) and at runtime. [src/main/java/picocli/CommandLine.java:L9079-9079](../src/main/java/picocli/CommandLine.java#L9079-L9079) |
| `public Object userObject()` | Returns the user object associated with this option or positional parameters. return: may return the annotated program element, or some other useful object [src/main/java/picocli/CommandLine.java:L9084-9084](../src/main/java/picocli/CommandLine.java#L9084-L9084) |
| `public String mapFallbackValue()` | Returns the fallback value for this Map option or positional parameter: the value that is put into the Map when only the key is specified for the option or positional parameter, like -Dkey instead of -Dkey=value. [src/main/java/picocli/CommandLine.java:L9094-9097](../src/main/java/picocli/CommandLine.java#L9094-L9097) |
| `public String defaultValue()` | Returns the default value to assign if this option or positional parameter was not specified on the command line, before splitting and type conversion. return: the programmatically set default value of this option/positional parameter, returning null means this option or positional parameter does not have a default [src/main/java/picocli/CommandLine.java:L9109-9109](../src/main/java/picocli/CommandLine.java#L9109-L9109) |
| `public Object initialValue()` | Returns the initial value of this option or positional parameter: the value that, if #hasInitialValue() is true, the option will be reset to before parsing (regardless of whether a default value exists), to clear values that would otherwise remain from parsing previous input. [src/main/java/picocli/CommandLine.java:L9113-9122](../src/main/java/picocli/CommandLine.java#L9113-L9122) |
| `public boolean hasInitialValue()` | Determines whether the option or positional parameter will be reset to the #initialValue() before parsing new input. [src/main/java/picocli/CommandLine.java:L9125-9125](../src/main/java/picocli/CommandLine.java#L9125-L9125) |
| `public Help.Visibility showDefaultValue()` | Returns whether this option or positional parameter's default value should be shown in the usage help. [src/main/java/picocli/CommandLine.java:L9128-9128](../src/main/java/picocli/CommandLine.java#L9128-L9128) |
| `public String defaultValueString()` | Returns the default value String for the purpose of displaying it in the description, without interpolating variables. [src/main/java/picocli/CommandLine.java:L9132-9132](../src/main/java/picocli/CommandLine.java#L9132-L9132) |
| `public String defaultValueString(boolean interpolateVariables)` | Returns the default value String displayed in the description; interpolating variables if specified. param: interpolateVariables whether to interpolate variables in the defaultValue attribute of this ArgSpec [src/main/java/picocli/CommandLine.java:L9142-9153](../src/main/java/picocli/CommandLine.java#L9142-L9153) |
| `public Iterable<String> completionCandidates()` | Returns the explicitly set completion candidates for this option or positional parameter, valid enum constant names, or null if this option or positional parameter does not have any completion candidates and its type is not an enum. return: the completion candidates for this option or positional parameter, valid enum constant names, or null [src/main/java/picocli/CommandLine.java:L9182-9182](../src/main/java/picocli/CommandLine.java#L9182-L9182) |
| `public IParameterConsumer parameterConsumer()` | Returns a custom IParameterConsumer to temporarily suspend picocli's parsing logic and process one or more command line arguments in a custom manner, or null. [src/main/java/picocli/CommandLine.java:L9188-9188](../src/main/java/picocli/CommandLine.java#L9188-L9188) |
| `public IParameterPreprocessor preprocessor()` | Returns a custom IParameterPreprocessor to either replace or complement picocli's parsing logic for the parameter(s) of this option or position. [src/main/java/picocli/CommandLine.java:L9193-9193](../src/main/java/picocli/CommandLine.java#L9193-L9193) |
| `public IGetter getter()` | Returns the IGetter that is responsible for supplying the value of this argument. [src/main/java/picocli/CommandLine.java:L9196-9196](../src/main/java/picocli/CommandLine.java#L9196-L9196) |
| `public ISetter setter()` | Returns the ISetter that is responsible for modifying the value of this argument. [src/main/java/picocli/CommandLine.java:L9198-9198](../src/main/java/picocli/CommandLine.java#L9198-L9198) |
| `public IScope scope()` | Returns the binding IScope that determines on which object to set the value (or from which object to get the value) of this argument. [src/main/java/picocli/CommandLine.java:L9200-9200](../src/main/java/picocli/CommandLine.java#L9200-L9200) |
| `public ScopeType scopeType()` | Returns the scope of this argument; is it local, or inherited (it applies to this command as well as all sub- and sub-subcommands). return: whether this argument applies to all descendent subcommands of the command where it is defined [src/main/java/picocli/CommandLine.java:L9205-9205](../src/main/java/picocli/CommandLine.java#L9205-L9205) |
| `public boolean isValueGettable()` | Check whether the #getValue() method is able to get an actual value from the current #getter(). [src/main/java/picocli/CommandLine.java:L9209-9221](../src/main/java/picocli/CommandLine.java#L9209-L9221) |
| `public <T> T getValue() throws PicocliException` | Returns the current value of this argument. [src/main/java/picocli/CommandLine.java:L9224-9231](../src/main/java/picocli/CommandLine.java#L9224-L9231) |
| `public <T> T setValue(T newValue) throws PicocliException` | Sets the value of this argument to the specified value and returns the previous value. [src/main/java/picocli/CommandLine.java:L9233-9239](../src/main/java/picocli/CommandLine.java#L9233-L9239) |
| `@Deprecated public <T> T setValue(T newValue, CommandLine commandLine) throws PicocliException` | Sets the value of this argument to the specified value and returns the previous value. deprecated: use #setValue(Object) instead. This was a design mistake. [src/main/java/picocli/CommandLine.java:L9243-9245](../src/main/java/picocli/CommandLine.java#L9243-L9245) |
| `public boolean isMultiValue()` | Returns true if this argument's #type() is an array, a Collection or a Map, false otherwise. [src/main/java/picocli/CommandLine.java:L9248-9248](../src/main/java/picocli/CommandLine.java#L9248-L9248) |
| `public abstract boolean isOption();` | Returns true if this argument is a named option, false otherwise. [src/main/java/picocli/CommandLine.java:L9250-9250](../src/main/java/picocli/CommandLine.java#L9250-L9250) |
| `public abstract boolean isPositional();` | Returns true if this argument is a positional parameter, false otherwise. [src/main/java/picocli/CommandLine.java:L9252-9252](../src/main/java/picocli/CommandLine.java#L9252-L9252) |
| `public ArgGroupSpec group()` | Returns the groups this option or positional parameter belongs to, or null if this option is not part of a group. [src/main/java/picocli/CommandLine.java:L9256-9256](../src/main/java/picocli/CommandLine.java#L9256-L9256) |
| `public CommandSpec command()` | Returns the command this option or positional parameter belongs to. [src/main/java/picocli/CommandLine.java:L9264-9264](../src/main/java/picocli/CommandLine.java#L9264-L9264) |
| `public List<String> stringValues()` | Returns the untyped command line arguments matched by this option or positional parameter spec. return: the matched arguments after splitting, but before type conversion. For map properties, "key=value" values are split into the key and the value part. [src/main/java/picocli/CommandLine.java:L9269-9269](../src/main/java/picocli/CommandLine.java#L9269-L9269) |
| `public List<Object> typedValues()` | Returns the typed command line arguments matched by this option or positional parameter spec. return: the matched arguments after splitting and type conversion. For map properties, "key=value" values are split into the key and the value part. [src/main/java/picocli/CommandLine.java:L9274-9274](../src/main/java/picocli/CommandLine.java#L9274-L9274) |
| `public List<String> originalStringValues()` | Returns the original command line arguments matched by this option or positional parameter spec. return: the matched arguments as found on the command line: empty Strings for options without value, the values have not been split, and for map properties values may look like "key=value" [src/main/java/picocli/CommandLine.java:L9282-9282](../src/main/java/picocli/CommandLine.java#L9282-L9282) |
| `public Messages messages()` | Returns the Messages for this arg specification, or null. [src/main/java/picocli/CommandLine.java:L9297-9297](../src/main/java/picocli/CommandLine.java#L9297-L9297) |
| `public ArgSpec messages(Messages msgs)` | Sets the Messages for this ArgSpec, and returns this ArgSpec. param: msgs the new Messages value, may be null [src/main/java/picocli/CommandLine.java:L9304-9304](../src/main/java/picocli/CommandLine.java#L9304-L9304) |
| `public String toString()` | Returns a string respresentation of this option or positional parameter. [src/main/java/picocli/CommandLine.java:L9307-9307](../src/main/java/picocli/CommandLine.java#L9307-L9307) |

**CommandLine.Model.OptionSpec** — [src/main/java/picocli/CommandLine.java:L9993-10238](../src/main/java/picocli/CommandLine.java#L9993-L10238)

The OptionSpec class models aspects of a named option of a command, including whether it is required or optional, the option parameters supported (or required) by the option, and attributes for the usage help message describing the option.

| Declaration | Contract and source |
|---|---|
| `public static class OptionSpec extends ArgSpec implements IOrdered` | The OptionSpec class models aspects of a named option of a command, including whether it is required or optional, the option parameters supported (or required) by the option, and attributes for the usage help message describing the option. [src/main/java/picocli/CommandLine.java:L9993-10238](../src/main/java/picocli/CommandLine.java#L9993-L10238) |
| `public static final String DEFAULT_FALLBACK_VALUE = "";` |  [src/main/java/picocli/CommandLine.java:L9994-9994](../src/main/java/picocli/CommandLine.java#L9994-L9994) |
| `public static OptionSpec.Builder builder(String name, String... names)` |  [src/main/java/picocli/CommandLine.java:L10005-10010](../src/main/java/picocli/CommandLine.java#L10005-L10010) |
| `public static OptionSpec.Builder builder(String[] names)` |  [src/main/java/picocli/CommandLine.java:L10011-10011](../src/main/java/picocli/CommandLine.java#L10011-L10011) |
| `public static OptionSpec.Builder builder(IAnnotatedElement source, IFactory factory)` |  [src/main/java/picocli/CommandLine.java:L10012-10012](../src/main/java/picocli/CommandLine.java#L10012-L10012) |
| `public static OptionSpec.Builder builder(OptionSpec original)` | Returns a Builder initialized from the specified OptionSpec. [src/main/java/picocli/CommandLine.java:L10015-10015](../src/main/java/picocli/CommandLine.java#L10015-L10015) |
| `public Builder toBuilder()` | Returns a new Builder initialized with the attributes from this OptionSpec. return: a builder that can create a copy of this spec [src/main/java/picocli/CommandLine.java:L10046-10046](../src/main/java/picocli/CommandLine.java#L10046-L10046) |
| `@Override public boolean isOption()` |  [src/main/java/picocli/CommandLine.java:L10047-10047](../src/main/java/picocli/CommandLine.java#L10047-L10047) |
| `@Override public boolean isPositional()` |  [src/main/java/picocli/CommandLine.java:L10048-10048](../src/main/java/picocli/CommandLine.java#L10048-L10048) |
| `public String[] names()` | Returns one or more option names. [src/main/java/picocli/CommandLine.java:L10065-10065](../src/main/java/picocli/CommandLine.java#L10065-L10065) |
| `public String longestName()` | Returns the longest option name. [src/main/java/picocli/CommandLine.java:L10068-10068](../src/main/java/picocli/CommandLine.java#L10068-L10068) |
| `public String shortestName()` | Returns the shortest option name. [src/main/java/picocli/CommandLine.java:L10072-10072](../src/main/java/picocli/CommandLine.java#L10072-L10072) |
| `public int order()` | Returns the position in the options list in the usage help message at which this option should be shown. [src/main/java/picocli/CommandLine.java:L10079-10079](../src/main/java/picocli/CommandLine.java#L10079-L10079) |
| `@Deprecated public boolean help()` | Returns whether this option disables validation of the other arguments. deprecated: Use #usageHelp() and #versionHelp() instead. [src/main/java/picocli/CommandLine.java:L10084-10084](../src/main/java/picocli/CommandLine.java#L10084-L10084) |
| `public boolean usageHelp()` | Returns whether this option allows the user to request usage help. [src/main/java/picocli/CommandLine.java:L10088-10088](../src/main/java/picocli/CommandLine.java#L10088-L10088) |
| `public boolean versionHelp()` | Returns whether this option allows the user to request version information. [src/main/java/picocli/CommandLine.java:L10092-10092](../src/main/java/picocli/CommandLine.java#L10092-L10092) |
| `public boolean negatable()` | Returns whether a negative version for this boolean option is automatically added. [src/main/java/picocli/CommandLine.java:L10097-10097](../src/main/java/picocli/CommandLine.java#L10097-L10097) |
| `public String fallbackValue()` | Returns the fallback value for this option: the value that is assigned for options with an optional parameter (for example, arity = "0..1") if the option was specified on the command line without parameter. [src/main/java/picocli/CommandLine.java:L10105-10107](../src/main/java/picocli/CommandLine.java#L10105-L10107) |
| `public boolean equals(Object obj)` |  [src/main/java/picocli/CommandLine.java:L10109-10121](../src/main/java/picocli/CommandLine.java#L10109-L10121) |
| `public int hashCode()` |  [src/main/java/picocli/CommandLine.java:L10122-10131](../src/main/java/picocli/CommandLine.java#L10122-L10131) |

**CommandLine.Model.OptionSpec.Builder** — [src/main/java/picocli/CommandLine.java:L10136-10237](../src/main/java/picocli/CommandLine.java#L10136-L10237)

Builder responsible for creating valid OptionSpec objects.

| Declaration | Contract and source |
|---|---|
| `public static class Builder extends ArgSpec.Builder<Builder>` | Builder responsible for creating valid OptionSpec objects. [src/main/java/picocli/CommandLine.java:L10136-10237](../src/main/java/picocli/CommandLine.java#L10136-L10237) |
| `@Override public OptionSpec build()` | Returns a valid OptionSpec instance. [src/main/java/picocli/CommandLine.java:L10172-10172](../src/main/java/picocli/CommandLine.java#L10172-L10172) |
| `public String[] names()` | Returns one or more option names. [src/main/java/picocli/CommandLine.java:L10178-10178](../src/main/java/picocli/CommandLine.java#L10178-L10178) |
| `@Deprecated public boolean help()` | Returns whether this option disables validation of the other arguments. deprecated: Use #usageHelp() and #versionHelp() instead. [src/main/java/picocli/CommandLine.java:L10183-10183](../src/main/java/picocli/CommandLine.java#L10183-L10183) |
| `public boolean usageHelp()` | Returns whether this option allows the user to request usage help. [src/main/java/picocli/CommandLine.java:L10187-10187](../src/main/java/picocli/CommandLine.java#L10187-L10187) |
| `public boolean versionHelp()` | Returns whether this option allows the user to request version information. [src/main/java/picocli/CommandLine.java:L10191-10191](../src/main/java/picocli/CommandLine.java#L10191-L10191) |
| `public boolean negatable()` | Returns whether a negative version for this boolean option is automatically added. [src/main/java/picocli/CommandLine.java:L10197-10197](../src/main/java/picocli/CommandLine.java#L10197-L10197) |
| `public String fallbackValue()` | Returns the fallback value for this option: the value that is assigned for options with an optional parameter if the option was specified on the command line without parameter. [src/main/java/picocli/CommandLine.java:L10203-10203](../src/main/java/picocli/CommandLine.java#L10203-L10203) |
| `public int order()` | Returns the position in the options list in the usage help message at which this option should be shown. [src/main/java/picocli/CommandLine.java:L10210-10210](../src/main/java/picocli/CommandLine.java#L10210-L10210) |
| `public Builder names(String... names)` | Replaces the option names with the specified values. return: this builder instance to provide a fluent interface [src/main/java/picocli/CommandLine.java:L10214-10214](../src/main/java/picocli/CommandLine.java#L10214-L10214) |
| `public Builder help(boolean help)` | Sets whether this option disables validation of the other arguments, and returns this builder. [src/main/java/picocli/CommandLine.java:L10217-10217](../src/main/java/picocli/CommandLine.java#L10217-L10217) |
| `public Builder usageHelp(boolean usageHelp)` | Sets whether this option allows the user to request usage help, and returns this builder. [src/main/java/picocli/CommandLine.java:L10220-10220](../src/main/java/picocli/CommandLine.java#L10220-L10220) |
| `public Builder versionHelp(boolean versionHelp)` | Sets whether this option allows the user to request version information, and returns this builder. [src/main/java/picocli/CommandLine.java:L10223-10223](../src/main/java/picocli/CommandLine.java#L10223-L10223) |
| `public Builder negatable(boolean negatable)` | Sets whether a negative version for this boolean option is automatically added, and returns this builder. [src/main/java/picocli/CommandLine.java:L10226-10226](../src/main/java/picocli/CommandLine.java#L10226-L10226) |
| `public Builder fallbackValue(String fallbackValue)` | Sets the fallback value for this option: the value that is assigned for options with an optional parameter if the option was specified on the command line without parameter, and returns this builder. [src/main/java/picocli/CommandLine.java:L10232-10232](../src/main/java/picocli/CommandLine.java#L10232-L10232) |
| `public Builder order(int order)` | Sets the position in the options list in the usage help message at which this option should be shown, and returns this builder. [src/main/java/picocli/CommandLine.java:L10236-10236](../src/main/java/picocli/CommandLine.java#L10236-L10236) |

**CommandLine.Model.PositionalParamSpec** — [src/main/java/picocli/CommandLine.java:L10280-10377](../src/main/java/picocli/CommandLine.java#L10280-L10377)

The PositionalParamSpec class models aspects of a positional parameter of a command, including whether it is required or optional, and attributes for the usage help message describing the positional parameter.

| Declaration | Contract and source |
|---|---|
| `public static class PositionalParamSpec extends ArgSpec` | The PositionalParamSpec class models aspects of a positional parameter of a command, including whether it is required or optional, and attributes for the usage help message describing the positional parameter. [src/main/java/picocli/CommandLine.java:L10280-10377](../src/main/java/picocli/CommandLine.java#L10280-L10377) |
| `public static Builder builder()` |  [src/main/java/picocli/CommandLine.java:L10300-10300](../src/main/java/picocli/CommandLine.java#L10300-L10300) |
| `public static Builder builder(PositionalParamSpec original)` | Returns a Builder initialized from the specified PositionalSpec. [src/main/java/picocli/CommandLine.java:L10303-10303](../src/main/java/picocli/CommandLine.java#L10303-L10303) |
| `public static Builder builder(IAnnotatedElement source, IFactory factory)` |  [src/main/java/picocli/CommandLine.java:L10304-10304](../src/main/java/picocli/CommandLine.java#L10304-L10304) |
| `public Builder toBuilder()` | Returns a new Builder initialized with the attributes from this PositionalParamSpec. return: a builder that can create a copy of this spec [src/main/java/picocli/CommandLine.java:L10308-10308](../src/main/java/picocli/CommandLine.java#L10308-L10308) |
| `@Override public boolean isOption()` |  [src/main/java/picocli/CommandLine.java:L10309-10309](../src/main/java/picocli/CommandLine.java#L10309-L10309) |
| `@Override public boolean isPositional()` |  [src/main/java/picocli/CommandLine.java:L10310-10310](../src/main/java/picocli/CommandLine.java#L10310-L10310) |
| `public Range index()` | Returns an index or range specifying which of the command line arguments should be assigned to this positional parameter. [src/main/java/picocli/CommandLine.java:L10321-10321](../src/main/java/picocli/CommandLine.java#L10321-L10321) |
| `public int hashCode()` |  [src/main/java/picocli/CommandLine.java:L10324-10328](../src/main/java/picocli/CommandLine.java#L10324-L10328) |
| `public boolean equals(Object obj)` |  [src/main/java/picocli/CommandLine.java:L10329-10340](../src/main/java/picocli/CommandLine.java#L10329-L10340) |

**CommandLine.Model.PositionalParamSpec.Builder** — [src/main/java/picocli/CommandLine.java:L10345-10376](../src/main/java/picocli/CommandLine.java#L10345-L10376)

Builder responsible for creating valid PositionalParamSpec objects.

| Declaration | Contract and source |
|---|---|
| `public static class Builder extends ArgSpec.Builder<Builder>` | Builder responsible for creating valid PositionalParamSpec objects. [src/main/java/picocli/CommandLine.java:L10345-10376](../src/main/java/picocli/CommandLine.java#L10345-L10376) |
| `@Override public PositionalParamSpec build()` | Returns a valid PositionalParamSpec instance. [src/main/java/picocli/CommandLine.java:L10360-10360](../src/main/java/picocli/CommandLine.java#L10360-L10360) |
| `public Range index()` | Returns an index or range specifying which of the command line arguments should be assigned to this positional parameter. [src/main/java/picocli/CommandLine.java:L10366-10366](../src/main/java/picocli/CommandLine.java#L10366-L10366) |
| `public Builder index(String range)` | Sets the index or range specifying which of the command line arguments should be assigned to this positional parameter, and returns this builder. [src/main/java/picocli/CommandLine.java:L10369-10369](../src/main/java/picocli/CommandLine.java#L10369-L10369) |
| `public Builder index(Range index)` | Sets the index or range specifying which of the command line arguments should be assigned to this positional parameter, and returns this builder. [src/main/java/picocli/CommandLine.java:L10372-10372](../src/main/java/picocli/CommandLine.java#L10372-L10372) |

**CommandLine.Model.IOrdered** — [src/main/java/picocli/CommandLine.java:L10381-10388](../src/main/java/picocli/CommandLine.java#L10381-L10388)

Interface for sorting options and groups together.

| Declaration | Contract and source |
|---|---|
| `public interface IOrdered` | Interface for sorting options and groups together. [src/main/java/picocli/CommandLine.java:L10381-10388](../src/main/java/picocli/CommandLine.java#L10381-L10388) |
| `int order();` | Returns the position in the options list in the usage help message at which this element should be shown. [src/main/java/picocli/CommandLine.java:L10387-10387](../src/main/java/picocli/CommandLine.java#L10387-L10387) |

**CommandLine.Model.ArgGroupSpec** — [src/main/java/picocli/CommandLine.java:L10393-11061](../src/main/java/picocli/CommandLine.java#L10393-L11061)

The ArgGroupSpec class models a group of arguments (options, positional parameters or a mixture of the two).

| Declaration | Contract and source |
|---|---|
| `public static class ArgGroupSpec implements IOrdered` | The ArgGroupSpec class models a group of arguments (options, positional parameters or a mixture of the two). [src/main/java/picocli/CommandLine.java:L10393-11061](../src/main/java/picocli/CommandLine.java#L10393-L11061) |
| `public static Builder builder()` | Returns a new Builder. return: a new ArgGroupSpec.Builder instance [src/main/java/picocli/CommandLine.java:L10460-10460](../src/main/java/picocli/CommandLine.java#L10460-L10460) |
| `public static Builder builder(IAnnotatedElement annotatedElement)` | Returns a new Builder associated with the specified annotated element. param: annotatedElement the annotated element containing; return: a new ArgGroupSpec.Builder instance [src/main/java/picocli/CommandLine.java:L10465-10465](../src/main/java/picocli/CommandLine.java#L10465-L10465) |
| `public boolean exclusive()` | Returns whether this is a mutually exclusive group; true by default. [src/main/java/picocli/CommandLine.java:L10470-10470](../src/main/java/picocli/CommandLine.java#L10470-L10470) |
| `public Range multiplicity()` | Returns the multiplicity of this group: how many occurrences it may have on the command line; "0..1" (optional) by default. [src/main/java/picocli/CommandLine.java:L10478-10478](../src/main/java/picocli/CommandLine.java#L10478-L10478) |
| `public boolean validate()` | Returns whether picocli should validate the rules of this group: for a mutually exclusive group this means that no more than one arguments in the group is specified on the command line; for a co-occurring group this means that all arguments in the group are specified on the command line. [src/main/java/picocli/CommandLine.java:L10485-10485](../src/main/java/picocli/CommandLine.java#L10485-L10485) |
| `public int order()` | Returns the position in the options list in the usage help message at which this group should be shown. [src/main/java/picocli/CommandLine.java:L10490-10490](../src/main/java/picocli/CommandLine.java#L10490-L10490) |
| `public String heading()` | Returns the heading of this group (may be null), used when generating the usage documentation. [src/main/java/picocli/CommandLine.java:L10494-10501](../src/main/java/picocli/CommandLine.java#L10494-L10501) |
| `public String headingKey()` | Returns the heading key of this group (may be null), used to get the heading from a resource bundle. [src/main/java/picocli/CommandLine.java:L10505-10505](../src/main/java/picocli/CommandLine.java#L10505-L10505) |
| `public ArgGroupSpec parentGroup()` | Returns the parent group that this group is part of, or null if this group is not part of a composite. [src/main/java/picocli/CommandLine.java:L10510-10510](../src/main/java/picocli/CommandLine.java#L10510-L10510) |
| `public List<ArgGroupSpec> subgroups()` | Return the subgroups that this group is composed of; may be empty but not null. return: immutable list of subgroups that this group is composed of. [src/main/java/picocli/CommandLine.java:L10514-10514](../src/main/java/picocli/CommandLine.java#L10514-L10514) |
| `public List<IAnnotatedElement> specElements()` | Returns the list of program elements annotated with {@literal @Spec} configured for this group. [src/main/java/picocli/CommandLine.java:L10517-10517](../src/main/java/picocli/CommandLine.java#L10517-L10517) |
| `public boolean isSubgroupOf(ArgGroupSpec group)` | Returns true if this group is a subgroup (or a nested sub-subgroup, to any level of depth) of the specified group, false otherwise. param: group the group to check if it contains this group; return: true if this group is a subgroup or a nested sub-subgroup of the specified group [src/main/java/picocli/CommandLine.java:L10525-10531](../src/main/java/picocli/CommandLine.java#L10525-L10531) |
| `public ITypeInfo typeInfo()` | Returns the type info for the annotated program element associated with this group. return: type information that does not require Class objects and be constructed both at runtime and compile time [src/main/java/picocli/CommandLine.java:L10535-10535](../src/main/java/picocli/CommandLine.java#L10535-L10535) |
| `public IGetter getter()` | Returns the IGetter that is responsible for supplying the value of the annotated program element associated with this group. [src/main/java/picocli/CommandLine.java:L10538-10538](../src/main/java/picocli/CommandLine.java#L10538-L10538) |
| `public ISetter setter()` | Returns the ISetter that is responsible for modifying the value of the annotated program element associated with this group. [src/main/java/picocli/CommandLine.java:L10540-10540](../src/main/java/picocli/CommandLine.java#L10540-L10540) |
| `public IScope scope()` | Returns the IScope that determines where the setter sets the value (or the getter gets the value) of the annotated program element associated with this group. [src/main/java/picocli/CommandLine.java:L10542-10542](../src/main/java/picocli/CommandLine.java#L10542-L10542) |
| `public Set<ArgSpec> args()` | Returns the options and positional parameters in this group; may be empty but not null. [src/main/java/picocli/CommandLine.java:L10564-10564](../src/main/java/picocli/CommandLine.java#L10564-L10564) |
| `public Set<ArgSpec> requiredArgs()` | Returns the required options and positional parameters in this group; may be empty but not null. [src/main/java/picocli/CommandLine.java:L10566-10572](../src/main/java/picocli/CommandLine.java#L10566-L10572) |
| `public List<PositionalParamSpec> positionalParameters()` | Returns the list of positional parameters configured for this group. return: an immutable list of positional parameters in this group. [src/main/java/picocli/CommandLine.java:L10576-10580](../src/main/java/picocli/CommandLine.java#L10576-L10580) |
| `public List<OptionSpec> options()` | Returns the list of options configured for this group. return: an immutable list of options in this group. [src/main/java/picocli/CommandLine.java:L10583-10587](../src/main/java/picocli/CommandLine.java#L10583-L10587) |
| `public List<OptionSpec> allOptionsNested()` | Returns all options configured for this group and all subgroups. return: an immutable list of all options in this group and its subgroups. [src/main/java/picocli/CommandLine.java:L10591-10593](../src/main/java/picocli/CommandLine.java#L10591-L10593) |
| `public List<PositionalParamSpec> allPositionalParametersNested()` | Returns all positional parameters configured for this group and all subgroups. return: an immutable list of all positional parameters in this group and its subgroups. [src/main/java/picocli/CommandLine.java:L10609-10611](../src/main/java/picocli/CommandLine.java#L10609-L10611) |
| `public String synopsis()` | Returns the synopsis of this group. [src/main/java/picocli/CommandLine.java:L10621-10623](../src/main/java/picocli/CommandLine.java#L10621-L10623) |
| `public Text synopsisText(Help.ColorScheme colorScheme, Set<ArgSpec> outparam_groupArgs)` | Returns the synopsis of this group. param: colorScheme the color scheme to use for options and positional parameters in this group and subgroups; param: outparam_groupArgs all options and positional parameters in the groups this method generates a synopsis for; these options and positional parameters should be excluded from appearing elsewhere in the synopsis; return: the synopsis Text [src/main/java/picocli/CommandLine.java:L10636-10651](../src/main/java/picocli/CommandLine.java#L10636-L10651) |
| `public Help.IParamLabelRenderer createLabelRenderer(CommandSpec commandSpec)` |  [src/main/java/picocli/CommandLine.java:L10734-10736](../src/main/java/picocli/CommandLine.java#L10734-L10736) |
| `public Messages messages()` | Returns the Messages for this argument group specification, or null. [src/main/java/picocli/CommandLine.java:L10738-10738](../src/main/java/picocli/CommandLine.java#L10738-L10738) |
| `public ArgGroupSpec messages(Messages msgs)` | Sets the Messages for this ArgGroupSpec, and returns this ArgGroupSpec. param: msgs the new Messages value, may be null [src/main/java/picocli/CommandLine.java:L10744-10748](../src/main/java/picocli/CommandLine.java#L10744-L10748) |
| `@Override public boolean equals(Object obj)` |  [src/main/java/picocli/CommandLine.java:L10756-10768](../src/main/java/picocli/CommandLine.java#L10756-L10768) |
| `@Override public int hashCode()` |  [src/main/java/picocli/CommandLine.java:L10770-10781](../src/main/java/picocli/CommandLine.java#L10770-L10781) |
| `@Override public String toString()` |  [src/main/java/picocli/CommandLine.java:L10783-10788](../src/main/java/picocli/CommandLine.java#L10783-L10788) |

**CommandLine.Model.ArgGroupSpec.Builder** — [src/main/java/picocli/CommandLine.java:L10907-11060](../src/main/java/picocli/CommandLine.java#L10907-L11060)

Builder responsible for creating valid ArgGroupSpec objects.

| Declaration | Contract and source |
|---|---|
| `public static class Builder` | Builder responsible for creating valid ArgGroupSpec objects. [src/main/java/picocli/CommandLine.java:L10907-11060](../src/main/java/picocli/CommandLine.java#L10907-L11060) |
| `public Builder updateArgGroupAttributes(ArgGroup group)` | Updates this builder from the specified annotation values. param: group annotation values; return: this builder for method chaining [src/main/java/picocli/CommandLine.java:L10937-10945](../src/main/java/picocli/CommandLine.java#L10937-L10945) |
| `public ArgGroupSpec build()` | Returns a valid ArgGroupSpec instance. [src/main/java/picocli/CommandLine.java:L10948-10948](../src/main/java/picocli/CommandLine.java#L10948-L10948) |
| `public boolean exclusive()` | Returns whether this is a mutually exclusive group; true by default. [src/main/java/picocli/CommandLine.java:L10953-10953](../src/main/java/picocli/CommandLine.java#L10953-L10953) |
| `public Builder exclusive(boolean newValue)` | Sets whether this is a mutually exclusive group; true by default. [src/main/java/picocli/CommandLine.java:L10957-10957](../src/main/java/picocli/CommandLine.java#L10957-L10957) |
| `public Range multiplicity()` | Returns the multiplicity of this group: how many occurrences it may have on the command line; "0..1" (optional) by default. [src/main/java/picocli/CommandLine.java:L10965-10965](../src/main/java/picocli/CommandLine.java#L10965-L10965) |
| `public Builder multiplicity(String newValue)` | Sets the multiplicity of this group: how many occurrences it may have on the command line; "0..1" (optional) by default. [src/main/java/picocli/CommandLine.java:L10972-10972](../src/main/java/picocli/CommandLine.java#L10972-L10972) |
| `public Builder multiplicity(Range newValue)` | Sets the multiplicity of this group: how many occurrences it may have on the command line; "0..1" (optional) by default. [src/main/java/picocli/CommandLine.java:L10979-10979](../src/main/java/picocli/CommandLine.java#L10979-L10979) |
| `public boolean validate()` | Returns whether picocli should validate the rules of this group: for a mutually exclusive group this means that no more than one arguments in the group is specified on the command line; for a co-occurring group this means that all arguments in the group are specified on the command line. [src/main/java/picocli/CommandLine.java:L10986-10986](../src/main/java/picocli/CommandLine.java#L10986-L10986) |
| `public Builder validate(boolean newValue)` | Sets whether picocli should validate the rules of this group: for a mutually exclusive group this means that no more than one arguments in the group is specified on the command line; for a co-occurring group this means that all arguments in the group are specified on the command line. [src/main/java/picocli/CommandLine.java:L10992-10992](../src/main/java/picocli/CommandLine.java#L10992-L10992) |
| `public int order()` | Returns the position in the options list in the usage help message at which this group should be shown. [src/main/java/picocli/CommandLine.java:L10997-10997](../src/main/java/picocli/CommandLine.java#L10997-L10997) |
| `public Builder order(int order)` | Sets the position in the options list in the usage help message at which this group should be shown, and returns this builder. [src/main/java/picocli/CommandLine.java:L11000-11000](../src/main/java/picocli/CommandLine.java#L11000-L11000) |
| `public String heading()` | Returns the heading of this group, used when generating the usage documentation. [src/main/java/picocli/CommandLine.java:L11004-11004](../src/main/java/picocli/CommandLine.java#L11004-L11004) |
| `public Builder heading(String newValue)` | Sets the heading of this group (may be null), used when generating the usage documentation. [src/main/java/picocli/CommandLine.java:L11008-11008](../src/main/java/picocli/CommandLine.java#L11008-L11008) |
| `public String headingKey()` | Returns the heading key of this group, used to get the heading from a resource bundle. [src/main/java/picocli/CommandLine.java:L11012-11012](../src/main/java/picocli/CommandLine.java#L11012-L11012) |
| `public Builder headingKey(String newValue)` | Sets the heading key of this group, used to get the heading from a resource bundle. [src/main/java/picocli/CommandLine.java:L11015-11015](../src/main/java/picocli/CommandLine.java#L11015-L11015) |
| `public ITypeInfo typeInfo()` | Returns the type info for the annotated program element associated with this group. return: type information that does not require Class objects and be constructed both at runtime and compile time [src/main/java/picocli/CommandLine.java:L11020-11020](../src/main/java/picocli/CommandLine.java#L11020-L11020) |
| `public Builder typeInfo(ITypeInfo newValue)` | Sets the type info for the annotated program element associated with this group, and returns this builder. param: newValue type information that does not require Class objects and be constructed both at runtime and compile time [src/main/java/picocli/CommandLine.java:L11024-11024](../src/main/java/picocli/CommandLine.java#L11024-L11024) |
| `public IGetter getter()` | Returns the IGetter that is responsible for supplying the value of the annotated program element associated with this group. [src/main/java/picocli/CommandLine.java:L11027-11027](../src/main/java/picocli/CommandLine.java#L11027-L11027) |
| `public Builder getter(IGetter getter)` | Sets the IGetter that is responsible for getting the value of the annotated program element associated with this group, and returns this builder. [src/main/java/picocli/CommandLine.java:L11029-11029](../src/main/java/picocli/CommandLine.java#L11029-L11029) |
| `public ISetter setter()` | Returns the ISetter that is responsible for modifying the value of the annotated program element associated with this group. [src/main/java/picocli/CommandLine.java:L11032-11032](../src/main/java/picocli/CommandLine.java#L11032-L11032) |
| `public Builder setter(ISetter setter)` | Sets the ISetter that is responsible for modifying the value of the annotated program element associated with this group, and returns this builder. [src/main/java/picocli/CommandLine.java:L11034-11034](../src/main/java/picocli/CommandLine.java#L11034-L11034) |
| `public IScope scope()` | Returns the IScope that determines where the setter sets the value (or the getter gets the value) of the annotated program element associated with this group. [src/main/java/picocli/CommandLine.java:L11037-11037](../src/main/java/picocli/CommandLine.java#L11037-L11037) |
| `public Builder scope(IScope scope)` | Sets the IScope that targets where the setter sets the value of the annotated program element associated with this group, and returns this builder. [src/main/java/picocli/CommandLine.java:L11039-11039](../src/main/java/picocli/CommandLine.java#L11039-L11039) |
| `public Builder addArg(ArgSpec arg)` | Adds the specified argument to the list of options and positional parameters that depend on this group. [src/main/java/picocli/CommandLine.java:L11042-11042](../src/main/java/picocli/CommandLine.java#L11042-L11042) |
| `public List<ArgSpec> args()` | Returns the list of options and positional parameters that depend on this group. [src/main/java/picocli/CommandLine.java:L11045-11045](../src/main/java/picocli/CommandLine.java#L11045-L11045) |
| `public Builder addSubgroup(ArgGroupSpec group)` | Adds the specified group to the list of subgroups that this group is composed of. [src/main/java/picocli/CommandLine.java:L11048-11048](../src/main/java/picocli/CommandLine.java#L11048-L11048) |
| `public List<ArgGroupSpec> subgroups()` | Returns the list of subgroups that this group is composed of. [src/main/java/picocli/CommandLine.java:L11051-11051](../src/main/java/picocli/CommandLine.java#L11051-L11051) |
| `public Builder addSpecElement(IAnnotatedElement element)` | Adds the specified {@literal @Spec} annotated program element to the list of spec elements for this group. [src/main/java/picocli/CommandLine.java:L11055-11055](../src/main/java/picocli/CommandLine.java#L11055-L11055) |
| `public List<IAnnotatedElement> specElements()` | Returns the list of program elements annotated with {@literal @Spec} configured for this group. [src/main/java/picocli/CommandLine.java:L11059-11059](../src/main/java/picocli/CommandLine.java#L11059-L11059) |

**CommandLine.Model.UnmatchedArgsBinding** — [src/main/java/picocli/CommandLine.java:L11067-11132](../src/main/java/picocli/CommandLine.java#L11067-L11132)

This class allows applications to specify a custom binding that will be invoked for unmatched arguments.

| Declaration | Contract and source |
|---|---|
| `public static class UnmatchedArgsBinding` | This class allows applications to specify a custom binding that will be invoked for unmatched arguments. [src/main/java/picocli/CommandLine.java:L11067-11132](../src/main/java/picocli/CommandLine.java#L11067-L11132) |
| `public static UnmatchedArgsBinding forStringArrayConsumer(ISetter setter)` | Creates a UnmatchedArgsBinding for a setter that consumes String[] objects. param: setter consumes the String[] array with unmatched arguments. [src/main/java/picocli/CommandLine.java:L11074-11074](../src/main/java/picocli/CommandLine.java#L11074-L11074) |
| `public static UnmatchedArgsBinding forStringCollectionSupplier(IGetter getter)` | Creates a UnmatchedArgsBinding for a getter that produces a Collection that the unmatched arguments can be added to. param: getter supplies a Collection that the unmatched arguments can be added to. [src/main/java/picocli/CommandLine.java:L11078-11078](../src/main/java/picocli/CommandLine.java#L11078-L11078) |
| `public IGetter getter()` | Returns the getter responsible for producing a Collection that the unmatched arguments can be added to. [src/main/java/picocli/CommandLine.java:L11093-11093](../src/main/java/picocli/CommandLine.java#L11093-L11093) |
| `public ISetter setter()` | Returns the setter responsible for consuming the unmatched arguments. [src/main/java/picocli/CommandLine.java:L11095-11095](../src/main/java/picocli/CommandLine.java#L11095-L11095) |

**CommandLine.Model.MethodParam** — [src/main/java/picocli/CommandLine.java:L11135-11168](../src/main/java/picocli/CommandLine.java#L11135-L11168)

Command method parameter, similar to java.lang.reflect.Parameter (not available before Java 8).

| Declaration | Contract and source |
|---|---|
| `public static class MethodParam extends AccessibleObject` | Command method parameter, similar to java.lang.reflect.Parameter (not available before Java 8). [src/main/java/picocli/CommandLine.java:L11135-11168](../src/main/java/picocli/CommandLine.java#L11135-L11168) |
| `@SuppressWarnings("deprecation") // AccessibleObject() in AccessibleObject has been deprecated public MethodParam(Method method, int paramIndex)` |  [src/main/java/picocli/CommandLine.java:L11140-11152](../src/main/java/picocli/CommandLine.java#L11140-L11152) |
| `public Type getParameterizedType()` |  [src/main/java/picocli/CommandLine.java:L11153-11153](../src/main/java/picocli/CommandLine.java#L11153-L11153) |
| `public String getName()` |  [src/main/java/picocli/CommandLine.java:L11154-11154](../src/main/java/picocli/CommandLine.java#L11154-L11154) |
| `public Class<?> getType()` |  [src/main/java/picocli/CommandLine.java:L11155-11155](../src/main/java/picocli/CommandLine.java#L11155-L11155) |
| `public Method getDeclaringExecutable()` |  [src/main/java/picocli/CommandLine.java:L11156-11156](../src/main/java/picocli/CommandLine.java#L11156-L11156) |
| `@Override public <T extends Annotation> T getAnnotation(Class<T> annotationClass)` |  [src/main/java/picocli/CommandLine.java:L11157-11162](../src/main/java/picocli/CommandLine.java#L11157-L11162) |
| `@Override public Annotation[] getDeclaredAnnotations()` |  [src/main/java/picocli/CommandLine.java:L11163-11163](../src/main/java/picocli/CommandLine.java#L11163-L11163) |
| `@Override public void setAccessible(boolean flag) throws SecurityException` |  [src/main/java/picocli/CommandLine.java:L11164-11164](../src/main/java/picocli/CommandLine.java#L11164-L11164) |
| `@SuppressWarnings("deprecation") @Override public boolean isAccessible() throws SecurityException` |  [src/main/java/picocli/CommandLine.java:L11165-11166](../src/main/java/picocli/CommandLine.java#L11165-L11166) |
| `@Override public String toString()` |  [src/main/java/picocli/CommandLine.java:L11167-11167](../src/main/java/picocli/CommandLine.java#L11167-L11167) |

**CommandLine.Model.ITypeInfo** — [src/main/java/picocli/CommandLine.java:L11175-11211](../src/main/java/picocli/CommandLine.java#L11175-L11211)

Encapculates type information for an option or parameter to make this information available both at runtime and at compile time (when Class values are not available).

| Declaration | Contract and source |
|---|---|
| `public interface ITypeInfo` | Encapculates type information for an option or parameter to make this information available both at runtime and at compile time (when Class values are not available). [src/main/java/picocli/CommandLine.java:L11175-11211](../src/main/java/picocli/CommandLine.java#L11175-L11211) |
| `boolean isBoolean();` | Returns true if #getType() is boolean or java.lang.Boolean. [src/main/java/picocli/CommandLine.java:L11177-11177](../src/main/java/picocli/CommandLine.java#L11177-L11177) |
| `boolean isMultiValue();` | Returns true if #getType() is an array, map or collection. [src/main/java/picocli/CommandLine.java:L11180-11180](../src/main/java/picocli/CommandLine.java#L11180-L11180) |
| `boolean isOptional();` | Returns true if #getType() is java.util.Optional [src/main/java/picocli/CommandLine.java:L11184-11184](../src/main/java/picocli/CommandLine.java#L11184-L11184) |
| `boolean isArray();` | Returns true if this type is an array multi-value type. [src/main/java/picocli/CommandLine.java:L11187-11187](../src/main/java/picocli/CommandLine.java#L11187-L11187) |
| `boolean isCollection();` |  [src/main/java/picocli/CommandLine.java:L11188-11188](../src/main/java/picocli/CommandLine.java#L11188-L11188) |
| `boolean isMap();` |  [src/main/java/picocli/CommandLine.java:L11189-11189](../src/main/java/picocli/CommandLine.java#L11189-L11189) |
| `boolean isEnum();` | Returns true if #getType() is an enum. [src/main/java/picocli/CommandLine.java:L11191-11191](../src/main/java/picocli/CommandLine.java#L11191-L11191) |
| `List<String> getEnumConstantNames();` |  [src/main/java/picocli/CommandLine.java:L11192-11192](../src/main/java/picocli/CommandLine.java#L11192-L11192) |
| `String getClassName();` |  [src/main/java/picocli/CommandLine.java:L11193-11193](../src/main/java/picocli/CommandLine.java#L11193-L11193) |
| `String getClassSimpleName();` |  [src/main/java/picocli/CommandLine.java:L11194-11194](../src/main/java/picocli/CommandLine.java#L11194-L11194) |
| `List<ITypeInfo> getAuxiliaryTypeInfos();` | Returns type information of components or elements of a multivalue type. [src/main/java/picocli/CommandLine.java:L11196-11196](../src/main/java/picocli/CommandLine.java#L11196-L11196) |
| `List<String> getActualGenericTypeArguments();` | Returns the names of the type arguments if this is a generic type. [src/main/java/picocli/CommandLine.java:L11198-11198](../src/main/java/picocli/CommandLine.java#L11198-L11198) |
| `Class<?> getType();` | Returns the class that the option or parameter value should be converted to when matched on the command line. return: the class that the option or parameter value should be converted to [src/main/java/picocli/CommandLine.java:L11204-11204](../src/main/java/picocli/CommandLine.java#L11204-L11204) |
| `Class<?>[] getAuxiliaryTypes();` | Returns the component class of an array, or the parameter type of a generic Collection, or the parameter types of the key and the value of a generic Map. return: the component type or types of an array, Collection or Map type [src/main/java/picocli/CommandLine.java:L11210-11210](../src/main/java/picocli/CommandLine.java#L11210-L11210) |

**CommandLine.Model.IAnnotatedElement** — [src/main/java/picocli/CommandLine.java:L11387-11411](../src/main/java/picocli/CommandLine.java#L11387-L11411)

Internal interface to allow annotation processors to construct a command model at compile time.

| Declaration | Contract and source |
|---|---|
| `public interface IAnnotatedElement` | Internal interface to allow annotation processors to construct a command model at compile time. [src/main/java/picocli/CommandLine.java:L11387-11411](../src/main/java/picocli/CommandLine.java#L11387-L11411) |
| `Object userObject();` |  [src/main/java/picocli/CommandLine.java:L11388-11388](../src/main/java/picocli/CommandLine.java#L11388-L11388) |
| `boolean isAnnotationPresent(Class<? extends Annotation> annotationClass);` |  [src/main/java/picocli/CommandLine.java:L11389-11389](../src/main/java/picocli/CommandLine.java#L11389-L11389) |
| `<T extends Annotation> T getAnnotation(Class<T> annotationClass);` |  [src/main/java/picocli/CommandLine.java:L11390-11390](../src/main/java/picocli/CommandLine.java#L11390-L11390) |
| `String getName();` |  [src/main/java/picocli/CommandLine.java:L11391-11391](../src/main/java/picocli/CommandLine.java#L11391-L11391) |
| `String getMixinName();` |  [src/main/java/picocli/CommandLine.java:L11392-11392](../src/main/java/picocli/CommandLine.java#L11392-L11392) |
| `boolean isArgSpec();` |  [src/main/java/picocli/CommandLine.java:L11393-11393](../src/main/java/picocli/CommandLine.java#L11393-L11393) |
| `boolean isOption();` |  [src/main/java/picocli/CommandLine.java:L11394-11394](../src/main/java/picocli/CommandLine.java#L11394-L11394) |
| `boolean isParameter();` |  [src/main/java/picocli/CommandLine.java:L11395-11395](../src/main/java/picocli/CommandLine.java#L11395-L11395) |
| `boolean isArgGroup();` |  [src/main/java/picocli/CommandLine.java:L11396-11396](../src/main/java/picocli/CommandLine.java#L11396-L11396) |
| `boolean isMixin();` |  [src/main/java/picocli/CommandLine.java:L11397-11397](../src/main/java/picocli/CommandLine.java#L11397-L11397) |
| `boolean isUnmatched();` |  [src/main/java/picocli/CommandLine.java:L11398-11398](../src/main/java/picocli/CommandLine.java#L11398-L11398) |
| `boolean isSpec();` |  [src/main/java/picocli/CommandLine.java:L11399-11399](../src/main/java/picocli/CommandLine.java#L11399-L11399) |
| `boolean isParentCommand();` |  [src/main/java/picocli/CommandLine.java:L11400-11400](../src/main/java/picocli/CommandLine.java#L11400-L11400) |
| `boolean isMultiValue();` |  [src/main/java/picocli/CommandLine.java:L11401-11401](../src/main/java/picocli/CommandLine.java#L11401-L11401) |
| `boolean isInteractive();` |  [src/main/java/picocli/CommandLine.java:L11402-11402](../src/main/java/picocli/CommandLine.java#L11402-L11402) |
| `boolean hasInitialValue();` |  [src/main/java/picocli/CommandLine.java:L11403-11403](../src/main/java/picocli/CommandLine.java#L11403-L11403) |
| `boolean isMethodParameter();` |  [src/main/java/picocli/CommandLine.java:L11404-11404](../src/main/java/picocli/CommandLine.java#L11404-L11404) |
| `int getMethodParamPosition();` |  [src/main/java/picocli/CommandLine.java:L11405-11405](../src/main/java/picocli/CommandLine.java#L11405-L11405) |
| `CommandLine.Model.IScope scope();` |  [src/main/java/picocli/CommandLine.java:L11406-11406](../src/main/java/picocli/CommandLine.java#L11406-L11406) |
| `CommandLine.Model.IGetter getter();` |  [src/main/java/picocli/CommandLine.java:L11407-11407](../src/main/java/picocli/CommandLine.java#L11407-L11407) |
| `CommandLine.Model.ISetter setter();` |  [src/main/java/picocli/CommandLine.java:L11408-11408](../src/main/java/picocli/CommandLine.java#L11408-L11408) |
| `ITypeInfo getTypeInfo();` |  [src/main/java/picocli/CommandLine.java:L11409-11409](../src/main/java/picocli/CommandLine.java#L11409-L11409) |
| `String getToString();` |  [src/main/java/picocli/CommandLine.java:L11410-11410](../src/main/java/picocli/CommandLine.java#L11410-L11410) |

**CommandLine.Model.IExtensible** — [src/main/java/picocli/CommandLine.java:L11425-11429](../src/main/java/picocli/CommandLine.java#L11425-L11429)

Interface to allow extending the capabilities of other interface without Java 8 default methods.

| Declaration | Contract and source |
|---|---|
| `public interface IExtensible` | Interface to allow extending the capabilities of other interface without Java 8 default methods. [src/main/java/picocli/CommandLine.java:L11425-11429](../src/main/java/picocli/CommandLine.java#L11425-L11429) |
| `<T> T getExtension(Class<T> cls);` | Returns an instance of the specified class, or null if this extension is not supported. param: cls class of the desired extension [src/main/java/picocli/CommandLine.java:L11428-11428](../src/main/java/picocli/CommandLine.java#L11428-L11428) |

**CommandLine.Model.Messages** — [src/main/java/picocli/CommandLine.java:L11663-11816](../src/main/java/picocli/CommandLine.java#L11663-L11816)

Utility class for getting resource bundle strings.

| Declaration | Contract and source |
|---|---|
| `public static class Messages` | Utility class for getting resource bundle strings. [src/main/java/picocli/CommandLine.java:L11663-11816](../src/main/java/picocli/CommandLine.java#L11663-L11816) |
| `public Messages(CommandSpec spec, String baseName)` |  [src/main/java/picocli/CommandLine.java:L11670-11672](../src/main/java/picocli/CommandLine.java#L11670-L11672) |
| `public Messages(CommandSpec spec, ResourceBundle rb)` |  [src/main/java/picocli/CommandLine.java:L11673-11675](../src/main/java/picocli/CommandLine.java#L11673-L11675) |
| `public Messages(CommandSpec spec, String baseName, ResourceBundle rb)` |  [src/main/java/picocli/CommandLine.java:L11676-11684](../src/main/java/picocli/CommandLine.java#L11676-L11684) |
| `public Messages parent()` |  [src/main/java/picocli/CommandLine.java:L11704-11718](../src/main/java/picocli/CommandLine.java#L11704-L11718) |
| `public static final void setLoadBundles(boolean loadBundles)` | During annotation processing, resource bundles may not be available on the classpath and thereby cause failures. param: loadBundles true if bundles should be loaded (default), false if bundles should not be loaded [src/main/java/picocli/CommandLine.java:L11734-11737](../src/main/java/picocli/CommandLine.java#L11734-L11737) |
| `public static Messages copy(CommandSpec spec, Messages original)` | Returns a copy of the specified Messages object with the CommandSpec replaced by the specified one. param: spec the CommandSpec of the returned Messages; param: original the Messages object whose ResourceBundle to reference; return: a Messages object with the specified CommandSpec and the ResourceBundle of the specified Messages object [src/main/java/picocli/CommandLine.java:L11744-11746](../src/main/java/picocli/CommandLine.java#L11744-L11746) |
| `public static boolean empty(Messages messages)` | Returns true if the specified Messages is null, has a null ResourceBundle, or has a null parent Messages. [src/main/java/picocli/CommandLine.java:L11748-11748](../src/main/java/picocli/CommandLine.java#L11748-L11748) |
| `public String getString(String key, String defaultValue)` | Returns the String value found in the resource bundle for the specified key, or the specified default value if not found. param: key unqualified resource bundle key. This method will first try to find a value by qualifying the key with the command's fully qualified name, and if not found, it will try with the unqualified key.; param: defaultValue value to return if the resource bundle is null or empty, or if no value was found by the qualified or unqualified key; return: the String value found in the resource bundle for the specified key, or the specified default value [src/main/java/picocli/CommandLine.java:L11756-11763](../src/main/java/picocli/CommandLine.java#L11756-L11763) |
| `public String[] getStringArray(String key, String[] defaultValues)` | Returns the String array value found in the resource bundle for the specified key, or the specified default value if not found. param: key unqualified resource bundle key. This method will first try to find a value by qualifying the key with the command's fully qualified name, and if not found, it will try with the unqualified key.; param: defaultValues value to return if the resource bundle is null or empty, or if no value was found by the qualified or unqualified key; return: the String array value found in the resource bundle for the specified key, or the specified default value [src/main/java/picocli/CommandLine.java:L11780-11787](../src/main/java/picocli/CommandLine.java#L11780-L11787) |
| `public static String resourceBundleBaseName(Messages messages)` | Returns the ResourceBundle of the specified Messages object or null if the specified Messages object is null. [src/main/java/picocli/CommandLine.java:L11806-11806](../src/main/java/picocli/CommandLine.java#L11806-L11806) |
| `public static ResourceBundle resourceBundle(Messages messages)` | Returns the ResourceBundle of the specified Messages object or null if the specified Messages object is null. [src/main/java/picocli/CommandLine.java:L11808-11808](../src/main/java/picocli/CommandLine.java#L11808-L11808) |
| `public String resourceBundleBaseName()` | Returns the base name of the ResourceBundle of this object or null. [src/main/java/picocli/CommandLine.java:L11811-11811](../src/main/java/picocli/CommandLine.java#L11811-L11811) |
| `public ResourceBundle resourceBundle()` | Returns the ResourceBundle of this object or null. [src/main/java/picocli/CommandLine.java:L11813-11813](../src/main/java/picocli/CommandLine.java#L11813-L11813) |
| `public CommandSpec commandSpec()` | Returns the CommandSpec of this object, never null. [src/main/java/picocli/CommandLine.java:L11815-11815](../src/main/java/picocli/CommandLine.java#L11815-L11815) |

**CommandLine.ParseResult** — [src/main/java/picocli/CommandLine.java:L12493-13369](../src/main/java/picocli/CommandLine.java#L12493-L13369)

Encapsulates the result of parsing an array of command line arguments.

| Declaration | Contract and source |
|---|---|
| `public static class ParseResult` | Encapsulates the result of parsing an array of command line arguments. [src/main/java/picocli/CommandLine.java:L12493-13369](../src/main/java/picocli/CommandLine.java#L12493-L13369) |
| `public static Builder builder(CommandSpec commandSpec)` | Creates and returns a new ParseResult.Builder for the specified command spec. [src/main/java/picocli/CommandLine.java:L12531-12531](../src/main/java/picocli/CommandLine.java#L12531-L12531) |
| `public List<GroupMatchContainer> findMatches(ArgGroupSpec group)` | Returns the matches for the specified argument group. [src/main/java/picocli/CommandLine.java:L12536-12538](../src/main/java/picocli/CommandLine.java#L12536-L12538) |
| `public List<GroupMatch> getGroupMatches()` | Returns the top-level container for the ArgGroupSpec match or matches found. [src/main/java/picocli/CommandLine.java:L12554-12556](../src/main/java/picocli/CommandLine.java#L12554-L12556) |
| `public OptionSpec matchedOption(char shortName)` | Returns the option with the specified short name, or null if no option with that name was matched on the command line. [src/main/java/picocli/CommandLine.java:L12568-12568](../src/main/java/picocli/CommandLine.java#L12568-L12568) |
| `public OptionSpec matchedOption(String name)` | Returns the option with the specified name, or null if no option with that name was matched on the command line. param: name used to search the matched options. May be an alias of the option name that was actually specified on the command line. The specified name may include option name prefix characters or not. [src/main/java/picocli/CommandLine.java:L12582-12582](../src/main/java/picocli/CommandLine.java#L12582-L12582) |
| `public PositionalParamSpec matchedPositional(int position)` | Returns the first PositionalParamSpec that matched an argument at the specified position, or null if no positional parameters were matched at that position. [src/main/java/picocli/CommandLine.java:L12585-12588](../src/main/java/picocli/CommandLine.java#L12585-L12588) |
| `public List<PositionalParamSpec> matchedPositionals(int position)` | Returns all PositionalParamSpec objects that matched an argument at the specified position, or an empty list if no positional parameters were matched at that position. [src/main/java/picocli/CommandLine.java:L12591-12594](../src/main/java/picocli/CommandLine.java#L12591-L12594) |
| `public CommandSpec commandSpec()` | Returns the CommandSpec for the matched command. [src/main/java/picocli/CommandLine.java:L12596-12596](../src/main/java/picocli/CommandLine.java#L12596-L12596) |
| `public boolean hasMatchedOption(char shortName)` | Returns whether an option whose aliases include the specified short name was matched on the command line. param: shortName used to search the matched options. May be an alias of the option name that was actually specified on the command line. [src/main/java/picocli/CommandLine.java:L12600-12600](../src/main/java/picocli/CommandLine.java#L12600-L12600) |
| `public boolean hasMatchedOption(String name)` | Returns whether an option whose aliases include the specified name was matched on the command line. param: name used to search the matched options. May be an alias of the option name that was actually specified on the command line. The specified name may include option name prefix characters or not. [src/main/java/picocli/CommandLine.java:L12604-12604](../src/main/java/picocli/CommandLine.java#L12604-L12604) |
| `public boolean hasMatchedOption(OptionSpec option)` | Returns whether the specified option was matched on the command line. [src/main/java/picocli/CommandLine.java:L12606-12606](../src/main/java/picocli/CommandLine.java#L12606-L12606) |
| `public boolean hasMatchedPositional(int position)` | Returns whether a positional parameter was matched at the specified position. [src/main/java/picocli/CommandLine.java:L12609-12609](../src/main/java/picocli/CommandLine.java#L12609-L12609) |
| `public boolean hasMatchedPositional(PositionalParamSpec positional)` | Returns whether the specified positional parameter was matched on the command line. [src/main/java/picocli/CommandLine.java:L12611-12611](../src/main/java/picocli/CommandLine.java#L12611-L12611) |
| `public Set<OptionSpec> matchedOptionsSet()` | Returns a set of matched options. [src/main/java/picocli/CommandLine.java:L12615-12615](../src/main/java/picocli/CommandLine.java#L12615-L12615) |
| `public List<OptionSpec> matchedOptions()` | Returns a list of matched options, in order they were matched on the command line. [src/main/java/picocli/CommandLine.java:L12620-12620](../src/main/java/picocli/CommandLine.java#L12620-L12620) |
| `public Set<PositionalParamSpec> matchedPositionalsSet()` | Returns a set of matched positional parameters. [src/main/java/picocli/CommandLine.java:L12624-12624](../src/main/java/picocli/CommandLine.java#L12624-L12624) |
| `public List<PositionalParamSpec> matchedPositionals()` | Returns a list of matched positional parameters, in order they were matched on the command line. [src/main/java/picocli/CommandLine.java:L12629-12629](../src/main/java/picocli/CommandLine.java#L12629-L12629) |
| `public List<ArgSpec> matchedArgs()` | Returns a list of matched options and positional parameters, in order they were matched on the command line. [src/main/java/picocli/CommandLine.java:L12634-12634](../src/main/java/picocli/CommandLine.java#L12634-L12634) |
| `public List<String> unmatched()` | Returns a list of command line arguments that did not match any options or positional parameters. [src/main/java/picocli/CommandLine.java:L12637-12637](../src/main/java/picocli/CommandLine.java#L12637-L12637) |
| `public List<String> originalArgs()` | Returns the original command line arguments that were passed to the CommandLine#parseArgs(String...) method, before @-file expansion. [src/main/java/picocli/CommandLine.java:L12641-12641](../src/main/java/picocli/CommandLine.java#L12641-L12641) |
| `public List<String> expandedArgs()` | Returns the command line arguments after @-files were expanded; these are the arguments that were actually parsed. [src/main/java/picocli/CommandLine.java:L12647-12647](../src/main/java/picocli/CommandLine.java#L12647-L12647) |
| `public List<Exception> errors()` | If ParserSpec#collectErrors is true, returns the list of exceptions that were encountered during parsing, otherwise, returns an empty list. [src/main/java/picocli/CommandLine.java:L12651-12651](../src/main/java/picocli/CommandLine.java#L12651-L12651) |
| `public <T> T matchedOptionValue(char shortName, T defaultValue)` | Returns the command line argument value of the option with the specified name, converted to the type of the option, or the specified default value if no option with the specified name was matched. [src/main/java/picocli/CommandLine.java:L12654-12654](../src/main/java/picocli/CommandLine.java#L12654-L12654) |
| `public <T> T matchedOptionValue(String name, T defaultValue)` | Returns the command line argument value of the option with the specified name, converted to the type of the option, or the specified default value if no option with the specified name was matched. [src/main/java/picocli/CommandLine.java:L12656-12656](../src/main/java/picocli/CommandLine.java#L12656-L12656) |
| `public <T> T matchedPositionalValue(int position, T defaultValue)` | Returns the command line argument value of the positional parameter at the specified position, converted to the type of the positional parameter, or the specified default value if no positional parameter was matched at that position. [src/main/java/picocli/CommandLine.java:L12662-12662](../src/main/java/picocli/CommandLine.java#L12662-L12662) |
| `public boolean hasSubcommand()` | Returns true if a subcommand was matched on the command line, false otherwise. [src/main/java/picocli/CommandLine.java:L12668-12668](../src/main/java/picocli/CommandLine.java#L12668-L12668) |
| `public ParseResult subcommand()` | Returns the ParseResult for the last subcommand of this command that was matched on the command line, or null if no subcommand was matched. [src/main/java/picocli/CommandLine.java:L12671-12671](../src/main/java/picocli/CommandLine.java#L12671-L12671) |
| `public List<ParseResult> subcommands()` | Returns a list with the ParseResult objects for each subcommand of this command that was matched on the command line or an empty list if no subcommands were matched. [src/main/java/picocli/CommandLine.java:L12677-12677](../src/main/java/picocli/CommandLine.java#L12677-L12677) |
| `public boolean isUsageHelpRequested()` | Returns true if one of the options that was matched on the command line is a usageHelp option. [src/main/java/picocli/CommandLine.java:L12680-12680](../src/main/java/picocli/CommandLine.java#L12680-L12680) |
| `public boolean isVersionHelpRequested()` | Returns true if one of the options that was matched on the command line is a versionHelp option. [src/main/java/picocli/CommandLine.java:L12683-12683](../src/main/java/picocli/CommandLine.java#L12683-L12683) |
| `public List<CommandLine> asCommandLineList()` | Returns this ParseResult as a list of CommandLine objects, one for each matched command/subcommand. [src/main/java/picocli/CommandLine.java:L12688-12690](../src/main/java/picocli/CommandLine.java#L12688-L12690) |

**CommandLine.ParseResult.Builder** — [src/main/java/picocli/CommandLine.java:L12705-12858](../src/main/java/picocli/CommandLine.java#L12705-L12858)

Builds immutable ParseResult instances.

| Declaration | Contract and source |
|---|---|
| `public static class Builder` | Builds immutable ParseResult instances. [src/main/java/picocli/CommandLine.java:L12705-12858](../src/main/java/picocli/CommandLine.java#L12705-L12858) |
| `public ParseResult build()` | Creates and returns a new ParseResult instance for this builder's configuration. [src/main/java/picocli/CommandLine.java:L12727-12729](../src/main/java/picocli/CommandLine.java#L12727-L12729) |
| `public Builder add(ArgSpec arg, int position)` | Adds the specified OptionSpec or PositionalParamSpec to the list of options and parameters that were matched on the command line. param: arg the matched OptionSpec or PositionalParamSpec; param: position the command line position at which the PositionalParamSpec was matched. Ignored for OptionSpecs.; return: this builder for method chaining [src/main/java/picocli/CommandLine.java:L12742-12749](../src/main/java/picocli/CommandLine.java#L12742-L12749) |
| `public Builder addOption(OptionSpec option)` | Adds the specified OptionSpec to the list of options that were matched on the command line. [src/main/java/picocli/CommandLine.java:L12752-12759](../src/main/java/picocli/CommandLine.java#L12752-L12759) |
| `public Builder addPositionalParam(PositionalParamSpec positionalParam, int position)` | Adds the specified PositionalParamSpec to the list of parameters that were matched on the command line. param: positionalParam the matched PositionalParamSpec; param: position the command line position at which the PositionalParamSpec was matched.; return: this builder for method chaining [src/main/java/picocli/CommandLine.java:L12764-12772](../src/main/java/picocli/CommandLine.java#L12764-L12772) |
| `public Builder addUnmatched(String arg)` | Adds the specified command line argument to the list of unmatched command line arguments. [src/main/java/picocli/CommandLine.java:L12784-12784](../src/main/java/picocli/CommandLine.java#L12784-L12784) |
| `public Builder addUnmatched(Stack<String> args)` | Adds all elements of the specified command line arguments stack to the list of unmatched command line arguments. [src/main/java/picocli/CommandLine.java:L12786-12789](../src/main/java/picocli/CommandLine.java#L12786-L12789) |
| `public Builder subcommand(ParseResult subcommand)` |  [src/main/java/picocli/CommandLine.java:L12797-12797](../src/main/java/picocli/CommandLine.java#L12797-L12797) |
| `public Builder originalArgs(String[] originalArgs)` | Sets the specified original command line arguments that were passed to the CommandLine#parseArgs(String...) method, before @-file expansion. [src/main/java/picocli/CommandLine.java:L12801-12801](../src/main/java/picocli/CommandLine.java#L12801-L12801) |
| `public Builder expandedArgs(Collection<String> expandedArgs)` | Sets the specified command line arguments after @-files were expanded; these are the arguments that were actually parsed. [src/main/java/picocli/CommandLine.java:L12807-12807](../src/main/java/picocli/CommandLine.java#L12807-L12807) |
| `public void addError(PicocliException ex)` |  [src/main/java/picocli/CommandLine.java:L12832-12834](../src/main/java/picocli/CommandLine.java#L12832-L12834) |

**CommandLine.ParseResult.GroupMatchContainer** — [src/main/java/picocli/CommandLine.java:L12898-13208](../src/main/java/picocli/CommandLine.java#L12898-L13208)

Provides information about an ArgGroup that was matched on the command line.

| Declaration | Contract and source |
|---|---|
| `public static class GroupMatchContainer` | Provides information about an ArgGroup that was matched on the command line. [src/main/java/picocli/CommandLine.java:L12898-13208](../src/main/java/picocli/CommandLine.java#L12898-L13208) |
| `public ArgGroupSpec group()` | Returns the ArgGroupSpec whose matches are captured in this GroupMatchContainer. [src/main/java/picocli/CommandLine.java:L12908-12908](../src/main/java/picocli/CommandLine.java#L12908-L12908) |
| `public List<GroupMatch> matches()` | Returns the list of GroupMatch instances: ArgGroupSpecs with a multiplicity greater than one may be matched multiple times. [src/main/java/picocli/CommandLine.java:L12912-12912](../src/main/java/picocli/CommandLine.java#L12912-L12912) |
| `@Override public String toString()` |  [src/main/java/picocli/CommandLine.java:L13005-13007](../src/main/java/picocli/CommandLine.java#L13005-L13007) |

**CommandLine.ParseResult.GroupMatch** — [src/main/java/picocli/CommandLine.java:L13215-13368](../src/main/java/picocli/CommandLine.java#L13215-L13368)

A group's multiplicity specifies how many matches of a group may appear on the command line.

| Declaration | Contract and source |
|---|---|
| `public static class GroupMatch` | A group's multiplicity specifies how many matches of a group may appear on the command line. [src/main/java/picocli/CommandLine.java:L13215-13368](../src/main/java/picocli/CommandLine.java#L13215-L13368) |
| `public boolean isEmpty()` | Returns true if this match has no matched arguments and no matched subgroups. [src/main/java/picocli/CommandLine.java:L13235-13235](../src/main/java/picocli/CommandLine.java#L13235-L13235) |
| `public ArgGroupSpec group()` | Returns the ArgGroupSpec of the container GroupMatchContainer of this match. [src/main/java/picocli/CommandLine.java:L13237-13237](../src/main/java/picocli/CommandLine.java#L13237-L13237) |
| `public GroupMatchContainer container()` | Returns the container GroupMatchContainer of this match. [src/main/java/picocli/CommandLine.java:L13239-13239](../src/main/java/picocli/CommandLine.java#L13239-L13239) |
| `public Map<ArgGroupSpec, GroupMatchContainer> matchedSubgroups()` | Returns matches for the subgroups, if any. [src/main/java/picocli/CommandLine.java:L13241-13241](../src/main/java/picocli/CommandLine.java#L13241-L13241) |
| `public List<Object> matchedValues(ArgSpec argSpec)` | Returns the values matched for the specified argument, converted to the type of the argument. [src/main/java/picocli/CommandLine.java:L13244-13244](../src/main/java/picocli/CommandLine.java#L13244-L13244) |
| `@Override public String toString()` |  [src/main/java/picocli/CommandLine.java:L13287-13289](../src/main/java/picocli/CommandLine.java#L13287-L13289) |

**CommandLine.HelpCommand** — [src/main/java/picocli/CommandLine.java:L15407-15475](../src/main/java/picocli/CommandLine.java#L15407-L15475)

Help command that can be installed as a subcommand on all application commands.

| Declaration | Contract and source |
|---|---|
| `@Command(name = "help", header = "Display help information about the specified command.", synopsisHeading = "%nUsage: ", helpCommand = true, description = {"%nWhen no COMMAND is given, the usage help for the main command is displayed.", "If a COMMAND is specified, the help for that command is shown.%n"}) public static final class HelpCommand implements IHelpCommandInitializable, IHelpCommandInitializable2, Runnable, Callable<Integer>` | Help command that can be installed as a subcommand on all application commands. [src/main/java/picocli/CommandLine.java:L15407-15475](../src/main/java/picocli/CommandLine.java#L15407-L15475) |
| `public void run()` | Invokes Help.ColorScheme) usage for the specified command, or for the parent command. [src/main/java/picocli/CommandLine.java:L15430-15430](../src/main/java/picocli/CommandLine.java#L15430-L15430) |
| `public Integer call()` |  [src/main/java/picocli/CommandLine.java:L15431-15460](../src/main/java/picocli/CommandLine.java#L15431-L15460) |
| `@Deprecated public void init(CommandLine helpCommandLine, Help.Ansi ansi, PrintStream out, PrintStream err)` | {@inheritDoc} [src/main/java/picocli/CommandLine.java:L15462-15467](../src/main/java/picocli/CommandLine.java#L15462-L15467) |
| `public void init(CommandLine helpCommandLine, Help.ColorScheme colorScheme, PrintWriter out, PrintWriter err)` | {@inheritDoc} [src/main/java/picocli/CommandLine.java:L15469-15474](../src/main/java/picocli/CommandLine.java#L15469-L15474) |

**CommandLine.IHelpCommandInitializable** — [src/main/java/picocli/CommandLine.java:L15488-15497](../src/main/java/picocli/CommandLine.java#L15488-L15497)

Help commands that provide usage help for other commands can implement this interface to be initialized with the information they need.

| Declaration | Contract and source |
|---|---|
| `@Deprecated public interface IHelpCommandInitializable` | Help commands that provide usage help for other commands can implement this interface to be initialized with the information they need. deprecated: use IHelpCommandInitializable2 instead [src/main/java/picocli/CommandLine.java:L15488-15497](../src/main/java/picocli/CommandLine.java#L15488-L15497) |
| `@Deprecated void init(CommandLine helpCommandLine, Help.Ansi ansi, PrintStream out, PrintStream err);` | Initializes this object with the information needed to implement a help command that provides usage help for other commands. param: helpCommandLine the CommandLine object associated with this help command. Implementors can use this to walk the command hierarchy and get access to the help command's parent and sibling commands.; param: ansi whether to use Ansi colors or not; param: out the stream to print the usage help message to; param: err the error stream to print any diagnostic messages to, in addition to the output from the exception handler [src/main/java/picocli/CommandLine.java:L15496-15496](../src/main/java/picocli/CommandLine.java#L15496-L15496) |

**CommandLine.IHelpCommandInitializable2** — [src/main/java/picocli/CommandLine.java:L15509-15518](../src/main/java/picocli/CommandLine.java#L15509-L15518)

Help commands that provide usage help for other commands can implement this interface to be initialized with the information they need.

| Declaration | Contract and source |
|---|---|
| `public interface IHelpCommandInitializable2` | Help commands that provide usage help for other commands can implement this interface to be initialized with the information they need. [src/main/java/picocli/CommandLine.java:L15509-15518](../src/main/java/picocli/CommandLine.java#L15509-L15518) |
| `void init(CommandLine helpCommandLine, Help.ColorScheme colorScheme, PrintWriter outWriter, PrintWriter errWriter);` | Initializes this object with the information needed to implement a help command that provides usage help for other commands. param: helpCommandLine the CommandLine object associated with this help command. Implementors can use this to walk the command hierarchy and get access to the help command's parent and sibling commands.; param: colorScheme the color scheme to use when printing help, including whether to use Ansi colors or not; param: outWriter the output writer to print the usage help message to; param: errWriter the error writer to print any diagnostic messages to, in addition to the output from the exception handler [src/main/java/picocli/CommandLine.java:L15517-15517](../src/main/java/picocli/CommandLine.java#L15517-L15517) |

**CommandLine.IHelpSectionRenderer** — [src/main/java/picocli/CommandLine.java:L15532-15541](../src/main/java/picocli/CommandLine.java#L15532-L15541)

Renders a section of the usage help message.

| Declaration | Contract and source |
|---|---|
| `public interface IHelpSectionRenderer` | Renders a section of the usage help message. [src/main/java/picocli/CommandLine.java:L15532-15541](../src/main/java/picocli/CommandLine.java#L15532-L15541) |
| `String render(Help help);` | Renders a section of the usage help, like header heading, header, synopsis heading, synopsis, description heading, description, etc. param: help the Help instance for which to render a section; return: the text for this section; may contain ANSI escape codes [src/main/java/picocli/CommandLine.java:L15540-15540](../src/main/java/picocli/CommandLine.java#L15540-L15540) |

**CommandLine.Help** — [src/main/java/picocli/CommandLine.java:L15581-18477](../src/main/java/picocli/CommandLine.java#L15581-L18477)

A collection of methods and inner classes that provide fine-grained control over the contents and layout of the usage help message to display to end users when help is requested or invalid input values were specified.

| Declaration | Contract and source |
|---|---|
| `public static class Help` | A collection of methods and inner classes that provide fine-grained control over the contents and layout of the usage help message to display to end users when help is requested or invalid input values were specified. [src/main/java/picocli/CommandLine.java:L15581-18477](../src/main/java/picocli/CommandLine.java#L15581-L18477) |
| `public final PositionalParamSpec AT_FILE_POSITIONAL_PARAM = PositionalParamSpec.builder() .paramLabel("${picocli.atfile.label:-@<filename>}").description("${picocli.atfile.description:-One or more argument files containing options.}").arity("0..*") .descriptionKey("picocli.atfile").build();` |  [src/main/java/picocli/CommandLine.java:L15589-15591](../src/main/java/picocli/CommandLine.java#L15589-L15591) |
| `public final OptionSpec END_OF_OPTIONS_OPTION = createEndOfOptionsOption(ParserSpec.DEFAULT_END_OF_OPTIONS_DELIMITER);` |  [src/main/java/picocli/CommandLine.java:L15593-15593](../src/main/java/picocli/CommandLine.java#L15593-L15593) |
| `public Help(Object command)` | Constructs a new Help instance with a default color scheme, initialized from annotations on the specified class and superclasses. param: command the annotated object to create usage help for [src/main/java/picocli/CommandLine.java:L15613-15615](../src/main/java/picocli/CommandLine.java#L15613-L15615) |
| `public Help(Object command, Ansi ansi)` | Constructs a new Help instance with a default color scheme, initialized from annotations on the specified class and superclasses. param: command the annotated object to create usage help for; param: ansi whether to emit ANSI escape codes or not [src/main/java/picocli/CommandLine.java:L15621-15623](../src/main/java/picocli/CommandLine.java#L15621-L15623) |
| `@Deprecated public Help(Object command, ColorScheme colorScheme)` | Constructs a new Help instance with the specified color scheme, initialized from annotations on the specified class and superclasses. param: command the annotated object to create usage help for; param: colorScheme the color scheme to use; deprecated: use picocli.CommandLine.Help.ColorScheme) [src/main/java/picocli/CommandLine.java:L15629-15631](../src/main/java/picocli/CommandLine.java#L15629-L15631) |
| `public Help(CommandSpec commandSpec, ColorScheme colorScheme)` | Constructs a new Help instance with the specified color scheme, initialized from annotations on the specified class and superclasses. param: commandSpec the command model to create usage help for; param: colorScheme the color scheme to use [src/main/java/picocli/CommandLine.java:L15636-15645](../src/main/java/picocli/CommandLine.java#L15636-L15645) |
| `public CommandSpec commandSpec()` | Returns the CommandSpec model that this Help was constructed with. [src/main/java/picocli/CommandLine.java:L15651-15651](../src/main/java/picocli/CommandLine.java#L15651-L15651) |
| `public ColorScheme colorScheme()` | Returns the ColorScheme model that this Help was constructed with. [src/main/java/picocli/CommandLine.java:L15655-15655](../src/main/java/picocli/CommandLine.java#L15655-L15655) |
| `public Map<String, Help> subcommands()` | Returns the map of non-hidden subcommand Help instances for this command Help. [src/main/java/picocli/CommandLine.java:L15664-15664](../src/main/java/picocli/CommandLine.java#L15664-L15664) |
| `public Map<String, Help> allSubcommands()` | Returns the map of all subcommand Help instances (including hidden commands) for this command Help. [src/main/java/picocli/CommandLine.java:L15669-15669](../src/main/java/picocli/CommandLine.java#L15669-L15669) |
| `public IParamLabelRenderer parameterLabelRenderer()` | Option and positional parameter value label renderer used for the synopsis line(s) and the option list. [src/main/java/picocli/CommandLine.java:L15679-15679](../src/main/java/picocli/CommandLine.java#L15679-L15679) |
| `public Help addAllSubcommands(Map<String, CommandLine> subcommands)` | Registers all specified subcommands with this Help. param: subcommands the subcommands of this command; return: this Help instance (for method chaining) [src/main/java/picocli/CommandLine.java:L15687-15692](../src/main/java/picocli/CommandLine.java#L15687-L15692) |
| `@Deprecated public Help addSubcommand(String commandName, Object command)` | Registers the specified subcommand as one of the visible commands in this Help. param: commandName the name of the subcommand to display in the usage message; param: command the CommandSpec or; return: this Help instance (for method chaining); deprecated: use #addAllSubcommands(Map) instead [src/main/java/picocli/CommandLine.java:L15732-15737](../src/main/java/picocli/CommandLine.java#L15732-L15737) |
| `public String fullSynopsis()` | Returns the full usage synopsis of this command. [src/main/java/picocli/CommandLine.java:L15748-15750](../src/main/java/picocli/CommandLine.java#L15748-L15750) |
| `@Deprecated public String synopsis()` | Returns a synopsis for the command without reserving space for the synopsis heading. return: a synopsis; deprecated: use #synopsis(int) instead [src/main/java/picocli/CommandLine.java:L15757-15757](../src/main/java/picocli/CommandLine.java#L15757-L15757) |
| `public String synopsis(int synopsisHeadingLength)` | Returns a synopsis for the command, reserving the specified space for the synopsis heading. param: synopsisHeadingLength the length of the synopsis heading that will be displayed on the same line; return: a synopsis [src/main/java/picocli/CommandLine.java:L15767-15775](../src/main/java/picocli/CommandLine.java#L15767-L15775) |
| `public String abbreviatedSynopsis()` | Generates a generic synopsis like [OPTIONS] [PARAM1 [PARAM2]...], omitting parts that don't apply to the command (e.g., does not show [OPTIONS] if the command has no options). return: a generic synopsis [src/main/java/picocli/CommandLine.java:L15780-15799](../src/main/java/picocli/CommandLine.java#L15780-L15799) |
| `@Deprecated public String detailedSynopsis(Comparator<OptionSpec> optionSort, boolean clusterBooleanOptions)` | Generates a detailed synopsis message showing all options and parameters. param: optionSort comparator to sort options or null if options should not be sorted; param: clusterBooleanOptions true if boolean short options should be clustered into a single string; return: a detailed synopsis; deprecated: use Comparator, boolean) instead. [src/main/java/picocli/CommandLine.java:L15806-15808](../src/main/java/picocli/CommandLine.java#L15806-L15808) |
| `public String detailedSynopsis(int synopsisHeadingLength, Comparator<OptionSpec> optionSort, boolean clusterBooleanOptions)` | Generates a detailed synopsis message showing all options and parameters. param: synopsisHeadingLength the length of the synopsis heading that will be displayed on the same line; param: optionSort comparator to sort options or null if options should not be sorted; param: clusterBooleanOptions true if boolean short options should be clustered into a single string; return: a detailed synopsis [src/main/java/picocli/CommandLine.java:L15817-15826](../src/main/java/picocli/CommandLine.java#L15817-L15826) |
| `public int synopsisHeadingLength()` | Returns the number of characters the synopsis heading will take on the same line as the synopsis. return: the number of characters the synopsis heading will take on the same line as the synopsis. [src/main/java/picocli/CommandLine.java:L16041-16044](../src/main/java/picocli/CommandLine.java#L16041-L16044) |
| `public Comparator<OptionSpec> createDefaultOptionSort()` | Returns a comparator for sorting options, or null, depending on the settings for this command. return: if sortOptions is selected, return a comparator for sorting options based on their short name. Otherwise, if any of the options has a non-default value for their order attribute, then return a comparator for sorting options based on the order attribute. Otherwise, return null to indicate that options should not be sorted. [src/main/java/picocli/CommandLine.java:L16080-16084](../src/main/java/picocli/CommandLine.java#L16080-L16084) |
| `public String optionList()` | Returns a description of all options in this command, including any argument groups. return: the fully formatted option list, including any argument groups [src/main/java/picocli/CommandLine.java:L16095-16097](../src/main/java/picocli/CommandLine.java#L16095-L16097) |
| `public String optionListExcludingGroups(List<OptionSpec> options)` | Returns a description of the specified list of options. param: options the options to display in the returned rendered section of the usage help message; return: the fully formatted portion of the option list for the specified options only (argument groups are not included) [src/main/java/picocli/CommandLine.java:L16112-16114](../src/main/java/picocli/CommandLine.java#L16112-L16114) |
| `public String optionList(Layout layout, Comparator<OptionSpec> optionSort, IParamLabelRenderer valueLabelRenderer)` | Sorts all Options with the specified comparator (if the comparator is non-null), then CommandLine.Help.IParamLabelRenderer) adds all non-hidden options to the specified TextTable and returns the result of TextTable.toString(). param: layout the layout responsible for rendering the option list; param: valueLabelRenderer used for options with a parameter; return: the fully formatted option list, including any argument groups [src/main/java/picocli/CommandLine.java:L16124-16127](../src/main/java/picocli/CommandLine.java#L16124-L16127) |
| `public String optionListExcludingGroups(List<OptionSpec> optionList, Layout layout, Comparator<OptionSpec> optionSort, IParamLabelRenderer valueLabelRenderer)` | Sorts all Options with the specified comparator (if the comparator is non-null), then CommandLine.Help.IParamLabelRenderer) adds the specified options to the specified TextTable and returns the result of TextTable.toString(). param: optionList the options to show (this may be a subset of the options in this command); it is the responsibility of the caller to remove options that should not be displayed; param: layout the layout responsible for rendering the option list; param: valueLabelRenderer used for options with a parameter; return: the fully formatted portion of the option list for the specified options only (argument groups are not included) [src/main/java/picocli/CommandLine.java:L16138-16146](../src/main/java/picocli/CommandLine.java#L16138-L16146) |
| `public String optionListGroupSections()` | Returns a rendered section of the usage help message that contains the argument groups that have a non-null heading. return: the fully formatted portion of the option list showing the argument groups [src/main/java/picocli/CommandLine.java:L16157-16159](../src/main/java/picocli/CommandLine.java#L16157-L16159) |
| `public List<ArgGroupSpec> optionSectionGroups()` | Returns the list of ArgGroupSpec instances in this command that have a non-null heading, most deeply nested argument groups first. [src/main/java/picocli/CommandLine.java:L16190-16194](../src/main/java/picocli/CommandLine.java#L16190-L16194) |
| `public String parameterList()` | Returns the rendered positional parameters section of the usage help message for all positional parameters in this command. return: the section of the usage help message that lists the parameters [src/main/java/picocli/CommandLine.java:L16207-16209](../src/main/java/picocli/CommandLine.java#L16207-L16209) |
| `public String parameterList(List<PositionalParamSpec> positionalParams)` | Returns the rendered positional parameters section of the usage help message for the specified positional parameters. param: positionalParams the positional parameters to display in the returned rendered section of the usage help message; the caller is responsible for removing parameters that should not be displayed; return: the section of the usage help message that lists the parameters [src/main/java/picocli/CommandLine.java:L16217-16219](../src/main/java/picocli/CommandLine.java#L16217-L16219) |
| `public String parameterList(Layout layout, IParamLabelRenderer paramLabelRenderer)` | Returns the rendered section of the usage help message that lists all positional parameters in this command with their descriptions. param: layout the layout to use; param: paramLabelRenderer for rendering parameter names; return: the section of the usage help message that lists the parameters [src/main/java/picocli/CommandLine.java:L16226-16228](../src/main/java/picocli/CommandLine.java#L16226-L16228) |
| `public String parameterList(List<PositionalParamSpec> positionalParams, Layout layout, IParamLabelRenderer paramLabelRenderer)` | Returns the rendered section of the usage help message that lists the specified parameters with their descriptions. param: positionalParams the positional parameters to display in the returned rendered section of the usage help message; the caller is responsible for removing parameters that should not be displayed; param: layout the layout to use; param: paramLabelRenderer for rendering parameter names; return: the section of the usage help message that lists the parameters [src/main/java/picocli/CommandLine.java:L16237-16240](../src/main/java/picocli/CommandLine.java#L16237-L16240) |
| `public boolean hasAtFileParameter()` | Returns true if the usage help should show the at file parameter in the parameter list, otherwise false. [src/main/java/picocli/CommandLine.java:L16244-16246](../src/main/java/picocli/CommandLine.java#L16244-L16246) |
| `public String atFileParameterList()` | Returns the section of the usage help message that lists the @-file and its description. return: the section of the usage help message that lists the @-file and its description [src/main/java/picocli/CommandLine.java:L16253-16261](../src/main/java/picocli/CommandLine.java#L16253-L16261) |
| `public String endOfOptionsList()` | Returns the section of the usage help message that lists the -- End of Options delimiter and its description. return: the section of the usage help message that lists the -- End of Options delimiter and its description. [src/main/java/picocli/CommandLine.java:L16268-16284](../src/main/java/picocli/CommandLine.java#L16268-L16284) |
| `@Deprecated public static StringBuilder join(Ansi ansi, int usageHelpWidth, String[] values, StringBuilder sb, Object... params)` | @deprecated Use int, boolean, String[], StringBuilder, Object...) instead deprecated: Use int, boolean, String[], StringBuilder, Object...) instead [src/main/java/picocli/CommandLine.java:L16306-16308](../src/main/java/picocli/CommandLine.java#L16306-L16308) |
| `public static StringBuilder join(Ansi ansi, int usageHelpWidth, boolean adjustCJK, String[] values, StringBuilder sb, Object... params)` | Formats each of the specified values and appends it to the specified StringBuilder. param: ansi whether the result should contain ANSI escape codes or not; param: usageHelpWidth the width of the usage help message; param: adjustCJK true if wide Chinese, Japanese and Korean characters should be counted as double the size of other characters for line-breaking purposes; param: values the values to format and append to the StringBuilder; param: sb the StringBuilder to collect the formatted strings; param: params the parameters to pass to the format method when formatting each value; return: the specified StringBuilder [src/main/java/picocli/CommandLine.java:L16319-16330](../src/main/java/picocli/CommandLine.java#L16319-L16330) |
| `public String customSynopsis(Object... params)` | Returns command custom synopsis as a string. param: params Arguments referenced by the format specifiers in the synopsis strings; return: the custom synopsis lines combined into a single String (which may be empty) [src/main/java/picocli/CommandLine.java:L16339-16341](../src/main/java/picocli/CommandLine.java#L16339-L16341) |
| `public String description(Object... params)` | Returns command description text as a string. param: params Arguments referenced by the format specifiers in the description strings; return: the description lines combined into a single String (which may be empty) [src/main/java/picocli/CommandLine.java:L16348-16350](../src/main/java/picocli/CommandLine.java#L16348-L16350) |
| `public String header(Object... params)` | Returns the command header text as a string. param: params Arguments referenced by the format specifiers in the header strings; return: the header lines combined into a single String (which may be empty) [src/main/java/picocli/CommandLine.java:L16357-16359](../src/main/java/picocli/CommandLine.java#L16357-L16359) |
| `public String footer(Object... params)` | Returns command footer text as a string. param: params Arguments referenced by the format specifiers in the footer strings; return: the footer lines combined into a single String (which may be empty) [src/main/java/picocli/CommandLine.java:L16366-16368](../src/main/java/picocli/CommandLine.java#L16366-L16368) |
| `public String headerHeading(Object... params)` | Returns the text displayed before the header text; the result of String.format(headerHeading, params). param: params the parameters to use to format the header heading; return: the formatted header heading [src/main/java/picocli/CommandLine.java:L16373-16375](../src/main/java/picocli/CommandLine.java#L16373-L16375) |
| `public String synopsisHeading(Object... params)` | Returns the text displayed before the synopsis text; the result of String.format(synopsisHeading, params). param: params the parameters to use to format the synopsis heading; return: the formatted synopsis heading [src/main/java/picocli/CommandLine.java:L16380-16382](../src/main/java/picocli/CommandLine.java#L16380-L16382) |
| `public String descriptionHeading(Object... params)` | Returns the text displayed before the description text; an empty string if there is no description, otherwise the result of String.format(descriptionHeading, params). param: params the parameters to use to format the description heading; return: the formatted description heading [src/main/java/picocli/CommandLine.java:L16388-16390](../src/main/java/picocli/CommandLine.java#L16388-L16390) |
| `public String parameterListHeading(Object... params)` | Returns the text displayed before the positional parameter list; an empty string if there are no positional parameters, otherwise the result of String.format(parameterListHeading, params). param: params the parameters to use to format the parameter list heading; return: the formatted parameter list heading [src/main/java/picocli/CommandLine.java:L16396-16401](../src/main/java/picocli/CommandLine.java#L16396-L16401) |
| `public String optionListHeading(Object... params)` | Returns the text displayed before the option list; an empty string if there are no options, otherwise the result of String.format(optionListHeading, params). param: params the parameters to use to format the option list heading; return: the formatted option list heading [src/main/java/picocli/CommandLine.java:L16407-16414](../src/main/java/picocli/CommandLine.java#L16407-L16414) |
| `public String commandListHeading(Object... params)` | Returns the text displayed before the command list; an empty string if there are no commands, otherwise the result of String.format(commandListHeading, params). param: params the parameters to use to format the command list heading; return: the formatted command list heading [src/main/java/picocli/CommandLine.java:L16420-16422](../src/main/java/picocli/CommandLine.java#L16420-L16422) |
| `public String footerHeading(Object... params)` | Returns the text displayed before the footer text; the result of String.format(footerHeading, params). param: params the parameters to use to format the footer heading; return: the formatted footer heading [src/main/java/picocli/CommandLine.java:L16427-16429](../src/main/java/picocli/CommandLine.java#L16427-L16429) |
| `public String exitCodeListHeading(Object... params)` | Returns the text displayed before the exit code list text; the result of String.format(exitCodeHeading, params). param: params the parameters to use to format the exit code heading; return: the formatted heading of the exit code section of the usage help message [src/main/java/picocli/CommandLine.java:L16435-16437](../src/main/java/picocli/CommandLine.java#L16435-L16437) |
| `public String exitCodeList()` | Returns a 2-column list with exit codes and their description. return: a usage help section describing the exit codes [src/main/java/picocli/CommandLine.java:L16441-16443](../src/main/java/picocli/CommandLine.java#L16441-L16443) |
| `public String createHeading(String text, Object... params)` | Returns a String that can be used as a help section heading. param: text a printf-style format string that may one or more embedded format specifiers; param: params optional parameters to use when formatting the specified text string; return: a help section heading String [src/main/java/picocli/CommandLine.java:L16456-16458](../src/main/java/picocli/CommandLine.java#L16456-L16458) |
| `public TextTable createTextTable(Map<?, ?> map)` | Returns a 2-column TextTable containing data from the specified map: the keys are put in the left column and the map values are in the right column. param: map the map to convert to a TextTable; return: a 2-column TextTable containing data from the specified map [src/main/java/picocli/CommandLine.java:L16474-16488](../src/main/java/picocli/CommandLine.java#L16474-L16488) |
| `public String commandList()` | Returns a 2-column list with the command names and first line of their header or (if absent) description of the commands returned by #subcommands(). return: a usage help section describing the added commands [src/main/java/picocli/CommandLine.java:L16492-16494](../src/main/java/picocli/CommandLine.java#L16492-L16494) |
| `public String commandList(Map<String, Help> subcommands)` | Returns a 2-column list with the command names and first line of their header or (if absent) description of the specified command map. return: a usage help section describing the added commands [src/main/java/picocli/CommandLine.java:L16500-16521](../src/main/java/picocli/CommandLine.java#L16500-L16521) |
| `public Text commandNamesText(String separator)` | Returns a Text object containing the command name and all aliases, separated with the specified separator. [src/main/java/picocli/CommandLine.java:L16531-16537](../src/main/java/picocli/CommandLine.java#L16531-L16537) |
| `public Layout createDefaultLayout()` | Returns a Layout instance configured with the user preferences captured in this Help instance. return: a Layout [src/main/java/picocli/CommandLine.java:L16554-16556](../src/main/java/picocli/CommandLine.java#L16554-L16556) |
| `public Layout createDefaultLayout(List<OptionSpec> options, List<PositionalParamSpec> positionals, ColorScheme aColorScheme)` | Returns a Layout instance configured with the user preferences captured in this Help instance. param: options used to calculate the long options column width in the layout; param: positionals used to calculate the long options column width in the layout; param: aColorScheme used in the layout to create Text values; return: a Layout with the default columns [src/main/java/picocli/CommandLine.java:L16563-16565](../src/main/java/picocli/CommandLine.java#L16563-L16565) |
| `public int calcLongOptionColumnWidth(List<OptionSpec> options, List<PositionalParamSpec> positionals, ColorScheme aColorScheme)` | Returns the width of the long options column in the usage help message. param: options the options shown in the usage help message; param: positionals the positional parameters shown in the usage help message; param: aColorScheme the colorscheme used in the layout to create Text values; return: the width of the long options column in the layout [src/main/java/picocli/CommandLine.java:L16579-16605](../src/main/java/picocli/CommandLine.java#L16579-L16605) |
| `public IOptionRenderer createDefaultOptionRenderer()` | Returns a new default OptionRenderer which converts Options to five columns of text to match the default TextTable column layout. return: a new default OptionRenderer [src/main/java/picocli/CommandLine.java:L16621-16623](../src/main/java/picocli/CommandLine.java#L16621-L16623) |
| `public static IOptionRenderer createMinimalOptionRenderer()` | Returns a new minimal OptionRenderer which converts Options to a single row with two columns of text: an option name and a description. return: a new minimal OptionRenderer [src/main/java/picocli/CommandLine.java:L16627-16629](../src/main/java/picocli/CommandLine.java#L16627-L16629) |
| `public IParameterRenderer createDefaultParameterRenderer()` | Returns a new default ParameterRenderer which converts positional parameters to four columns of text to match the default TextTable column layout. return: a new default ParameterRenderer [src/main/java/picocli/CommandLine.java:L16644-16646](../src/main/java/picocli/CommandLine.java#L16644-L16646) |
| `public static IParameterRenderer createMinimalParameterRenderer()` | Returns a new minimal ParameterRenderer which converts positional parameters to a single row with two columns of text: an option name and a description. return: a new minimal ParameterRenderer [src/main/java/picocli/CommandLine.java:L16650-16652](../src/main/java/picocli/CommandLine.java#L16650-L16652) |
| `public static IParamLabelRenderer createMinimalParamLabelRenderer()` | Returns a value renderer that returns the paramLabel if defined or the field name otherwise. return: a new minimal ParamLabelRenderer [src/main/java/picocli/CommandLine.java:L16656-16665](../src/main/java/picocli/CommandLine.java#L16656-L16665) |
| `public IParamLabelRenderer createDefaultParamLabelRenderer()` | Returns a new default param label renderer that separates option parameters from their option name with the specified separator string, and, unless ArgSpec#hideParamSyntax() is true, surrounds optional parameters with '[' and ']' characters and uses ellipses ("...") to indicate that any number of a parameter are allowed. return: a new default ParamLabelRenderer [src/main/java/picocli/CommandLine.java:L16672-16674](../src/main/java/picocli/CommandLine.java#L16672-L16674) |
| `public static Comparator<OptionSpec> createShortOptionNameComparator()` | Sorts OptionSpecs by their option name in case-insensitive alphabetic order. return: a comparator that sorts OptionSpecs by their option name in case-insensitive alphabetic order [src/main/java/picocli/CommandLine.java:L16678-16680](../src/main/java/picocli/CommandLine.java#L16678-L16680) |
| `public static Comparator<OptionSpec> createShortOptionArityAndNameComparator()` | Sorts OptionSpecs by their option max arity first, by min arity next, and by option name last. return: a comparator that sorts OptionSpecs by arity first, then their option name [src/main/java/picocli/CommandLine.java:L16684-16686](../src/main/java/picocli/CommandLine.java#L16684-L16686) |
| `public static Comparator<String> shortestFirst()` | Sorts short strings before longer strings. return: a comparators that sorts short strings before longer strings [src/main/java/picocli/CommandLine.java:L16689-16689](../src/main/java/picocli/CommandLine.java#L16689-L16689) |
| `public Ansi ansi()` | Returns whether ANSI escape codes are enabled or not. return: whether ANSI escape codes are enabled or not [src/main/java/picocli/CommandLine.java:L16700-16700](../src/main/java/picocli/CommandLine.java#L16700-L16700) |

**CommandLine.Help.Visibility** — [src/main/java/picocli/CommandLine.java:L16703-16703](../src/main/java/picocli/CommandLine.java#L16703-L16703)

Controls the visibility of certain aspects of the usage help message.

| Declaration | Contract and source |
|---|---|
| `public enum Visibility` | Controls the visibility of certain aspects of the usage help message. [src/main/java/picocli/CommandLine.java:L16703-16703](../src/main/java/picocli/CommandLine.java#L16703-L16703) |

**CommandLine.Help.IOptionRenderer** — [src/main/java/picocli/CommandLine.java:L16709-16719](../src/main/java/picocli/CommandLine.java#L16709-L16719)

When customizing online help for Option details, a custom IOptionRenderer can be used to create textual representation of an Option in a tabular format: one or more rows, each containing one or more columns.

| Declaration | Contract and source |
|---|---|
| `public interface IOptionRenderer` | When customizing online help for Option details, a custom IOptionRenderer can be used to create textual representation of an Option in a tabular format: one or more rows, each containing one or more columns. [src/main/java/picocli/CommandLine.java:L16709-16719](../src/main/java/picocli/CommandLine.java#L16709-L16719) |
| `Text[][] render(OptionSpec option, IParamLabelRenderer parameterLabelRenderer, ColorScheme scheme);` | Returns a text representation of the specified option and its parameter(s) if any. param: option the command line option to show online usage help for; param: parameterLabelRenderer responsible for rendering option parameters to text; param: scheme color scheme for applying ansi color styles to options and option parameters; return: a 2-dimensional array of text values: one or more rows, each containing one or more columns [src/main/java/picocli/CommandLine.java:L16718-16718](../src/main/java/picocli/CommandLine.java#L16718-L16718) |

**CommandLine.Help.IParameterRenderer** — [src/main/java/picocli/CommandLine.java:L16829-16839](../src/main/java/picocli/CommandLine.java#L16829-L16839)

When customizing online help for positional parameters details, a custom IParameterRenderer can be used to create textual representation of a Parameters field in a tabular format: one or more rows, each containing one or more columns.

| Declaration | Contract and source |
|---|---|
| `public interface IParameterRenderer` | When customizing online help for positional parameters details, a custom IParameterRenderer can be used to create textual representation of a Parameters field in a tabular format: one or more rows, each containing one or more columns. [src/main/java/picocli/CommandLine.java:L16829-16839](../src/main/java/picocli/CommandLine.java#L16829-L16839) |
| `Text[][] render(PositionalParamSpec param, IParamLabelRenderer parameterLabelRenderer, ColorScheme scheme);` | Returns a text representation of the specified positional parameter. param: param the positional parameter to show online usage help for; param: parameterLabelRenderer responsible for rendering parameter labels to text; param: scheme color scheme for applying ansi color styles to positional parameters; return: a 2-dimensional array of text values: one or more rows, each containing one or more columns [src/main/java/picocli/CommandLine.java:L16838-16838](../src/main/java/picocli/CommandLine.java#L16838-L16838) |

**CommandLine.Help.IParamLabelRenderer** — [src/main/java/picocli/CommandLine.java:L16903-16917](../src/main/java/picocli/CommandLine.java#L16903-L16917)

When customizing online usage help for an option parameter or a positional parameter, a custom IParamLabelRenderer can be used to render the parameter name or label to a String.

| Declaration | Contract and source |
|---|---|
| `public interface IParamLabelRenderer` | When customizing online usage help for an option parameter or a positional parameter, a custom IParamLabelRenderer can be used to render the parameter name or label to a String. [src/main/java/picocli/CommandLine.java:L16903-16917](../src/main/java/picocli/CommandLine.java#L16903-L16917) |
| `Text renderParameterLabel(ArgSpec argSpec, Ansi ansi, List<IStyle> styles);` | Returns a text rendering of the option parameter or positional parameter; returns an empty string "" if the option is a boolean and does not take a parameter. param: argSpec the named or positional parameter with a parameter label; param: ansi determines whether ANSI escape codes should be emitted or not; param: styles the styles to apply to the parameter label; return: a text rendering of the Option parameter or positional parameter [src/main/java/picocli/CommandLine.java:L16912-16912](../src/main/java/picocli/CommandLine.java#L16912-L16912) |
| `String separator();` | Returns the separator between option name and param label. return: the separator between option name and param label [src/main/java/picocli/CommandLine.java:L16916-16916](../src/main/java/picocli/CommandLine.java#L16916-L16916) |

**CommandLine.Help.Layout** — [src/main/java/picocli/CommandLine.java:L17001-17120](../src/main/java/picocli/CommandLine.java#L17001-L17120)

Use a Layout to format usage help text for options and parameters in tabular format.

| Declaration | Contract and source |
|---|---|
| `public static class Layout` | Use a Layout to format usage help text for options and parameters in tabular format. [src/main/java/picocli/CommandLine.java:L17001-17120](../src/main/java/picocli/CommandLine.java#L17001-L17120) |
| `public Layout(ColorScheme colorScheme, int tableWidth)` | Constructs a Layout with the specified color scheme, a new default TextTable, the default option renderer, and the default parameter renderer. param: colorScheme the color scheme to use for common, auto-generated parts of the usage help message [src/main/java/picocli/CommandLine.java:L17011-17012](../src/main/java/picocli/CommandLine.java#L17011-L17012) |
| `public Layout(ColorScheme colorScheme, TextTable textTable)` | Constructs a Layout with the specified color scheme, the specified TextTable, the default option renderer, and the default parameter renderer. param: colorScheme the color scheme to use for common, auto-generated parts of the usage help message; param: textTable the TextTable to lay out parts of the usage help message in tabular format [src/main/java/picocli/CommandLine.java:L17019-17021](../src/main/java/picocli/CommandLine.java#L17019-L17021) |
| `public Layout(ColorScheme colorScheme, TextTable textTable, IOptionRenderer optionRenderer, IParameterRenderer parameterRenderer)` | Constructs a Layout with the specified color scheme, the specified TextTable, the specified option renderer and the specified parameter renderer. param: colorScheme the color scheme to use for common, auto-generated parts of the usage help message; param: optionRenderer the object responsible for rendering Options to Text; param: parameterRenderer the object responsible for rendering Parameters to Text; param: textTable the TextTable to lay out parts of the usage help message in tabular format [src/main/java/picocli/CommandLine.java:L17028-17033](../src/main/java/picocli/CommandLine.java#L17028-L17033) |
| `public void layout(ArgSpec argSpec, Text[][] cellValues)` | Copies the specified text values into the correct cells in the TextTable. param: argSpec the Option or Parameters; param: cellValues the text values representing the Option/Parameters, to be displayed in tabular form [src/main/java/picocli/CommandLine.java:L17041-17045](../src/main/java/picocli/CommandLine.java#L17041-L17045) |
| `public void addOptions(List<OptionSpec> options, IParamLabelRenderer paramLabelRenderer)` | Calls CommandLine.Help.IParamLabelRenderer) for all non-hidden Options in the list. param: options options to add usage descriptions for; param: paramLabelRenderer object that knows how to render option parameters [src/main/java/picocli/CommandLine.java:L17050-17056](../src/main/java/picocli/CommandLine.java#L17050-L17056) |
| `public void addAllOptions(List<OptionSpec> options, IParamLabelRenderer paramLabelRenderer)` | Calls CommandLine.Help.IParamLabelRenderer) for all Options in the specified list. param: options options to add usage descriptions for; it is the responsibility of the caller to exclude options that should not be shown; param: paramLabelRenderer object that knows how to render option parameters [src/main/java/picocli/CommandLine.java:L17062-17064](../src/main/java/picocli/CommandLine.java#L17062-L17064) |
| `public void addOption(OptionSpec option, IParamLabelRenderer paramLabelRenderer)` | Delegates to the option renderer of this layout to obtain text values for the specified OptionSpec, and then calls the CommandLine.Help.Ansi.Text[][]) method to write these text values into the correct cells in the TextTable. param: option the option argument; param: paramLabelRenderer knows how to render option parameters [src/main/java/picocli/CommandLine.java:L17072-17075](../src/main/java/picocli/CommandLine.java#L17072-L17075) |
| `public void addPositionalParameters(List<PositionalParamSpec> params, IParamLabelRenderer paramLabelRenderer)` | Calls CommandLine.Help.IParamLabelRenderer) for all non-hidden Parameters in the list. param: params positional parameters to add usage descriptions for; param: paramLabelRenderer knows how to render option parameters [src/main/java/picocli/CommandLine.java:L17080-17086](../src/main/java/picocli/CommandLine.java#L17080-L17086) |
| `public void addAllPositionalParameters(List<PositionalParamSpec> params, IParamLabelRenderer paramLabelRenderer)` | Calls CommandLine.Help.IParamLabelRenderer) for all positional parameters in the specified list. param: params positional parameters to add usage descriptions for; it is the responsibility of the caller to exclude positional parameters that should not be shown; param: paramLabelRenderer knows how to render option parameters [src/main/java/picocli/CommandLine.java:L17092-17094](../src/main/java/picocli/CommandLine.java#L17092-L17094) |
| `public void addPositionalParameter(PositionalParamSpec param, IParamLabelRenderer paramLabelRenderer)` | Delegates to the parameter renderer of this layout to obtain text values for the specified positional parameter, and then calls CommandLine.Help.Ansi.Text[][]) to write these text values into the correct cells in the TextTable. param: param the positional parameter; param: paramLabelRenderer knows how to render option parameters [src/main/java/picocli/CommandLine.java:L17102-17105](../src/main/java/picocli/CommandLine.java#L17102-L17105) |
| `@Override public String toString()` | Returns the section of the usage help message accumulated in the TextTable owned by this layout. [src/main/java/picocli/CommandLine.java:L17107-17107](../src/main/java/picocli/CommandLine.java#L17107-L17107) |
| `public ColorScheme colorScheme()` | Returns the ColorScheme used to create Text objects in this layout. [src/main/java/picocli/CommandLine.java:L17110-17110](../src/main/java/picocli/CommandLine.java#L17110-L17110) |
| `public TextTable textTable()` | Returns the TextTable used in this layout. [src/main/java/picocli/CommandLine.java:L17113-17113](../src/main/java/picocli/CommandLine.java#L17113-L17113) |
| `public IOptionRenderer optionRenderer()` | Returns the IOptionRenderer used to render options to Text before adding this text to the TextTable in this layout. [src/main/java/picocli/CommandLine.java:L17116-17116](../src/main/java/picocli/CommandLine.java#L17116-L17116) |
| `public IParameterRenderer parameterRenderer()` | Returns the IParameterRenderer used to render positional params to Text before adding this text to the TextTable in this layout. [src/main/java/picocli/CommandLine.java:L17119-17119](../src/main/java/picocli/CommandLine.java#L17119-L17119) |

**CommandLine.Help.TextTable** — [src/main/java/picocli/CommandLine.java:L17177-17523](../src/main/java/picocli/CommandLine.java#L17177-L17523)

Responsible for spacing out Text values according to the Column definitions the table was created with.

| Declaration | Contract and source |
|---|---|
| `public static class TextTable` | Responsible for spacing out Text values according to the Column definitions the table was created with. [src/main/java/picocli/CommandLine.java:L17177-17523](../src/main/java/picocli/CommandLine.java#L17177-L17523) |

**CommandLine.Help.TextTable.Cell** — [src/main/java/picocli/CommandLine.java:L17182-17191](../src/main/java/picocli/CommandLine.java#L17182-L17191)

Helper class to index positions in a Help.TextTable.

| Declaration | Contract and source |
|---|---|
| `public static class Cell` | Helper class to index positions in a Help.TextTable. [src/main/java/picocli/CommandLine.java:L17182-17191](../src/main/java/picocli/CommandLine.java#L17182-L17191) |
| `public final int column;` | Table column index (zero based). [src/main/java/picocli/CommandLine.java:L17184-17184](../src/main/java/picocli/CommandLine.java#L17184-L17184) |
| `public final int row;` | Table row index (zero based). [src/main/java/picocli/CommandLine.java:L17186-17186](../src/main/java/picocli/CommandLine.java#L17186-L17186) |
| `public Cell(int column, int row)` | Constructs a new Cell with the specified coordinates in the table. param: column the zero-based table column; param: row the zero-based table row [src/main/java/picocli/CommandLine.java:L17190-17190](../src/main/java/picocli/CommandLine.java#L17190-L17190) |
| `public int indentWrappedLines = 2;` | By default, indent wrapped lines by 2 spaces. [src/main/java/picocli/CommandLine.java:L17203-17203](../src/main/java/picocli/CommandLine.java#L17203-L17203) |
| `@Deprecated public static TextTable forDefaultColumns(Ansi ansi, int usageHelpWidth)` | Constructs a TextTable with five columns as follows: required option/parameter marker (width: 2, indent: 0, TRUNCATE on overflow) short option name (width: 2, indent: 0, TRUNCATE on overflow) comma separator (width: 1, indent: 0, TRUNCATE on overflow) long option name(s) (width: 24, indent: 1, SPAN multiple columns on overflow) description line(s) (width: 51, indent: 1, WRAP to next row on overflow) param: ansi whether to emit ANSI escape codes or not; param: usageHelpWidth the total width of the columns combined; deprecated: use int, int) instead [src/main/java/picocli/CommandLine.java:L17221-17224](../src/main/java/picocli/CommandLine.java#L17221-L17224) |
| `@Deprecated public static TextTable forDefaultColumns(Ansi ansi, int longOptionsColumnWidth, int usageHelpWidth)` | Constructs a TextTable with five columns as follows: required option/parameter marker (width: 2, indent: 0, TRUNCATE on overflow) short option name (width: 2, indent: 0, TRUNCATE on overflow) comma separator (width: 1, indent: 0, TRUNCATE on overflow) long option name(s) (width: 24, indent: 1, SPAN multiple columns on overflow) description line(s) (width: 51, indent: 1, WRAP to next row on overflow) param: ansi whether to emit ANSI escape codes or not; param: longOptionsColumnWidth the width of the long options column; param: usageHelpWidth the total width of the columns combined; deprecated: use int, int) instead [src/main/java/picocli/CommandLine.java:L17238-17240](../src/main/java/picocli/CommandLine.java#L17238-L17240) |
| `public static TextTable forDefaultColumns(ColorScheme colorScheme, int longOptionsColumnWidth, int usageHelpWidth)` | Constructs a TextTable with five columns as follows: required option/parameter marker (width: 2, indent: 0, TRUNCATE on overflow) short option name (width: 2, indent: 0, TRUNCATE on overflow) comma separator (width: 1, indent: 0, TRUNCATE on overflow) long option name(s) (width: 24, indent: 1, SPAN multiple columns on overflow) description line(s) (width: 51, indent: 1, WRAP to next row on overflow) param: colorScheme the styles and ANSI mode to use for embedded markup; param: longOptionsColumnWidth the width of the long options column; param: usageHelpWidth the total width of the columns combined [src/main/java/picocli/CommandLine.java:L17253-17262](../src/main/java/picocli/CommandLine.java#L17253-L17262) |
| `@Deprecated public static TextTable forColumnWidths(Ansi ansi, int... columnWidths)` | Constructs a new TextTable with columns with the specified width, all SPANning multiple columns on overflow except the last column which WRAPS to the next row. param: ansi whether to emit ANSI escape codes or not; param: columnWidths the width of each table column (all columns have zero indent); deprecated: use CommandLine.Help.Column...) instead [src/main/java/picocli/CommandLine.java:L17269-17271](../src/main/java/picocli/CommandLine.java#L17269-L17271) |
| `public static TextTable forColumnWidths(ColorScheme colorScheme, int... columnWidths)` | Constructs a new TextTable with columns with the specified width, all SPANning multiple columns on overflow except the last column which WRAPS to the next row. param: colorScheme the styles and ANSI mode to use for embedded markup; param: columnWidths the width of each table column (all columns have zero indent) [src/main/java/picocli/CommandLine.java:L17277-17283](../src/main/java/picocli/CommandLine.java#L17277-L17283) |
| `@Deprecated public static TextTable forColumns(Ansi ansi, Column... columns)` | Constructs a TextTable with the specified columns. param: ansi whether to emit ANSI escape codes or not; param: columns columns to construct this TextTable with; deprecated: use CommandLine.Help.Column...) instead [src/main/java/picocli/CommandLine.java:L17288-17288](../src/main/java/picocli/CommandLine.java#L17288-L17288) |
| `public static TextTable forColumns(ColorScheme colorScheme, Column... columns)` | Constructs a TextTable with the specified columns. param: colorScheme the styles and ANSI mode to use for embedded markup; param: columns columns to construct this TextTable with [src/main/java/picocli/CommandLine.java:L17293-17293](../src/main/java/picocli/CommandLine.java#L17293-L17293) |
| `public boolean isAdjustLineBreaksForWideCJKCharacters()` | @see UsageMessageSpec#adjustLineBreaksForWideCJKCharacters() [src/main/java/picocli/CommandLine.java:L17306-17306](../src/main/java/picocli/CommandLine.java#L17306-L17306) |
| `public TextTable setAdjustLineBreaksForWideCJKCharacters(boolean adjustLineBreaksForWideCJKCharacters)` | @see UsageMessageSpec#adjustLineBreaksForWideCJKCharacters(boolean) [src/main/java/picocli/CommandLine.java:L17309-17312](../src/main/java/picocli/CommandLine.java#L17309-L17312) |
| `public Column[] columns()` | The column definitions of this table. [src/main/java/picocli/CommandLine.java:L17314-17314](../src/main/java/picocli/CommandLine.java#L17314-L17314) |
| `public Text textAt(int row, int col)` | Returns the Text slot at the specified row and column to write a text value into. param: row the row of the cell whose Text to return; param: col the column of the cell whose Text to return; return: the Text object at the specified row and column [src/main/java/picocli/CommandLine.java:L17320-17320](../src/main/java/picocli/CommandLine.java#L17320-L17320) |
| `@Deprecated public Text cellAt(int row, int col)` | Returns the Text slot at the specified row and column to write a text value into. param: row the row of the cell whose Text to return; param: col the column of the cell whose Text to return; return: the Text object at the specified row and column; deprecated: use int) instead [src/main/java/picocli/CommandLine.java:L17327-17327](../src/main/java/picocli/CommandLine.java#L17327-L17327) |
| `public int rowCount()` | Returns the current number of rows of this TextTable. return: the current number of rows in this TextTable [src/main/java/picocli/CommandLine.java:L17331-17331](../src/main/java/picocli/CommandLine.java#L17331-L17331) |
| `public void addEmptyRow()` | Adds the required char[] slots for a new row to the #columnValues field. [src/main/java/picocli/CommandLine.java:L17334-17338](../src/main/java/picocli/CommandLine.java#L17334-L17338) |
| `public void addRowValues(String... values)` | Delegates to #addRowValues(CommandLine.Help.Ansi.Text...), after ensuring that multi-line values are layed out in the correct row and column. param: values the text values to display in each column of the current row [src/main/java/picocli/CommandLine.java:L17343-17363](../src/main/java/picocli/CommandLine.java#L17343-L17363) |
| `public void addRowValues(Text... values)` | Adds a new empty row, then calls int, CommandLine.Help.Ansi.Text) putValue for each of the specified values, adding more empty rows if the return value indicates that the value spanned multiple columns or was wrapped to multiple rows. param: values the values to write into a new row in this TextTable; throws: IllegalArgumentException if the number of values exceeds the number of Columns in this table [src/main/java/picocli/CommandLine.java:L17371-17388](../src/main/java/picocli/CommandLine.java#L17371-L17388) |
| `public Cell putValue(int row, int col, Text value)` | Writes the specified value into the cell at the specified row and column and returns the last row and column written to. param: row the target row in the table; param: col the target column in the table to write to; param: value the value to write; return: a Cell indicating the position in the table that was last written to (since 2.0); throws: IllegalArgumentException if the specified row exceeds the table's row count [src/main/java/picocli/CommandLine.java:L17414-17459](../src/main/java/picocli/CommandLine.java#L17414-L17459) |
| `public StringBuilder toString(StringBuilder text)` | Copies the text representation that we built up from the options into the specified StringBuilder. param: text the StringBuilder to write into; return: the specified StringBuilder object (to allow method chaining and a more fluid API) [src/main/java/picocli/CommandLine.java:L17505-17521](../src/main/java/picocli/CommandLine.java#L17505-L17521) |
| `public String toString()` |  [src/main/java/picocli/CommandLine.java:L17522-17522](../src/main/java/picocli/CommandLine.java#L17522-L17522) |

**CommandLine.Help.Column** — [src/main/java/picocli/CommandLine.java:L17526-17553](../src/main/java/picocli/CommandLine.java#L17526-L17553)

Columns define the width, indent (leading number of spaces in a column before the value) and Overflow policy of a column in a TextTable.

| Declaration | Contract and source |
|---|---|
| `public static class Column` | Columns define the width, indent (leading number of spaces in a column before the value) and Overflow policy of a column in a TextTable. [src/main/java/picocli/CommandLine.java:L17526-17553](../src/main/java/picocli/CommandLine.java#L17526-L17553) |

**CommandLine.Help.Column.Overflow** — [src/main/java/picocli/CommandLine.java:L17530-17530](../src/main/java/picocli/CommandLine.java#L17530-L17530)

Policy for handling text that is longer than the column width: span multiple columns, wrap to the next row, or simply truncate the portion that doesn't fit.

| Declaration | Contract and source |
|---|---|
| `public enum Overflow` | Policy for handling text that is longer than the column width: span multiple columns, wrap to the next row, or simply truncate the portion that doesn't fit. [src/main/java/picocli/CommandLine.java:L17530-17530](../src/main/java/picocli/CommandLine.java#L17530-L17530) |
| `public final int width;` | Column width in characters [src/main/java/picocli/CommandLine.java:L17533-17533](../src/main/java/picocli/CommandLine.java#L17533-L17533) |
| `public int indent;` | Indent (number of empty spaces at the start of the column preceding the text value) [src/main/java/picocli/CommandLine.java:L17536-17536](../src/main/java/picocli/CommandLine.java#L17536-L17536) |
| `public final Overflow overflow;` | Policy that determines how to handle values larger than the column width. [src/main/java/picocli/CommandLine.java:L17539-17539](../src/main/java/picocli/CommandLine.java#L17539-L17539) |
| `public Column(int width, int indent, Overflow overflow)` |  [src/main/java/picocli/CommandLine.java:L17540-17544](../src/main/java/picocli/CommandLine.java#L17540-L17544) |
| `public boolean equals(Object obj)` |  [src/main/java/picocli/CommandLine.java:L17545-17550](../src/main/java/picocli/CommandLine.java#L17545-L17550) |
| `public int hashCode()` |  [src/main/java/picocli/CommandLine.java:L17551-17551](../src/main/java/picocli/CommandLine.java#L17551-L17551) |
| `public String toString()` |  [src/main/java/picocli/CommandLine.java:L17552-17552](../src/main/java/picocli/CommandLine.java#L17552-L17552) |

**CommandLine.Help.ColorScheme** — [src/main/java/picocli/CommandLine.java:L17564-17887](../src/main/java/picocli/CommandLine.java#L17564-L17887)

All usage help message are generated with a color scheme that assigns certain styles and colors to common parts of a usage message: the command name, options, positional parameters and option parameters.

| Declaration | Contract and source |
|---|---|
| `public static class ColorScheme` | All usage help message are generated with a color scheme that assigns certain styles and colors to common parts of a usage message: the command name, options, positional parameters and option parameters. [src/main/java/picocli/CommandLine.java:L17564-17887](../src/main/java/picocli/CommandLine.java#L17564-L17887) |
| `public Ansi.Text commandText(String command)` | Returns a Text with all command styles applied to the specified command string. param: command the command string to apply the registered command styles to; return: a Text with all command styles applied to the specified command string [src/main/java/picocli/CommandLine.java:L17596-17596](../src/main/java/picocli/CommandLine.java#L17596-L17596) |
| `public Ansi.Text optionText(String option)` | Returns a Text with all option styles applied to the specified option string. param: option the option string to apply the registered option styles to; return: a Text with all option styles applied to the specified option string [src/main/java/picocli/CommandLine.java:L17600-17600](../src/main/java/picocli/CommandLine.java#L17600-L17600) |
| `public Ansi.Text parameterText(String parameter)` | Returns a Text with all parameter styles applied to the specified parameter string. param: parameter the parameter string to apply the registered parameter styles to; return: a Text with all parameter styles applied to the specified parameter string [src/main/java/picocli/CommandLine.java:L17604-17604](../src/main/java/picocli/CommandLine.java#L17604-L17604) |
| `public Ansi.Text optionParamText(String optionParam)` | Returns a Text with all optionParam styles applied to the specified optionParam string. param: optionParam the option parameter string to apply the registered option parameter styles to; return: a Text with all option parameter styles applied to the specified option parameter string [src/main/java/picocli/CommandLine.java:L17608-17608](../src/main/java/picocli/CommandLine.java#L17608-L17608) |
| `public Ansi.Text errorText(String error)` | Returns a Text with all error styles applied to the specified error string. param: error the error string to apply the registered error styles to; return: a Text with all error styles applied to the specified error string [src/main/java/picocli/CommandLine.java:L17613-17613](../src/main/java/picocli/CommandLine.java#L17613-L17613) |
| `public Ansi.Text stackTraceText(String stackTrace)` | Returns a Text with all stackTrace styles applied to all lines in the specified stackTrace string. param: stackTrace the stack trace string to apply the registered stack trace styles to; return: a Text with all stack trace styles applied to the specified stack trace string [src/main/java/picocli/CommandLine.java:L17618-17618](../src/main/java/picocli/CommandLine.java#L17618-L17618) |
| `public Ansi.Text stackTraceText(Throwable t)` | Returns a Text with all stackTrace styles applied to all lines in the stack trace of the specified Throwable. param: t the Throwable whose stack trace string to apply the registered stack trace styles to; return: a Text with all stack trace styles applied to the stack trace of the specified Throwable [src/main/java/picocli/CommandLine.java:L17623-17627](../src/main/java/picocli/CommandLine.java#L17623-L17627) |
| `public String richStackTraceString(Throwable t)` | Returns a String with the error styles applied to the stack trace lines showing the throwable class name and error message (including "Caused by:..." lines), and the stack trace styles applied to the remaining stack trace of lines the specified Throwable. param: t the Throwable whose stack trace string to apply the error and stack trace styles to; return: a String with error and stack trace styles applied to the stack trace of the specified Throwable [src/main/java/picocli/CommandLine.java:L17634-17634](../src/main/java/picocli/CommandLine.java#L17634-L17634) |
| `public Ansi ansi()` | Returns the Ansi setting of this color scheme. [src/main/java/picocli/CommandLine.java:L17637-17637](../src/main/java/picocli/CommandLine.java#L17637-L17637) |
| `public List<IStyle> commandStyles()` | Returns the registered styles for commands in this color scheme. [src/main/java/picocli/CommandLine.java:L17640-17640](../src/main/java/picocli/CommandLine.java#L17640-L17640) |
| `public List<IStyle> optionStyles()` | Returns the registered styles for options in this color scheme. [src/main/java/picocli/CommandLine.java:L17643-17643](../src/main/java/picocli/CommandLine.java#L17643-L17643) |
| `public List<IStyle> parameterStyles()` | Returns the registered styles for positional parameters in this color scheme. [src/main/java/picocli/CommandLine.java:L17646-17646](../src/main/java/picocli/CommandLine.java#L17646-L17646) |
| `public List<IStyle> optionParamStyles()` | Returns the registered styles for option parameters in this color scheme. [src/main/java/picocli/CommandLine.java:L17649-17649](../src/main/java/picocli/CommandLine.java#L17649-L17649) |
| `public List<IStyle> errorStyles()` | Returns the registered styles for errors in this color scheme. [src/main/java/picocli/CommandLine.java:L17652-17652](../src/main/java/picocli/CommandLine.java#L17652-L17652) |
| `public List<IStyle> stackTraceStyles()` | Returns the registered styles for stack traces in this color scheme. [src/main/java/picocli/CommandLine.java:L17655-17655](../src/main/java/picocli/CommandLine.java#L17655-L17655) |
| `public Map<String, IStyle> customMarkupMap()` | Returns the custom mapping from markup names (the names of the Style enum constants, like bold, italic, fg_blue, bg_green, etc) to IStyle objects in this color scheme. [src/main/java/picocli/CommandLine.java:L17660-17660](../src/main/java/picocli/CommandLine.java#L17660-L17660) |
| `public IStyle[] parse(String commaSeparatedCodes)` | Converts the specified markup styles to an array of IStyle objects. param: commaSeparatedCodes a string with a comma-separated list of markup styles (for example, "bold,underline,bg_red" [src/main/java/picocli/CommandLine.java:L17667-17681](../src/main/java/picocli/CommandLine.java#L17667-L17681) |
| `public IStyle resetStyle()` | Returns the style that "resets" the style state to neutral. return: Style#reset if no #customMarkupMap() is defined, otherwise either the style registered with the "reset" name or an empty IStyle if no such style is registered. [src/main/java/picocli/CommandLine.java:L17687-17690](../src/main/java/picocli/CommandLine.java#L17687-L17690) |
| `@Override public boolean equals(Object obj)` |  [src/main/java/picocli/CommandLine.java:L17692-17704](../src/main/java/picocli/CommandLine.java#L17692-L17704) |
| `@Override public int hashCode()` |  [src/main/java/picocli/CommandLine.java:L17705-17716](../src/main/java/picocli/CommandLine.java#L17705-L17716) |
| `@Override public String toString()` |  [src/main/java/picocli/CommandLine.java:L17717-17727](../src/main/java/picocli/CommandLine.java#L17717-L17727) |
| `public Text apply(String plainText, List<IStyle> styles)` | Returns a new Text object where all the specified styles are applied to the full length of the specified plain text. param: plainText the string to apply all styles to. Must not contain markup!; param: styles the styles to apply to the full plain text; return: a new Text object [src/main/java/picocli/CommandLine.java:L17736-17746](../src/main/java/picocli/CommandLine.java#L17736-L17746) |
| `public Text text(String stringWithMarkup)` | Returns a new Text object for this ColorScheme, encapsulating the specified string which may contain markup like @\|bg(red),white,underline some text\|@. [src/main/java/picocli/CommandLine.java:L17758-17758](../src/main/java/picocli/CommandLine.java#L17758-L17758) |
| `public String string(String stringWithMarkup)` | Returns a String where any markup like @\|bg(red),white,underline some text\|@ is converted to the styles defined in this ColorScheme (if its Ansi mode is ON), or to the plain text without the markup (if this ColorScheme's Ansi mode is OFF). [src/main/java/picocli/CommandLine.java:L17768-17768](../src/main/java/picocli/CommandLine.java#L17768-L17768) |

**CommandLine.Help.ColorScheme.Builder** — [src/main/java/picocli/CommandLine.java:L17772-17886](../src/main/java/picocli/CommandLine.java#L17772-L17886)

Builder class to create ColorScheme instances.

| Declaration | Contract and source |
|---|---|
| `public static class Builder` | Builder class to create ColorScheme instances. [src/main/java/picocli/CommandLine.java:L17772-17886](../src/main/java/picocli/CommandLine.java#L17772-L17886) |
| `public Builder()` | Constructs an empty color scheme builder with Ansi.AUTO. [src/main/java/picocli/CommandLine.java:L17783-17783](../src/main/java/picocli/CommandLine.java#L17783-L17783) |
| `public Builder(Ansi ansi)` | Constructs an empty color scheme builder with the specified Ansi value. [src/main/java/picocli/CommandLine.java:L17785-17785](../src/main/java/picocli/CommandLine.java#L17785-L17785) |
| `public Builder(ColorScheme existing)` | Constructs a color scheme builder with all attributes copied from the specified color scheme. [src/main/java/picocli/CommandLine.java:L17787-17799](../src/main/java/picocli/CommandLine.java#L17787-L17799) |
| `public Ansi ansi()` | Returns the Ansi setting of this color scheme builder. [src/main/java/picocli/CommandLine.java:L17801-17801](../src/main/java/picocli/CommandLine.java#L17801-L17801) |
| `public ColorScheme.Builder ansi(Ansi ansi)` | Set the Ansi setting of this color scheme builder. [src/main/java/picocli/CommandLine.java:L17803-17803](../src/main/java/picocli/CommandLine.java#L17803-L17803) |
| `public List<IStyle> commandStyles()` | Returns the registered styles for commands in this color scheme builder. [src/main/java/picocli/CommandLine.java:L17805-17805](../src/main/java/picocli/CommandLine.java#L17805-L17805) |
| `public List<IStyle> optionStyles()` | Returns the registered styles for options in this color scheme builder. [src/main/java/picocli/CommandLine.java:L17807-17807](../src/main/java/picocli/CommandLine.java#L17807-L17807) |
| `public List<IStyle> parameterStyles()` | Returns the registered styles for positional parameters in this color scheme builder. [src/main/java/picocli/CommandLine.java:L17809-17809](../src/main/java/picocli/CommandLine.java#L17809-L17809) |
| `public List<IStyle> optionParamStyles()` | Returns the registered styles for option parameters in this color scheme builder. [src/main/java/picocli/CommandLine.java:L17811-17811](../src/main/java/picocli/CommandLine.java#L17811-L17811) |
| `public List<IStyle> errorStyles()` | Returns the registered styles for errors in this color scheme builder. [src/main/java/picocli/CommandLine.java:L17814-17814](../src/main/java/picocli/CommandLine.java#L17814-L17814) |
| `public List<IStyle> stackTraceStyles()` | Returns the registered styles for stack traces in this color scheme builder. [src/main/java/picocli/CommandLine.java:L17817-17817](../src/main/java/picocli/CommandLine.java#L17817-L17817) |
| `public Map<String, IStyle> customMarkupMap()` | Returns the custom mapping from markup names (the names of the Style enum constants, like bold, italic, fg_blue, bg_green, etc) to IStyle objects in this color scheme. [src/main/java/picocli/CommandLine.java:L17821-17821](../src/main/java/picocli/CommandLine.java#L17821-L17821) |
| `public ColorScheme.Builder customMarkupMap(Map<String, IStyle> newValue)` | Sets the custom mapping from markup names (the names of the Style enum constants, like bold, italic, fg_blue, bg_green, etc) to IStyle objects in this color scheme. return: this color scheme builder to enable method chaining for a more fluent API [src/main/java/picocli/CommandLine.java:L17825-17825](../src/main/java/picocli/CommandLine.java#L17825-L17825) |
| `public ColorScheme.Builder commands(IStyle... styles)` | Adds the specified styles to the registered styles for commands in this color scheme builder and returns this builder. param: styles the styles to add to the registered styles for commands in this color scheme builder; return: this color scheme builder to enable method chaining for a more fluent API [src/main/java/picocli/CommandLine.java:L17830-17830](../src/main/java/picocli/CommandLine.java#L17830-L17830) |
| `public ColorScheme.Builder options(IStyle... styles)` | Adds the specified styles to the registered styles for options in this color scheme and returns this color scheme. param: styles the styles to add to registered the styles for options in this color scheme builder; return: this color scheme builder to enable method chaining for a more fluent API [src/main/java/picocli/CommandLine.java:L17834-17834](../src/main/java/picocli/CommandLine.java#L17834-L17834) |
| `public ColorScheme.Builder parameters(IStyle... styles)` | Adds the specified styles to the registered styles for positional parameters in this color scheme builder and returns this builder. param: styles the styles to add to registered the styles for parameters in this color scheme builder; return: this color scheme builder to enable method chaining for a more fluent API [src/main/java/picocli/CommandLine.java:L17838-17838](../src/main/java/picocli/CommandLine.java#L17838-L17838) |
| `public ColorScheme.Builder optionParams(IStyle... styles)` | Adds the specified styles to the registered styles for option parameters in this color scheme builder and returns this builder. param: styles the styles to add to the registered styles for option parameters in this color scheme builder; return: this color scheme builder to enable method chaining for a more fluent API [src/main/java/picocli/CommandLine.java:L17842-17842](../src/main/java/picocli/CommandLine.java#L17842-L17842) |
| `public ColorScheme.Builder errors(IStyle... styles)` | Adds the specified styles to the registered styles for errors in this color scheme builder and returns this builder. param: styles the styles to add to the registered styles for errors in this color scheme builder; return: this color scheme builder to enable method chaining for a more fluent API [src/main/java/picocli/CommandLine.java:L17847-17847](../src/main/java/picocli/CommandLine.java#L17847-L17847) |
| `public ColorScheme.Builder stackTraces(IStyle... styles)` | Adds the specified styles to the registered styles for stack traces in this color scheme builder and returns this builder. param: styles the styles to add to the registered styles for stack traces in this color scheme builder; return: this color scheme builder to enable method chaining for a more fluent API [src/main/java/picocli/CommandLine.java:L17852-17852](../src/main/java/picocli/CommandLine.java#L17852-L17852) |
| `public ColorScheme.Builder applySystemProperties()` | Replaces colors and styles in this scheme builder with ones specified in system properties, and returns this builder. return: this ColorScheme builder [src/main/java/picocli/CommandLine.java:L17865-17873](../src/main/java/picocli/CommandLine.java#L17865-L17873) |
| `public ColorScheme build()` | Creates and returns a new ColorScheme with the values configured on this builder. [src/main/java/picocli/CommandLine.java:L17885-17885](../src/main/java/picocli/CommandLine.java#L17885-L17885) |
| `public static ColorScheme defaultColorScheme(Ansi ansi)` | Creates and returns a new ColorScheme initialized with picocli default values: commands are bold, options and parameters use a yellow foreground, and option parameters use italic. param: ansi whether the usage help message should contain ANSI escape codes or not; return: a new default color scheme [src/main/java/picocli/CommandLine.java:L17894-17902](../src/main/java/picocli/CommandLine.java#L17894-L17902) |

**CommandLine.Help.Ansi** — [src/main/java/picocli/CommandLine.java:L17905-18476](../src/main/java/picocli/CommandLine.java#L17905-L18476)

Provides methods and inner classes to support using ANSI escape codes in usage help messages.

| Declaration | Contract and source |
|---|---|
| `public enum Ansi` | Provides methods and inner classes to support using ANSI escape codes in usage help messages. [src/main/java/picocli/CommandLine.java:L17905-18476](../src/main/java/picocli/CommandLine.java#L17905-L18476) |
| `public boolean enabled()` | Returns true if ANSI escape codes should be emitted, false otherwise. return: ON: true, OFF: false, AUTO: if system property "picocli.ansi" has value "tty" (case-insensitive), then return true if either System.console() != null or picocli guesses the application is running in a pseudo-terminal pty on a Linux emulator in Windows. If system property "picocli.ansi" has value "true" (case-sensitive) then return true. Otherwise use picocli's Heuristics for Enabling ANSI to determine whether the platform supports ANSI escape codes. [src/main/java/picocli/CommandLine.java:L18034-18041](../src/main/java/picocli/CommandLine.java#L18034-L18041) |
| `public Text text(String stringWithMarkup)` | Returns a new Text object for this Ansi mode, encapsulating the specified string which may contain markup like @\|bg(red),white,underline some text\|@. [src/main/java/picocli/CommandLine.java:L18052-18052](../src/main/java/picocli/CommandLine.java#L18052-L18052) |
| `public String string(String stringWithMarkup)` | Returns a String where any markup like @\|bg(red),white,underline some text\|@ is converted to ANSI escape codes if this Ansi is ON, or suppressed if this Ansi is OFF. [src/main/java/picocli/CommandLine.java:L18062-18062](../src/main/java/picocli/CommandLine.java#L18062-L18062) |
| `public static Ansi valueOf(boolean enabled)` | Returns Ansi.ON if the specified enabled flag is true, Ansi.OFF otherwise. [src/main/java/picocli/CommandLine.java:L18066-18066](../src/main/java/picocli/CommandLine.java#L18066-L18066) |

**CommandLine.Help.Ansi.IStyle** — [src/main/java/picocli/CommandLine.java:L18069-18081](../src/main/java/picocli/CommandLine.java#L18069-L18081)

Defines the interface for an ANSI escape sequence.

| Declaration | Contract and source |
|---|---|
| `public interface IStyle` | Defines the interface for an ANSI escape sequence. [src/main/java/picocli/CommandLine.java:L18069-18081](../src/main/java/picocli/CommandLine.java#L18069-L18081) |
| `String CSI = "\u001B[";` | The Control Sequence Introducer (CSI) escape sequence . [src/main/java/picocli/CommandLine.java:L18072-18072](../src/main/java/picocli/CommandLine.java#L18072-L18072) |
| `String on();` | Returns the ANSI escape code for turning this style on. return: the ANSI escape code for turning this style on [src/main/java/picocli/CommandLine.java:L18076-18076](../src/main/java/picocli/CommandLine.java#L18076-L18076) |
| `String off();` | Returns the ANSI escape code for turning this style off. return: the ANSI escape code for turning this style off [src/main/java/picocli/CommandLine.java:L18080-18080](../src/main/java/picocli/CommandLine.java#L18080-L18080) |

**CommandLine.Help.Ansi.Style** — [src/main/java/picocli/CommandLine.java:L18088-18166](../src/main/java/picocli/CommandLine.java#L18088-L18166)

A set of pre-defined ANSI escape code styles and colors, and a set of convenience methods for parsing text with embedded markup style names, as well as convenience methods for converting styles to strings with embedded escape codes.

| Declaration | Contract and source |
|---|---|
| `public enum Style implements IStyle` | A set of pre-defined ANSI escape code styles and colors, and a set of convenience methods for parsing text with embedded markup style names, as well as convenience methods for converting styles to strings with embedded escape codes. [src/main/java/picocli/CommandLine.java:L18088-18166](../src/main/java/picocli/CommandLine.java#L18088-L18166) |
| `public String on()` |  [src/main/java/picocli/CommandLine.java:L18097-18097](../src/main/java/picocli/CommandLine.java#L18097-L18097) |
| `public String off()` |  [src/main/java/picocli/CommandLine.java:L18098-18098](../src/main/java/picocli/CommandLine.java#L18098-L18098) |
| `public static String on(IStyle... styles)` | Returns the concatenated ANSI escape codes for turning all specified styles on. param: styles the styles to generate ANSI escape codes for; return: the concatenated ANSI escape codes for turning all specified styles on [src/main/java/picocli/CommandLine.java:L18103-18109](../src/main/java/picocli/CommandLine.java#L18103-L18109) |
| `public static String off(IStyle... styles)` | Returns the concatenated ANSI escape codes for turning all specified styles off. param: styles the styles to generate ANSI escape codes for; return: the concatenated ANSI escape codes for turning all specified styles off [src/main/java/picocli/CommandLine.java:L18113-18119](../src/main/java/picocli/CommandLine.java#L18113-L18119) |
| `public static IStyle fg(String str)` | Parses the specified style markup and returns the associated style. param: str the case-insensitive style markup to convert, e.g. "blue" or "fg_blue", or "46" (indexed color) or "0;5;0" (RGB components of an indexed color); return: the IStyle for the specified converter [src/main/java/picocli/CommandLine.java:L18127-18131](../src/main/java/picocli/CommandLine.java#L18127-L18131) |
| `public static IStyle bg(String str)` | Parses the specified style markup and returns the associated style. param: str the case-insensitive style markup to convert, e.g. "blue" or "bg_blue", or "46" (indexed color) or "0;5;0" (RGB components of an indexed color); return: the IStyle for the specified converter [src/main/java/picocli/CommandLine.java:L18139-18143](../src/main/java/picocli/CommandLine.java#L18139-L18143) |
| `public static IStyle[] parse(String commaSeparatedCodes)` | Parses the specified comma-separated sequence of style descriptors and returns the associated styles. param: commaSeparatedCodes one or more descriptors, e.g. "bg(blue),underline,red"; return: an array with all styles for the specified descriptors [src/main/java/picocli/CommandLine.java:L18150-18165](../src/main/java/picocli/CommandLine.java#L18150-L18165) |
| `@Deprecated public Text apply(String plainText, List<IStyle> styles)` | @deprecated use List) instead deprecated: use List) instead [src/main/java/picocli/CommandLine.java:L18207-18209](../src/main/java/picocli/CommandLine.java#L18207-L18209) |

**CommandLine.Help.Ansi.Text** — [src/main/java/picocli/CommandLine.java:L18216-18475](../src/main/java/picocli/CommandLine.java#L18216-L18475)

Encapsulates rich text with styles and colors.

| Declaration | Contract and source |
|---|---|
| `public class Text implements Cloneable` | Encapsulates rich text with styles and colors. [src/main/java/picocli/CommandLine.java:L18216-18475](../src/main/java/picocli/CommandLine.java#L18216-L18475) |
| `public Text(int maxLength)` | Constructs a Text with the specified max length (for use in a TextTable Column). param: maxLength max length of this text [src/main/java/picocli/CommandLine.java:L18226-18226](../src/main/java/picocli/CommandLine.java#L18226-L18226) |
| `public Text(int maxLength, ColorScheme colorScheme)` | Constructs a Text with the specified max length (for use in a TextTable Column). param: maxLength max length of this text; param: colorScheme the colorScheme to use [src/main/java/picocli/CommandLine.java:L18231-18231](../src/main/java/picocli/CommandLine.java#L18231-L18231) |
| `public Text(Text other)` | Copy constructor. [src/main/java/picocli/CommandLine.java:L18235-18242](../src/main/java/picocli/CommandLine.java#L18235-L18242) |
| `public Text(String input)` | Constructs a Text with the specified String, which may contain markup like @\|bg(red),white,underline some text\|@. param: input the string with markup to parse [src/main/java/picocli/CommandLine.java:L18248-18250](../src/main/java/picocli/CommandLine.java#L18248-L18250) |
| `public Text(String input, ColorScheme colorScheme)` | Constructs a Text with the specified String (which may contain markup), and ColorScheme. param: input the string with markup like @\|bg(red),white,underline some text\|@ to parse; param: colorScheme the ColorScheme to use to map markup to replacement strings [src/main/java/picocli/CommandLine.java:L18257-18298](../src/main/java/picocli/CommandLine.java#L18257-L18298) |
| `public Object clone()` |  [src/main/java/picocli/CommandLine.java:L18302-18302](../src/main/java/picocli/CommandLine.java#L18302-L18302) |
| `public Text[] splitLines()` |  [src/main/java/picocli/CommandLine.java:L18304-18320](../src/main/java/picocli/CommandLine.java#L18304-L18320) |
| `public Text substring(int start)` | Returns a new Text instance that is a substring of this Text. param: start index in the plain text where to start the substring; return: a new Text instance that is a substring of this Text [src/main/java/picocli/CommandLine.java:L18325-18327](../src/main/java/picocli/CommandLine.java#L18325-L18327) |
| `public Text substring(int start, int end)` | Returns a new Text instance that is a substring of this Text. param: start index in the plain text where to start the substring; param: end index in the plain text where to end the substring; return: a new Text instance that is a substring of this Text [src/main/java/picocli/CommandLine.java:L18333-18344](../src/main/java/picocli/CommandLine.java#L18333-L18344) |
| `@Deprecated public Text append(String string)` | @deprecated use #concat(String) instead deprecated: use #concat(String) instead [src/main/java/picocli/CommandLine.java:L18346-18346](../src/main/java/picocli/CommandLine.java#L18346-L18346) |
| `@Deprecated public Text append(Text text)` | @deprecated use #concat(CommandLine.Help.Ansi.Text) instead deprecated: use #concat(CommandLine.Help.Ansi.Text) instead [src/main/java/picocli/CommandLine.java:L18348-18348](../src/main/java/picocli/CommandLine.java#L18348-L18348) |
| `public Text concat(String string)` | Returns a copy of this Text instance with the specified text concatenated to the end. param: string the text to concatenate to the end of this Text; return: a new Text instance [src/main/java/picocli/CommandLine.java:L18354-18354](../src/main/java/picocli/CommandLine.java#L18354-L18354) |
| `public Text concat(Text other)` | Returns a copy of this Text instance with the specified text concatenated to the end. param: other the text to concatenate to the end of this Text; return: a new Text instance [src/main/java/picocli/CommandLine.java:L18360-18375](../src/main/java/picocli/CommandLine.java#L18360-L18375) |
| `public void getStyledChars(int from, int length, Text destination, int offset)` | Copies the specified substring of this Text into the specified destination, preserving the markup. param: from start of the substring; param: length length of the substring; param: destination destination Text to modify; param: offset indentation (padding) [src/main/java/picocli/CommandLine.java:L18384-18398](../src/main/java/picocli/CommandLine.java#L18384-L18398) |
| `public String plainString()` | Returns the plain text without any formatting. return: the plain text without any formatting [src/main/java/picocli/CommandLine.java:L18401-18401](../src/main/java/picocli/CommandLine.java#L18401-L18401) |
| `public boolean equals(Object obj)` |  [src/main/java/picocli/CommandLine.java:L18403-18403](../src/main/java/picocli/CommandLine.java#L18403-L18403) |
| `public int hashCode()` |  [src/main/java/picocli/CommandLine.java:L18404-18404](../src/main/java/picocli/CommandLine.java#L18404-L18404) |
| `public String toString()` | Returns a String representation of the text with ANSI escape codes embedded, unless ANSI is Ansi#enabled() not enabled}, in which case the plain text is returned. return: a String representation of the text with ANSI escape codes embedded (if enabled) [src/main/java/picocli/CommandLine.java:L18409-18428](../src/main/java/picocli/CommandLine.java#L18409-L18428) |
| `public int getCJKAdjustedLength()` | Returns the number of columns this Text will occupy on the console, adjusted for wide CJK characters. return: the number of columns this Text will occupy on the console, adjusted for wide CJK characters [src/main/java/picocli/CommandLine.java:L18442-18444](../src/main/java/picocli/CommandLine.java#L18442-L18444) |
| `public int getCJKAdjustedLength(int fromPosition, int charCount)` | Returns the number of columns that the specified portion of this Text will occupy on the console, adjusted for wide CJK characters. param: fromPosition the position to start counting; param: charCount the number of characters in this Text to consider; return: the number of columns that the specified portion of this Text will occupy on the console, adjusted for wide CJK characters [src/main/java/picocli/CommandLine.java:L18451-18474](../src/main/java/picocli/CommandLine.java#L18451-L18474) |

**CommandLine.TraceLevel** — [src/main/java/picocli/CommandLine.java:L18510-18518](../src/main/java/picocli/CommandLine.java#L18510-L18518)

Enumerates over the trace level values for filtering which internal debug statements should be printed.

| Declaration | Contract and source |
|---|---|
| `public enum TraceLevel` | Enumerates over the trace level values for filtering which internal debug statements should be printed. [src/main/java/picocli/CommandLine.java:L18510-18518](../src/main/java/picocli/CommandLine.java#L18510-L18518) |
| `public boolean isEnabled(TraceLevel other)` | Returns whether messages at the specified other trace level would be printed for the current trace level. [src/main/java/picocli/CommandLine.java:L18512-18512](../src/main/java/picocli/CommandLine.java#L18512-L18512) |

**CommandLine.Tracer** — [src/main/java/picocli/CommandLine.java:L18523-18562](../src/main/java/picocli/CommandLine.java#L18523-L18562)

Utility class for printing internal debug statements.

| Declaration | Contract and source |
|---|---|
| `public static final class Tracer` | Utility class for printing internal debug statements. [src/main/java/picocli/CommandLine.java:L18523-18562](../src/main/java/picocli/CommandLine.java#L18523-L18562) |
| `public TraceLevel getLevel()` | Returns the trace level that needs to be matched or exceeded for internal tracing statements to be printed. return: the trace level that needs to be matched or exceeded for tracing statements to be printed [src/main/java/picocli/CommandLine.java:L18532-18532](../src/main/java/picocli/CommandLine.java#L18532-L18532) |
| `public void setLevel(TraceLevel level)` | Sets the trace level that needs to be matched or exceeded for internal tracing statements to be printed. param: level the trace level that needs to be matched or exceeded for tracing statements to be printed [src/main/java/picocli/CommandLine.java:L18537-18537](../src/main/java/picocli/CommandLine.java#L18537-L18537) |
| `public boolean isDebug()` | Returns whether the current trace level is DEBUG (the highest). [src/main/java/picocli/CommandLine.java:L18539-18539](../src/main/java/picocli/CommandLine.java#L18539-L18539) |
| `public boolean isInfo()` | Returns whether the current trace level is INFO or higher. [src/main/java/picocli/CommandLine.java:L18541-18541](../src/main/java/picocli/CommandLine.java#L18541-L18541) |
| `public boolean isWarn()` | Returns whether the current trace level is WARN or higher. [src/main/java/picocli/CommandLine.java:L18543-18543](../src/main/java/picocli/CommandLine.java#L18543-L18543) |
| `public boolean isOff()` | Returns whether the current trace level is OFF (the lowest). [src/main/java/picocli/CommandLine.java:L18545-18545](../src/main/java/picocli/CommandLine.java#L18545-L18545) |
| `public void warn (String msg, Object... params)` | Prints the specified message if the current trace level is WARN or higher. param: msg the message to print; may use Object...) syntax; param: params Arguments referenced by the format specifiers in the format string. If there are more arguments than format specifiers, the extra arguments are ignored. The number of arguments is variable and may be zero. [src/main/java/picocli/CommandLine.java:L18550-18550](../src/main/java/picocli/CommandLine.java#L18550-L18550) |
| `public void info (String msg, Object... params)` | Prints the specified message if the current trace level is INFO or higher. param: msg the message to print; may use Object...) syntax; param: params Arguments referenced by the format specifiers in the format string. If there are more arguments than format specifiers, the extra arguments are ignored. The number of arguments is variable and may be zero. [src/main/java/picocli/CommandLine.java:L18555-18555](../src/main/java/picocli/CommandLine.java#L18555-L18555) |
| `public void debug(String msg, Object... params)` | Prints the specified message if the current trace level is DEBUG or higher. param: msg the message to print; may use Object...) syntax; param: params Arguments referenced by the format specifiers in the format string. If there are more arguments than format specifiers, the extra arguments are ignored. The number of arguments is variable and may be zero. [src/main/java/picocli/CommandLine.java:L18560-18560](../src/main/java/picocli/CommandLine.java#L18560-L18560) |
| `public String toString()` |  [src/main/java/picocli/CommandLine.java:L18561-18561](../src/main/java/picocli/CommandLine.java#L18561-L18561) |
| `public static Tracer tracer()` | Returns the Tracer used internally for printing internal debug statements. return: the Tracer used internally for printing internal debug statements [src/main/java/picocli/CommandLine.java:L18566-18574](../src/main/java/picocli/CommandLine.java#L18566-L18574) |

**CommandLine.PicocliException** — [src/main/java/picocli/CommandLine.java:L18621-18625](../src/main/java/picocli/CommandLine.java#L18621-L18625)

Base class of all exceptions thrown by picocli.CommandLine.

| Declaration | Contract and source |
|---|---|
| `public static class PicocliException extends RuntimeException` | Base class of all exceptions thrown by picocli.CommandLine. [src/main/java/picocli/CommandLine.java:L18621-18625](../src/main/java/picocli/CommandLine.java#L18621-L18625) |
| `public PicocliException(String msg)` |  [src/main/java/picocli/CommandLine.java:L18623-18623](../src/main/java/picocli/CommandLine.java#L18623-L18623) |
| `public PicocliException(String msg, Throwable t)` |  [src/main/java/picocli/CommandLine.java:L18624-18624](../src/main/java/picocli/CommandLine.java#L18624-L18624) |

**CommandLine.InitializationException** — [src/main/java/picocli/CommandLine.java:L18628-18632](../src/main/java/picocli/CommandLine.java#L18628-L18632)

Exception indicating a problem during CommandLine initialization.

| Declaration | Contract and source |
|---|---|
| `public static class InitializationException extends PicocliException` | Exception indicating a problem during CommandLine initialization. [src/main/java/picocli/CommandLine.java:L18628-18632](../src/main/java/picocli/CommandLine.java#L18628-L18632) |
| `public InitializationException(String msg)` |  [src/main/java/picocli/CommandLine.java:L18630-18630](../src/main/java/picocli/CommandLine.java#L18630-L18630) |
| `public InitializationException(String msg, Exception ex)` |  [src/main/java/picocli/CommandLine.java:L18631-18631](../src/main/java/picocli/CommandLine.java#L18631-L18631) |

**CommandLine.ExecutionException** — [src/main/java/picocli/CommandLine.java:L18637-18652](../src/main/java/picocli/CommandLine.java#L18637-L18652)

Exception indicating a problem while invoking a command or subcommand.

| Declaration | Contract and source |
|---|---|
| `public static class ExecutionException extends PicocliException` | Exception indicating a problem while invoking a command or subcommand. [src/main/java/picocli/CommandLine.java:L18637-18652](../src/main/java/picocli/CommandLine.java#L18637-L18652) |
| `public ExecutionException(CommandLine commandLine, String msg)` |  [src/main/java/picocli/CommandLine.java:L18640-18643](../src/main/java/picocli/CommandLine.java#L18640-L18643) |
| `public ExecutionException(CommandLine commandLine, String msg, Throwable t)` |  [src/main/java/picocli/CommandLine.java:L18644-18647](../src/main/java/picocli/CommandLine.java#L18644-L18647) |
| `public CommandLine getCommandLine()` | Returns the CommandLine object for the (sub)command that could not be invoked. return: the CommandLine object for the (sub)command where invocation failed. [src/main/java/picocli/CommandLine.java:L18651-18651](../src/main/java/picocli/CommandLine.java#L18651-L18651) |

**CommandLine.TypeConversionException** — [src/main/java/picocli/CommandLine.java:L18655-18660](../src/main/java/picocli/CommandLine.java#L18655-L18660)

Exception thrown by ITypeConverter implementations to indicate a String could not be converted.

| Declaration | Contract and source |
|---|---|
| `public static class TypeConversionException extends PicocliException` | Exception thrown by ITypeConverter implementations to indicate a String could not be converted. [src/main/java/picocli/CommandLine.java:L18655-18660](../src/main/java/picocli/CommandLine.java#L18655-L18660) |
| `public TypeConversionException(String msg)` | Constructs a TypeConversionException. [src/main/java/picocli/CommandLine.java:L18659-18659](../src/main/java/picocli/CommandLine.java#L18659-L18659) |

**CommandLine.ParameterException** — [src/main/java/picocli/CommandLine.java:L18662-18740](../src/main/java/picocli/CommandLine.java#L18662-L18740)

Exception indicating something went wrong while parsing command line options.

| Declaration | Contract and source |
|---|---|
| `public static class ParameterException extends PicocliException` | Exception indicating something went wrong while parsing command line options. [src/main/java/picocli/CommandLine.java:L18662-18740](../src/main/java/picocli/CommandLine.java#L18662-L18740) |
| `public ParameterException(CommandLine commandLine, String msg)` | Constructs a new ParameterException with the specified CommandLine and error message. param: commandLine the command or subcommand whose input was invalid; param: msg describes the problem [src/main/java/picocli/CommandLine.java:L18672-18675](../src/main/java/picocli/CommandLine.java#L18672-L18675) |
| `public ParameterException(CommandLine commandLine, String msg, Throwable t)` | Constructs a new ParameterException with the specified CommandLine and error message. param: commandLine the command or subcommand whose input was invalid; param: msg describes the problem; param: t the throwable that caused this ParameterException [src/main/java/picocli/CommandLine.java:L18682-18685](../src/main/java/picocli/CommandLine.java#L18682-L18685) |
| `public ParameterException(CommandLine commandLine, String msg, Throwable t, ArgSpec argSpec, String value)` | Constructs a new ParameterException with the specified CommandLine and error message. param: commandLine the command or subcommand whose input was invalid; param: msg describes the problem; param: t the throwable that caused this ParameterException; param: argSpec the argSpec that caused this ParameterException; param: value the value that caused this ParameterException [src/main/java/picocli/CommandLine.java:L18694-18700](../src/main/java/picocli/CommandLine.java#L18694-L18700) |
| `public ParameterException(CommandLine commandLine, String msg, ArgSpec argSpec, String value)` | Constructs a new ParameterException with the specified CommandLine and error message. param: commandLine the command or subcommand whose input was invalid; param: msg describes the problem; param: argSpec the argSpec that caused this ParameterException; param: value the value that caused this ParameterException [src/main/java/picocli/CommandLine.java:L18708-18714](../src/main/java/picocli/CommandLine.java#L18708-L18714) |
| `public CommandLine getCommandLine()` | Returns the CommandLine object for the (sub)command whose input could not be parsed. return: the CommandLine object for the (sub)command where parsing failed. [src/main/java/picocli/CommandLine.java:L18721-18721](../src/main/java/picocli/CommandLine.java#L18721-L18721) |
| `public ArgSpec getArgSpec()` | Returns the ArgSpec object for the (sub)command whose input could not be parsed. return: the ArgSpec object for the (sub)command where parsing failed. [src/main/java/picocli/CommandLine.java:L18727-18727](../src/main/java/picocli/CommandLine.java#L18727-L18727) |
| `public String getValue()` | Returns the String value for the (sub)command whose input could not be parsed. return: the String value for the (sub)command where parsing failed. [src/main/java/picocli/CommandLine.java:L18733-18733](../src/main/java/picocli/CommandLine.java#L18733-L18733) |

**CommandLine.MissingParameterException** — [src/main/java/picocli/CommandLine.java:L18744-18758](../src/main/java/picocli/CommandLine.java#L18744-L18758)

Exception indicating that a required parameter was not specified.

| Declaration | Contract and source |
|---|---|
| `public static class MissingParameterException extends ParameterException` | Exception indicating that a required parameter was not specified. [src/main/java/picocli/CommandLine.java:L18744-18758](../src/main/java/picocli/CommandLine.java#L18744-L18758) |
| `public MissingParameterException(CommandLine commandLine, ArgSpec missing, String msg)` |  [src/main/java/picocli/CommandLine.java:L18747-18747](../src/main/java/picocli/CommandLine.java#L18747-L18747) |
| `public MissingParameterException(CommandLine commandLine, Collection<ArgSpec> missing, String msg)` |  [src/main/java/picocli/CommandLine.java:L18748-18751](../src/main/java/picocli/CommandLine.java#L18748-L18751) |
| `public List<ArgSpec> getMissing()` |  [src/main/java/picocli/CommandLine.java:L18752-18752](../src/main/java/picocli/CommandLine.java#L18752-L18752) |

**CommandLine.MutuallyExclusiveArgsException** — [src/main/java/picocli/CommandLine.java:L18761-18764](../src/main/java/picocli/CommandLine.java#L18761-L18764)

Exception indicating that the user input included multiple arguments from a mutually exclusive group.

| Declaration | Contract and source |
|---|---|
| `public static class MutuallyExclusiveArgsException extends ParameterException` | Exception indicating that the user input included multiple arguments from a mutually exclusive group. [src/main/java/picocli/CommandLine.java:L18761-18764](../src/main/java/picocli/CommandLine.java#L18761-L18764) |
| `public MutuallyExclusiveArgsException(CommandLine commandLine, String msg)` |  [src/main/java/picocli/CommandLine.java:L18763-18763](../src/main/java/picocli/CommandLine.java#L18763-L18763) |

**CommandLine.DuplicateNameException** — [src/main/java/picocli/CommandLine.java:L18768-18771](../src/main/java/picocli/CommandLine.java#L18768-L18771)

Exception indicating that multiple named elements have incorrectly used the same name.

| Declaration | Contract and source |
|---|---|
| `public static class DuplicateNameException extends InitializationException` | Exception indicating that multiple named elements have incorrectly used the same name. [src/main/java/picocli/CommandLine.java:L18768-18771](../src/main/java/picocli/CommandLine.java#L18768-L18771) |
| `public DuplicateNameException(String msg)` |  [src/main/java/picocli/CommandLine.java:L18770-18770](../src/main/java/picocli/CommandLine.java#L18770-L18770) |

**CommandLine.DuplicateOptionAnnotationsException** — [src/main/java/picocli/CommandLine.java:L18775-18783](../src/main/java/picocli/CommandLine.java#L18775-L18783)

Exception indicating that multiple fields have been annotated with the same Option name.

| Declaration | Contract and source |
|---|---|
| `public static class DuplicateOptionAnnotationsException extends DuplicateNameException` | Exception indicating that multiple fields have been annotated with the same Option name. [src/main/java/picocli/CommandLine.java:L18775-18783](../src/main/java/picocli/CommandLine.java#L18775-L18783) |
| `public DuplicateOptionAnnotationsException(String msg)` |  [src/main/java/picocli/CommandLine.java:L18777-18777](../src/main/java/picocli/CommandLine.java#L18777-L18777) |

**CommandLine.ParameterIndexGapException** — [src/main/java/picocli/CommandLine.java:L18785-18788](../src/main/java/picocli/CommandLine.java#L18785-L18788)

Exception indicating that there was a gap in the indices of the fields annotated with Parameters.

| Declaration | Contract and source |
|---|---|
| `public static class ParameterIndexGapException extends InitializationException` | Exception indicating that there was a gap in the indices of the fields annotated with Parameters. [src/main/java/picocli/CommandLine.java:L18785-18788](../src/main/java/picocli/CommandLine.java#L18785-L18788) |
| `public ParameterIndexGapException(String msg)` |  [src/main/java/picocli/CommandLine.java:L18787-18787](../src/main/java/picocli/CommandLine.java#L18787-L18787) |

**CommandLine.UnmatchedArgumentException** — [src/main/java/picocli/CommandLine.java:L18791-18902](../src/main/java/picocli/CommandLine.java#L18791-L18902)

Exception indicating that a command line argument could not be mapped to any of the fields annotated with Option or Parameters.

| Declaration | Contract and source |
|---|---|
| `public static class UnmatchedArgumentException extends ParameterException` | Exception indicating that a command line argument could not be mapped to any of the fields annotated with Option or Parameters. [src/main/java/picocli/CommandLine.java:L18791-18902](../src/main/java/picocli/CommandLine.java#L18791-L18902) |
| `public UnmatchedArgumentException(CommandLine commandLine, String msg)` |  [src/main/java/picocli/CommandLine.java:L18794-18794](../src/main/java/picocli/CommandLine.java#L18794-L18794) |
| `public UnmatchedArgumentException(CommandLine commandLine, Stack<String> args)` |  [src/main/java/picocli/CommandLine.java:L18795-18795](../src/main/java/picocli/CommandLine.java#L18795-L18795) |
| `public UnmatchedArgumentException(CommandLine commandLine, List<String> args)` |  [src/main/java/picocli/CommandLine.java:L18796-18796](../src/main/java/picocli/CommandLine.java#L18796-L18796) |
| `public UnmatchedArgumentException(CommandLine commandLine, List<String> args, String extraMsg)` |  [src/main/java/picocli/CommandLine.java:L18797-18800](../src/main/java/picocli/CommandLine.java#L18797-L18800) |
| `public static boolean printSuggestions(ParameterException ex, PrintStream out)` | Returns true and prints suggested solutions to the specified stream if such solutions exist, otherwise returns false. [src/main/java/picocli/CommandLine.java:L18803-18805](../src/main/java/picocli/CommandLine.java#L18803-L18805) |
| `public static boolean printSuggestions(ParameterException ex, PrintWriter writer)` | Returns true and prints suggested solutions to the specified writer if such solutions exist, otherwise returns false. [src/main/java/picocli/CommandLine.java:L18808-18810](../src/main/java/picocli/CommandLine.java#L18808-L18810) |
| `public List<String> getUnmatched()` | Returns the unmatched command line arguments. [src/main/java/picocli/CommandLine.java:L18813-18813](../src/main/java/picocli/CommandLine.java#L18813-L18813) |
| `public boolean isUnknownOption()` | Returns true if the first unmatched command line arguments resembles an option, false otherwise. [src/main/java/picocli/CommandLine.java:L18825-18825](../src/main/java/picocli/CommandLine.java#L18825-L18825) |
| `public boolean printSuggestions(PrintStream out)` | Returns true and prints suggested solutions to the specified stream if such solutions exist, otherwise returns false. [src/main/java/picocli/CommandLine.java:L18828-18828](../src/main/java/picocli/CommandLine.java#L18828-L18828) |
| `public boolean printSuggestions(PrintWriter writer)` | Returns true and prints suggested solutions to the specified stream if such solutions exist, otherwise returns false. [src/main/java/picocli/CommandLine.java:L18831-18840](../src/main/java/picocli/CommandLine.java#L18831-L18840) |
| `public List<String> getSuggestions()` | Returns suggested solutions if such solutions exist, otherwise returns an empty list. [src/main/java/picocli/CommandLine.java:L18859-18875](../src/main/java/picocli/CommandLine.java#L18859-L18875) |

**CommandLine.MaxValuesExceededException** — [src/main/java/picocli/CommandLine.java:L18904-18907](../src/main/java/picocli/CommandLine.java#L18904-L18907)

Exception indicating that more values were specified for an option or parameter than its arity allows.

| Declaration | Contract and source |
|---|---|
| `public static class MaxValuesExceededException extends ParameterException` | Exception indicating that more values were specified for an option or parameter than its arity allows. [src/main/java/picocli/CommandLine.java:L18904-18907](../src/main/java/picocli/CommandLine.java#L18904-L18907) |
| `public MaxValuesExceededException(CommandLine commandLine, String msg)` |  [src/main/java/picocli/CommandLine.java:L18906-18906](../src/main/java/picocli/CommandLine.java#L18906-L18906) |

**CommandLine.OverwrittenOptionException** — [src/main/java/picocli/CommandLine.java:L18909-18919](../src/main/java/picocli/CommandLine.java#L18909-L18919)

Exception indicating that an option for a single-value option field has been specified multiple times on the command line.

| Declaration | Contract and source |
|---|---|
| `public static class OverwrittenOptionException extends ParameterException` | Exception indicating that an option for a single-value option field has been specified multiple times on the command line. [src/main/java/picocli/CommandLine.java:L18909-18919](../src/main/java/picocli/CommandLine.java#L18909-L18919) |
| `public OverwrittenOptionException(CommandLine commandLine, ArgSpec overwritten, String msg)` |  [src/main/java/picocli/CommandLine.java:L18912-18915](../src/main/java/picocli/CommandLine.java#L18912-L18915) |
| `public ArgSpec getOverwritten()` | Returns the ArgSpec for the option which was being overwritten. [src/main/java/picocli/CommandLine.java:L18918-18918](../src/main/java/picocli/CommandLine.java#L18918-L18918) |

**CommandLine.MissingTypeConverterException** — [src/main/java/picocli/CommandLine.java:L18924-18927](../src/main/java/picocli/CommandLine.java#L18924-L18927)

Exception indicating that an annotated field had a type for which no ITypeConverter was ITypeConverter) registered.

| Declaration | Contract and source |
|---|---|
| `public static class MissingTypeConverterException extends ParameterException` | Exception indicating that an annotated field had a type for which no ITypeConverter was ITypeConverter) registered. [src/main/java/picocli/CommandLine.java:L18924-18927](../src/main/java/picocli/CommandLine.java#L18924-L18927) |
| `public MissingTypeConverterException(CommandLine commandLine, String msg)` |  [src/main/java/picocli/CommandLine.java:L18926-18926](../src/main/java/picocli/CommandLine.java#L18926-L18926) |

**CommandLine.PropertiesDefaultProvider** — [src/main/java/picocli/CommandLine.java:L18981-19157](../src/main/java/picocli/CommandLine.java#L18981-L19157)

IDefaultValueProvider implementation that loads default values for command line options and positional parameters from a properties file or Properties object.

| Declaration | Contract and source |
|---|---|
| `public static class PropertiesDefaultProvider implements IDefaultValueProvider` | IDefaultValueProvider implementation that loads default values for command line options and positional parameters from a properties file or Properties object. [src/main/java/picocli/CommandLine.java:L18981-19157](../src/main/java/picocli/CommandLine.java#L18981-L19157) |
| `public PropertiesDefaultProvider()` | Default constructor, used when this default value provider is specified in the annotations: @Command(name = "mycmd", defaultValueProvider = PropertiesDefaultProvider.class) class MyCommand // ... [src/main/java/picocli/CommandLine.java:L19003-19003](../src/main/java/picocli/CommandLine.java#L19003-L19003) |
| `public PropertiesDefaultProvider(Properties properties)` | This constructor loads default values from the specified properties object. param: properties the properties containing the default values [src/main/java/picocli/CommandLine.java:L19017-19019](../src/main/java/picocli/CommandLine.java#L19017-L19019) |
| `public PropertiesDefaultProvider(File file)` | This constructor loads default values from the specified properties file. param: file the file to load default values from. Must be non-null and must contain default values in the standard java Properties format. [src/main/java/picocli/CommandLine.java:L19034-19038](../src/main/java/picocli/CommandLine.java#L19034-L19038) |
| `public String defaultValue(ArgSpec argSpec) throws Exception` |  [src/main/java/picocli/CommandLine.java:L19112-19123](../src/main/java/picocli/CommandLine.java#L19112-L19123) |
| `@Override public String toString()` |  [src/main/java/picocli/CommandLine.java:L19154-19156](../src/main/java/picocli/CommandLine.java#L19154-L19156) |

</details>

## Dependencies

Core source uses JDK APIs. Root test dependencies such as Groovy, Jansi, JUnit, Hamcrest and System Rules are test-scoped, not mandatory consumer runtime dependencies ([build.gradle:L110-118](../build.gradle#L110-L118)). Optional modules depend on the root library, not the reverse.

## Configuration

Annotation properties configure names, required values, arity, defaults, splitting, converters, and usage. Model setters/builders provide the programmatic equivalent. Parser configuration is represented by `CommandLine.Model.ParserSpec` ([src/main/java/picocli/CommandLine.java:L8542-8757](../src/main/java/picocli/CommandLine.java#L8542-L8757)); help configuration by `CommandLine.Model.UsageMessageSpec` ([src/main/java/picocli/CommandLine.java:L7652-8539](../src/main/java/picocli/CommandLine.java#L7652-L8539)). Defaults should be checked per declaration in the reference above, not inferred from examples.

Runtime diagnostics use the `picocli.trace` system property; ANSI detection uses `picocli.ansi`, terminal checks and environment signals including `NO_COLOR`, `CLICOLOR`, and `CLICOLOR_FORCE` ([src/main/java/picocli/CommandLine.java:L13496-13497](../src/main/java/picocli/CommandLine.java#L13496-L13497), [src/main/java/picocli/CommandLine.java:L18028-18041](../src/main/java/picocli/CommandLine.java#L18028-L18041), [src/main/java/picocli/CommandLine.java:L18523-18562](../src/main/java/picocli/CommandLine.java#L18523-L18562)). These are optional presentation/diagnostic settings, not application secrets or required startup variables.

`CommandLine.PropertiesDefaultProvider` ([src/main/java/picocli/CommandLine.java:L18981-19157](../src/main/java/picocli/CommandLine.java#L18981-L19157)) supplies defaults from properties; it is distinct from assuming every application option automatically reads an environment variable. Configure explicit providers or supported interpolation where required.

## Usage Examples

This is the actual execution and error-routing implementation; it shows why parse-only callers must handle failures themselves:

Source example: [src/main/java/picocli/CommandLine.java:L2169-2191](../src/main/java/picocli/CommandLine.java#L2169-L2191).

```java
    public int execute(String... args) {
        ParseResult[] parseResult = new ParseResult[1];
        clearExecutionResults();
        try {
            parseResult[0] = parseArgs(args);
            return enrichForBackwardsCompatibility(getExecutionStrategy()).execute(parseResult[0]);
        } catch (ParameterException ex) {
            try {
                return getParameterExceptionHandler().handleParseException(ex, args);
            } catch (Exception ex2) {
                return handleUnhandled(ex2, ex.getCommandLine(), ex.getCommandLine().getCommandSpec().exitCodeOnInvalidInput());
            }
        } catch (ExecutionException ex) {
            try {
                Exception cause = ex.getCause() instanceof Exception ? (Exception) ex.getCause() : ex;
                return getExecutionExceptionHandler().handleExecutionException(cause, ex.getCommandLine(), parseResult[0]);
            } catch (Exception ex2) {
                return handleUnhandled(ex2, ex.getCommandLine(), ex.getCommandLine().getCommandSpec().exitCodeOnExecutionException());
            }
        } catch (Exception ex) {
            return handleUnhandled(ex, this, getCommandSpec().exitCodeOnExecutionException());
        }
    }
```


For a complete application use the greeting in Chapter 2. To define commands dynamically, use the public command/option/positional builders indexed above. Validate names and arities at construction; do not bypass the facade's model validation. Completion consumes this same model in Chapter 4.

# 4. Completion generation and runtime candidates

## Overview

The `picocli` package's `AutoComplete` ([src/main/java/picocli/AutoComplete.java:L53-1052](../src/main/java/picocli/AutoComplete.java#L53-L1052)) has two roles: generate bash/zsh completion scripts and compute completion candidates from an existing command model. Static shell generation and JLine adapters are separate consumers of the model; this component does not start an interactive shell by itself.

## Architecture

```plantuml
@startuml
class AutoComplete\nclass CommandLine\nclass CommandSpec\nfile "completion script" as Script\nAutoComplete --> CommandLine : introspect\nCommandLine --> CommandSpec\nAutoComplete --> Script : bash()\nAutoComplete --> CommandSpec : complete()
@enduml
```


The script writer checks output file existence, writes the completion text and optionally a command script. Candidate generation accepts argument/cursor coordinates and fills a caller-owned list. The runtime adapter behavior is defined in [src/main/java/picocli/AutoComplete.java:L497-542](../src/main/java/picocli/AutoComplete.java#L497-L542) and [src/main/java/picocli/AutoComplete.java:L892-957](../src/main/java/picocli/AutoComplete.java#L892-L957). Runtime candidate generation temporarily enables collection of parse errors, parses the token array, filters matching prefixes, and restores the original error-collection setting in a `finally` block. It uses mutable parser/model state; do not assume completion is a read-only operation.

## Public API

`AutoComplete.bash` ([src/main/java/picocli/AutoComplete.java:L497-518](../src/main/java/picocli/AutoComplete.java#L497-L518)) has file-writing and string-returning overloads. File-writing accepts a script name, completion output, optional command output, and a command facade; it declares I/O failures. `AutoComplete.complete` ([src/main/java/picocli/AutoComplete.java:L892-957](../src/main/java/picocli/AutoComplete.java#L892-L957)) accepts a model, token array, token index, position in token, absolute cursor and candidate list; it returns the supplied cursor when candidates remain, or `-1` when no candidates remain. Null required inputs raise null-pointer exceptions and invalid token/position coordinates raise illegal-argument exceptions.

`AutoComplete.GenerateCompletion` ([src/main/java/picocli/AutoComplete.java:L220-244](../src/main/java/picocli/AutoComplete.java#L220-L244)) is an embeddable `generate-completion` subcommand. The standalone main method accepts CLI arguments. Public exit constants distinguish success, invalid input, existing script files, and execution failure.

The following reference is extracted from public declarations in this checkout. Signatures give parameter names, types, return types, annotation defaults, and declared exceptions. Contract text is taken from source Javadoc; where absent, the linked implementation is authoritative. Inherited members are documented with their declaring type, not repeated. Deprecated declarations remain visible for migration.

**AutoComplete** — [src/main/java/picocli/AutoComplete.java:L53-1052](../src/main/java/picocli/AutoComplete.java#L53-L1052)

Stand-alone tool that generates bash auto-complete scripts for picocli-based command line applications.

| Declaration | Contract and source |
|---|---|
| `public class AutoComplete` | Stand-alone tool that generates bash auto-complete scripts for picocli-based command line applications. [src/main/java/picocli/AutoComplete.java:L53-1052](../src/main/java/picocli/AutoComplete.java#L53-L1052) |
| `public static final int EXIT_CODE_SUCCESS = 0;` | Normal exit code of this application (). [src/main/java/picocli/AutoComplete.java:L55-55](../src/main/java/picocli/AutoComplete.java#L55-L55) |
| `public static final int EXIT_CODE_INVALID_INPUT = 1;` | Exit code of this application when the specified command line arguments are invalid (). [src/main/java/picocli/AutoComplete.java:L57-57](../src/main/java/picocli/AutoComplete.java#L57-L57) |
| `public static final int EXIT_CODE_COMMAND_SCRIPT_EXISTS = 2;` | Exit code of this application when the specified command script exists (). [src/main/java/picocli/AutoComplete.java:L59-59](../src/main/java/picocli/AutoComplete.java#L59-L59) |
| `public static final int EXIT_CODE_COMPLETION_SCRIPT_EXISTS = 3;` | Exit code of this application when the specified completion script exists (). [src/main/java/picocli/AutoComplete.java:L61-61](../src/main/java/picocli/AutoComplete.java#L61-L61) |
| `public static final int EXIT_CODE_EXECUTION_ERROR = 4;` | Exit code of this application when an exception was encountered during operation (). [src/main/java/picocli/AutoComplete.java:L63-63](../src/main/java/picocli/AutoComplete.java#L63-L63) |
| `public static void main(String... args)` | Generates a bash completion script for the specified command class. param: args command line options. Specify at least the commandLineFQCN mandatory parameter, which is the fully qualified class name of the annotated [src/main/java/picocli/AutoComplete.java:L73-87](../src/main/java/picocli/AutoComplete.java#L73-L87) |

**AutoComplete.GenerateCompletion** — [src/main/java/picocli/AutoComplete.java:L220-244](../src/main/java/picocli/AutoComplete.java#L220-L244)

Command that generates a Bash/ZSH completion script for its top-level command.

| Declaration | Contract and source |
|---|---|
| `@Command(name = "generate-completion", version = "generate-completion " + CommandLine.VERSION, mixinStandardHelpOptions = true, description = { "Generate bash/zsh completion script for ${ROOT-COMMAND-NAME:-the root command of this command}.", "Run the following command to give `${ROOT-COMMAND-NAME:-$PARENTCOMMAND}` TAB completion in the current shell:", "", " source <(${PARENT-COMMAND-FULL-NAME:-$PARENTCOMMAND} ${COMMAND-NAME})", ""}, optionListHeading = "Options:%n", helpCommand = true ) public static class GenerateCompletion implements Runnable` | Command that generates a Bash/ZSH completion script for its top-level command. [src/main/java/picocli/AutoComplete.java:L220-244](../src/main/java/picocli/AutoComplete.java#L220-L244) |
| `public void run()` |  [src/main/java/picocli/AutoComplete.java:L235-243](../src/main/java/picocli/AutoComplete.java#L235-L243) |
| `public static void bash(String scriptName, File out, File command, CommandLine commandLine) throws IOException` | Generates source code for an autocompletion bash script for the specified picocli-based application, and writes this script to the specified out file, and optionally writes an invocation script to the specified command file. param: scriptName the name of the command to generate a bash autocompletion script for; param: commandLine the CommandLine instance for the command line application; param: out the file to write the autocompletion bash script source code to; param: command the file to write a helper script to that invokes the command, or null if no helper script file should be written; throws: IOException if a problem occurred writing to the specified files [src/main/java/picocli/AutoComplete.java:L497-518](../src/main/java/picocli/AutoComplete.java#L497-L518) |
| `public static String bash(String scriptName, CommandLine commandLine)` | Generates and returns the source code for an autocompletion bash script for the specified picocli-based application. param: scriptName the name of the command to generate a bash autocompletion script for; param: commandLine the CommandLine instance for the command line application; return: source code for an autocompletion bash script [src/main/java/picocli/AutoComplete.java:L526-542](../src/main/java/picocli/AutoComplete.java#L526-L542) |
| `public static int complete(CommandSpec spec, String[] args, int argIndex, int positionInArg, int cursor, List<CharSequence> candidates)` |  [src/main/java/picocli/AutoComplete.java:L892-957](../src/main/java/picocli/AutoComplete.java#L892-L957) |


## Dependencies

Only the core command API and JDK are needed here. JLine-specific candidate classes are confined to Chapters 7–8.

## Configuration

Select script names and outputs using the generator command's annotated options. Avoid overwriting existing output unintentionally; consult the output-file checks before using overwrite controls. The JAR manifest points at this generator as its main class ([build.gradle:L156-165](../build.gradle#L156-L165)).

## Usage Examples

Use the runtime JAR's entry point to inspect supported generator options:

```powershell
java -jar build/libs/picocli-4.7.8-SNAPSHOT.jar --help
```

For embedded completion the source implementation itself demonstrates supplying an existing facade:
Source example: [src/main/java/picocli/AutoComplete.java:L526-542](../src/main/java/picocli/AutoComplete.java#L526-L542).

```java
    public static String bash(String scriptName, CommandLine commandLine) {
        if (scriptName == null)  { throw new NullPointerException("scriptName"); }
        if (commandLine == null) { throw new NullPointerException("commandLine"); }
        scriptName = sanitizeScriptName(scriptName);
        StringBuilder result = new StringBuilder();
        result.append(format(SCRIPT_HEADER, scriptName, CommandLine.VERSION));

        List<CommandDescriptor> hierarchy = createHierarchy(scriptName, commandLine);
        result.append(generateEntryPointFunction(scriptName, commandLine, hierarchy));

        for (CommandDescriptor descriptor : hierarchy) {
            if (descriptor.commandLine.getCommandSpec().usageMessage().hidden()) { continue; } // #887 skip hidden subcommands
            result.append(generateFunctionForCommand(descriptor.functionName, descriptor.commandName, descriptor.commandLine));
        }
        result.append(format(SCRIPT_FOOTER, scriptName));
        return result.toString();
    }
```


Generate candidates from the same model your parser uses, so option names and subcommands do not drift between parsing and completion.

# 5. Code generation and annotation processing

## Overview

`picocli-codegen` converts command models into documentation and native-image configuration. It is an optional build-time toolkit rather than a runtime requirement.

| Package | Boundary and responsibility |
|---|---|
| `picocli.codegen.annotation.processing` | The public abstract command-spec processor translates compiler elements into command models; element holders and type metadata bridge compiler representations to runtime model interfaces. Package-private validator/type helpers are internal. |
| `picocli.codegen.aot.graalvm` | Reflection, resource, dynamic-proxy and JNI configuration generator entry points; outputs are native-image configuration, not native binaries. |
| `picocli.codegen.aot.graalvm.processor` | Native-image processor composes reflection/resource/proxy generators during annotation processing; individual generator helpers remain internal. |
| `picocli.codegen.docgen.manpage` | Man-page generator emits AsciiDoc using command usage metadata and optional customization files. |
| `picocli.codegen.util` | Shared null checks, command-spec loading, close helpers, and Java-util-logging formatting; support code, not another execution engine. |

## Architecture

```plantuml
@startuml
participant Compiler\nparticipant NativeImageConfigGeneratorProcessor as Processor\nparticipant AbstractCommandSpecProcessor as ModelBuilder\nparticipant Generators\nfile "META-INF/native-image" as Output\nCompiler -> Processor : init / processing rounds\nProcessor -> ModelBuilder : collect annotated commands\nModelBuilder --> Processor : command models\nProcessor -> Generators : generate(models)\nGenerators -> Output : reflection / resource / proxy JSON
@enduml
```


The composite processor installs three generators at initialization ([picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java:L1-48](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L1-L48)). The processor base owns compile-time extraction and the public extension point for processing models. Compile-time metadata is not an executable user command instance: helper implementations should not be mistaken for runtime converters/providers.

The man-page branch traverses command models into AsciiDoc. The Gradle module then renders manpage and HTML backends with Asciidoctor ([picocli-codegen/build.gradle:L62-93](../picocli-codegen/build.gradle#L62-L93)).

## Public API

Primary entry points are `AbstractCommandSpecProcessor` ([picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java:L94-1181](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L94-L1181)), the native-image processor, generator `main` methods, and string-returning generation methods. The reflection generator takes command models and declares exceptions; resources accept models, additional bundle names and regular-expression patterns; proxy generation accepts models and extra interface names. Man-page generation accepts output/customization directories, verbosity, overwrite policy and command model; the source reference records all parameter details.

The processor's protected subclass contract is `boolean handleCommands(Map<Element, CommandSpec> commands, Set<? extends TypeElement> annotations, RoundEnvironment roundEnv)`: consume the compiler-element/model mapping and round context; return whether annotation types are claimed. Returning false allows later processors to process unclaimed annotations ([picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java:L215-234](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L215-L234)). Resource bundles are not loaded during annotation processing by default; the public bundle-loading switch enables them when available ([picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java:L176-187](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L176-L187)).
<details>
<summary>Codegen declared public API reference</summary>


The following reference is extracted from public declarations in this checkout. Signatures give parameter names, types, return types, annotation defaults, and declared exceptions. Contract text is taken from source Javadoc; where absent, the linked implementation is authoritative. Inherited members are documented with their declaring type, not repeated. Deprecated declarations remain visible for migration.

**AbstractCommandSpecProcessor** — [picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java:L94-1181](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L94-L1181)

Abstract annotation processor for @picocli.* annotations that produces a set of CommandSpec objects built from the annotated source code.

| Declaration | Contract and source |
|---|---|
| `public abstract class AbstractCommandSpecProcessor extends AbstractProcessor` | Abstract annotation processor for @picocli.* annotations that produces a set of CommandSpec objects built from the annotated source code. [picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java:L94-1181](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L94-L1181) |
| `@Override public Set<String> getSupportedAnnotationTypes()` | Returns the annotation types supported by the super class, and adds "picocli.*" if necessary. return: the set of supported annotation types, with at least "picocli.*" [picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java:L131-139](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L131-L139) |
| `@Override public SourceVersion getSupportedSourceVersion()` | Returns the max supported source version. return: the max supported source version [picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java:L147-156](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L147-L156) |
| `@Override public synchronized void init(ProcessingEnvironment processingEnv)` |  [picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java:L158-161](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L158-L161) |
| `@Override public boolean process(Set<? extends TypeElement> annotations, RoundEnvironment roundEnv)` |  [picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java:L163-175](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L163-L175) |
| `public static final void setLoadResourceBundles(boolean loadBundles)` | During annotation processing, resource bundles may not be available on the classpath and thereby cause failures. param: loadBundles true if bundles should be loaded, false (default) if bundles should not be loaded [picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java:L185-187](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L185-L187) |

**AnnotatedElementHolder** — [picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AnnotatedElementHolder.java:L15-64](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AnnotatedElementHolder.java#L15-L64)

Implementation of the IGetter and ISetter interface that allows custom CommandSpec annotation processors to inspect ArgSpec objects to discover what program element was annotated with @Option or @Parameters.

| Declaration | Contract and source |
|---|---|
| `public class AnnotatedElementHolder implements IGetter, ISetter` | Implementation of the IGetter and ISetter interface that allows custom CommandSpec annotation processors to inspect ArgSpec objects to discover what program element was annotated with @Option or @Parameters. [picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AnnotatedElementHolder.java:L15-64](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AnnotatedElementHolder.java#L15-L64) |
| `public AnnotatedElementHolder(Element element)` | Constructs a new AnnotatedElementHolder with the specified element param: element the program element annotated with [picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AnnotatedElementHolder.java:L23-25](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AnnotatedElementHolder.java#L23-L25) |
| `public Element getElement()` | Returns the program element annotated with @Option or @Parameters. return: the program element for an ArgSpec. [picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AnnotatedElementHolder.java:L31-33](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AnnotatedElementHolder.java#L31-L33) |
| `@Override public <T> T get()` | This implementation does nothing and always returns null. param: ignored; return: null always [picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AnnotatedElementHolder.java:L40-43](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AnnotatedElementHolder.java#L40-L43) |
| `@Override public <T> T set(T value)` | This implementation does nothing. param: value the new value of the option or positional parameter. Ignored.; param: ignored; return: null always [picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AnnotatedElementHolder.java:L51-54](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AnnotatedElementHolder.java#L51-L54) |
| `@Override public String toString()` | Returns a string representation of this binding, for debugging purposes. return: a string representation of this binding [picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AnnotatedElementHolder.java:L60-63](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AnnotatedElementHolder.java#L60-L63) |

**ITypeMetaData** — [picocli-codegen/src/main/java/picocli/codegen/annotation/processing/ITypeMetaData.java:L14-34](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/ITypeMetaData.java#L14-L34)

Abstraction over annotation attributes that take a class (or array of classes) as their value.

| Declaration | Contract and source |
|---|---|
| `public interface ITypeMetaData` | Abstraction over annotation attributes that take a class (or array of classes) as their value. [picocli-codegen/src/main/java/picocli/codegen/annotation/processing/ITypeMetaData.java:L14-34](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/ITypeMetaData.java#L14-L34) |
| `boolean isDefault();` | Returns true if the annotated element did not have the annotation attribute. return: true if the value is the default value. [picocli-codegen/src/main/java/picocli/codegen/annotation/processing/ITypeMetaData.java:L20-20](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/ITypeMetaData.java#L20-L20) |
| `TypeMirror getTypeMirror();` | Returns the TypeMirror of the value. return: the TypeMirror of the [picocli-codegen/src/main/java/picocli/codegen/annotation/processing/ITypeMetaData.java:L26-26](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/ITypeMetaData.java#L26-L26) |
| `TypeElement getTypeElement();` | Returns the TypeElement of the type mirror. return: the type mirror as a TypeElement [picocli-codegen/src/main/java/picocli/codegen/annotation/processing/ITypeMetaData.java:L32-32](../picocli-codegen/src/main/java/picocli/codegen/annotation/processing/ITypeMetaData.java#L32-L32) |

**DynamicProxyConfigGenerator** — [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/DynamicProxyConfigGenerator.java:L44-188](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/DynamicProxyConfigGenerator.java#L44-L188)

DynamicProxyConfigGenerator generates a JSON String with the fully qualified interface names for which dynamic proxy classes should be generated at native image build time.

| Declaration | Contract and source |
|---|---|
| `public class DynamicProxyConfigGenerator` | DynamicProxyConfigGenerator generates a JSON String with the fully qualified interface names for which dynamic proxy classes should be generated at native image build time. [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/DynamicProxyConfigGenerator.java:L44-188](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/DynamicProxyConfigGenerator.java#L44-L188) |
| `public static void main(String... args)` | Runs this class as a standalone application, printing the resulting JSON String to a file or to System.out. param: args one or more fully qualified class names of [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/DynamicProxyConfigGenerator.java:L99-105](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/DynamicProxyConfigGenerator.java#L99-L105) |
| `public static String generateProxyConfig(CommandSpec[] specs, String[] interfaceClasses)` | Returns a JSON String with the interface names to generate dynamic proxy classes for in the native image, used by the specified CommandSpec objects. param: specs one or more CommandSpec objects to inspect for dynamic proxies; param: interfaceClasses other (non-@Command) fully qualified interface names to generate dynamic proxy classes for; return: a JSON String in the format required by the -H:DynamicProxyConfigurationFiles=/path/to/proxy-config.json option of the GraalVM native-image utility. [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/DynamicProxyConfigGenerator.java:L116-122](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/DynamicProxyConfigGenerator.java#L116-L122) |

**JniConfigGenerator** — [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/JniConfigGenerator.java:L16-105](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/JniConfigGenerator.java#L16-L105)

| Declaration | Contract and source |
|---|---|
| `public class JniConfigGenerator` |  [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/JniConfigGenerator.java:L16-105](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/JniConfigGenerator.java#L16-L105) |
| `public static void main(String... args)` | Runs this class as a standalone application, printing the resulting JSON String to a file or to System.out. param: args one or more fully qualified class names of [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/JniConfigGenerator.java:L63-69](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/JniConfigGenerator.java#L63-L69) |

**NativeImageConfigGeneratorProcessor** — [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java:L16-48](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L16-L48)

| Declaration | Contract and source |
|---|---|
| `@SupportedOptions({ AbstractGenerator.OPTION_VERBOSE, NativeImageConfigGeneratorProcessor.OPTION_PROJECT, ReflectConfigGen.OPTION_DISABLE, ResourceConfigGen.OPTION_BUNDLES, ResourceConfigGen.OPTION_DISABLE, ResourceConfigGen.OPTION_RESOURCE_REGEX, ProxyConfigGen.OPTION_DISABLE, ProxyConfigGen.OPTION_INTERFACE_CLASSES, }) public class NativeImageConfigGeneratorProcessor extends AbstractCompositeGeneratorProcessor` | @see ReflectionConfigGenerator [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java:L16-48](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L16-L48) |
| `public static final String BASE_PATH = "META-INF/native-image/picocli-generated/";` | Base path where generated files will be written to: . [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java:L30-30](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L30-L30) |
| `public static final String OPTION_PROJECT = "project";` | Name of the annotation processor option that can be used to control the actual location where the generated file(s) are to be written to, relative to the #BASE_PATH. [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java:L37-37](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L37-L37) |
| `public NativeImageConfigGeneratorProcessor()` |  [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java:L39-39](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L39-L39) |
| `@Override public synchronized void init(ProcessingEnvironment processingEnv)` |  [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java:L41-47](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L41-L47) |

**ReflectionConfigGenerator** — [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ReflectionConfigGenerator.java:L72-663](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ReflectionConfigGenerator.java#L72-L663)

ReflectionConfigGenerator generates a JSON String with the program elements that will be accessed reflectively in a picocli-based application, in order to compile this application ahead-of-time into a native executable with GraalVM.

| Declaration | Contract and source |
|---|---|
| `public class ReflectionConfigGenerator` | ReflectionConfigGenerator generates a JSON String with the program elements that will be accessed reflectively in a picocli-based application, in order to compile this application ahead-of-time into a native executable with GraalVM. [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ReflectionConfigGenerator.java:L72-663](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ReflectionConfigGenerator.java#L72-L663) |
| `public static void main(String... args)` | Runs this class as a standalone application, printing the resulting JSON String to a file or to System.out. param: args one or more fully qualified class names of [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ReflectionConfigGenerator.java:L133-139](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ReflectionConfigGenerator.java#L133-L139) |
| `public static String generateReflectionConfig(CommandSpec... specs) throws Exception` | Returns a JSON String with the program elements that will be accessed reflectively for the specified CommandSpec objects. param: specs one or more CommandSpec objects to inspect; return: a JSON String in the format required by the -H:ReflectionConfigurationFiles=/path/to/reflect-config.json option of the GraalVM native-image utility.; throws: NoSuchFieldException if a problem occurs while processing the specified specs; throws: IllegalAccessException if a problem occurs while processing the specified specs [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ReflectionConfigGenerator.java:L151-157](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ReflectionConfigGenerator.java#L151-L157) |

**ResourceConfigGenerator** — [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ResourceConfigGenerator.java:L40-175](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ResourceConfigGenerator.java#L40-L175)

ResourceConfigGenerator generates a JSON String with the resource bundles and other classpath resources that should be included in the Substrate VM native image.

| Declaration | Contract and source |
|---|---|
| `public class ResourceConfigGenerator` | ResourceConfigGenerator generates a JSON String with the resource bundles and other classpath resources that should be included in the Substrate VM native image. [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ResourceConfigGenerator.java:L40-175](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ResourceConfigGenerator.java#L40-L175) |
| `public static void main(String... args)` | Runs this class as a standalone application, printing the resulting JSON String to a file or to System.out. param: args one or more fully qualified class names of [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ResourceConfigGenerator.java:L99-105](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ResourceConfigGenerator.java#L99-L105) |
| `public static String generateResourceConfig(CommandSpec[] specs, String[] bundles, String[] resourceRegex)` | Returns a JSON String with the resources and resource bundles to include for the specified CommandSpec objects. param: specs one or more CommandSpec objects to inspect for resource bundles; param: bundles base names of additional resource bundles to be included in the image; param: resourceRegex one or more Java regular expressions that match resource(s) to be included in the image; return: a JSON String in the format required by the -H:ResourceConfigurationFiles=/path/to/resource-config.json option of the GraalVM native-image utility. [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ResourceConfigGenerator.java:L117-126](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ResourceConfigGenerator.java#L117-L126) |

**ManPageGenerator** — [picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java:L45-813](../picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L45-L813)

Generates AsciiDoc files in a special format that can be converted to HTML, PDF and Unix Man pages.

| Declaration | Contract and source |
|---|---|
| `@Command(name = "gen-manpage", version = "${COMMAND-FULL-NAME} " + CommandLine.VERSION, helpCommand = true, // don't validate required options and positional parameters of the parent command showAtFileInUsageHelp = true, mixinStandardHelpOptions = true, sortOptions = false, usageHelpAutoWidth = true, usageHelpWidth = 100, description = {"Generates man pages for all commands in the specified directory."}, //exitCodeListHeading = "%nExit Codes (if enabled with `--exit`)%n", //exitCodeList = { // "0:Successful program execution.", // "1:A runtime exception occurred while generating man pages.", // "2:Usage error: user input for the command was incorrect, " + // "e.g., the wrong number of arguments, a bad flag, " + // "a bad syntax in a parameter, etc.", // "4:A template file exists in the template directory. (Remove the `--template-dir` option or use `--force` to overwrite.)" //}, footerHeading = "%nConverting to Man Page Format%n%n", footer = {"Use the `asciidoctor` tool to convert the generated AsciiDoc files to man pages in roff format:", "", "`asciidoctor --backend=manpage --source-dir=SOURCE_DIR --destination-dir=DESTINATION *.adoc`", "", "Point the SOURCE_DIR to either the `--outdir` directory or the `--template-dir` directory. Use some other directory as the DESTINATION.", "See https://asciidoctor.org/docs/user-manual/#man-pages", "See http://man7.org/linux/man-pages/man7/roff.7.html", } ) public class ManPageGenerator implements Callable<Integer>` | Generates AsciiDoc files in a special format that can be converted to HTML, PDF and Unix Man pages. [picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java:L45-813](../picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L45-L813) |
| `public Integer call() throws IOException` | Invokes CommandLine.Model.CommandSpec...) to generate man pages for all non-hidden commands in the hierarchy from the top-level command down. return: an exit code indicating success or failure, as follows: 0: Successful program execution. 1: A runtime exception occurred while generating man pages. 2: Usage error: user input for the command was incorrect, e.g., the wrong number of arguments, a bad flag, a bad syntax in a parameter, etc. 4: A template file exists in the template directory. (Remove the '--template-dir' option or use '--force' to overwrite.); throws: IOException if a problem occurred writing files. [picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java:L109-111](../picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L109-L111) |
| `public static void main(String[] args)` | Invokes CommandLine.Model.CommandSpec...) to generate man pages for the user-specified @Command-annotated classes. param: args command line arguments to be parsed. Must include the classes to generate man pages for. [picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java:L237-243](../picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L237-L243) |
| `public static int generateManPage(File outdir, File customizablePagesDirectory, boolean[] verbosity, boolean overwriteCustomizablePages, CommandSpec... specs) throws IOException` | Generates AsciiDoc files for the specified classes to the specified output directory, optionally also generating template files in the customizablePagesDirectory directory. param: outdir Output directory to write the generated AsciiDoc files to.; param: customizablePagesDirectory Optional directory to write customizable man page template files. If non-null, an additional "template" file is created here for each generated manpage AsciiDoc file.; param: verbosity the length of this array determines verbosity during processing; param: overwriteCustomizablePages Overwrite existing man page templates. The default is false, meaning processing is aborted and the process exits with status code 4 if a man page template file already exists.; param: specs the Commands to generate AsciiDoc man pages for; return: the exit code; throws: IOException if a problem occurred writing to the file system [picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java:L260-272](../picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L260-L272) |
| `public static void writeSingleManPage(PrintWriter pw, CommandSpec spec)` |  [picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java:L415-426](../picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L415-L426) |

**Assert** — [picocli-codegen/src/main/java/picocli/codegen/util/Assert.java:L6-25](../picocli-codegen/src/main/java/picocli/codegen/util/Assert.java#L6-L25)

Utility class providing some defensive coding convenience methods.

| Declaration | Contract and source |
|---|---|
| `public final class Assert` | Utility class providing some defensive coding convenience methods. [picocli-codegen/src/main/java/picocli/codegen/util/Assert.java:L6-25](../picocli-codegen/src/main/java/picocli/codegen/util/Assert.java#L6-L25) |
| `public static <T> T notNull(T object, String description)` | Throws a NullPointerException if the specified object is null. param: object the object to verify; param: description error message; param: type of the object to check; return: the verified object [picocli-codegen/src/main/java/picocli/codegen/util/Assert.java:L14-19](../picocli-codegen/src/main/java/picocli/codegen/util/Assert.java#L14-L19) |
| `public static boolean equals(Object obj1, Object obj2)` |  [picocli-codegen/src/main/java/picocli/codegen/util/Assert.java:L20-20](../picocli-codegen/src/main/java/picocli/codegen/util/Assert.java#L20-L20) |
| `public static int hashCode(Object obj)` |  [picocli-codegen/src/main/java/picocli/codegen/util/Assert.java:L21-21](../picocli-codegen/src/main/java/picocli/codegen/util/Assert.java#L21-L21) |
| `public static int hashCode(boolean bool)` |  [picocli-codegen/src/main/java/picocli/codegen/util/Assert.java:L22-22](../picocli-codegen/src/main/java/picocli/codegen/util/Assert.java#L22-L22) |

**JulLogFormatter** — [picocli-codegen/src/main/java/picocli/codegen/util/JulLogFormatter.java:L8-23](../picocli-codegen/src/main/java/picocli/codegen/util/JulLogFormatter.java#L8-L23)

| Declaration | Contract and source |
|---|---|
| `public class JulLogFormatter extends Formatter` |  [picocli-codegen/src/main/java/picocli/codegen/util/JulLogFormatter.java:L8-23](../picocli-codegen/src/main/java/picocli/codegen/util/JulLogFormatter.java#L8-L23) |
| `@Override public synchronized String format(LogRecord record)` |  [picocli-codegen/src/main/java/picocli/codegen/util/JulLogFormatter.java:L11-22](../picocli-codegen/src/main/java/picocli/codegen/util/JulLogFormatter.java#L11-L22) |

**Util** — [picocli-codegen/src/main/java/picocli/codegen/util/Util.java:L12-35](../picocli-codegen/src/main/java/picocli/codegen/util/Util.java#L12-L35)

| Declaration | Contract and source |
|---|---|
| `public final class Util` |  [picocli-codegen/src/main/java/picocli/codegen/util/Util.java:L12-35](../picocli-codegen/src/main/java/picocli/codegen/util/Util.java#L12-L35) |
| `public static List<CommandSpec> getCommandSpecs(String factoryClass, Class<?>[] classes) throws Exception` |  [picocli-codegen/src/main/java/picocli/codegen/util/Util.java:L15-25](../picocli-codegen/src/main/java/picocli/codegen/util/Util.java#L15-L25) |
| `public static void closeSilently(Closeable closeable)` |  [picocli-codegen/src/main/java/picocli/codegen/util/Util.java:L27-34](../picocli-codegen/src/main/java/picocli/codegen/util/Util.java#L27-L34) |

</details>

## Dependencies

The module exposes the root runtime as its Gradle API dependency; compiler processing uses `javax.annotation.processing` and language-model APIs from the JDK ([picocli-codegen/build.gradle:L10-22](../picocli-codegen/build.gradle#L10-L22)). Asciidoctor is a documentation build dependency. GraalVM configuration generation is not evidence that GraalVM is needed just to parse a command line.

## Configuration

The service registration enables compiler discovery: [picocli-codegen/src/main/resources/META-INF/services/javax.annotation.processing.Processor:L1-1](../picocli-codegen/src/main/resources/META-INF/services/javax.annotation.processing.Processor#L1-L1). Processor options include `verbose`, `project`, `disable.reflect.config`, `disable.resource.config`, `disable.proxy.config`, `other.resource.bundles`, `other.resource.patterns`, and `other.proxy.interfaces`. These are annotation-processor options, not environment variables. Their supported-option registration appears in [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java:L1-48](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L1-L48); declarations are in [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/AbstractGenerator.java:L1-77](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/AbstractGenerator.java#L1-L77), [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/ReflectConfigGen.java:L1-23](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/ReflectConfigGen.java#L1-L23), [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/ResourceConfigGen.java:L1-45](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/ResourceConfigGen.java#L1-L45), and [picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/ProxyConfigGen.java:L1-34](../picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/ProxyConfigGen.java#L1-L34). Generated configuration uses the base path `META-INF/native-image/picocli-generated/`; `project` controls the relative project location.

## Usage Examples

Inspect the man-page CLI using a classpath containing both codegen and runtime JARs:

```powershell
java -cp "picocli-codegen/build/libs/*;build/libs/*" picocli.codegen.docgen.manpage.ManPageGenerator --help
```

The checked-in documentation task is a complete generator invocation with actual command classes and output arguments:
Source example: [picocli-codegen/build.gradle:L62-75](../picocli-codegen/build.gradle#L62-L75).

```groovy
task generateManpageAsciiDoc(type: JavaExec) {
    dependsOn(classes)
    group = "Documentation"
    description = "Generate AsciiDoc manpage"
    classpath(configurations.compileClasspath, configurations.annotationProcessor, sourceSets.main.runtimeClasspath)
    mainClass = 'picocli.codegen.docgen.manpage.ManPageGenerator'
    outputs.dir("${project.buildDir}/picocli-generated-docs")
    args 'picocli.codegen.docgen.manpage.ManPageGenerator$App',
            'picocli.codegen.aot.graalvm.DynamicProxyConfigGenerator$App',
            'picocli.codegen.aot.graalvm.ReflectionConfigGenerator$App',
            'picocli.codegen.aot.graalvm.ResourceConfigGenerator$App',
            'picocli.AutoComplete$App', // the command line app
            'picocli.AutoComplete$GenerateCompletion', // generate completion subcommand
            "--outdir=${project.buildDir}/picocli-generated-docs", "-v" //, "--template-dir=src/docs/mantemplates"
```


When extending the abstract processor, use its documented protected model-processing hooks and compiler lifecycle rather than trying to run a compile-time metadata converter as a real command.

# 6. Groovy script integration

## Overview

The `picocli.groovy` package adapts annotation-driven command parsing to Groovy scripts. It contains old and new script annotations/base classes plus an AST transformation. The newer `PicocliBaseScript2` ([picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java:L79-302](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L79-L302)) delegates execution to the current core execution lifecycle, supports command methods/help subcommands, and records an exit code; the older base class retains its own compatibility execution path ([picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java:L60-74](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L60-L74)).

## Architecture

```plantuml
@startuml
class "Groovy Script" as Script\nclass PicocliBaseScript2\nclass PicocliScriptASTTransformation\nclass CommandLine\nPicocliBaseScript2 --|> Script\nPicocliScriptASTTransformation --> Script : set base / transform body\nPicocliBaseScript2 --> CommandLine : execute(script arguments)
@enduml
```


The AST transformation operates at semantic analysis. The new base caches a command facade, calls a pre-parse hook, executes the arguments, then passes the exit code and exception to an after-execution hook. The script body becomes a callable command body ([picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java:L97-162](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L97-L162)).

## Public API

The annotation pair selects script bases; the `2` variant is preferred by the new base's own documentation. The base offers script argument access and facade construction. Protected extension hooks:

| Hook | Parameters and return |
|---|---|
| `CommandLine getOrCreateCommandLine()` | No input; returns the cached facade or creates/stores one ([picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java:L220-246](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L220-L246)). |
| `CommandLine beforeParseArgs(CommandLine customizable)` | Input is the facade to customize; returns the facade to execute. The default wraps parameter errors to print arguments and captures execution exceptions ([picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java:L248-282](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L248-L282)). |
| `Object afterExecution(CommandLine commandLine, int exitCode, Exception exception)` | Inputs are executed facade, exit code, and captured exception; returns the script result or throws a Groovy runtime exception ([picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java:L164-190](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L164-L190)). |

Process exit is an opt-in script override, not the default after-execution behavior.

The following reference is extracted from public declarations in this checkout. Signatures give parameter names, types, return types, annotation defaults, and declared exceptions. Contract text is taken from source Javadoc; where absent, the linked implementation is authoritative. Inherited members are documented with their declaring type, not repeated. Deprecated declarations remain visible for migration.

**PicocliBaseScript** — [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java:L64-316](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java#L64-L316)

Base script class that provides picocli declarative (annotation-based) command line argument processing for Groovy scripts, superseded by PicocliBaseScript2.

| Declaration | Contract and source |
|---|---|
| `abstract public class PicocliBaseScript extends Script` | Base script class that provides picocli declarative (annotation-based) command line argument processing for Groovy scripts, superseded by PicocliBaseScript2. deprecated: Use PicocliBaseScript2 instead. [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java:L64-316](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java#L64-L316) |
| `public final static String COMMAND_LINE = "commandLine";` | Name of the property that holds the CommandLine instance for this script (). [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java:L68-68](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java#L68-L68) |
| `@Override public Object run()` | Parses the command line and initializes @Field variables annotated with @Option or @Parameters before executing the script body. return: The result of the script evaluation. [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java:L106-131](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java#L106-L131) |
| `public String[] getScriptArguments()` | Return the script arguments as an array of strings. return: the script arguments as an array of strings. [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java:L139-141](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java#L139-L141) |
| `public CommandLine createCommandLine()` | Create and returns a new CommandLine instance. return: A CommandLine instance. [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java:L181-187](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java#L181-L187) |
| `@SuppressWarnings("deprecation") public List<CommandLine> parseScriptArguments(CommandLine commandLine, String[] args)` | Returns the result of calling CommandLine#parse(String...) with the given arguments. param: commandLine The CommandLine instance for this script instance.; param: args The argument array.; return: the list of CommandLine objects that result from parsing the user input [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java:L198-201](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java#L198-L201) |
| `public void runRunnableSubcommand(List<CommandLine> parsedCommands) throws Exception` | If the most specific subcommand (the last CommandLine object in the list) implements Runnable or Callable, then run it. param: parsedCommands the list of CommandLine objects returns from the CommandLine.parse method; throws: Exception if the Callable throws an exception [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java:L211-222](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java#L211-L222) |
| `public void printErrorMessage(String message)` | Error messages that arise from command line processing call this. param: message the error message to print [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java:L231-233](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java#L231-L233) |
| `public Object handleParameterException(ParameterException pe, String[] args)` | If a ParameterException occurs during String[]) then this method gets called to report the problem. param: pe The ParameterException that occurred; param: args The argument array; return: The value that Script.run should return. This implementation returns 1, subclasses may override. [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java:L247-251](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java#L247-L251) |
| `public Object handleExecutionException(CommandLine commandLine, String[] args, Exception ex)` | If an Exception occurs during #runRunnableSubcommand(List), or #runScriptBody() then this gets called to report the problem. param: commandLine The CommandLine instance; param: args The argument array; param: ex The Exception that occurred; return: The value that Script.run should return when overriding this method; throws: ExecutionException wrapping the specified exception by default [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java:L264-269](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java#L264-L269) |
| `public Object printHelpMessage(CommandLine commandLine)` | If an @Option whose usageHelp attribute is annotated as true appears in the arguments. param: commandLine The CommandLine instance; return: The value that Script.run should return (null by default). [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java:L281-283](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java#L281-L283) |
| `public Object printHelpMessage(CommandLine commandLine, PrintStream stream)` | If an @Option whose usageHelp attribute is annotated as true appears in the arguments. param: commandLine The CommandLine instance; param: stream the stream to print the usage help message to; return: The value that Script.run should return (null by default). [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java:L297-300](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java#L297-L300) |
| `public Object printVersionHelpMessage(CommandLine commandLine)` | If an @Option whose versionHelp attribute is annotated as true appears in the arguments. param: commandLine The CommandLine instance; return: The value that Script.run should return (null by default). [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java:L312-315](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript.java#L312-L315) |

**PicocliBaseScript2** — [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java:L79-302](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L79-L302)

Base script class that provides picocli declarative (annotation-based) command line argument processing for Groovy scripts, updated for picocli version 4 and greater.

| Declaration | Contract and source |
|---|---|
| `public abstract class PicocliBaseScript2 extends Script implements Callable<Object>` | Base script class that provides picocli declarative (annotation-based) command line argument processing for Groovy scripts, updated for picocli version 4 and greater. [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java:L79-302](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L79-L302) |
| `public final static String COMMAND_LINE = "commandLine";` | Name of the property that holds the CommandLine instance for this script (). [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java:L83-83](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L83-L83) |
| `public abstract Object call();` | The script body. return: The result of the script evaluation. [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java:L95-95](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L95-L95) |
| `@Override public Object run()` | Parses the command line and initializes @Field variables annotated with @Option or @Parameters before executing the script body. return: The result of the script evaluation. [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java:L156-162](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L156-L162) |
| `public String[] getScriptArguments()` | Returns the script arguments as an array of strings. return: the script arguments as an array of strings. [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java:L216-218](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L216-L218) |
| `public CommandLine createCommandLine()` | Create and returns a new CommandLine instance. return: A CommandLine instance. [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java:L294-300](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L294-L300) |

**PicocliScript** — [picocli-groovy/src/main/java/picocli/groovy/PicocliScript.java:L88-96](../picocli-groovy/src/main/java/picocli/groovy/PicocliScript.java#L88-L96)

Annotation to give Groovy scripts convenient access to picocli functionality, superseded by PicocliScript2.

| Declaration | Contract and source |
|---|---|
| `@java.lang.annotation.Documented @Retention(RetentionPolicy.SOURCE) @Target({ElementType.LOCAL_VARIABLE, ElementType.PACKAGE, ElementType.TYPE, ElementType.FIELD /*, ElementType.IMPORT*/}) @GroovyASTTransformationClass("picocli.groovy.PicocliScriptASTTransformation") @Deprecated public @interface PicocliScript` | Annotation to give Groovy scripts convenient access to picocli functionality, superseded by PicocliScript2. deprecated: Use PicocliScript2 instead. [picocli-groovy/src/main/java/picocli/groovy/PicocliScript.java:L88-96](../picocli-groovy/src/main/java/picocli/groovy/PicocliScript.java#L88-L96) |
| `@SuppressWarnings("deprecation") Class<?> value() default PicocliBaseScript.class;` |  [picocli-groovy/src/main/java/picocli/groovy/PicocliScript.java:L94-95](../picocli-groovy/src/main/java/picocli/groovy/PicocliScript.java#L94-L95) |

**PicocliScript2** — [picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java:L91-97](../picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java#L91-L97)

Annotation to give Groovy scripts convenient access to picocli functionality, updated for picocli version 4 and greater.

| Declaration | Contract and source |
|---|---|
| `@java.lang.annotation.Documented @Retention(RetentionPolicy.SOURCE) @Target({ElementType.LOCAL_VARIABLE, ElementType.PACKAGE, ElementType.TYPE, ElementType.FIELD /*, ElementType.IMPORT*/}) @GroovyASTTransformationClass("picocli.groovy.PicocliScriptASTTransformation") public @interface PicocliScript2` | Annotation to give Groovy scripts convenient access to picocli functionality, updated for picocli version 4 and greater. [picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java:L91-97](../picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java#L91-L97) |
| `Class<?> value() default PicocliBaseScript2.class;` |  [picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java:L96-96](../picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java#L96-L96) |

**PicocliScriptASTTransformation** — [picocli-groovy/src/main/java/picocli/groovy/PicocliScriptASTTransformation.java:L45-203](../picocli-groovy/src/main/java/picocli/groovy/PicocliScriptASTTransformation.java#L45-L203)

Ensures that Groovy scripts annotated with PicocliScript are transformed into a class that extends PicocliBaseScript.

| Declaration | Contract and source |
|---|---|
| `@GroovyASTTransformation(phase = CompilePhase.SEMANTIC_ANALYSIS) public class PicocliScriptASTTransformation extends AbstractASTTransformation` | Ensures that Groovy scripts annotated with PicocliScript are transformed into a class that extends PicocliBaseScript. [picocli-groovy/src/main/java/picocli/groovy/PicocliScriptASTTransformation.java:L45-203](../picocli-groovy/src/main/java/picocli/groovy/PicocliScriptASTTransformation.java#L45-L203) |
| `public void visit(ASTNode[] nodes, SourceUnit source)` |  [picocli-groovy/src/main/java/picocli/groovy/PicocliScriptASTTransformation.java:L64-77](../picocli-groovy/src/main/java/picocli/groovy/PicocliScriptASTTransformation.java#L64-L77) |


## Dependencies

Depends on the core library and Groovy; dependency versions are centralized in [dependencies.gradle:L18-18](../dependencies.gradle#L18-L18) and module scopes in [picocli-groovy/build.gradle:L1-60](../picocli-groovy/build.gradle#L1-L60). No separate shell service is started.

## Configuration

Use script annotations and Groovy field annotations for variables to be populated before the script body. The `commandLine` property caches the facade. Override lifecycle hooks when parser settings or exception handling must change; do not assume Groovy scripts automatically terminate the host JVM.

## Usage Examples

The source Javadoc includes a greeting script with a script annotation, command annotation and annotated field ([picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java:L28-46](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L28-L46)). The underlying lifecycle is:
Source example: [picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java:L156-162](../picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L156-L162).

```java
    @Override
    public Object run() {
        String[] args = getScriptArguments();
        CommandLine commandLine = beforeParseArgs(getOrCreateCommandLine());
        exitCode = commandLine.execute(args);
        return afterExecution(commandLine, exitCode, exception);
    }
```


For full runnable Groovy examples, see the scripts listed in Chapter 10. Choose the newer base for execution semantics aligned with the Java API.

# 7. JLine 2 completion

## Overview

`picocli.shell.jline2` contains `PicocliJLineCompleter` ([picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java:L17-55](../picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L17-L55)), an adapter implementing JLine 2's completion interface. Its boundary is tokenization and candidate delegation, not command execution.

## Architecture

```plantuml
@startuml
participant "JLine 2 caller" as JLine\nparticipant PicocliJLineCompleter as Adapter\nparticipant "WhitespaceArgumentDelimiter" as Delimiter\nparticipant AutoComplete\nJLine -> Adapter : complete(buffer, cursor, candidates)\nAdapter -> Delimiter : delimit(buffer, cursor)\nDelimiter --> Adapter : tokens and cursor positions\nAdapter -> AutoComplete : complete(spec, tokens, positions, candidates)\nAutoComplete --> Adapter : replacement offset\nAdapter --> JLine : offset
@enduml
```


## Public API

The following reference is extracted from public declarations in this checkout. Signatures give parameter names, types, return types, annotation defaults, and declared exceptions. Contract text is taken from source Javadoc; where absent, the linked implementation is authoritative. Inherited members are documented with their declaring type, not repeated. Deprecated declarations remain visible for migration.

**PicocliJLineCompleter** — [picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java:L17-55](../picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L17-L55)

Implementation of the JLine 2 Completer interface that generates completion candidates for the specified command line based on the CommandSpec that this PicocliJLineCompleter was constructed with.

| Declaration | Contract and source |
|---|---|
| `public class PicocliJLineCompleter implements Completer` | Implementation of the JLine 2 Completer interface that generates completion candidates for the specified command line based on the CommandSpec that this PicocliJLineCompleter was constructed with. [picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java:L17-55](../picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L17-L55) |
| `public PicocliJLineCompleter(CommandSpec spec)` | Constructs a new PicocliJLineCompleter for the given command spec. param: spec the command specification to generate completions for. Must be non-null. [picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java:L24-27](../picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L24-L27) |
| `public int complete(String buffer, int cursor, List<CharSequence> candidates)` |  [picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java:L42-54](../picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L42-L54) |


## Dependencies

Consumes the core model/completion API and JLine 2, pinned to 2.14.6 in [dependencies.gradle:L23-23](../dependencies.gradle#L23-L23); module scopes: [picocli-shell-jline2/build.gradle:L1-43](../picocli-shell-jline2/build.gradle#L1-L43).

## Configuration

Construct with a non-null command specification and install the adapter in the application's existing JLine 2 reader. The constructor rejects null; the completion call appends to the supplied candidate list. No adapter-specific environment variable is defined in this class.

## Usage Examples

The full adapter method shows how the JLine coordinates are mapped:
Source example: [picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java:L42-54](../picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L42-L54).

```java
    public int complete(String buffer, int cursor, List<CharSequence> candidates) {
        // use the jline internal parser to split the line into tokens
        ArgumentCompleter.ArgumentList list =
                new ArgumentCompleter.WhitespaceArgumentDelimiter().delimit(buffer, cursor);

        // let picocli generate completion candidates for the token where the cursor is at
        return AutoComplete.complete(spec,
                list.getArguments(),
                list.getCursorArgumentIndex(),
                list.getArgumentPosition(),
                cursor,
                candidates);
    }
```


Do not pass JLine 3 reader/candidate objects to this API; Chapter 8 documents the separate adapter.

# 8. JLine 3 completion and command registry

## Overview

`picocli.shell.jline3` offers `PicocliJLineCompleter` ([picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java:L21-63](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L21-L63)) for a JLine 3 reader and `PicocliCommands` ([picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L44-339](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L44-L339)) for the JLine command-registry abstraction. Registry support adds names/aliases, descriptions and invocation on top of completion.

## Architecture

```plantuml
@startuml
interface "JLine Completer" as Completer\nclass PicocliJLineCompleter\ninterface "JLine CommandRegistry" as Registry\nclass PicocliCommands\nclass CommandLine\nclass AutoComplete\nPicocliJLineCompleter ..|> Completer\nPicocliCommands ..|> Registry\nPicocliJLineCompleter --> AutoComplete\nPicocliCommands --> CommandLine\nPicocliCommands --> "SystemCompleter"
@enduml
```


The simple adapter translates JLine's parsed words to a token array, delegates to core completion and wraps returned strings as JLine candidates. JLine filters/sorts candidates ([picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java:L33-62](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L33-L62)). The registry independently builds option/subcommand completions and descriptions from usage metadata ([picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L154-203](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L154-L203), [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L244-273](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L244-L273)). Its current invocation method converts objects to string arguments, executes through the root facade and returns the parse result; the retained older execution overload instead returns null. A retained single-string description overload also returns null ([picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L285-317](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L285-L317)).

## Public API

The following reference is extracted from public declarations in this checkout. Signatures give parameter names, types, return types, annotation defaults, and declared exceptions. Contract text is taken from source Javadoc; where absent, the linked implementation is authoritative. Inherited members are documented with their declaring type, not repeated. Deprecated declarations remain visible for migration.

**PicocliCommands** — [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L44-339](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L44-L339)

Compiles SystemCompleter for command completion and implements a method commandDescription() that provides command descriptions for JLine TailTipWidgets to be displayed in terminal status bar.

| Declaration | Contract and source |
|---|---|
| `public class PicocliCommands implements CommandRegistry` | Compiles SystemCompleter for command completion and implements a method commandDescription() that provides command descriptions for JLine TailTipWidgets to be displayed in terminal status bar. [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L44-339](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L44-L339) |

**PicocliCommands.ClearScreen** — [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L65-77](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L65-L77)

Command that clears the screen.

| Declaration | Contract and source |
|---|---|
| `@Command(name = "cls", aliases = "clear", mixinStandardHelpOptions = true, description = "Clears the screen", version = "1.0") public static class ClearScreen implements Callable<Void>` | Command that clears the screen. [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L65-77](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L65-L77) |
| `public Void call() throws IOException` |  [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L73-76](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L73-L76) |

**PicocliCommands.PicocliCommandsFactory** — [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L104-128](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L104-L128)

Command factory that is necessary for applications that want the use the ClearScreen subcommand.

| Declaration | Contract and source |
|---|---|
| `public static class PicocliCommandsFactory implements CommandLine.IFactory` | Command factory that is necessary for applications that want the use the ClearScreen subcommand. [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L104-128](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L104-L128) |
| `public PicocliCommandsFactory()` |  [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L108-110](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L108-L110) |
| `public PicocliCommandsFactory(IFactory nextFactory)` |  [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L112-115](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L112-L115) |
| `@SuppressWarnings("unchecked") public <K> K create(Class<K> clazz) throws Exception` |  [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L117-122](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L117-L122) |
| `public void setTerminal(Terminal terminal)` |  [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L124-127](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L124-L127) |
| `public PicocliCommands(CommandLine cmd)` |  [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L134-142](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L134-L142) |
| `public boolean hasCommand(String command)` | @param command param: command; return: true if PicocliCommands contains command [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L149-151](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L149-L151) |
| `public SystemCompleter compileCompleters()` |  [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L154-161](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L154-L161) |
| `@Override public CmdDesc commandDescription(List<String> args)` | @param args param: args; return: command description for JLine TailTipWidgets to be displayed in terminal status bar. [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L244-273](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L244-L273) |
| `@Override public List<String> commandInfo(String command)` |  [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L275-283](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L275-L283) |
| `@Override public Object invoke(CommandRegistry.CommandSession session, String command, Object... args) throws Exception` |  [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L286-293](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L286-L293) |
| `public Object execute(CommandRegistry.CommandSession session, String command, String[] args) throws Exception` |  [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L296-302](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L296-L302) |
| `@Override public Set<String> commandNames()` |  [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L304-307](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L304-L307) |
| `@Override public Map<String, String> commandAliases()` |  [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L309-312](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L309-L312) |
| `public CmdDesc commandDescription(String command)` |  [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L315-317](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L315-L317) |
| `@Override public String name()` | Returns the name shown for this collection of picocli commands in the usage help message. return: the name shown for this collection of picocli commands in the usage help message [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L324-330](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L324-L330) |
| `public void name(String newName)` | Sets the name shown for this collection of picocli commands in the usage help message. param: newName the new name to show [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L336-338](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L336-L338) |

**PicocliJLineCompleter** — [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java:L21-63](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L21-L63)

Implementation of the JLine 3 Completer interface that generates completion candidates for the specified command line based on the CommandSpec that this PicocliJLineCompleter was constructed with.

| Declaration | Contract and source |
|---|---|
| `public class PicocliJLineCompleter implements Completer` | Implementation of the JLine 3 Completer interface that generates completion candidates for the specified command line based on the CommandSpec that this PicocliJLineCompleter was constructed with. [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java:L21-63](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L21-L63) |
| `public PicocliJLineCompleter(CommandSpec spec)` | Constructs a new PicocliJLineCompleter for the given command spec. param: spec the command specification to generate completions for. Must be non-null. [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java:L28-31](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L28-L31) |
| `public void complete(LineReader reader, ParsedLine line, List<Candidate> candidates)` |  [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java:L48-62](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L48-L62) |


## Dependencies

Depends on the core plus JLine reader/console APIs; JLine 3 is pinned to 3.29.0 ([dependencies.gradle:L24-24](../dependencies.gradle#L24-L24), [dependencies.gradle:L46-47](../dependencies.gradle#L46-L47)). The registry uses Java 8 stream APIs; root settings includes this module only on Java 8+ ([settings.gradle:L8-14](../settings.gradle#L8-L14)).

## Configuration

Pass the root facade to the registry; its constructor collects subcommand keys and aliases. The clear-screen command uses a specialized factory; create the facade with that factory and call its terminal setter. Without a terminal, clear-screen does not issue terminal output. Factories may be chained ([picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L47-128](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L47-L128)). Set up the command tree before constructing the registry so its captured aliases describe the intended commands.

## Usage Examples

The actual JLine 3 adapter demonstrates candidate conversion:
Source example: [picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java:L48-62](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L48-L62).

```java
    public void complete(LineReader reader, ParsedLine line, List<Candidate> candidates) {
       // let picocli generate completion candidates for the token where the cursor is at
        String[] words = new String[line.words().size()];
        words = line.words().toArray(words);
        List<CharSequence> cs = new ArrayList<CharSequence>();
        AutoComplete.complete(spec,
                words,
                line.wordIndex(),
                0,
                line.cursor(),
                cs);
        for(CharSequence c: cs){
            candidates.add(new Candidate((String)c)); 
        }
    }
```


For clear-screen wiring, use the source's factory/terminal pattern ([picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L88-100](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L88-L100)). The application still owns terminal creation, reader loops and lifecycle; this module is an integration adapter, not a preconfigured shell process.

# 9. Spring dependency injection and Boot configuration

## Overview

The `picocli.spring` package supplies `PicocliSpringFactory` ([picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java:L19-68](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L19-L68)), implementing the core factory contract. `picocli.spring.boot.autoconfigure` supplies `PicocliAutoConfiguration` ([picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java:L16-32](../picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L16-L32)) to expose conditional factory beans. It does not expose REST endpoints or automatically run an application's command.

## Architecture

```plantuml
@startuml
start\n:factory.create(clazz);\nif (context.getBean succeeds?) then (yes)\n :return existing bean;\nelse (no)\n if (autowire createBean succeeds?) then (yes)\n  :return new Spring-created bean;\n else (no)\n  :log fallback;\n  :return fallbackFactory.create(clazz);\n endif\nendif\nstop
@enduml
```


The fallback is broader than missing-bean lookup: any exception from lookup/autowiring reaches the outer fallback. This matters when debugging bean construction failures ([picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java:L49-67](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L49-L67)). The default fallback is the core default factory; both context and fallback are non-null constructor requirements.

## Public API

The following reference is extracted from public declarations in this checkout. Signatures give parameter names, types, return types, annotation defaults, and declared exceptions. Contract text is taken from source Javadoc; where absent, the linked implementation is authoritative. Inherited members are documented with their declaring type, not repeated. Deprecated declarations remain visible for migration.

**PicocliAutoConfiguration** — [picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java:L16-32](../picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L16-L32)

| Declaration | Contract and source |
|---|---|
| `@Configuration(proxyBeanMethods = false) @ConditionalOnClass(CommandLine.class) public class PicocliAutoConfiguration` | @author Thibaud Leprêtre [picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java:L16-32](../picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L16-L32) |
| `@Primary @Bean @ConditionalOnMissingBean(IFactory.class) public IFactory picocliSpringFactory(ApplicationContext applicationContext)` |  [picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java:L20-25](../picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L20-L25) |
| `@Bean @ConditionalOnMissingBean(PicocliSpringFactory.class) public PicocliSpringFactory picocliSpringFactoryImpl(ApplicationContext applicationContext)` |  [picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java:L27-31](../picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L27-L31) |

**PicocliSpringFactory** — [picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java:L19-68](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L19-L68)

PicocliSpringFactory is a picocli.CommandLine.IFactory implementation that looks up classes in a given org.springframework.context.ApplicationContext.

| Declaration | Contract and source |
|---|---|
| `public class PicocliSpringFactory implements CommandLine.IFactory` | PicocliSpringFactory is a picocli.CommandLine.IFactory implementation that looks up classes in a given org.springframework.context.ApplicationContext. [picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java:L19-68](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L19-L68) |
| `public PicocliSpringFactory(ApplicationContext applicationContext)` | Constructs a PicocliSpringFactory with the specified Application context, and picocli's default factory as the fallback factory for classes not found in the application context. param: applicationContext the application context to look up classes in; must be non-null [picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java:L31-33](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L31-L33) |
| `public PicocliSpringFactory(ApplicationContext applicationContext, CommandLine.IFactory fallbackFactory)` | Constructs a PicocliSpringFactory with the specified Application context, and the specified fallback factory for classes not found in the application context. param: applicationContext the application context to look up classes in; must be non-null; param: fallbackFactory the factory used to instantiate classes that are not found in the specified application context; must be non-null [picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java:L44-47](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L44-L47) |
| `@Override public <K> K create(Class<K> clazz) throws Exception` |  [picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java:L49-59](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L49-L59) |


## Dependencies

The module depends on the root runtime and Spring. On Java 17+, its Gradle configuration selects Boot 3.1.2 and Java 17 targets; otherwise it selects Boot 2.7.12 and Java 8 targets. This conditional dependency selection is more precise than saying all builds require Boot 3 ([picocli-spring-boot-starter/build.gradle:L10-26](../picocli-spring-boot-starter/build.gradle#L10-L26), [picocli-spring-boot-starter/build.gradle:L42-65](../picocli-spring-boot-starter/build.gradle#L42-L65)).

## Configuration

Boot registration is present in both the traditional factories resource and the newer auto-configuration imports resource (linked in this chapter's source list). The configuration is conditional on the command facade class. Its primary factory bean is conditional on no existing core factory bean; a concrete Spring factory bean has a separate missing-concrete-bean condition ([picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java:L16-31](../picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L16-L31)). No custom starter properties or environment variables are declared here.

## Usage Examples

This is the actual factory creation/lookup implementation:
Source example: [picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java:L49-67](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L49-L67).

```java
    @Override
    public <K> K create(Class<K> clazz) throws Exception {
        try {
            return getBeanOrCreate(clazz);
        } catch (Exception e) {
            logger.info(String.format(
                "Unable to get bean of class %s from ApplicationContext, using fallback factory %s (%s)",
                clazz, fallbackFactory.getClass().getName(), e.toString()));
            return fallbackFactory.create(clazz);
        }
    }

    private <K> K getBeanOrCreate(Class<K> clazz) {
        try {
            return applicationContext.getBean(clazz);
        } catch (Exception e) {
            return applicationContext.getAutowireCapableBeanFactory().createBean(clazz);
        }
    }
```


Applications can inject the core factory bean and pass it to the two-argument facade constructor (Chapter 3). If custom DI behavior is needed, supply a factory bean or pass an explicit fallback; watch the factory's info-level fallback log before assuming the returned command was Spring-managed.

# 10. Examples and application workflows

## Overview

`picocli-examples` is a collection of applications, not a stable library API. Its Gradle build applies Groovy, Kotlin and Scala plugins in addition to Java. The shared `picocli.examples` package and its subpackages show concrete composition of command annotations and extension interfaces.

Use the source inventory to locate examples by feature: argument groups, case sensitivity, custom help, default providers, environment-variable interpolation, exit codes, exceptions, converters, interactive input, internationalization, completion candidates, logging mixins, and subcommands. Java/Groovy/Kotlin/Scala source sets illustrate language-specific syntax.

## Architecture

```plantuml
@startuml
actor User\nparticipant "Example main/script" as App\nparticipant CommandLine\nparticipant "Annotated command" as Command\nUser -> App : arguments\nApp -> CommandLine : construct and execute\nCommandLine -> Command : populate fields\nCommandLine -> Command : run/call\nCommand --> User : application output
@enduml
```


Examples depend on core features and optional adapters where relevant; core does not depend on them. The Git example composes subcommands, while the greeting in Chapter 2 is the smallest learning path.

## Public API

Example `main` methods and command bodies are demonstration entry points, not compatibility-promised APIs. The complete greeting command has a required `--user`/`-u` string option and prints a greeting ([picocli-examples/src/main/java/picocli/examples/Greet.java:L23-35](../picocli-examples/src/main/java/picocli/examples/Greet.java#L23-L35)). The Git example's declared command/subcommand relationships are in [picocli-examples/src/main/java/picocli/examples/git/Git.java:L1-125](../picocli-examples/src/main/java/picocli/examples/git/Git.java#L1-L125).

## Dependencies

The module depends on root and Groovy support, Kotlin standard library, Scala library, Ivy, Log4j, and Bean Validation dependencies for specific examples. These example-only dependencies are not added to the core runtime ([picocli-examples/build.gradle:L26-44](../picocli-examples/build.gradle#L26-L44)). Kotlin plugin is 2.1.20; the examples use a Java 8 source/target setting in the module build.

## Configuration

The version resource task writes a generated `version.txt` for the version-provider demonstration; its build timestamp is ignored in runtime classpath normalization ([picocli-examples/build.gradle:L56-85](../picocli-examples/build.gradle#L56-L85)). Groovy compilation adds Ivy to work around script `@Grab` compilation classloading ([picocli-examples/build.gradle:L45-51](../picocli-examples/build.gradle#L45-L51)).

## Usage Examples

Run the greeting from Chapter 2 first. For the Groovy scripting workflow, this is a checked-in complete example:
Source example: [picocli-examples/src/main/groovy/picocli/examples/checksumscript.groovy:L1-22](../picocli-examples/src/main/groovy/picocli/examples/checksumscript.groovy#L1-L22).

```groovy
package picocli.examples

@Grab('info.picocli:picocli-groovy:4.5.1')
//@GrabExclude('org.codehaus.groovy:groovy-all')
import groovy.transform.Field
import java.security.MessageDigest
import static picocli.CommandLine.*

@picocli.groovy.PicocliScript
@Command(name = 'checksum', mixinStandardHelpOptions = true, version = 'checksum 4.0',
        description = 'Print a checksum of each specified FILE, using the specified MessageDigest algorithm.')

@Parameters(arity = '1', paramLabel = 'FILE', description = 'The file(s) whose checksum to calculate.')
@Field private File[] files

@Option(names = ['-a', '--algorithm'], description = ['MD2, MD5, SHA-1, SHA-256, SHA-384, SHA-512,',
        '  or any other MessageDigest algorithm.'])
@Field private String algorithm = 'SHA-1'

files.each {
    println MessageDigest.getInstance(algorithm).digest(it.bytes).encodeHex().toString() + "\t" + it
}
```


Choose feature-specific examples rather than transplanting the entire examples dependency set into a consumer application.

# 11. Build, tests, configuration, and maintenance

The primary build is Gradle multi-project. Root settings always includes Groovy, examples, JLine 2, codegen and Java 8 tests; it gates Spring/JLine 3 on Java 8+ and codegen/Java 9 test modules on Java 9+ ([settings.gradle:L1-26](../settings.gradle#L1-L26)). Other fixture directories have their own build descriptors and are not all root subprojects.

| Configuration | Role |
|---|---|
| [build.gradle:L1-228](../build.gradle#L1-L228) | Shared Java plugins, compilation, test libraries, core JAR manifest, modular JAR settings and release/docs wiring |
| [dependencies.gradle:L1-64](../dependencies.gradle#L1-L64) | Snapshot/release bookkeeping and dependency pins |
| [gradle/wrapper/gradle-wrapper.properties:L1-5](../gradle/wrapper/gradle-wrapper.properties#L1-L5) | Wrapper distribution location |
| Module `build.gradle` files | Module dependencies, target differences, resources and publication |
| [gradle/docs.gradle:L1-64](../gradle/docs.gradle#L1-L64) | API and AsciiDoc documentation build |
| [gradle/jacoco.gradle:L1-24](../gradle/jacoco.gradle#L1-L24) | Coverage setup, conditionally applied by the root build |
| [gradle/publish-mavencentral.gradle:L1-85](../gradle/publish-mavencentral.gradle#L1-L85) | Artifact publication configuration |
| [gradle/release-tasks.gradle:L1-245](../gradle/release-tasks.gradle#L1-L245) | Release task automation and version/document changes |
| [bnd.bnd:L1-3](../bnd.bnd#L1-L3) | OSGi bundle metadata |
| [.editorconfig:L1-11](../.editorconfig#L1-L11) | Editor formatting settings |
| [logging.properties:L1-59](../logging.properties#L1-L59) | Java-util-logging configuration |
| [_config.yml:L1-1](../_config.yml#L1-L1) | Site configuration |
| [.github/workflows/ci.yml:L1-157](../.github/workflows/ci.yml#L1-L157) | CI build commands and JDK/OS matrices |
| `src/main/java9/module-info.java` and optional module descriptors | JPMS requirements/exports |
| `pom.xml` | Older Maven metadata; do not substitute its version for Gradle's |

The root build selects Java 5 source/target on pre-Java-9 build JVMs, otherwise Java 8; codegen selects Java 6 or Java 8. The Spring branch has its own Java 17 selection. These source settings must be distinguished from the JVM needed by the pinned Gradle wrapper and from JDK-specific fixture requirements ([build.gradle:L86-94](../build.gradle#L86-L94), [picocli-codegen/build.gradle:L10-18](../picocli-codegen/build.gradle#L10-L18)).

Important dependency groups from [dependencies.gradle:L1-64](../dependencies.gradle#L1-L64): JUnit 4.13.2/JUnit Jupiter 5.12.2, Hamcrest 2.2, System Rules/System Lambda and compile-testing support tests; Groovy 2.4.21 supports scripts; JLine 2/3 support terminals; Spring Boot supports DI; Asciidoctor supports generated docs. Jansi 2.4.1 is test-scoped in the root. Error Prone 2.37.0 is conditionally added on JDK 17+ with warnings disabled. Gradle also configures Bnd, JReleaser, Nexus staging and modular-JAR tooling for build/publication purposes.

Development commands, not executed as part of this documentation assignment:

```powershell
.\gradlew.bat :test
.\gradlew.bat :picocli-codegen:test
.\gradlew.bat :picocli-shell-jline3:test
.\gradlew.bat :javadoc
```

Core tests are under `src/test`; parser arity/splitting, argument groups, at-files, completions, help/ANSI, models and command methods have dedicated test classes. Separate Java-level test projects exercise platform-specific behavior; JPMS fixtures contain application modules and integration tests. Use their own descriptors when working outside root inclusion. The CI builds invoke wrapper clean/build operations and publish XML test results ([.github/workflows/ci.yml:L7-63](../.github/workflows/ci.yml#L7-L63)). This document makes no claim that those workflows currently pass.

Coverage is skipped by the root build on Java 11+; Java 18 through 23 test execution sets `java.security.manager=allow`, but Java 24 is excluded from that switch ([build.gradle:L199-214](../build.gradle#L199-L214)). Treat these as concrete compatibility branches, not portable settings to copy indiscriminately.

The core JPMS module is `info.picocli`; it exports `picocli` and has a static `java.sql` requirement ([src/main/java9/module-info.java:L79-82](../src/main/java9/module-info.java#L79-L82)). Root modular-JAR configuration points at the Java 9 descriptor, selects multi-release version 9, and sets `neverCompileModuleInfo = true`; descriptor presence alone is not proof that the current task embeds a compiled module descriptor ([build.gradle:L149-155](../build.gradle#L149-L155)).

Publication has environment-dependent behavior: `MAVEN_OSS_USER` controls one Bnd plugin path ([build.gradle:L33-41](../build.gradle#L33-L41)). The Maven publication script adds Javadoc, source, test and test-source artifacts, disables Gradle module metadata, and stages to a local build-directory repository ([gradle/publish-mavencentral.gradle:L1-85](../gradle/publish-mavencentral.gradle#L1-L85)). Normal parsing and local JAR usage require no publication credential. Read the publication/release scripts before running release tasks; they are not necessary for normal development.

The code is organized for source embedding and backward-compatible public nested types, at the cost of a very large core source file. Optional integration boundaries and substantial feature-specific tests help keep external frameworks out of the core. This is a structural assessment, not an automated quality score.

# 12. Troubleshooting and advanced integration

| Symptom | Source-grounded action |
|---|---|
| Missing required argument or invalid value | Inspect the parameter exception and attached command; parse-only callers must catch failures and decide whether to print help. Normal execution routes these through the parameter exception handler ([src/main/java/picocli/CommandLine.java:L2169-2180](../src/main/java/picocli/CommandLine.java#L2169-L2180)). |
| Command returns an error but process status stays successful | Explicitly propagate the execution return code at the application's process entry point; the greeting sample does not do so ([picocli-examples/src/main/java/picocli/examples/Greet.java:L33-35](../picocli-examples/src/main/java/picocli/examples/Greet.java#L33-L35)). |
| Wrong command executes in a hierarchy | Default is last-command dispatch; choose first/all/custom strategy deliberately (Chapter 3). |
| Initialization failure before parsing | Check duplicate option/subcommand names, model consistency and annotations; the constructor validates the model ([src/main/java/picocli/CommandLine.java:L227-235](../src/main/java/picocli/CommandLine.java#L227-L235)). |
| Uncolored output or visible escape sequences | Inspect ANSI policy and terminal environment; override `picocli.ansi` only when appropriate ([src/main/java/picocli/CommandLine.java:L18028-18041](../src/main/java/picocli/CommandLine.java#L18028-L18041)). |
| Need parser diagnostics | Set `-Dpicocli.trace=DEBUG` on the JVM before main; the tracer reads the system property ([src/main/java/picocli/CommandLine.java:L18523-18562](../src/main/java/picocli/CommandLine.java#L18523-L18562)). Avoid exposing secret argument values in diagnostic logs. |
| DI object is unexpectedly not Spring-managed | Follow lookup → autowire → fallback behavior and check the factory log; even construction exceptions trigger fallback ([picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java:L49-67](../picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L49-L67)). |
| Clear-screen does nothing | Construct with the JLine 3 commands factory and attach the terminal ([picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java:L47-127](../picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L47-L127)). |
| Completion artifact already exists | Inspect generator output/overwrite options and existing-file checks; completion distinguishes file-collision exit codes ([src/main/java/picocli/AutoComplete.java:L55-63](../src/main/java/picocli/AutoComplete.java#L55-L63), [src/main/java/picocli/AutoComplete.java:L497-518](../src/main/java/picocli/AutoComplete.java#L497-L518)). |
| Optional project missing from Gradle | Check Java-version gates rather than assuming a source directory is included ([settings.gradle:L1-26](../settings.gradle#L1-L26)). |
| Groovy example `@Grab` classloading failure | Preserve the examples module's Ivy/Groovy-classpath workaround ([picocli-examples/build.gradle:L45-51](../picocli-examples/build.gradle#L45-L51)). |
| Wrapper/JDK mismatch | Separate the build JVM from configured bytecode targets; use the checked-in wrapper configuration and module compatibility branches (Chapter 11). |

Advanced composition uses custom converters/providers and model transformations rather than modifying the private interpreter. Replace execution/exception strategies when application policy differs; customize help through its declared renderer interfaces. For embedded tools, configure facade writers instead of redirecting global standard streams ([src/main/java/picocli/CommandLine.java:L2143-2150](../src/main/java/picocli/CommandLine.java#L2143-L2150)).

Optimization should start with the actual application profile. The source supports sharing a definition between parsing, completion, man pages and native-image metadata; that reduces duplicated command definitions, but no throughput or memory benchmark is asserted here. Avoid building a new help model solely to duplicate the model already owned by a facade. Keep unrelated Spring/Groovy/JLine dependencies out of applications that need only core parsing.

Final integration checklist: choose execution versus parsing; construct the command tree; configure factories/converters/providers; test help and invalid input; propagate process status where intended; generate completion/docs from the same model; validate optional integrations with their module tests.
