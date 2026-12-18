# Picocli developer task guide

## Table of contents

- [1. Understand the project boundaries](#c1)
  - [Locate the owning source tree](#c1-1)
- [2. Build the checkout safely](#c2)
  - [Separate artifact and tool versions](#c2-1)
  - [Add only the needed dependency](#c2-2)
- [3. Execute a complete command](#c3)
  - [Bind values before business logic](#c3-1)
  - [Choose parse or execution ownership](#c3-2)
- [4. Design arguments and subcommands](#c4)
  - [Match the declaration to input](#c4-1)
  - [Dispatch a nested command](#c4-2)
- [5. Convert values and report failures](#c5)
  - [Reject invalid values early](#c5-1)
  - [Select the appropriate extension](#c5-2)
- [6. Construct and inspect command models](#c6)
  - [Build a parse-only application](#c6-1)
  - [Keep model responsibilities separate](#c6-2)
- [7. Render and localize useful help](#c7)
  - [Capture stable text output](#c7-1)
  - [Replace one help section](#c7-2)
- [8. Generate scripts and candidate lists](#c8)
  - [Generate a script for a command](#c8-1)
  - [Probe candidates without a terminal](#c8-2)
- [9. Connect interactive reader adapters](#c9)
  - [Use the JLine completion contract](#c9-1)
  - [Register commands with JLine](#c9-2)
- [10. Generate metadata and man pages](#c10)
  - [Generate JSON from a model](#c10-1)
  - [Understand compiler output locations](#c10-2)
  - [Keep manual man-page edits separate](#c10-3)
- [11. Control script and container lifecycles](#c11)
  - [Bind fields in Groovy scripts](#c11-1)
  - [Create objects through Spring](#c11-2)
- [12. Run focused regression checks](#c12)
  - [Reproduce the tutorial smoke run](#c12-1)
  - [Choose the matching Gradle task](#c12-2)
- [13. Diagnose parsing and build problems](#c13)
  - [Trace the failing command](#c13-1)
  - [Separate runtime and build settings](#c13-2)
- [14. Find complete API contracts](#c14)
  - [Browse a focused contract volume](#c14-1)
  - [Use standardized module chapters](#c14-2)
  - [Follow portable source links](#c14-3)
- [15. Audit coverage across all modules](#c15)
  - [Review the source-root census](#c15-1)
  - [Distinguish APIs from support code](#c15-2)
  - [Understand the remaining limits](#c15-3)
- [16. Core parsing and execution](modules/core.md)
- [17. Command models and value bindings](modules/model.md)
- [18. Help rendering and localized output](modules/help.md)
- [19. Shell completion and candidate generation](modules/completion.md)
- [20. Compiler metadata and document generation](modules/codegen.md)
- [21. Groovy script lifecycle integration](modules/groovy.md)
- [22. JLine 2 completion integration](modules/jline2.md)
- [23. JLine 3 registry integration](modules/jline3.md)
- [24. Spring object factory integration](modules/spring.md)
- [25. Complete public contract directory](#c14)
  - [25.1 Execution and error contracts](reference/api_facade.md)
  - [25.2 Annotations and extension contracts](reference/api_annotations.md)
  - [25.3 Command and parser contracts](reference/api_model-command.md)
  - [25.4 Argument and binding contracts](reference/api_model-arguments.md)
  - [25.5 Parsed value inspection contracts](reference/api_results.md)
  - [25.6 Help and style contracts](reference/api_help.md)
  - [25.7 Script and candidate contracts](reference/api_completion.md)
  - [25.8 Generation and compiler contracts](reference/api_codegen.md)
  - [25.9 Groovy script lifecycle contracts](reference/api_groovy.md)
  - [25.10 JLine reader integration contracts](reference/api_jline.md)
  - [25.11 Spring object creation contracts](reference/api_spring.md)

This guide describes artifact `4.7.8-SNAPSHOT`. Main chapters are task guides; standardized logical-module chapters and exhaustive API contracts are included as portable supplements. Essential setup, contracts and examples are present here.

<a id="c1"></a>
## 1. Understand the project boundaries

Picocli builds command-line interfaces from Java objects or command models. It parses input, converts values, prints help and can call application code. It is a library, not a server. Start with [the project description](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/build.gradle#L25-L28).

| Need | Read next |
|---|---|
| Run a small command | [Build the checkout](#c2), then [execute a command](#c3) |
| Inspect input without running it | [Build a model](#c6) |
| Change output or language | [Render useful help](#c7) |
| Add completion | [Generate scripts](#c8), then [connect a reader](#c9) |
| Generate build artifacts | [Generate metadata](#c10) |
| Use Groovy or Spring | [Control lifecycle integration](#c11) |

<a id="c1-1"></a>
### Locate the owning source tree

Core parsing, models and help share [the main source file](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L148-L19329). Completion has [a separate core class](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/AutoComplete.java#L53-L1052). Each optional module adds a focused adapter or tool. This makes source inclusion possible without pulling every integration into an application.

| Directory | Responsibility |
|---|---|
| `src/main/java/picocli` | Runtime parser, model, execution, help and completion |
| `picocli-codegen` | Compiler models, native-image metadata and man pages |
| `picocli-groovy` | Script annotations and AST/base-script lifecycle |
| `picocli-shell-jline2`, `picocli-shell-jline3` | Reader completion; JLine 3 also provides a registry |
| `picocli-spring-boot-starter` | Spring object creation and conditional Boot beans |
| `picocli-examples` | Java, Groovy, Kotlin and Scala demonstrations |
| `picocli-tests-*`, `picocli-codegen-tests-java9plus` | Special runtime, compiler and module tests |
| `gradle`, `.github/workflows` | Build, documentation, publication and CI |

The [settings file](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/settings.gradle#L1-L26) defines the root build. Legacy and JPMS projects have separate builds. Optional libraries depend on core; they are not required just to parse a command.

```plantuml
@startuml
package "Application" {
  [Command object]
}
package "Core" {
  [CommandLine] --> [CommandSpec]
  [CommandLine] --> [Private interpreter]
  [Private interpreter] --> [ParseResult]
  [Help] --> [CommandSpec]
  [AutoComplete] --> [CommandSpec]
}
[Command object] --> [CommandLine]
[Codegen] --> [CommandSpec]
[Groovy base script] --> [CommandLine]
[JLine adapter] --> [AutoComplete]
[Spring factory] --> [CommandLine] : IFactory
@enduml
```

Use the public model, strategy, factory and renderer hooks to extend behavior. The interpreter is private implementation, not a plugin interface. Its execution path is described in [chapter 3](#c3).

<a id="c2"></a>
## 2. Build the checkout safely

Use a JDK and the supplied Gradle wrapper. JDK 17 is a practical baseline for a full build. On that branch, the Spring starter selects Boot 3.1.2 and targets Java 17. The [older build branch](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-spring-boot-starter/build.gradle#L10-L67) uses Boot 2.7.12 and target 8.

<a id="c2-1"></a>
### Separate artifact and tool versions

| Version | Meaning | Evidence |
|---|---|---|
| `4.7.8-SNAPSHOT` | This checkout's project/artifact version | [Version constants](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/dependencies.gradle#L5-L13) |
| `8.14` | Gradle wrapper distribution | [Wrapper settings](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/gradle/wrapper/gradle-wrapper.properties#L1-L5) |
| `4.0.0-alpha-3` | Stale root Maven POM version | [Root POM](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/pom.xml#L3-L9) |

Do not use the old POM as the current multi-project build definition. A Java source target also does not prove that the wrapper and every dependency run on that JDK.

From the repository root, build core and the real greeting example:

```powershell
.\gradlew.bat :jar :picocli-examples:classes
java -cp "build/classes/java/main;picocli-examples/build/classes/java/main" picocli.examples.Greet --user Ada
```

The [checked-in greeting command](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-examples/src/main/java/picocli/examples/Greet.java#L23-L35) prints `Hello, Ada`. POSIX users use `./gradlew` and `:` between classpath entries. The Gradle commands above are instructions, not a full-build result from this assignment.

<a id="c2-2"></a>
### Add only the needed dependency

For a consumer with the matching artifact available:

```groovy
implementation 'info.picocli:picocli:4.7.8-SNAPSHOT'
```

The coordinate follows [the group and version settings](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/build.gradle#L25-L28). It does not assert that a snapshot is present in Maven Central. The core dependency block contains [test support libraries](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/build.gradle#L110-L118), not a required Spring or JLine runtime.

For the runnable tutorial programs below, this assignment also compiled the core and codegen sources directly. The command in [chapter 12](#c12) reproduces that narrow check without claiming a Gradle build.

<a id="c3"></a>
## 3. Execute a complete command

Use [CommandLine](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L148-L235) to bind arguments to an object. Implement `Runnable` or `Callable`, or use an annotated command method. The [execute method](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L2095-L2195) returns an integer status. It does not terminate the JVM.

<a id="c3-1"></a>
### Bind values before business logic

This complete tutorial program is saved under `.opencode/tmp/scripts/iteration_3_examples`. It adds a required user, a repeat count and an optional greeting. Its fields follow the annotation pattern in [the repository example](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-examples/src/main/java/picocli/examples/Greet.java#L23-L35).

```java
import java.util.concurrent.Callable;
import picocli.CommandLine;
import picocli.CommandLine.Command;
import picocli.CommandLine.Option;
import picocli.CommandLine.Parameters;
import picocli.CommandLine.Spec;
import picocli.CommandLine.Model.CommandSpec;

@Command(name = "greet", mixinStandardHelpOptions = true, version = "greet 1.0")
public class CliWalkthrough implements Callable<Integer> {
    @Option(names = {"-u", "--user"}, required = true, description = "Name to greet.")
    String user;

    @Option(names = {"-n", "--count"}, defaultValue = "1", description = "Repeat count.")
    int count;

    @Parameters(index = "0", arity = "0..1", defaultValue = "Hello")
    String greeting;

    @Spec CommandSpec spec;

    public Integer call() {
        if (count < 1) {
            throw new CommandLine.ParameterException(spec.commandLine(), "Count must be positive.");
        }
        for (int i = 0; i < count; i++) {
            spec.commandLine().getOut().printf("%s, %s%n", greeting, user);
        }
        return 0;
    }

    public static void main(String[] args) {
        System.exit(new CommandLine(new CliWalkthrough()).execute(args));
    }
}
```

The default greeting is `Hello`. The optional positional can change it. The model injected through [@Spec](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L4480-L4505) gives validation code the owning facade. A parameter exception reports invalid input through the normal error path.

Compile and run from the root after the smoke-check command in [chapter 12](#c12):

```powershell
java -Dpicocli.ansi=false -cp .opencode/tmp/smoke_classes_iteration_3 CliWalkthrough --user Ada
java -Dpicocli.ansi=false -cp .opencode/tmp/smoke_classes_iteration_3 CliWalkthrough --user Ada --count 2 Hi
java -Dpicocli.ansi=false -cp .opencode/tmp/smoke_classes_iteration_3 CliWalkthrough --help
```

Observed outputs were `Hello, Ada`, two lines of `Hi, Ada`, and usage help. Each run returned 0. `--user` without a value and a count of zero returned 2 in the smoke checks.

<a id="c3-2"></a>
### Choose parse or execution ownership

| Signature | Inputs and return | Who handles requests/errors? |
|---|---|---|
| `CommandLine(Object command)` | Annotated object/model/class → facade | Constructor validates metadata |
| `CommandLine(Object command, IFactory factory)` | Command plus creation strategy → facade | Supplied factory creates collaborators |
| `ParseResult parseArgs(String... args)` | Tokens → matches and bound values | Caller handles parse exceptions and help |
| `int execute(String... args)` | Tokens → status after dispatch | Execution path handles parse/invocation failures |
| `<T> T getExecutionResult()` | No input → business result or null | Strategy must set the result |

Contracts: [constructors](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L188-L235), [parse/results](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L1536-L1574), [execution](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L2095-L2195). Return status and business result are different values. Embedded applications can keep status instead of calling `System.exit`.

```plantuml
@startuml
actor Caller
participant CommandLine
participant Interpreter
participant "Execution strategy" as Strategy
participant "User command" as User
Caller -> CommandLine : execute(args)
CommandLine -> CommandLine : clearExecutionResults()
CommandLine -> Interpreter : parse(args)
Interpreter --> CommandLine : ParseResult
alt help requested
  CommandLine -> Strategy : execute(result)
  Strategy -> CommandLine : handle help request
else normal command
  CommandLine -> Strategy : execute(result)
  Strategy -> User : call / run / invoke
  User --> CommandLine : result
end
CommandLine --> Caller : int status
@enduml
```

The default strategy runs the last selected command. [First/all strategies](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L2153-L2156) provide other choices. Error handlers cover failure branches that the diagram omits for clarity.

<a id="c4"></a>
## 4. Design arguments and subcommands

An option has a name; a positional argument has an index. Arity says how many values an argument consumes. Requiredness says whether the argument must be supplied. These settings are related, but they are not interchangeable. See [option attributes](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L3710-L4142) and [positional attributes](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L4170-L4395).

<a id="c4-1"></a>
### Match the declaration to input

| Declaration concept | Use it for |
|---|---|
| `@Option(names = ...)` | Named switches or named values |
| `@Parameters(index = ..., arity = ...)` | Values identified by position |
| `type`, converters and collection/map types | Strongly typed values |
| `split` and `arity` | Multiple values and consumption rules |
| `@ArgGroup` | Exclusive, co-occurring or repeated composite arguments |
| `@Mixin` | Reused option/parameter declarations |
| `@ParentCommand` | Access to the enclosing command |
| `@Unmatched` | Captured tokens under the chosen unmatched policy |

The full [annotation surface](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L3710-L5000) defines defaults and constraints. For example, the tutorial's optional greeting consumes at most one token. Its count option consumes a value and then application code checks the valid range.

<a id="c4-2"></a>
### Dispatch a nested command

Subcommands can be class-based, method-based or added to a model. The checked-in method example resolves country and language codes:

```powershell
.\gradlew.bat :picocli-examples:classes
java -cp "build/classes/java/main;picocli-examples/build/classes/java/main" picocli.examples.subcommands.SubCmdsViaMethods country US
java -cp "build/classes/java/main;picocli-examples/build/classes/java/main" picocli.examples.subcommands.SubCmdsViaMethods language en
```

The source contains both [annotated methods](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-examples/src/main/java/picocli/examples/subcommands/SubCmdsViaMethods.java#L11-L45) and an explicit parent error when no subcommand is chosen. Display names depend on the JVM locale. These commands illustrate that repository program; they were not part of the smoke run.

Use [addSubcommand](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L305-L395) to register commands in code. Add a mixin through [the mixin API](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L266-L290) or its annotation. Keep common options in one place instead of copying declarations into each subcommand.

For larger groups, use the model/group builders rather than inventing token rules in application code. [Chapter 6](#c6) shows how those models fit together.

<a id="c5"></a>
## 5. Convert values and report failures

Use a converter when a Java type needs an application-specific input format or range. Parsing failures and business failures have separate handlers. A custom business handler does not replace conversion error handling.

<a id="c5-1"></a>
### Reject invalid values early

This complete program is another saved tutorial source. Its converter accepts ports from 1 to 65535. It also exposes a deliberate business failure to show the second error path. The pattern is supported by [the converter interface](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L5005-L5024) and [the checked-in handler example](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-examples/src/main/java/picocli/examples/exceptionhandler/ExecutionExceptionHandlerDemo.java#L20-L34).

```java
import java.util.concurrent.Callable;
import picocli.CommandLine;
import picocli.CommandLine.Command;
import picocli.CommandLine.Option;

@Command(name = "connect", mixinStandardHelpOptions = true)
public class ExtensionWalkthrough implements Callable<Integer> {
    public static class PortConverter implements CommandLine.ITypeConverter<Integer> {
        public Integer convert(String value) {
            try {
                int port = Integer.parseInt(value);
                if (port < 1 || port > 65535) {
                    throw new NumberFormatException();
                }
                return port;
            } catch (NumberFormatException ex) {
                throw new CommandLine.TypeConversionException("Expected a port from 1 to 65535.");
            }
        }
    }

    @Option(names = "--port", converter = PortConverter.class, defaultValue = "443")
    int port;
    @Option(names = "--fail") boolean fail;

    public Integer call() {
        if (fail) {
            throw new IllegalStateException("Simulated application failure.");
        }
        System.out.println("port=" + port);
        return 0;
    }

    public static void main(String[] args) {
        CommandLine cli = new CommandLine(new ExtensionWalkthrough());
        cli.setExecutionExceptionHandler((ex, command, result) -> {
            command.getErr().println(ex.getMessage());
            return 70;
        });
        System.exit(cli.execute(args));
    }
}
```

The smoke run confirmed a default of 443. A port of zero returned 2 with the converter's message. `--fail` returned 70 with the application message. Nothing in that latter handler changes the port converter's contract.

<a id="c5-2"></a>
### Select the appropriate extension

| Public extension | Inputs → result |
|---|---|
| `ITypeConverter<K>.convert(String)` | Input text → typed value; may throw |
| `IDefaultValueProvider.defaultValue(ArgSpec)` | Argument metadata → default text or null |
| `IFactory.create(Class<K>)` | Requested type → collaborator instance; may throw |
| `IParameterExceptionHandler.handleParseException(...)` | Invalid-input exception and tokens → status |
| `IExecutionExceptionHandler.handleExecutionException(...)` | Invocation failure, facade and parse result → status |
| `IExitCodeExceptionMapper.getExitCode(Throwable)` | Unhandled exception → mapped status |

See [conversion/default/factory contracts](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L5005-L5621) and [error-handler contracts](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L1658-L1785) for exact parameters. [registerConverter](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L3375-L3399) registers a converter for a type without an annotation.

For properties-based defaults, core includes [PropertiesDefaultProvider](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L18981-L19156). The examples also contain a provider implementation. Do not confuse those two types when importing a default provider.

<a id="c6"></a>
## 6. Construct and inspect command models

Use a model when command names or options are discovered at runtime. Parsing, help, completion and codegen all consume command metadata. You do not need to add annotations to a generated class just to describe an option.

<a id="c6-1"></a>
### Build a parse-only application

The following complete tutorial builds a string option in code. It prints whether the option matched and its value. This follows the [dynamic model example](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-examples/src/main/java/picocli/examples/programmatic/Demo.java#L10-L36) and [parse-result example](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-examples/src/main/java/picocli/examples/parseresult/ParseResultDemo.java#L29-L46).

```java
import picocli.CommandLine;
import picocli.CommandLine.Model.CommandSpec;
import picocli.CommandLine.Model.OptionSpec;
import picocli.CommandLine.ParseResult;

public class ModelWalkthrough {
    public static void main(String[] args) {
        CommandSpec spec = CommandSpec.create().name("inspect");
        spec.addOption(OptionSpec.builder("--name").type(String.class).build());
        CommandLine cli = new CommandLine(spec);
        try {
            ParseResult result = cli.parseArgs(args);
            String name = result.matchedOptionValue("--name", "(absent)");
            System.out.println("matched=" + result.hasMatchedOption("--name"));
            System.out.println("name=" + name);
        } catch (CommandLine.ParameterException ex) {
            cli.getErr().println(ex.getMessage());
            cli.usage(cli.getErr());
            System.exit(2);
        }
    }
}
```

The smoke checks returned `matched=true` and `name=Ada` with `--name Ada`. Without input they returned `matched=false` and `name=(absent)`. The program deliberately owns its parse error handling.

<a id="c6-2"></a>
### Keep model responsibilities separate

```plantuml
@startuml
entity CommandSpec
entity OptionSpec
entity PositionalParamSpec
entity ArgGroupSpec
entity ParserSpec
entity UsageMessageSpec
entity ParseResult
CommandSpec ||--o{ CommandSpec : subcommands
CommandSpec ||--o{ OptionSpec : options
CommandSpec ||--o{ PositionalParamSpec : positionals
CommandSpec ||--o{ ArgGroupSpec : groups
CommandSpec ||--|| ParserSpec : parser policy
CommandSpec ||--|| UsageMessageSpec : help settings
ParseResult }o--|| CommandSpec : parsed command
@enduml
```

This is an in-memory model, not a database schema. The [command specification](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L6251-L7583) owns the hierarchy. [Parser settings](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L8542-L8760) govern interpretation. [Usage settings](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L7652-L8541) govern help.

| Construction API | Return/use |
|---|---|
| `CommandSpec.create()` | Empty command model |
| `CommandSpec.wrapWithoutInspection(Object)` | Model associated with execution logic |
| `OptionSpec.builder(String...)` | Named-option builder |
| `PositionalParamSpec.builder()` | Positional builder |
| `ArgGroupSpec.builder()` | Group builder |
| `ParseResult.matchedOptionValue(..., fallback)` | Matched value or caller fallback |

Sources: [model factories](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L6369-L6383), [argument/group types](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L9993-L10690), [parse results](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L12493-L12990). Shared builder methods are declared in the package-private [argument-builder base](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L9482-L9990) and inherited by the public concrete builders.

Bound fields can contain defaults even when an option did not match. Inspect matches and values separately. The facade retains parse and execution state; no concurrent-use guarantee is made here.

<a id="c7"></a>
## 7. Render and localize useful help

Generate help from the same model that parses input. This avoids a separate hand-written usage string. Set the command name, descriptions and standard help/version mixin in metadata, then let the renderer build the message.

<a id="c7-1"></a>
### Capture stable text output

In the first tutorial, help is available before the required user is supplied:

```powershell
java -Dpicocli.ansi=false -cp .opencode/tmp/smoke_classes_iteration_3 CliWalkthrough --help
java -Dpicocli.ansi=false -cp .opencode/tmp/smoke_classes_iteration_3 CliWalkthrough --version
```

The help request was smoke-tested. The version command follows the same [standard help/version metadata](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L4547-L4615); it was not a separate smoke assertion.

For embedded use, [usage and message overloads](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L2690-L2792) accept writers/streams or return text. `getUsageMessage(Help.Ansi.OFF)` returns non-ANSI help. That is useful for logs and text assertions without changing business output.

<a id="c7-2"></a>
### Replace one help section

| API | Effect |
|---|---|
| `setHelpSectionKeys(List<String>)` | Choose section order |
| `setHelpSectionMap(Map<String,IHelpSectionRenderer>)` | Replace/add section renderers |
| `setHelpFactory(IHelpFactory)` | Customize help creation |
| `setResourceBundle(ResourceBundle)` | Configure localized messages |
| `setUsageHelpWidth(int)`, `setUsageHelpAutoWidth(boolean)` | Choose help width policy |

Sources: [help hooks](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L431-L528), [bundle and width settings](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L3428-L3519). A custom [section renderer](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L15520-L15540) owns its own layout and ANSI output.

```plantuml
@startuml
class CommandLine
interface IHelpFactory
class Help
class UsageMessageSpec
interface IHelpSectionRenderer
class ColorScheme
CommandLine --> IHelpFactory
IHelpFactory --> Help : creates
Help --> UsageMessageSpec
UsageMessageSpec --> IHelpSectionRenderer : ordered sections
Help --> ColorScheme
@enduml
```

Automatic colors depend on the JVM `picocli.ansi` property and terminal/environment hints. [The detection code](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L17900-L18045) also considers `NO_COLOR`, `CLICOLOR` and `CLICOLOR_FORCE`. These are inputs to detection, not required application settings.

Use a resource bundle to localize metadata. The [localization example](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-examples/src/main/java/picocli/examples/i18n/I18NDemo.java#L1-L34) supplies that pattern. It does not translate arbitrary hard-coded output in a command's business method.

<a id="c8"></a>
## 8. Generate scripts and candidate lists

The core completion class can write a shell script or return interactive candidates. Both paths use the command model. The standalone script tool constructs the command but does not invoke its application logic.

<a id="c8-1"></a>
### Generate a script for a command

After building the greeting example in chapter 2:

```powershell
java -cp "build/classes/java/main;picocli-examples/build/classes/java/main" picocli.AutoComplete --name Greet --completionScript Greet_completion picocli.examples.Greet
```

The [generator options](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/AutoComplete.java#L137-L206) select the factory, command name, script path, optional wrapper and overwrite policy. Existing outputs are protected unless force is requested. In Bash, source the resulting script in the shell that will use it.

The tool returns codes 0 success, 1 invalid input, 2 wrapper collision, 3 completion-script collision and 4 execution failure. The [exit policy](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/AutoComplete.java#L54-L99) is separate: process termination is opt-in through its two autocomplete system properties.

```plantuml
@startuml
start
:Load command and optional factory;
:Construct command metadata;
if (Protected output exists without force?) then (yes)
  :Report collision status;
else (no)
  :Generate completion script;
  :Optionally write command wrapper;
endif
stop
@enduml
```

<a id="c8-2"></a>
### Probe candidates without a terminal

This complete tutorial program uses only core. It exercises both interactive completion and script generation:

```java
import java.util.ArrayList;
import java.util.List;
import picocli.AutoComplete;
import picocli.CommandLine;
import picocli.CommandLine.Model.CommandSpec;
import picocli.CommandLine.Model.OptionSpec;

public class CompletionWalkthrough {
    public static void main(String[] args) {
        CommandSpec spec = CommandSpec.create().name("probe");
        spec.addOption(OptionSpec.builder("--verbose").type(boolean.class).build());
        List<CharSequence> candidates = new ArrayList<>();
        int offset = AutoComplete.complete(spec, new String[] {"--v"}, 0, 3, 3, candidates);
        System.out.println("offset=" + offset);
        System.out.println(candidates);
        String script = AutoComplete.bash("probe", new CommandLine(spec));
        System.out.println("scriptGenerated=" + script.contains("probe"));
    }
}
```

The observed candidate suffix was `erbose`, with insertion offset 3. Script generation reported true. The offset and candidate suffix belong together; do not assume the engine always returns a complete replacement token. Exact cursor semantics are in [complete](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/AutoComplete.java#L861-L911).

| Signature | Contract |
|---|---|
| `bash(String, CommandLine)` | Return script text |
| `bash(String, File, File, CommandLine)` | Write completion and optional wrapper files; declares I/O errors |
| `complete(CommandSpec, String[], int, int, int, List<CharSequence>)` | Append candidates and return insertion offset |
| `GenerateCompletion` | Public subcommand emitting completion for the root command |

Sources: [bash overloads](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/AutoComplete.java#L478-L542), [public subcommand](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/AutoComplete.java#L210-L242). The embedded subcommand prints script text without `println` to avoid platform line separators.

<a id="c9"></a>
## 9. Connect interactive reader adapters

Choose the adapter matching your JLine major version. Each takes the same command model that your application parses. Neither module owns the reader loop or terminal lifecycle.

<a id="c9-1"></a>
### Use the JLine completion contract

| Module/API | Inputs → result |
|---|---|
| JLine 2 `PicocliJLineCompleter(CommandSpec)` | Non-null model → adapter |
| JLine 2 `complete(String,int,List<CharSequence>)` | Raw buffer/cursor → candidates and offset |
| JLine 3 `PicocliJLineCompleter(CommandSpec)` | Non-null model → adapter |
| JLine 3 `complete(LineReader,ParsedLine,List<Candidate>)` | Parsed words/cursor → appended candidates |

The [JLine 2 adapter](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-shell-jline2/src/main/java/picocli/shell/jline2/PicocliJLineCompleter.java#L17-L54) uses a whitespace delimiter, then calls the shared engine. The [JLine 3 adapter](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliJLineCompleter.java#L21-L61) uses parsed words and lets JLine filter/sort candidates.

The configured dependencies are JLine 2.14.6 or JLine reader/console 3.29.0. Sources: [version constants](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/dependencies.gradle#L23-L24), [JLine 2 dependencies](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-shell-jline2/build.gradle#L10-L13), [JLine 3 dependencies](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-shell-jline3/build.gradle#L10-L19).

<a id="c9-2"></a>
### Register commands with JLine

[PicocliCommands](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L44-L339) bridges subcommand names, aliases, descriptions, completers and invocation to the JLine registry. Its `invoke` method executes tokens through the facade and returns a parse result.

| Registry operation | Purpose |
|---|---|
| `hasCommand(String)` | Check name/alias |
| `compileCompleters()` | Build a system completer |
| `commandDescription(...)`, `commandInfo(String)` | Provide console help metadata |
| `invoke(CommandSession,String,Object...)` | Dispatch through the facade |
| `PicocliCommandsFactory`, `setTerminal(Terminal)` | Provide the terminal for `cls` / `clear` |

Sources: [lookup/completion](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L104-L161), [description/invocation](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L239-L339). The registry retains a subcommand key-set view but fills its alias map during construction. These are not both frozen snapshots.

Construct the hierarchy before wiring the registry. For the screen-clearing command, pass the commands factory when constructing the facade and set its terminal. The [factory chain](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-shell-jline3/src/main/java/picocli/shell/jline3/PicocliCommands.java#L47-L127) can delegate all other object creation.

No JLine integration was executed in the core smoke check. The complete candidate probe in [chapter 8](#c8) tests the shared engine without claiming reader integration success.

<a id="c10"></a>
## 10. Generate metadata and man pages

Use codegen during a build to produce native-image JSON or command documentation. Runtime tools inspect command classes/models. The compiler processor builds models from source elements before a runtime class is available.

<a id="c10-1"></a>
### Generate JSON from a model

This complete tutorial program needs both core and codegen. It declares its checked exception and prints two result checks instead of writing files:

```java
import picocli.CommandLine;
import picocli.CommandLine.Command;
import picocli.CommandLine.Option;
import picocli.codegen.aot.graalvm.ReflectionConfigGenerator;
import picocli.codegen.aot.graalvm.ResourceConfigGenerator;

public class GenerationWalkthrough {
    @Command(name = "sample")
    public static class Sample {
        @Option(names = "--name") String name;
    }

    public static void main(String[] args) throws Exception {
        CommandLine.Model.CommandSpec spec =
            new CommandLine(new Sample()).getCommandSpec();
        String reflection = ReflectionConfigGenerator.generateReflectionConfig(spec);
        String resources = ResourceConfigGenerator.generateResourceConfig(
            new CommandLine.Model.CommandSpec[] {spec}, new String[0], new String[0]);
        System.out.println("reflectionHasSample=" + reflection.contains("Sample"));
        System.out.println("resourceJson=" + resources.trim().startsWith("{"));
    }
}
```

Both result checks were true in the smoke run. The [reflection generator](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ReflectionConfigGenerator.java#L130-L168) returns JSON. The [resource generator](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/ResourceConfigGenerator.java#L96-L127) also accepts bundle names and resource regexes.

| Generator | Main public operation |
|---|---|
| Reflection | `generateReflectionConfig(CommandSpec...)` → JSON, may throw |
| Resources | `generateResourceConfig(CommandSpec[],String[],String[])` → JSON |
| Dynamic proxies | `generateProxyConfig(CommandSpec[],String[])` → JSON |
| JNI | Standalone class inspection entry point |
| Man pages | `generateManPage(File,File,boolean[],boolean,CommandSpec...)` → status, may throw I/O errors |

Sources: [proxy API](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/DynamicProxyConfigGenerator.java#L96-L123), [JNI path](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/JniConfigGenerator.java#L63-L105), [man-page API](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L245-L306).

<a id="c10-2"></a>
### Understand compiler output locations

The native-image processor is [service registered](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-codegen/src/main/resources/META-INF/services/javax.annotation.processing.Processor#L1-L1). It installs reflection, resource and proxy generators. Its [base path and options](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/NativeImageConfigGeneratorProcessor.java#L16-L47) define `META-INF/native-image/picocli-generated/`.

The `project` processor option appends an identifier beneath that base in compiler **CLASS_OUTPUT**. It is not an arbitrary project-filesystem output directory. The exact logic is [createRelativePath and generation](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-codegen/src/main/java/picocli/codegen/aot/graalvm/processor/AbstractGenerator.java#L25-L55).

Custom compiler processors extend [AbstractCommandSpecProcessor](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-codegen/src/main/java/picocli/codegen/annotation/processing/AbstractCommandSpecProcessor.java#L94-L234). Its protected `handleCommands` receives element-to-model mappings, annotation types and round state. It returns whether annotations are claimed.

<a id="c10-3"></a>
### Keep manual man-page edits separate

```powershell
.\gradlew.bat :picocli-codegen:generateManpageAsciiDoc
```

That [repository task](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-codegen/build.gradle#L62-L93) generates AsciiDoc for the project's tool commands. Its AsciiDoctor task then has manpage and HTML backends.

The CLI supports output/template directories, verbosity, factory, force and opt-in exit. Output and template directories must differ. Existing templates return 4 without force; hidden subcommands are skipped during recursion. Source: [man-page configuration and traversal](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-codegen/src/main/java/picocli/codegen/docgen/manpage/ManPageGenerator.java#L122-L306).

Native-image metadata covers discovered model needs. It is not a promise that every application dependency can be compiled to a native image.

<a id="c11"></a>
## 11. Control script and container lifecycles

Groovy and Spring integrate through different seams. Groovy changes a script's base/lifecycle. Spring supplies objects to the core factory. Neither removes the application's need to choose exit and resource policies.

<a id="c11-1"></a>
### Bind fields in Groovy scripts

The module exposes two generations of script annotations/base classes. The [second-generation annotation](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-groovy/src/main/java/picocli/groovy/PicocliScript2.java#L27-L97) selects an AST transformation and supports custom base classes. Its documented script uses field annotations so values are set before the body runs.

| Hook | Role |
|---|---|
| `getScriptArguments()` | Get script token array |
| `createCommandLine()` | Create facade for the script |
| `getOrCreateCommandLine()` | Use/cache script facade |
| `beforeParseArgs(CommandLine)` | Install/customize handlers |
| `afterExecution(CommandLine,int,Exception)` | Return results or decide failure/exit behavior |

The [second-generation base](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-groovy/src/main/java/picocli/groovy/PicocliBaseScript2.java#L156-L299) stores status and wraps a stored execution exception by default. Overriding its post-execution hook is how a script can choose process exit.

Core is an API dependency; Groovy is compile-only and must be present in the script runtime. This checkout configures Groovy 2.4.21 and Ivy support for Grab-related build compilation. Sources: [module dependencies](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-groovy/build.gradle#L23-L37), [version constants](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/dependencies.gradle#L18-L24).

<a id="c11-2"></a>
### Create objects through Spring

[PicocliSpringFactory](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L19-L68) first looks up a bean. If lookup fails, it asks Spring to create/autowire one. If that path fails, it logs the transition and delegates to a fallback factory.

```plantuml
@startuml
participant CommandLine
participant PicocliSpringFactory
participant ApplicationContext
participant "Autowire bean factory" as Autowire
participant "Fallback IFactory" as Fallback
CommandLine -> PicocliSpringFactory : create(type)
PicocliSpringFactory -> ApplicationContext : getBean(type)
alt lookup failed
  PicocliSpringFactory -> Autowire : createBean(type)
end
alt Spring creation failed
  PicocliSpringFactory -> Fallback : create(type)
end
PicocliSpringFactory --> CommandLine : object
@enduml
```

| API | Contract |
|---|---|
| `PicocliSpringFactory(ApplicationContext)` | Non-null context; core default fallback |
| `PicocliSpringFactory(ApplicationContext, IFactory)` | Non-null context and explicit fallback |
| `<K> K create(Class<K>) throws Exception` | Managed/autowired or fallback object |
| Conditional Boot factory methods | Supply primary interface/concrete beans when absent |

The [Boot configuration](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-spring-boot-starter/src/main/java/picocli/spring/boot/autoconfigure/PicocliAutoConfiguration.java#L16-L31) is conditional on the core class and missing beans. Both [legacy discovery metadata](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-spring-boot-starter/src/main/resources/META-INF/spring.factories#L1-L1) and [AutoConfiguration imports](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-spring-boot-starter/src/main/resources/META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports#L1-L1) are present.

Construct the facade with your command class and the factory. Execute only after the context is ready. Boot registration does not automatically invoke every command bean. No required custom starter environment variable appears in these classes.

Groovy and Spring integration were inspected, not run. The dependency/JDK split for Spring is explained in [chapter 2](#c2).

<a id="c12"></a>
## 12. Run focused regression checks

Pick the test build that owns the changed behavior. Core tests cover parsing, models, groups, help and completion. Integration modules have their own tests. Compiler, Java-version and JPMS projects cover other environments.

<a id="c12-1"></a>
### Reproduce the tutorial smoke run

The source programs in this guide are real generated tutorial artifacts, not claimed upstream example classes. This assignment compiled core, codegen and those five programs with `javac 21.0.6`, using `--release 8` and annotation processing disabled.

```powershell
python .opencode/tmp/scripts/smoke_iteration_3.py
```

The run passed all 12 assertions. It covered normal/help/error execution, dynamic parsing, a converter, a business error handler, completion and generator JSON. Compiler output included obsolete Java-8-target and unchecked-operation warnings. The [smoke record](reference/smoke_results.json) retains commands, statuses and output.

This was **not** a Gradle/JUnit run, Groovy run, Spring run, JLine reader run or native-image build. Do not treat it as a substitute for those tests.

<a id="c12-2"></a>
### Choose the matching Gradle task

```powershell
.\gradlew.bat :test --tests picocli.CommandLineTest
.\gradlew.bat :test
.\gradlew.bat build --no-daemon
```

CI uses [clean/full root builds](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/.github/workflows/ci.yml#L35-L60) and collects test XML from root and subprojects. Some matrix entries are [allowed to fail](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/.github/workflows/ci.yml#L8-L15). Matrix membership is not proof of success.

| Build boundary | Special concern |
|---|---|
| Root | JUnit 4 support dependencies |
| Java 8 / Java 9+ tests | Jupiter dependencies and runtime-specific behavior |
| Codegen Java 9+ tests | Compiler APIs and required opens |
| Legacy Java 5/6/7 build | Old wrapper, local jars, shared parent source trees |
| JPMS build | Separate modular application/integration projects |

Sources: [root test dependencies](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/build.gradle#L110-L118), [Java 8 tests](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-tests-java8/build.gradle#L14-L20), [Java 9 opens](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-tests-java9plus/build.gradle#L15-L32), [compiler opens](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-codegen-tests-java9plus/build.gradle#L28-L35).

The [legacy build](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-tests-java567/build.gradle#L7-L46) resolves local jars and reuses parent source/test trees. CI runs its own wrapper from that directory. The [JPMS build](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-tests-jpms-modules/build.gradle#L12-L40) is separate and resolves through Maven local/Central.

<a id="c13"></a>
## 13. Diagnose parsing and build problems

Start with the failing layer: metadata construction, token parsing, application invocation or integration. The same symptom can have a different owner. For example, a populated field does not prove that business logic was invoked.

<a id="c13-1"></a>
### Trace the failing command

| Symptom | Check first |
|---|---|
| Values are set but nothing runs | `parseArgs` only parses; choose execution or invoke logic yourself |
| Parent command refuses input | A subcommand may be required, or the selected object may lack runnable/callable logic |
| Help bypasses application code | Inspect help/version flags and help-command metadata |
| Status is non-zero but process stays alive | The facade returns status; the caller owns process exit |
| Spring injections are absent | Read the logged lookup/autowiring/fallback failure chain |
| Generated output already exists | Choose another path or intentionally enable overwrite |
| Redirected help contains escapes | Use ANSI off or inspect terminal/environment detection |

Evidence: [parse-only contract](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L1536-L1555), [execution validation](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L2088-L2195), [help dispatch](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L1986-L2021), [Spring fallback](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/picocli-spring-boot-starter/src/main/java/picocli/spring/PicocliSpringFactory.java#L49-L66).

```powershell
java -Dpicocli.trace=DEBUG -Dpicocli.ansi=false -cp .opencode/tmp/smoke_classes_iteration_3 CliWalkthrough --user Ada
```

Supported trace levels are OFF, WARN, INFO and DEBUG. WARN is the default. [Trace initialization](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L18508-L18573) also explains how the property is refreshed.

<a id="c13-2"></a>
### Separate runtime and build settings

The root build enables Error Prone on Java 17+, skips its old JaCoCo branch on Java 11+, and explicitly allows the Security Manager for Java 18–23 tests. Java 24 is excluded from that switch. Source: [JDK-dependent build logic](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/build.gradle#L73-L94), [coverage/test switches](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/build.gradle#L199-L214).

| Configuration | Purpose |
|---|---|
| `.editorconfig` | UTF-8, spaces, final-newline and whitespace rules |
| `bnd.bnd` | OSGi exports and optional-import exclusions |
| `logging.properties` | JUL console/global settings; distinct from core trace |
| `_config.yml` | Jekyll theme |
| `gradle/docs.gradle` | Javadoc/AsciiDoctor input/output |
| Publication/release scripts | Artifact staging and release maintenance |

Sources: [editing rules](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/.editorconfig#L1-L11), [OSGi settings](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/bnd.bnd#L1-L3), [JUL levels](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/logging.properties#L1-L44), [theme](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/_config.yml#L1-L1). JUL's actual levels are FINE despite comments mentioning INFO.

Root docs are configured under `docs`, which is absent in this checkout. [Release tasks](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/gradle/release-tasks.gradle#L30-L49) also name README inputs missing here. Inspect available inputs before running release-wide edits.

Publication stages source/Javadoc/test artifacts in `build/staging-deploy`. [The publication script](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/gradle/publish-mavencentral.gradle#L6-L84) configures those artifacts. [JReleaser settings](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/gradle/release-tasks.gradle#L1-L28) enable close but disable automatic release.

No benchmark was run. Native-image metadata and extension hooks are capabilities, not startup/memory guarantees. Measure an actual workload before tuning it.

<a id="c14"></a>
## 14. Find complete API contracts

The guide above contains the essential contracts and executable workflows. Use the linked references when you need every overload, annotation default, generic bound or protected extension hook. Keep the `reference` and `modules` folders beside this document when distributing it.

<a id="c14-1"></a>
### Browse a focused contract volume

| Reference volume | Declarations | Declaring types |
|---|---:|---:|
| [Execution and error contracts](reference/api_facade.md) | 322 | 35 |
| [Annotations and extension contracts](reference/api_annotations.md) | 145 | 22 |
| [Command and parser contracts](reference/api_model-command.md) | 253 | 5 |
| [Argument and binding contracts](reference/api_model-arguments.md) | 311 | 18 |
| [Parsed value inspection contracts](reference/api_results.md) | 54 | 4 |
| [Help and style contracts](reference/api_help.md) | 244 | 21 |
| [Script and candidate contracts](reference/api_completion.md) | 12 | 2 |
| [Generation and compiler contracts](reference/api_codegen.md) | 54 | 12 |
| [Groovy script lifecycle contracts](reference/api_groovy.md) | 30 | 5 |
| [JLine reader integration contracts](reference/api_jline.md) | 26 | 5 |
| [Spring object creation contracts](reference/api_spring.md) | 7 | 2 |

Every entry preserves its source signature and links to a pinned upstream revision. Source comments are rendered with balanced inline references, so overload parameters and generic labels are not cut at whitespace.

The two earlier index mistakes are resolved at their declaring types: [CommandLine](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L148-L19329) starts at line 148, not its `defaultFactory()` member; the [shared argument-builder base](https://github.com/remkop/picocli/blob/10509c0af89aa3254ca14ba90d9b3b7168e57994/src/main/java/picocli/CommandLine.java#L9482-L9990) starts at line 9482, not its `build()` member. The base is package-private, but its public methods are inherited by public option and positional builders.

<a id="c14-2"></a>
### Use standardized module chapters

Supplemental chapters preserve the module template: Overview, Architecture, API, Dependencies, Setup and Examples. They complement this task guide rather than replace any essential workflow.

- [16. Core parsing and execution](modules/core.md)
- [17. Command models and value bindings](modules/model.md)
- [18. Help rendering and localized output](modules/help.md)
- [19. Shell completion and candidate generation](modules/completion.md)
- [20. Compiler metadata and document generation](modules/codegen.md)
- [21. Groovy script lifecycle integration](modules/groovy.md)
- [22. JLine 2 completion integration](modules/jline2.md)
- [23. JLine 3 registry integration](modules/jline3.md)
- [24. Spring object factory integration](modules/spring.md)

The module pages explain incoming/outgoing dependencies and separate public hooks from private internals. Core's nested APIs remain in one artifact; optional integration modules are separate artifacts.

<a id="c14-3"></a>
### Follow portable source links

Source URLs use GitHub revision `10509c0af89aa3254ca14ba90d9b3b7168e57994` and include file paths and line ranges. The core file at that revision was compared to the checkout and matched after newline normalization. The [source validation record](reference/source_validation.json) reports checks for the other linked files.

These are HTTP(S) links, not machine-specific drive URLs. Local API/module links are relative. Copies of those folders accompany both the canonical guide and the review snapshot, so the same guide text works from either location.

For broader reading, see the [project manual](https://picocli.info) and [upstream repository](https://github.com/remkop/picocli). Their current contents may differ from this pinned checkout; local source analysis is the basis for this guide.

<a id="c15"></a>
## 15. Audit coverage across all modules

The earlier verifier's perfect coverage score used the root Java tree only. It returned one package and two top-level classes. That is not an all-module API census. This section provides a separate inventory without changing that earlier metric.

<a id="c15-1"></a>
### Review the source-root census

| Module/project | Source files | Main roots | Test roots | Guide coverage |
|---|---:|---:|---:|---|
| `picocli` | 127 | 2 | 1 | Chapters 3–8; core/model/help/completion module chapters |
| `picocli-codegen` | 53 | 2 | 1 | Chapter 10; codegen module chapter |
| `picocli-codegen-tests-java9plus` | 77 | 1 | 2 | Chapter 12 |
| `picocli-examples` | 142 | 10 | 1 | Chapters 2, 4, 6, 7 and 12 |
| `picocli-groovy` | 27 | 2 | 1 | Chapter 11; Groovy module chapter |
| `picocli-shell-jline2` | 6 | 2 | 1 | Chapter 9; JLine 2 module chapter |
| `picocli-shell-jline3` | 5 | 2 | 1 | Chapter 9; JLine 3 module chapter |
| `picocli-spring-boot-starter` | 12 | 2 | 1 | Chapter 11; Spring module chapter |
| `picocli-tests-java567` | 5 | 0 | 1 | Chapter 12 |
| `picocli-tests-java8` | 4 | 0 | 1 | Chapter 12 |
| `picocli-tests-java9plus` | 4 | 0 | 1 | Chapter 12 |
| `picocli-tests-jpms-modules` | 6 | 2 | 2 | Chapter 12 |

The audit includes Java, Groovy, Kotlin scripts/sources and Scala files outside generated/build directories. A root is the directory immediately under `src/main` or `src/test`. Test resources containing source files can therefore appear as a test root.

Tree-sitter parsed 179 Java main-source files, including Java-9 descriptors and nested example projects. There were no syntax-tree error flags. Non-Java files were inventoried, not parsed as Java. Test files were inventoried for scope; this is not a test-execution result.

<a id="c15-2"></a>
### Distinguish APIs from support code

The full [all-module audit](reference/all_module_audit.json) records source roots, language counts and main packages. The [API manifest](reference/api_manifest.json) maps library declarations to their reference volume. Example applications and compiler/JPMS test support are not advertised as public library APIs.

There are 1458 extracted library declarations in the references, including public/protected nested members and shared argument-builder methods. Inherited JDK methods and compiler-generated enum methods are not repeated. This is a declared scope, not a fabricated replacement coverage score.

<a id="c15-3"></a>
### Understand the remaining limits

The supplied structure utility was refreshed with depth 5. Deeper package analysis comes from the source-root scan, not from pretending the bounded tree lists every file. No AGENTS instructions were found in this repository.

The tutorial smoke run adds evidence for narrow core/codegen workflows. It does not validate all integration behavior. Use the focused builds in [chapter 12](#c12) before making compatibility claims.
