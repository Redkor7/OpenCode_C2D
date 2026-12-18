# Table of contents

- [1. Getting started](#chapter-1)
  - [Installation](#section-1-1)
  - [First local workflow](#section-1-2)
- [2. Repository and architecture](#chapter-2)
  - [Analysis and reading plan](#section-2-1)
  - [Directory and configuration map](#section-2-2)
  - [Component relationships](#section-2-3)
- [3. Jsoup facade](#chapter-3)
  - [Overview](#section-3-1)
  - [Architecture](#section-3-2)
  - [Public API](#section-3-3)
  - [Dependencies](#section-3-4)
  - [Configuration](#section-3-5)
  - [Usage Examples](#section-3-6)
- [4. HTML and XML parser](#chapter-4)
  - [Overview](#section-4-1)
  - [Architecture](#section-4-2)
  - [Public API](#section-4-3)
  - [Dependencies](#section-4-4)
  - [Configuration](#section-4-5)
  - [Usage Examples](#section-4-6)
- [5. DOM, attributes, and serialization](#chapter-5)
  - [Overview](#section-5-1)
  - [Architecture](#section-5-2)
  - [Public API](#section-5-3)
  - [Dependencies](#section-5-4)
  - [Configuration](#section-5-5)
  - [Usage Examples](#section-5-6)
- [6. CSS selection, node queries, and traversal](#chapter-6)
  - [Overview](#section-6-1)
  - [Architecture](#section-6-2)
  - [Public API](#section-6-3)
  - [Dependencies](#section-6-4)
  - [Configuration](#section-6-5)
  - [Usage Examples](#section-6-6)
- [7. HTTP connections and sessions](#chapter-7)
  - [Overview](#section-7-1)
  - [Architecture](#section-7-2)
  - [Public API](#section-7-3)
  - [Dependencies](#section-7-4)
  - [Configuration](#section-7-5)
  - [Usage Examples](#section-7-6)
- [8. Safelist cleaning](#chapter-8)
  - [Overview](#section-8-1)
  - [Architecture](#section-8-2)
  - [Public API](#section-8-3)
  - [Dependencies](#section-8-4)
  - [Configuration](#section-8-5)
  - [Usage Examples](#section-8-6)
- [9. Incremental StreamParser](#chapter-9)
  - [Overview](#section-9-1)
  - [Architecture](#section-9-2)
  - [Public API](#section-9-3)
  - [Dependencies](#section-9-4)
  - [Configuration](#section-9-5)
  - [Usage Examples](#section-9-6)
- [10. Helper utilities and integration](#chapter-10)
  - [Overview](#section-10-1)
  - [Architecture](#section-10-2)
  - [Public API](#section-10-3)
  - [Dependencies](#section-10-4)
  - [Configuration](#section-10-5)
  - [Usage Examples](#section-10-6)
- [11. Internals and executable examples](#chapter-11)
  - [Overview](#section-11-1)
  - [Architecture](#section-11-2)
  - [Public API](#section-11-3)
  - [Dependencies](#section-11-4)
  - [Configuration](#section-11-5)
  - [Usage Examples](#section-11-6)
- [12. Development, diagnostics, and operational limits](#chapter-12)
  - [Build and dependency reference](#section-12-1)
  - [Testing and contribution workflow](#section-12-2)
  - [Troubleshooting](#section-12-3)
  - [Optimization and extension boundaries](#section-12-4)
  - [Security and support](#section-12-5)
- [13. Public interface reference](#chapter-13)
  - [Connection](#section-13-1)
  - [examples.HtmlToPlainText](#section-13-2)
  - [examples.ListLinks](#section-13-3)
  - [examples.Wikipedia](#section-13-4)
  - [helper.DataUtil](#section-13-5)
  - [helper.HttpConnection](#section-13-6)
  - [helper.Regex](#section-13-7)
  - [helper.RequestAuthenticator](#section-13-8)
  - [helper.Validate](#section-13-9)
  - [helper.ValidationException](#section-13-10)
  - [helper.W3CDom](#section-13-11)
  - [HttpStatusException](#section-13-12)
  - [Jsoup](#section-13-13)
  - [nodes.Attribute](#section-13-14)
  - [nodes.Attributes](#section-13-15)
  - [nodes.CDataNode](#section-13-16)
  - [nodes.Comment](#section-13-17)
  - [nodes.DataNode](#section-13-18)
  - [nodes.Document](#section-13-19)
  - [nodes.DocumentType](#section-13-20)
  - [nodes.Element](#section-13-21)
  - [nodes.Entities](#section-13-22)
  - [nodes.FormElement](#section-13-23)
  - [nodes.LeafNode](#section-13-24)
  - [nodes.Node](#section-13-25)
  - [nodes.NodeInternals](#section-13-26)
  - [nodes.NodeIterator](#section-13-27)
  - [nodes.ProcessingInstruction](#section-13-28)
  - [nodes.Range](#section-13-29)
  - [nodes.TextNode](#section-13-30)
  - [nodes.XmlDeclaration](#section-13-31)
  - [parser.CharacterReader](#section-13-32)
  - [parser.HtmlTreeBuilder](#section-13-33)
  - [parser.ParseError](#section-13-34)
  - [parser.ParseErrorList](#section-13-35)
  - [parser.Parser](#section-13-36)
  - [parser.ParseSettings](#section-13-37)
  - [parser.StreamParser](#section-13-38)
  - [parser.Tag](#section-13-39)
  - [parser.TagSet](#section-13-40)
  - [parser.TokenQueue](#section-13-41)
  - [parser.XmlTreeBuilder](#section-13-42)
  - [Progress](#section-13-43)
  - [safety.Cleaner](#section-13-44)
  - [safety.Safelist](#section-13-45)
  - [select.Collector](#section-13-46)
  - [select.CombiningEvaluator](#section-13-47)
  - [select.Elements](#section-13-48)
  - [select.Evaluator](#section-13-49)
  - [select.EvaluatorInternals](#section-13-50)
  - [select.NodeFilter](#section-13-51)
  - [select.Nodes](#section-13-52)
  - [select.NodeTraversor](#section-13-53)
  - [select.NodeVisitor](#section-13-54)
  - [select.QueryParser](#section-13-55)
  - [select.Selector](#section-13-56)
  - [SerializationException](#section-13-57)
  - [UnsupportedMimeTypeException](#section-13-58)

---
<a id="chapter-1"></a>
# 1. Getting started

jsoup is a Java library for fetching, parsing, querying, changing, and cleaning real-world HTML and XML. It is an embeddable library, not a web server: there are no application routes, database migrations, or service deployment settings. This checkout identifies itself as **org.jsoup:jsoup:1.24.2-SNAPSHOT**. Use its source version when investigating behavior rather than assuming an older released jar has the same API. Evidence: [pom.xml:L4-10](../pom.xml#L4-L10), [src/main/java/org/jsoup/Jsoup.java:L20-38](../src/main/java/org/jsoup/Jsoup.java#L20-L38).

Start with strings and the DOM, then learn selectors, fetching, and cleaning. Advanced users can continue with incremental parsing, evaluator reuse, XPath conversion, and the source-derived API reference.

<a id="section-1-1"></a>
## Installation

Use Java and Maven to build this checkout. The build has a Java 8 profile and an automatically activated JDK 11+ multi-release profile; JDK 17 is one of the checked-in CI choices. The Java 11 overlay adds the HTTP client implementation and module descriptor. The POM does not declare a minimum Maven version; use an installation compatible with its configured plugins. Evidence: [pom.xml:L392-531](../pom.xml#L392-L531), [.github/workflows/build.yml:L7-31](../.github/workflows/build.yml#L7-L31).

Run these commands from the repository root to compile, install the checkout locally, and generate the project's own API documentation:

```bash
mvn compile
mvn install
mvn javadoc:javadoc
```

These are usage instructions, not commands executed during this documentation assignment. Installing runs the configured Maven lifecycle; see [Development](#chapter-12) before interpreting test or compatibility failures. Plugin configuration: [pom.xml:L39-88](../pom.xml#L39-L88), [pom.xml:L159-180](../pom.xml#L159-L180), [pom.xml:L318-365](../pom.xml#L318-L365).

After local installation, a consuming Maven project can declare this checkout's coordinates:

```xml
<dependency>
  <groupId>org.jsoup</groupId>
  <artifactId>jsoup</artifactId>
  <version>1.24.2-SNAPSHOT</version>
</dependency>
```

The version above is a development snapshot, not a claim that a public release or snapshot repository provides it. Source: [pom.xml:L6-8](../pom.xml#L6-L8).

<a id="section-1-2"></a>
## First local workflow

This complete example parses a string, selects a link, resolves its URL using the supplied base URI, changes its text, and serializes the body:

```java
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import org.jsoup.nodes.Element;

public class QuickStart {
    public static void main(String[] args) {
        Document doc = Jsoup.parse("<p><a href='/guide'>Guide</a></p>",
            "https://example.com/");
        Element link = doc.expectFirst("a[href]");
        String absoluteUrl = link.absUrl("href");
        link.text("Read the guide");
        System.out.println(absoluteUrl);
        System.out.println(doc.body().html());
    }
}
```

API evidence for the example: [src/main/java/org/jsoup/Jsoup.java:L36-38](../src/main/java/org/jsoup/Jsoup.java#L36-L38), [src/main/java/org/jsoup/nodes/Element.java:L611-619](../src/main/java/org/jsoup/nodes/Element.java#L611-L619), [src/main/java/org/jsoup/nodes/Node.java:L260-266](../src/main/java/org/jsoup/nodes/Node.java#L260-L266), [src/main/java/org/jsoup/nodes/Element.java:L1720-1730](../src/main/java/org/jsoup/nodes/Element.java#L1720-L1730), [src/main/java/org/jsoup/nodes/Document.java:L155-164](../src/main/java/org/jsoup/nodes/Document.java#L155-L164), [src/main/java/org/jsoup/nodes/Element.java:L2032-2037](../src/main/java/org/jsoup/nodes/Element.java#L2032-L2037). Parsing untrusted markup does **not** by itself apply a safety policy; see [Cleaning](#chapter-8).

<a id="chapter-2"></a>
# 2. Repository and architecture

<a id="section-2-1"></a>
## Analysis and reading plan

<analysis_results>

- Purpose: an in-process HTML/XML processing library with optional HTTP acquisition, DOM transformations, CSS/node queries, XPath interoperation, and safelist cleaning.
- Stack: Java production and example code, Java 11 overlays, Maven XML build configuration, YAML automation, JUnit tests, and HTML/XML test resources.
- Architecture: a public facade delegates to parser, connection, and cleaner subsystems; the mutable DOM is the common data model. This is not a microservice system.
- Boundaries: public packages are explicitly exported by the Java module descriptor. The internal package is deliberately unsupported and not exported. Helper code contains both supported utilities and package-private transport machinery.
- Data flow: strings or decoded bytes become parser tokens and then DOM nodes; selectors return node references; mutation changes the DOM; serializers produce text or markup. Cleaning creates a separate document. XPath conversion creates a separate W3C tree with source-node links.
- Learning path: local parsing, DOM operations, queries, HTTP sessions, safety, streaming, helper integration, then maintenance and public-interface reference.
- Evidence: Java declarations and coordinates were extracted with tree-sitter-java, with implementation and Javadoc reading for behavior. The supplied repository utility was called with max_depth=5; the accompanying JSON additionally lists files below that depth.
- Iteration: first generation; no previous quality reports or recommendations were supplied. No verification utility or test suite was invoked for this assignment.

</analysis_results>

The export boundary is in [src/main/java11/module-info.java:L1-12](../src/main/java11/module-info.java#L1-L12); facade delegation is in [src/main/java/org/jsoup/Jsoup.java:L36-123](../src/main/java/org/jsoup/Jsoup.java#L36-L123) and [src/main/java/org/jsoup/Jsoup.java:L346-355](../src/main/java/org/jsoup/Jsoup.java#L346-L355). Unsupported internals are identified in [src/main/java/org/jsoup/internal/package-info.java:L1-8](../src/main/java/org/jsoup/internal/package-info.java#L1-L8) and [src/main/java/org/jsoup/internal/SharedConstants.java:L3-7](../src/main/java/org/jsoup/internal/SharedConstants.java#L3-L7).

<a id="section-2-2"></a>
## Directory and configuration map

| Location | Responsibility |
|---|---|
| `src/main/java/org/jsoup` | Public facade, connection contracts, exceptions, and progress callback. |
| `src/main/java/org/jsoup/parser` | HTML/XML parsing, tokenization, tag metadata, positions, and incremental parsing. |
| `src/main/java/org/jsoup/nodes` | DOM, attributes, entities, ranges, and serialization. |
| `src/main/java/org/jsoup/select` | CSS parsing/evaluation, collections, visitors, and filters. |
| `src/main/java/org/jsoup/safety` | Safelist policy and cleaner. |
| `src/main/java/org/jsoup/helper` | HTTP implementation, byte loading, W3C conversion, regex, validation, authentication. |
| `src/main/java/org/jsoup/internal` | Unsupported shared implementation machinery. |
| `src/main/java/org/jsoup/examples` | Command-line examples, separately packaged. |
| `src/main/java11` | Java 11 HTTP transport and module metadata. |
| `src/test/java`, `src/test/java11` | Base and Java 11 tests. |
| `src/test/resources` | Parser, selector, and other test fixtures. |
| `.github` | CI, security scanning/fuzzing automation, dependency updates, and contributor guidance. |
| `pom.xml` | Dependencies, build profiles, jars, checks, publication, and signing. |
| `LICENSE`, `SECURITY.md`, `change-archive.txt` | License, security boundary/reporting policy, historical changes. |
| `.gitattributes`, `.gitignore` | Git file handling and ignored outputs. |
| `.opencode` | Generated documentation and analysis artifacts for this assignment, not a jsoup runtime module. |

The complete discovered file inventory is saved in `tmp/repository_structure.json` beside this document. Build/resource mapping: [pom.xml:L181-247](../pom.xml#L181-L247), [pom.xml:L376-389](../pom.xml#L376-L389), [pom.xml:L448-465](../pom.xml#L448-L465).

<a id="section-2-3"></a>
## Component relationships

This diagram summarizes dependencies rather than separate processes:

```plantuml
@startuml
component "Jsoup facade" as J
component "Connection / HTTP" as H
component "Parser" as P
component "DOM nodes" as D
component "Selectors / traversal" as S
component "Cleaner / Safelist" as C
component "W3CDom" as W
J --> H
J --> P
J --> C
H --> P
P --> D
D --> S
S --> D
C --> D
C --> S
W --> D
@enduml
```

Source dependencies: [src/main/java/org/jsoup/Jsoup.java:L3-10](../src/main/java/org/jsoup/Jsoup.java#L3-L10), [src/main/java/org/jsoup/parser/StreamParser.java:L3-12](../src/main/java/org/jsoup/parser/StreamParser.java#L3-L12), [src/main/java/org/jsoup/safety/Cleaner.java:L3-15](../src/main/java/org/jsoup/safety/Cleaner.java#L3-L15), [src/main/java/org/jsoup/helper/W3CDom.java:L1-609](../src/main/java/org/jsoup/helper/W3CDom.java#L1-L609). The reciprocal DOM/query dependency is intentional: element methods expose queries while evaluators consume DOM objects.

<a id="chapter-3"></a>
# 3. Jsoup facade

<a id="section-3-1"></a>
## Overview

The entry point is [src/main/java/org/jsoup/Jsoup.java:L1-437](../src/main/java/org/jsoup/Jsoup.java#L1-L437). It offers static parsing, connection/session creation, body-fragment parsing, cleaning, and validity checking. It has no application configuration object or persistent global document store.

<a id="section-3-2"></a>
## Architecture

The facade chooses the subsystem; supplied parser instances control HTML versus XML behavior:

```plantuml
@startuml
class Jsoup
class Parser
class DataUtil
class HttpConnection
class Cleaner
Jsoup ..> Parser : strings / fragments
Jsoup ..> DataUtil : files / streams
Jsoup ..> HttpConnection : connect / session
Jsoup ..> Cleaner : cleaning
@enduml
```

Evidence: [src/main/java/org/jsoup/Jsoup.java:L36-96](../src/main/java/org/jsoup/Jsoup.java#L36-L96), [src/main/java/org/jsoup/Jsoup.java:L136-187](../src/main/java/org/jsoup/Jsoup.java#L136-L187), [src/main/java/org/jsoup/Jsoup.java:L266-309](../src/main/java/org/jsoup/Jsoup.java#L266-L309), [src/main/java/org/jsoup/Jsoup.java:L346-410](../src/main/java/org/jsoup/Jsoup.java#L346-L410).

<a id="section-3-3"></a>
## Public API

| Interface family | Inputs and return |
|---|---|
| Parsing | String input, optional base URI and parser → document. File/Path overloads accept optional charset, base URI, and parser; stream overloads accept charset/base URI and optional parser. I/O-backed overloads declare IOException. |
| Body fragment | Body markup, optional base URI → document with fragment content in its body. |
| URL compatibility overload | URL and timeout milliseconds → fetched document; the source recommends the fluent connection interface instead. |
| Connection/session | URL string → configured connection; session factory → reusable connection settings and cookies. |
| Cleaning | Body markup, safelist, optional base URI and output settings → filtered body HTML string. |
| Validity | Body markup and safelist → boolean; not a replacement for normalization. |

Exact overloads and their parameter/return contracts are in the [Public interface reference](#chapter-13). Source: [src/main/java/org/jsoup/Jsoup.java:L1-437](../src/main/java/org/jsoup/Jsoup.java#L1-L437).

<a id="section-3-4"></a>
## Dependencies

Incoming: application code and examples. Outgoing: parser, nodes, helper loading/HTTP, and safety packages. The facade uses JDK I/O and URL types plus build-time nullness annotations; dependency scopes are specified in [pom.xml:L586-633](../pom.xml#L586-L633).

<a id="section-3-5"></a>
## Configuration

Supply a base URI whenever relative URL resolution matters. A charset argument of `null` requests detection on byte-backed inputs; this differs from supplying a pre-decoded string. To use XML, pass an explicit XML parser. Evidence: [src/main/java/org/jsoup/Jsoup.java:L40-66](../src/main/java/org/jsoup/Jsoup.java#L40-L66), [src/main/java/org/jsoup/Jsoup.java:L125-169](../src/main/java/org/jsoup/Jsoup.java#L125-L169), [src/main/java/org/jsoup/Jsoup.java:L255-285](../src/main/java/org/jsoup/Jsoup.java#L255-L285).

<a id="section-3-6"></a>
## Usage Examples

Parse a body fragment without fetching a URL, and parse XML without HTML tree balancing:

```java
org.jsoup.nodes.Document fragment =
    org.jsoup.Jsoup.parseBodyFragment("<em>Hello</em>");
org.jsoup.nodes.Document xml = org.jsoup.Jsoup.parse(
    "<Catalog><Item id='a'/></Catalog>",
    org.jsoup.parser.Parser.xmlParser());
```

Sources: [src/main/java/org/jsoup/Jsoup.java:L308-310](../src/main/java/org/jsoup/Jsoup.java#L308-L310), [src/main/java/org/jsoup/Jsoup.java:L64-66](../src/main/java/org/jsoup/Jsoup.java#L64-L66), [src/main/java/org/jsoup/parser/Parser.java:L396-398](../src/main/java/org/jsoup/parser/Parser.java#L396-L398). Continue with the parser chapter when you need diagnostics or custom tag handling.

<a id="chapter-4"></a>
# 4. HTML and XML parser

<a id="section-4-1"></a>
## Overview

[src/main/java/org/jsoup/parser/Parser.java:L1-399](../src/main/java/org/jsoup/parser/Parser.java#L1-L399) controls parsing configuration and collects diagnostics. HTML and XML use different tree builders. HTML tree construction contains insertion-mode states; XML uses a simpler stack-oriented builder. These are implementation subsystems, not plugins discovered from the environment. Evidence: [src/main/java/org/jsoup/parser/HtmlTreeBuilder.java:L1-1328](../src/main/java/org/jsoup/parser/HtmlTreeBuilder.java#L1-L1328), [src/main/java/org/jsoup/parser/HtmlTreeBuilderState.java:L1-1810](../src/main/java/org/jsoup/parser/HtmlTreeBuilderState.java#L1-L1810), [src/main/java/org/jsoup/parser/XmlTreeBuilder.java:L1-278](../src/main/java/org/jsoup/parser/XmlTreeBuilder.java#L1-L278).

<a id="section-4-2"></a>
## Architecture

Input is read, tokenized, and processed by a tree builder into nodes. A parser keeps a tree builder, settings, error list, tag set, position-tracking flag, and depth limit. The string and reader parse calls lock the instance; independent parser copies allow concurrent work. Evidence: [src/main/java/org/jsoup/parser/Parser.java:L28-96](../src/main/java/org/jsoup/parser/Parser.java#L28-L96), [src/main/java/org/jsoup/parser/TreeBuilder.java:L1-408](../src/main/java/org/jsoup/parser/TreeBuilder.java#L1-L408), [src/main/java/org/jsoup/parser/Tokeniser.java:L1-454](../src/main/java/org/jsoup/parser/Tokeniser.java#L1-L454), [src/main/java/org/jsoup/parser/CharacterReader.java:L1-768](../src/main/java/org/jsoup/parser/CharacterReader.java#L1-L768).

```plantuml
@startuml
participant Caller
participant Parser
participant TreeBuilder
participant CharacterReader
participant Tokeniser
participant Document
Caller -> Parser : parseInput(input, baseUri)
Parser -> TreeBuilder : parse(input, baseUri, parser)
TreeBuilder -> CharacterReader : initialize reader
TreeBuilder -> Tokeniser : read tokens
loop until input complete
  Tokeniser --> TreeBuilder : token
  TreeBuilder -> Document : build / adjust nodes
end
TreeBuilder --> Parser : document
Parser --> Caller : document
@enduml
```

The diagram abstracts token processing, not a promise of one DOM append per token. HTML recovery can adjust existing nodes. Implementation: [src/main/java/org/jsoup/parser/TreeBuilder.java:L1-408](../src/main/java/org/jsoup/parser/TreeBuilder.java#L1-L408), [src/main/java/org/jsoup/parser/HtmlTreeBuilder.java:L1-1328](../src/main/java/org/jsoup/parser/HtmlTreeBuilder.java#L1-L1328), [src/main/java/org/jsoup/parser/XmlTreeBuilder.java:L1-278](../src/main/java/org/jsoup/parser/XmlTreeBuilder.java#L1-L278).

<a id="section-4-3"></a>
## Public API

- Factories return HTML or XML parsers; input parsing returns a document, while fragment parsing returns a list of nodes, optionally using an element as context.
- Attribute parsing accepts a standalone attribute string and returns attributes according to current settings.
- Error tracking accepts the maximum recorded errors; zero disables tracking. Errors describe the last parse.
- Position tracking makes source ranges available on resulting nodes; it is off by default.
- Depth control requires a value of at least one. The parser Javadoc documents a default of 512 open elements and removal of new open elements when the limit is reached.
- Tag-set configuration copies the supplied tag set so parser discoveries do not modify the original.

Contracts: [src/main/java/org/jsoup/parser/Parser.java:L98-144](../src/main/java/org/jsoup/parser/Parser.java#L98-L144), [src/main/java/org/jsoup/parser/Parser.java:L155-265](../src/main/java/org/jsoup/parser/Parser.java#L155-L265). Supporting public models are [src/main/java/org/jsoup/parser/ParseSettings.java:L1-84](../src/main/java/org/jsoup/parser/ParseSettings.java#L1-L84), [src/main/java/org/jsoup/parser/ParseError.java:L1-63](../src/main/java/org/jsoup/parser/ParseError.java#L1-L63), [src/main/java/org/jsoup/parser/ParseErrorList.java:L1-50](../src/main/java/org/jsoup/parser/ParseErrorList.java#L1-L50), [src/main/java/org/jsoup/parser/Tag.java:L1-413](../src/main/java/org/jsoup/parser/Tag.java#L1-L413), and [src/main/java/org/jsoup/parser/TagSet.java:L1-313](../src/main/java/org/jsoup/parser/TagSet.java#L1-L313). Exact signatures, including entity unescaping and fragment utilities, appear in chapter 13.

<a id="section-4-4"></a>
## Dependencies

Incoming: facade, byte-loading helper, HTTP response parsing, and streaming. Outgoing: nodes, entities, internal reader/string helpers, validation, and JDK readers/locks. Token classes, tokenizer states, and tree-builder mechanics are implementation details; callers normally configure the parser rather than depending on them. Evidence: [src/main/java/org/jsoup/parser/Parser.java:L1-399](../src/main/java/org/jsoup/parser/Parser.java#L1-L399), [src/main/java/org/jsoup/parser/TreeBuilder.java:L1-408](../src/main/java/org/jsoup/parser/TreeBuilder.java#L1-L408), [src/main/java/org/jsoup/parser/TokeniserState.java:L1-1977](../src/main/java/org/jsoup/parser/TokeniserState.java#L1-L1977).

<a id="section-4-5"></a>
## Configuration

Use parse settings for tag/attribute case handling, not query-mode properties: parsing and query matching are separate concerns. Use tag sets for custom tag behavior; a callback can customize newly found tags. Parser copies carry configuration but start their own tree builder and error storage. Evidence: [src/main/java/org/jsoup/parser/Parser.java:L61-68](../src/main/java/org/jsoup/parser/Parser.java#L61-L68), [src/main/java/org/jsoup/parser/Parser.java:L202-265](../src/main/java/org/jsoup/parser/Parser.java#L202-L265), [src/main/java/org/jsoup/parser/TagSet.java:L213-219](../src/main/java/org/jsoup/parser/TagSet.java#L213-L219), [src/main/java/org/jsoup/parser/ParseSettings.java:L1-84](../src/main/java/org/jsoup/parser/ParseSettings.java#L1-L84).

<a id="section-4-6"></a>
## Usage Examples

Collect a bounded list of parse errors and enable source positions for debugging:

```java
org.jsoup.parser.Parser parser = org.jsoup.parser.Parser.htmlParser()
    .setTrackErrors(20)
    .setTrackPosition(true)
    .setMaxDepth(512);
org.jsoup.nodes.Document doc = parser.parseInput(
    "<p><b>example</p>", "https://example.com/");
System.out.println(parser.getErrors());
System.out.println(doc.expectFirst("p").sourceRange());
```

Sources: [src/main/java/org/jsoup/parser/Parser.java:L387-389](../src/main/java/org/jsoup/parser/Parser.java#L387-L389), [src/main/java/org/jsoup/parser/Parser.java:L168-171](../src/main/java/org/jsoup/parser/Parser.java#L168-L171), [src/main/java/org/jsoup/parser/Parser.java:L197-200](../src/main/java/org/jsoup/parser/Parser.java#L197-L200), [src/main/java/org/jsoup/parser/Parser.java:L227-231](../src/main/java/org/jsoup/parser/Parser.java#L227-L231), [src/main/java/org/jsoup/parser/Parser.java:L77-79](../src/main/java/org/jsoup/parser/Parser.java#L77-L79), [src/main/java/org/jsoup/nodes/Node.java:L955-957](../src/main/java/org/jsoup/nodes/Node.java#L955-L957), [src/main/java/org/jsoup/nodes/Element.java:L611-619](../src/main/java/org/jsoup/nodes/Element.java#L611-L619). HTML recovery means malformed input can still produce a document; inspect tracked diagnostics rather than treating parsing as strict validation.

<a id="chapter-5"></a>
# 5. DOM, attributes, and serialization

<a id="section-5-1"></a>
## Overview

The mutable tree is built around [src/main/java/org/jsoup/nodes/Node.java:L1-1097](../src/main/java/org/jsoup/nodes/Node.java#L1-L1097), [src/main/java/org/jsoup/nodes/Element.java:L1-2205](../src/main/java/org/jsoup/nodes/Element.java#L1-L2205), and [src/main/java/org/jsoup/nodes/Document.java:L1-595](../src/main/java/org/jsoup/nodes/Document.java#L1-L595). Attribute storage is represented by [src/main/java/org/jsoup/nodes/Attributes.java:L1-779](../src/main/java/org/jsoup/nodes/Attributes.java#L1-L779) and [src/main/java/org/jsoup/nodes/Attribute.java:L1-325](../src/main/java/org/jsoup/nodes/Attribute.java#L1-L325). Leaf types distinguish text, comments, raw data, CDATA, declarations, processing instructions, and document types; see the full type list in chapter 13.

<a id="section-5-2"></a>
## Architecture

Parent links and sibling indices live on the node model; elements own child nodes, tag metadata, and attributes. A document extends an element, adding document-level behavior and output settings. This diagram is the in-memory entity model, not a relational database schema:

```plantuml
@startuml
entity Node {
  parentNode
  siblingIndex
}
entity Element {
  tag
  childNodes
  attributes
}
entity Document {
  outputSettings
}
entity Attributes
entity Attribute {
  key
  value
}
Node <|-- Element
Element <|-- Document
Element "1" o-- "0..*" Node : children
Element "1" o-- "0..1" Attributes
Attributes "1" o-- "0..*" Attribute
Node "0..*" --> "0..1" Element : parent
@enduml
```

Evidence: [src/main/java/org/jsoup/nodes/Node.java:L21-35](../src/main/java/org/jsoup/nodes/Node.java#L21-L35), [src/main/java/org/jsoup/nodes/Element.java:L56-120](../src/main/java/org/jsoup/nodes/Element.java#L56-L120), [src/main/java/org/jsoup/nodes/Document.java:L26-60](../src/main/java/org/jsoup/nodes/Document.java#L26-L60), [src/main/java/org/jsoup/nodes/Attributes.java:L1-779](../src/main/java/org/jsoup/nodes/Attributes.java#L1-L779), [src/main/java/org/jsoup/nodes/Attribute.java:L1-325](../src/main/java/org/jsoup/nodes/Attribute.java#L1-L325). Attribute entries expose a view on parent storage; the diagram does not imply an SQL table or one persistent Java attribute object per stored entry.

<a id="section-5-3"></a>
## Public API

| Area | Main operations and results |
|---|---|
| Navigation | Parent/children/siblings, document ownership, and typed node streams; nullable relationships are annotated in source. |
| Mutation | Set attributes/text/HTML, append/prepend/insert, remove/replace/unwrap, copy, and clone. Many mutators return the receiver for chaining. |
| Content extraction | Normalized text, own text, whole text, inner HTML, outer HTML, node values, and data. |
| URLs | Resolve an attribute against the node's base URI; an unresolved or absent attribute returns an empty string. |
| Serialization | Return markup strings or write to an Appendable; configure document output settings. |
| Source locations | Node, end-tag, and attribute ranges when parsing tracked positions. |
| Forms | Associated controls, copied form data, and a prepared submission connection. |

Sources: [src/main/java/org/jsoup/nodes/Node.java:L1-1097](../src/main/java/org/jsoup/nodes/Node.java#L1-L1097), [src/main/java/org/jsoup/nodes/Element.java:L1-2205](../src/main/java/org/jsoup/nodes/Element.java#L1-L2205), [src/main/java/org/jsoup/nodes/Range.java:L1-538](../src/main/java/org/jsoup/nodes/Range.java#L1-L538), [src/main/java/org/jsoup/nodes/FormElement.java:L38-118](../src/main/java/org/jsoup/nodes/FormElement.java#L38-L118). The reference catalogs declared signatures, parameters, returns, and source contracts, including the less commonly used leaf-node APIs and entity utilities.

<a id="section-5-4"></a>
## Dependencies

Incoming: every processing subsystem. Outgoing: parser tag/fragment functionality, selection/traversal, entity utilities, internal string/printing helpers, and JDK collections/streams. DOM mutability is shared by queries: selecting nodes does not create independent copies. The separate cleaner output and W3C conversion are exceptions discussed in their chapters. Evidence: [src/main/java/org/jsoup/nodes/Element.java:L1-2205](../src/main/java/org/jsoup/nodes/Element.java#L1-L2205), [src/main/java/org/jsoup/nodes/Node.java:L1-1097](../src/main/java/org/jsoup/nodes/Node.java#L1-L1097), [src/main/java/org/jsoup/safety/Cleaner.java:L55-70](../src/main/java/org/jsoup/safety/Cleaner.java#L55-L70), [src/main/java/org/jsoup/helper/W3CDom.java:L179-219](../src/main/java/org/jsoup/helper/W3CDom.java#L179-L219).

<a id="section-5-5"></a>
## Configuration

Output defaults are UTF-8, HTML syntax, base entity escaping, pretty printing enabled, outline disabled, one-space indentation, and maximum padding width 30. XML output syntax switches escape mode to XHTML unless changed afterward. Input parsing and output syntax are separate choices. Evidence: [src/main/java/org/jsoup/nodes/Document.java:L335-435](../src/main/java/org/jsoup/nodes/Document.java#L335-L435).

Changing output settings controls serialization, not the original source bytes. Position tracking preserves input coordinates; it is not an edit-history system. Evidence: [src/main/java/org/jsoup/nodes/Node.java:L955-957](../src/main/java/org/jsoup/nodes/Node.java#L955-L957), [src/main/java/org/jsoup/parser/Parser.java:L182-200](../src/main/java/org/jsoup/parser/Parser.java#L182-L200).

<a id="section-5-6"></a>
## Usage Examples

Construct a small tree and request compact output:

```java
org.jsoup.nodes.Document doc =
    org.jsoup.nodes.Document.createShell("https://example.com/");
doc.body().appendElement("p").attr("class", "notice").text("A < B");
doc.outputSettings().prettyPrint(false);
String html = doc.body().html();
```

Sources: [src/main/java/org/jsoup/nodes/Document.java:L65-74](../src/main/java/org/jsoup/nodes/Document.java#L65-L74), [src/main/java/org/jsoup/nodes/Document.java:L155-164](../src/main/java/org/jsoup/nodes/Document.java#L155-L164), [src/main/java/org/jsoup/nodes/Element.java:L923-925](../src/main/java/org/jsoup/nodes/Element.java#L923-L925), [src/main/java/org/jsoup/nodes/Element.java:L285-288](../src/main/java/org/jsoup/nodes/Element.java#L285-L288), [src/main/java/org/jsoup/nodes/Element.java:L1720-1730](../src/main/java/org/jsoup/nodes/Element.java#L1720-L1730), [src/main/java/org/jsoup/nodes/Document.java:L534-536](../src/main/java/org/jsoup/nodes/Document.java#L534-L536), [src/main/java/org/jsoup/nodes/Document.java:L451-454](../src/main/java/org/jsoup/nodes/Document.java#L451-L454), [src/main/java/org/jsoup/nodes/Element.java:L2032-2037](../src/main/java/org/jsoup/nodes/Element.java#L2032-L2037). Text setters create text content rather than treating the supplied string as markup.

Prepare, but do not execute, a form submission:

```java
org.jsoup.nodes.Document doc = org.jsoup.Jsoup.parse(
    "<form action='/search'><input name='q' value='jsoup'></form>",
    "https://example.com/");
org.jsoup.nodes.FormElement form =
    (org.jsoup.nodes.FormElement) doc.expectFirst("form");
org.jsoup.Connection request = form.submit();
```

The prepared request inherits a document's connection/session when available. Named, enabled controls are collected; checked-state and selected-option handling are implemented explicitly. Source: [src/main/java/org/jsoup/nodes/FormElement.java:L90-155](../src/main/java/org/jsoup/nodes/FormElement.java#L90-L155), [src/main/java/org/jsoup/Jsoup.java:L36-38](../src/main/java/org/jsoup/Jsoup.java#L36-L38), [src/main/java/org/jsoup/nodes/Element.java:L611-619](../src/main/java/org/jsoup/nodes/Element.java#L611-L619).

<a id="chapter-6"></a>
# 6. CSS selection, node queries, and traversal

<a id="section-6-1"></a>
## Overview

CSS selection is exposed on elements and through [src/main/java/org/jsoup/select/Selector.java:L1-483](../src/main/java/org/jsoup/select/Selector.java#L1-L483). Query compilation creates [src/main/java/org/jsoup/select/Evaluator.java:L1-1240](../src/main/java/org/jsoup/select/Evaluator.java#L1-L1240) trees; results use [src/main/java/org/jsoup/select/Elements.java:L1-804](../src/main/java/org/jsoup/select/Elements.java#L1-L804) or typed [src/main/java/org/jsoup/select/Nodes.java:L1-345](../src/main/java/org/jsoup/select/Nodes.java#L1-L345) collections. Visitors and filters provide explicit traversal without writing recursive application code.

<a id="section-6-2"></a>
## Architecture

```plantuml
@startuml
class Selector
class QueryParser
class Evaluator
class Collector
class Element
class Elements
Selector ..> QueryParser : compile string
QueryParser --> Evaluator : creates tree
Selector ..> Collector
Collector ..> Evaluator : matching
Collector ..> Element : traverse tree
Collector --> Elements : collect references
@enduml
```

String queries select the current query mode, compile, and collect. Check mode can additionally compare Web results. Supplied evaluators retain their compiled behavior instead of being recompiled for each call. Sources: [src/main/java/org/jsoup/select/Selector.java:L276-364](../src/main/java/org/jsoup/select/Selector.java#L276-L364), [src/main/java/org/jsoup/select/QueryParser.java:L1-776](../src/main/java/org/jsoup/select/QueryParser.java#L1-L776), [src/main/java/org/jsoup/select/Collector.java:L1-107](../src/main/java/org/jsoup/select/Collector.java#L1-L107), [src/main/java/org/jsoup/select/QueryCompat.java:L18-77](../src/main/java/org/jsoup/select/QueryCompat.java#L18-L77).

<a id="section-6-3"></a>
## Public API

- Element queries return collections, a nullable first match, a required match that throws if absent, or streams.
- Node queries can select text/comments/data/CDATA/processing instructions and optionally constrain the result type.
- Compile a selector once and supply the evaluator for repeated use. Custom evaluators implement the evaluator matching contract.
- Visitor callbacks receive a node and depth on entry/exit. Filter callbacks can continue, skip children, skip the entire node, remove, or stop.
- XPath is also available on elements but uses W3C conversion rather than CSS evaluators; see [Helpers](#chapter-10).

Sources: [src/main/java/org/jsoup/nodes/Element.java:L500-720](../src/main/java/org/jsoup/nodes/Element.java#L500-L720), [src/main/java/org/jsoup/nodes/Element.java:L780-815](../src/main/java/org/jsoup/nodes/Element.java#L780-L815), [src/main/java/org/jsoup/select/Selector.java:L1-483](../src/main/java/org/jsoup/select/Selector.java#L1-L483), [src/main/java/org/jsoup/select/Evaluator.java:L1-1240](../src/main/java/org/jsoup/select/Evaluator.java#L1-L1240), [src/main/java/org/jsoup/select/NodeVisitor.java:L1-75](../src/main/java/org/jsoup/select/NodeVisitor.java#L1-L75), [src/main/java/org/jsoup/select/NodeFilter.java:L1-69](../src/main/java/org/jsoup/select/NodeFilter.java#L1-L69).

Selector families include tag, ID/class/attribute matching, descendant/child/sibling combinators, logical selectors, structural selectors, text/regex predicates, and node pseudo-selectors. The authoritative syntax table and Java-string escaping rules are in [src/main/java/org/jsoup/select/Selector.java:L40-189](../src/main/java/org/jsoup/select/Selector.java#L40-L189).

<a id="section-6-4"></a>
## Dependencies

Incoming: element convenience methods, cleaner traversal, streaming queries, and applications. Outgoing: nodes, token-queue utilities, regex abstraction, validation, and internal query-scope/case handling. Legacy query parsing and compatibility comparison are migration internals, not user extension APIs. Evidence: [src/main/java/org/jsoup/select/Selector.java:L3-12](../src/main/java/org/jsoup/select/Selector.java#L3-L12), [src/main/java/org/jsoup/select/QueryParser.java:L1-776](../src/main/java/org/jsoup/select/QueryParser.java#L1-L776), [src/main/java/org/jsoup/select/LegacyQueryParser.java:L1-101](../src/main/java/org/jsoup/select/LegacyQueryParser.java#L1-L101), [src/main/java/org/jsoup/select/QueryCompat.java:L1-108](../src/main/java/org/jsoup/select/QueryCompat.java#L1-L108).

<a id="section-6-5"></a>
## Configuration

The `jsoup.queryMode` JVM property accepts `legacy`, `web`, or `check`, case-insensitively. This checkout defaults to `legacy`; invalid values throw. In Web mode, element query results exclude the starting element, ancestor relationships can extend outside the result subtree, XML/foreign names match exactly, and `~=` means a whitespace-separated token instead of a regex. Prefer `:matchesAttr` for attribute regexes across modes. Sources: [src/main/java/org/jsoup/internal/QueryMode.java:L17-27](../src/main/java/org/jsoup/internal/QueryMode.java#L17-L27), [src/main/java/org/jsoup/select/Selector.java:L193-263](../src/main/java/org/jsoup/select/Selector.java#L193-L263).

Check mode returns legacy results and reports differences to stderr for supported string queries. It does not check all streams, node queries, supplied evaluators, or convenience finders, and doubles supported query work. Source: [src/main/java/org/jsoup/select/Selector.java:L224-235](../src/main/java/org/jsoup/select/Selector.java#L224-L235). The source describes later version migration plans; those are not treated here as behavior already active in this snapshot.

<a id="section-6-6"></a>
## Usage Examples

Select links and direct text nodes, then reuse a compiled query:

```java
org.jsoup.nodes.Document doc = org.jsoup.Jsoup.parse(
    "<article><p>Hello <b>jsoup</b></p><a href='/docs'>Docs</a></article>");
org.jsoup.select.Elements links = doc.select("article a[href]");
org.jsoup.select.Nodes<org.jsoup.nodes.TextNode> text =
    doc.selectNodes("p > ::text", org.jsoup.nodes.TextNode.class);
org.jsoup.select.Evaluator query =
    org.jsoup.select.Selector.evaluatorOf("a[href]");
org.jsoup.select.Elements again = doc.select(query);
```

Sources: [src/main/java/org/jsoup/Jsoup.java:L77-79](../src/main/java/org/jsoup/Jsoup.java#L77-L79), [src/main/java/org/jsoup/nodes/Element.java:L525-527](../src/main/java/org/jsoup/nodes/Element.java#L525-L527), [src/main/java/org/jsoup/nodes/Element.java:L675-678](../src/main/java/org/jsoup/nodes/Element.java#L675-L678), [src/main/java/org/jsoup/select/Selector.java:L466-468](../src/main/java/org/jsoup/select/Selector.java#L466-L468), [src/main/java/org/jsoup/nodes/Element.java:L537-539](../src/main/java/org/jsoup/nodes/Element.java#L537-L539).

Inspect traversal using a visitor lambda; its single abstract callback is the entry visit:

```java
doc.traverse((node, depth) ->
    System.out.println(depth + ": " + node.nodeName()));
```

Sources: [src/main/java/org/jsoup/nodes/Element.java:L2134-2137](../src/main/java/org/jsoup/nodes/Element.java#L2134-L2137), [src/main/java/org/jsoup/select/NodeVisitor.java:L1-75](../src/main/java/org/jsoup/select/NodeVisitor.java#L1-L75), [src/main/java/org/jsoup/nodes/Node.java:L42-42](../src/main/java/org/jsoup/nodes/Node.java#L42-L42). Structural mutations to the current node are supported on entry, not exit; obey the documented traversal contract rather than assuming arbitrary concurrent edits are supported. Source: [src/main/java/org/jsoup/select/NodeTraversor.java:L8-17](../src/main/java/org/jsoup/select/NodeTraversor.java#L8-L17).

<a id="chapter-7"></a>
# 7. HTTP connections and sessions

<a id="section-7-1"></a>
## Overview

[src/main/java/org/jsoup/Connection.java:L1-1107](../src/main/java/org/jsoup/Connection.java#L1-L1107) is the public fluent HTTP contract. [src/main/java/org/jsoup/helper/HttpConnection.java:L1-1473](../src/main/java/org/jsoup/helper/HttpConnection.java#L1-L1473) implements request settings, sessions/cookies, redirects, validation, response consumption, and parsing. This is an outbound HTTP/HTTPS client, not a hosted API.

<a id="section-7-2"></a>
## Architecture

The response pipeline below includes the actual dispatch decision and validation order:

```plantuml
@startuml
start
:Validate HTTP/HTTPS URL and request body;
:Prepare query or body encoding;
if (HttpClient available and enabled\nand transport settings compatible?) then (yes)
  :Use Java 11 HttpClient executor;
else (no)
  :Use URLConnection executor;
endif
:Execute request;
if (Followable redirect?) then (yes)
  :Adjust method/body if required;
  :Remove sensitive headers on origin change;
  :Execute redirected request;
else (no)
  :Check HTTP status and content type;
  :Choose XML parser if applicable\nand no explicit parser was supplied;
  :Decode supported compression;
  :Expose bounded response stream;
endif
stop
@enduml
```

Dispatch also falls back if client construction fails, if a socket factory is configured, or for SOCKS proxy requests. Evidence: [src/main/java/org/jsoup/helper/RequestDispatch.java:L12-51](../src/main/java/org/jsoup/helper/RequestDispatch.java#L12-L51), [src/main/java/org/jsoup/helper/HttpConnection.java:L903-1006](../src/main/java/org/jsoup/helper/HttpConnection.java#L903-L1006). Transport implementations: [src/main/java/org/jsoup/helper/UrlConnectionExecutor.java:L1-130](../src/main/java/org/jsoup/helper/UrlConnectionExecutor.java#L1-L130), [src/main/java11/org/jsoup/helper/HttpClientExecutor.java:L1-241](../src/main/java11/org/jsoup/helper/HttpClientExecutor.java#L1-L241).

<a id="section-7-3"></a>
## Public API

| Operation group | Parameters / result |
|---|---|
| Session and request | New request from session; URL, proxy, headers/cookies, timeout, size cap, redirects, user agent/referrer → fluent connection. |
| Request body | Form key-values, file upload streams/content types, raw string body, or raw input stream → fluent connection. |
| Execution | GET/POST → parsed document; explicit method then execute → response; I/O failures declare IOException. |
| Response metadata | Status code/message, charset, content type, URL, headers/cookies → metadata. |
| Response content | Parse → document; stream parser → incremental parser; read body/string/bytes or raw buffered stream. |
| Policy and callbacks | Ignore HTTP/content-type errors, SSL context, authenticator, progress callback → configured connection. |

Exact nested request/response/key-value contracts and enum methods are in chapter 13. Source: [src/main/java/org/jsoup/Connection.java:L1-1107](../src/main/java/org/jsoup/Connection.java#L1-L1107).

Response consumption has state: parsing and raw-stream access normally consume the body; buffering supports repeat access, but retaining bytes increases memory use. Read truncation status after consumption when the configured maximum body size matters. Sources: [src/main/java/org/jsoup/Connection.java:L944-1039](../src/main/java/org/jsoup/Connection.java#L944-L1039), [src/main/java/org/jsoup/helper/HttpConnection.java:L1035-1163](../src/main/java/org/jsoup/helper/HttpConnection.java#L1035-L1163).

<a id="section-7-4"></a>
## Dependencies

Incoming: facade, applications, form submission. Outgoing: parser/byte loader, cookies, URL construction, transport executors, authentication, internal controllable streams, and JDK networking/TLS. Java 11 transport is shipped as a multi-release overlay; it is not available in the Java 8-only build. Sources: [pom.xml:L500-513](../pom.xml#L500-L513), [src/main/java11/module-info.java:L9-11](../src/main/java11/module-info.java#L9-L11), [src/main/java/org/jsoup/helper/HttpConnection.java:L1-1473](../src/main/java/org/jsoup/helper/HttpConnection.java#L1-L1473).

<a id="section-7-5"></a>
## Configuration

Request defaults in this checkout are GET, a 30,000 ms timeout, a 2 MiB maximum body, redirects enabled, HTML parser, gzip acceptance, and an in-memory cookie manager. Copies retain settings and share the cookie manager but do **not** copy request data or body. Evidence: [src/main/java/org/jsoup/helper/HttpConnection.java:L635-666](../src/main/java/org/jsoup/helper/HttpConnection.java#L635-L666).

Set `-Djsoup.useHttpClient=false` to choose the URLConnection transport. Create one new request per concurrent operation; do not share an executing request. Sessions may be shared as described by the facade. TLS customization uses the supplied SSL context rather than a documented global trust-disable flag. Sources: [src/main/java/org/jsoup/helper/RequestDispatch.java:L33-50](../src/main/java/org/jsoup/helper/RequestDispatch.java#L33-L50), [src/main/java/org/jsoup/Jsoup.java:L98-123](../src/main/java/org/jsoup/Jsoup.java#L98-L123), [src/main/java/org/jsoup/Connection.java:L213-224](../src/main/java/org/jsoup/Connection.java#L213-L224).

For uploads/raw streams, redirects that require resending streamed content fail rather than replaying a consumed stream. Disable automatic redirects and provide a fresh stream when handling these cases yourself. Cross-origin redirects remove sensitive authorization/cookie headers and explicit request cookies. Source: [src/main/java/org/jsoup/helper/HttpConnection.java:L928-953](../src/main/java/org/jsoup/helper/HttpConnection.java#L928-L953).

<a id="section-7-6"></a>
## Usage Examples

Create a session, fetch a page, and inspect explicit response metadata. These examples perform external network access when run:

```java
org.jsoup.Connection session = org.jsoup.Jsoup.newSession()
    .userAgent("ExampleReader")
    .timeout(20000);
org.jsoup.nodes.Document page =
    session.newRequest("https://example.com/").get();
org.jsoup.Connection.Response response =
    session.newRequest("https://example.com/").execute();
int status = response.statusCode();
org.jsoup.nodes.Document parsed = response.parse();
```

Sources: [src/main/java/org/jsoup/Jsoup.java:L121-123](../src/main/java/org/jsoup/Jsoup.java#L121-L123), [src/main/java/org/jsoup/Connection.java:L96-98](../src/main/java/org/jsoup/Connection.java#L96-L98), [src/main/java/org/jsoup/Connection.java:L146-146](../src/main/java/org/jsoup/Connection.java#L146-L146), [src/main/java/org/jsoup/Connection.java:L160-160](../src/main/java/org/jsoup/Connection.java#L160-L160), [src/main/java/org/jsoup/Connection.java:L464-464](../src/main/java/org/jsoup/Connection.java#L464-L464), [src/main/java/org/jsoup/Connection.java:L486-486](../src/main/java/org/jsoup/Connection.java#L486-L486), [src/main/java/org/jsoup/Connection.java:L917-917](../src/main/java/org/jsoup/Connection.java#L917-L917), [src/main/java/org/jsoup/Connection.java:L952-952](../src/main/java/org/jsoup/Connection.java#L952-L952). Store per-request data on each new request; use session settings for shared policy.

<a id="chapter-8"></a>
# 8. Safelist cleaning

<a id="section-8-1"></a>
## Overview

[src/main/java/org/jsoup/safety/Cleaner.java:L1-247](../src/main/java/org/jsoup/safety/Cleaner.java#L1-L247) filters parsed body content through [src/main/java/org/jsoup/safety/Safelist.java:L1-695](../src/main/java/org/jsoup/safety/Safelist.java#L1-L695). Cleaning creates a new document and leaves the original unchanged. Presets cover no tags, simple text markup, basic markup, basic markup with images, and relaxed markup. Custom policies require deliberate review; permissive changes can invalidate the intended safety boundary.

<a id="section-8-2"></a>
## Architecture

The cleaner traverses source nodes, creates allowed destination elements, filters attributes/protocols, copies safe text/data, and applies enforced attributes:

```plantuml
@startuml
participant Caller
participant Cleaner
participant Safelist
participant "Dirty DOM" as Dirty
participant "Clean DOM" as Clean
Caller -> Cleaner : clean(dirty)
Cleaner -> Clean : createShell(baseUri)
loop traverse dirty body
  Cleaner -> Dirty : inspect node / attributes
  Cleaner -> Safelist : isSafeTag / isSafeAttribute
  Safelist --> Cleaner : allow / reject
  Cleaner -> Clean : copy permitted content
end
Cleaner -> Clean : clone output settings
Cleaner --> Caller : new clean document
@enduml
```

Evidence: [src/main/java/org/jsoup/safety/Cleaner.java:L55-70](../src/main/java/org/jsoup/safety/Cleaner.java#L55-L70), [src/main/java/org/jsoup/safety/Cleaner.java:L135-234](../src/main/java/org/jsoup/safety/Cleaner.java#L135-L234).

<a id="section-8-3"></a>
## Public API

- Cleaner constructor accepts a policy; cleaning accepts a dirty document and returns a new document.
- Document/body validity methods return booleans. They do not normalize the input and must not replace cleaning before storage/display.
- Safelist presets return policy instances. Add/remove tags, attributes, enforced attributes, and allowed protocols using fluent methods.
- Relative-link preservation controls serialization of accepted URLs, not whether arbitrary protocols are safe.
- Tag and attribute tests can be overridden through the public policy type.

Sources: [src/main/java/org/jsoup/safety/Cleaner.java:L46-133](../src/main/java/org/jsoup/safety/Cleaner.java#L46-L133), [src/main/java/org/jsoup/safety/Safelist.java:L1-695](../src/main/java/org/jsoup/safety/Safelist.java#L1-L695), [src/main/java/org/jsoup/Jsoup.java:L413-437](../src/main/java/org/jsoup/Jsoup.java#L413-L437). Exact public signatures and argument contracts appear in chapter 13.

<a id="section-8-4"></a>
## Dependencies

Incoming: facade and direct callers. Outgoing: parser/DOM, traversal visitor, safelist policy and URL handling. There is no remote policy service or environment-loaded rules file. Evidence: [src/main/java/org/jsoup/safety/Cleaner.java:L3-21](../src/main/java/org/jsoup/safety/Cleaner.java#L3-L21), [src/main/java/org/jsoup/safety/Safelist.java:L1-695](../src/main/java/org/jsoup/safety/Safelist.java#L1-L695).

<a id="section-8-5"></a>
## Configuration

Configure the policy before sharing a cleaner across threads. The cleaner keeps the supplied safelist directly; subsequent policy mutation affects subsequent clean calls. Copy an existing safelist to derive a variant. Source: [src/main/java/org/jsoup/safety/Cleaner.java:L23-53](../src/main/java/org/jsoup/safety/Cleaner.java#L23-L53), [src/main/java/org/jsoup/safety/Safelist.java:L229-246](../src/main/java/org/jsoup/safety/Safelist.java#L229-L246).

The facade's clean methods treat input as body markup and return body HTML, not plain text. Even the no-tags policy returns escaped HTML. Supply a trustworthy base URI when resolving relative URLs; preserving relative links still requires protocol checks. Sources: [src/main/java/org/jsoup/Jsoup.java:L335-410](../src/main/java/org/jsoup/Jsoup.java#L335-L410), [src/main/java/org/jsoup/safety/Safelist.java:L418-471](../src/main/java/org/jsoup/safety/Safelist.java#L418-L471).

<a id="section-8-6"></a>
## Usage Examples

Use a preset policy to normalize untrusted markup. Keep validity checking separate from the value used later:

```java
org.jsoup.safety.Safelist policy = org.jsoup.safety.Safelist.basic();
String dirty = "<p>Hello <script>alert(1)</script><b>reader</b></p>";
boolean valid = org.jsoup.Jsoup.isValid(dirty, policy);
String safeHtml = org.jsoup.Jsoup.clean(
    dirty, "https://example.com/", policy);
```

Sources: [src/main/java/org/jsoup/safety/Safelist.java:L134-152](../src/main/java/org/jsoup/safety/Safelist.java#L134-L152), [src/main/java/org/jsoup/Jsoup.java:L434-436](../src/main/java/org/jsoup/Jsoup.java#L434-L436), [src/main/java/org/jsoup/Jsoup.java:L346-355](../src/main/java/org/jsoup/Jsoup.java#L346-L355). Use the cleaned value irrespective of the validity boolean. Head content is not preserved by ordinary body cleaning; this is not a full-document passthrough sanitizer.

<a id="chapter-9"></a>
# 9. Incremental StreamParser

<a id="section-9-1"></a>
## Overview

[src/main/java/org/jsoup/parser/StreamParser.java:L1-451](../src/main/java/org/jsoup/parser/StreamParser.java#L1-L451) provides progressive DOM parsing. Elements are emitted once ready, with their children complete; children are emitted before parents. You can remove processed nodes to avoid retaining the whole DOM. Streaming alone does not guarantee bounded memory if you keep all parsed nodes attached.

<a id="section-9-2"></a>
## Architecture

```plantuml
@startuml
participant Consumer
participant StreamParser
participant TreeBuilder
participant "Element iterator" as Iterator
Consumer -> StreamParser : parse(reader, baseUri)
StreamParser -> TreeBuilder : initialize independent builder
Consumer -> StreamParser : selectNext / stream consumption
StreamParser -> Iterator : request ready element
Iterator -> TreeBuilder : advance parsing
TreeBuilder -> Iterator : node completion callbacks
Iterator --> Consumer : completed element
Consumer -> Consumer : extract data, optionally remove node
Consumer -> StreamParser : close
StreamParser -> TreeBuilder : close input and parser resources
@enduml
```

Evidence: [src/main/java/org/jsoup/parser/StreamParser.java:L30-88](../src/main/java/org/jsoup/parser/StreamParser.java#L30-L88), [src/main/java/org/jsoup/parser/StreamParser.java:L128-177](../src/main/java/org/jsoup/parser/StreamParser.java#L128-L177), [src/main/java/org/jsoup/parser/StreamParser.java:L313-451](../src/main/java/org/jsoup/parser/StreamParser.java#L313-L451).

<a id="section-9-3"></a>
## Public API

Constructor: configured base parser → new streamer with its own tree builder. Input setup accepts string/reader plus base URI, or fragment input plus optional context. Setup is lazy; consuming operations advance input.

Stream/iterator operations expose ready elements. First/next match methods accept selectors or evaluators and return a nullable match; expectation variants throw on no match. Current-document access returns a partial document; completion returns a completed document or fragment nodes. Stop flags the iterator to stop; close releases resources. I/O-backed stream/iterator consumption can throw unchecked I/O errors; matching/completion methods declare IOException. Sources: [src/main/java/org/jsoup/parser/StreamParser.java:L66-323](../src/main/java/org/jsoup/parser/StreamParser.java#L66-L323).

<a id="section-9-4"></a>
## Dependencies

Incoming: applications, file stream helper, HTTP responses. Outgoing: parser configuration/tree builder, DOM and evaluator machinery. File and response factories are [src/main/java/org/jsoup/helper/DataUtil.java:L139-151](../src/main/java/org/jsoup/helper/DataUtil.java#L139-L151) and [src/main/java/org/jsoup/Connection.java:L1037-1039](../src/main/java/org/jsoup/Connection.java#L1037-L1039).

<a id="section-9-5"></a>
## Configuration

A streamer is reusable but not thread-safe for concurrent inputs. Fully consuming input closes its reader; use try-with-resources when stopping early. Current document contents are incomplete until completion. Selectors requiring knowledge of later siblings, such as last/only-child predicates and their negations, require completing the parse first. Source: [src/main/java/org/jsoup/parser/StreamParser.java:L30-57](../src/main/java/org/jsoup/parser/StreamParser.java#L30-L57).

<a id="section-9-6"></a>
## Usage Examples

Extract and discard completed records from an input string. For a large input, use a reader or the file/HTTP factory instead:

```java
try (org.jsoup.parser.StreamParser stream =
         new org.jsoup.parser.StreamParser(org.jsoup.parser.Parser.htmlParser())) {
    stream.parse("<section><article>A</article><article>B</article></section>",
        "https://example.com/");
    org.jsoup.nodes.Element article;
    while ((article = stream.selectNext("article")) != null) {
        System.out.println(article.text());
        article.remove();
    }
}
```

Sources: [src/main/java/org/jsoup/parser/StreamParser.java:L71-75](../src/main/java/org/jsoup/parser/StreamParser.java#L71-L75), [src/main/java/org/jsoup/parser/StreamParser.java:L97-99](../src/main/java/org/jsoup/parser/StreamParser.java#L97-L99), [src/main/java/org/jsoup/parser/StreamParser.java:L283-285](../src/main/java/org/jsoup/parser/StreamParser.java#L283-L285), [src/main/java/org/jsoup/parser/StreamParser.java:L173-177](../src/main/java/org/jsoup/parser/StreamParser.java#L173-L177), [src/main/java/org/jsoup/parser/Parser.java:L387-389](../src/main/java/org/jsoup/parser/Parser.java#L387-L389), [src/main/java/org/jsoup/nodes/Element.java:L1557-1561](../src/main/java/org/jsoup/nodes/Element.java#L1557-L1561), [src/main/java/org/jsoup/nodes/Node.java:L381-384](../src/main/java/org/jsoup/nodes/Node.java#L381-L384). Removing nodes changes what a later completed document contains; it is intentional in this memory-conserving workflow.

<a id="chapter-10"></a>
# 10. Helper utilities and integration

<a id="section-10-1"></a>
## Overview

Supported helper surfaces include byte loading, W3C DOM conversion/XPath, regex abstraction, validation, and authentication callbacks. Transport executors and cookie/URL dispatch helpers are implementation mechanics rather than separately configured services. Sources: [src/main/java/org/jsoup/helper/DataUtil.java:L1-426](../src/main/java/org/jsoup/helper/DataUtil.java#L1-L426), [src/main/java/org/jsoup/helper/W3CDom.java:L1-609](../src/main/java/org/jsoup/helper/W3CDom.java#L1-L609), [src/main/java/org/jsoup/helper/Regex.java:L1-119](../src/main/java/org/jsoup/helper/Regex.java#L1-L119), [src/main/java/org/jsoup/helper/Validate.java:L1-208](../src/main/java/org/jsoup/helper/Validate.java#L1-L208), [src/main/java/org/jsoup/helper/RequestAuthenticator.java:L1-92](../src/main/java/org/jsoup/helper/RequestAuthenticator.java#L1-L92), [src/main/java/org/jsoup/helper/RequestDispatch.java:L1-52](../src/main/java/org/jsoup/helper/RequestDispatch.java#L1-L52).

<a id="section-10-2"></a>
## Architecture

```plantuml
@startuml
component "Byte input" as B
component DataUtil as D
component Parser as P
component "jsoup DOM" as J
component W3CDom as W
component "W3C DOM / XPath" as X
B --> D : BOM / charset detection
D --> P : decoded Reader
P --> J
J --> W : conversion
W --> X : copied nodes + source links
X --> W : NodeList
W --> J : retrieve original source nodes
@enduml
```

Evidence: [src/main/java/org/jsoup/helper/DataUtil.java:L223-344](../src/main/java/org/jsoup/helper/DataUtil.java#L223-L344), [src/main/java/org/jsoup/helper/W3CDom.java:L179-324](../src/main/java/org/jsoup/helper/W3CDom.java#L179-L324). Conversion is not live synchronization: later mutations on either tree do not propagate to the other.

<a id="section-10-3"></a>
## Public API

| Helper | Interface and behavior |
|---|---|
| Byte loading | File/Path/InputStream plus charset/base URI and optional parser → document; Path plus charset/base URI/parser → incremental parser. |
| W3C conversion | jsoup document/element → W3C document; conversion into supplied W3C document; serialize with optional transformer properties. |
| XPath | Expression plus W3C document/context node → NodeList; recover original jsoup nodes by requested class. |
| Regex | Compile string → regex wrapper; wrap JDK pattern; create matcher and find a match; inspect whether optional re2j is active. |
| Authentication | Functional callback takes request authentication context → nullable password authentication. |
| Validation | Argument/state checks and null-expectation helpers; invalid calls throw the documented exceptions rather than returning validation reports. |

Source contracts: [src/main/java/org/jsoup/helper/DataUtil.java:L1-426](../src/main/java/org/jsoup/helper/DataUtil.java#L1-L426), [src/main/java/org/jsoup/helper/W3CDom.java:L1-609](../src/main/java/org/jsoup/helper/W3CDom.java#L1-L609), [src/main/java/org/jsoup/helper/Regex.java:L1-119](../src/main/java/org/jsoup/helper/Regex.java#L1-L119), [src/main/java/org/jsoup/helper/RequestAuthenticator.java:L1-92](../src/main/java/org/jsoup/helper/RequestAuthenticator.java#L1-L92), [src/main/java/org/jsoup/helper/Validate.java:L1-208](../src/main/java/org/jsoup/helper/Validate.java#L1-L208). Element XPath convenience methods return jsoup nodes using the bridge: [src/main/java/org/jsoup/nodes/Element.java:L780-815](../src/main/java/org/jsoup/nodes/Element.java#L780-L815).

<a id="section-10-4"></a>
## Dependencies

The W3C bridge uses the JDK XML DOM, transformer, and XPath APIs; the Java module therefore requires transitive java.xml. Nullness annotations are provided-scope. re2j is optional; the ordinary JDK regex path remains available. Sources: [src/main/java11/module-info.java:L1-12](../src/main/java11/module-info.java#L1-L12), [pom.xml:L618-633](../pom.xml#L618-L633), [src/main/java/org/jsoup/helper/Regex.java:L28-91](../src/main/java/org/jsoup/helper/Regex.java#L28-L91).

<a id="section-10-5"></a>
## Configuration

- Charset detection: BOM overrides supplied encoding; when no encoding is specified, sniff HTML metadata or XML declaration, then fall back to UTF-8. Gzip files with `.gz` or `.z` suffixes are recognized with a magic-byte check. Sources: [src/main/java/org/jsoup/helper/DataUtil.java:L153-168](../src/main/java/org/jsoup/helper/DataUtil.java#L153-L168), [src/main/java/org/jsoup/helper/DataUtil.java:L251-320](../src/main/java/org/jsoup/helper/DataUtil.java#L251-L320).
- W3C conversion is namespace-aware by default; element XPath convenience disables this for query convenience. Configure an alternate XPath factory with `javax.xml.xpath.XPathFactory:jsoup` when supplying an implementation. Sources: [src/main/java/org/jsoup/helper/W3CDom.java:L65-95](../src/main/java/org/jsoup/helper/W3CDom.java#L65-L95), [src/main/java/org/jsoup/helper/W3CDom.java:L274-294](../src/main/java/org/jsoup/helper/W3CDom.java#L274-L294).
- If re2j is on the classpath, it is used by default. `-Djsoup.useRe2j=false` selects JDK regex; wrapping an existing JDK pattern does not switch engines. Source: [src/main/java/org/jsoup/helper/Regex.java:L10-61](../src/main/java/org/jsoup/helper/Regex.java#L10-L61).
- Byte-loading routines close streams after reading; incremental consumers should close their streamer on early exit. Sources: [src/main/java/org/jsoup/helper/DataUtil.java:L171-194](../src/main/java/org/jsoup/helper/DataUtil.java#L171-L194), [src/main/java/org/jsoup/helper/DataUtil.java:L223-235](../src/main/java/org/jsoup/helper/DataUtil.java#L223-L235), [src/main/java/org/jsoup/parser/StreamParser.java:L168-177](../src/main/java/org/jsoup/parser/StreamParser.java#L168-L177).

These are JVM properties and per-call configuration, not documented jsoup-specific environment variables.

<a id="section-10-6"></a>
## Usage Examples

Query text nodes through XPath and convert a complete document for another W3C API:

```java
org.jsoup.nodes.Document doc = org.jsoup.Jsoup.parse("<p>Example</p>");
java.util.List<org.jsoup.nodes.TextNode> text =
    doc.selectXpath("//p/text()", org.jsoup.nodes.TextNode.class);
org.w3c.dom.Document w3c = org.jsoup.helper.W3CDom.convert(doc);
String serialized = org.jsoup.helper.W3CDom.asString(
    w3c, org.jsoup.helper.W3CDom.OutputHtml());
```

Sources: [src/main/java/org/jsoup/Jsoup.java:L77-79](../src/main/java/org/jsoup/Jsoup.java#L77-L79), [src/main/java/org/jsoup/nodes/Element.java:L806-808](../src/main/java/org/jsoup/nodes/Element.java#L806-L808), [src/main/java/org/jsoup/helper/W3CDom.java:L103-105](../src/main/java/org/jsoup/helper/W3CDom.java#L103-L105), [src/main/java/org/jsoup/helper/W3CDom.java:L126-155](../src/main/java/org/jsoup/helper/W3CDom.java#L126-L155), [src/main/java/org/jsoup/helper/W3CDom.java:L164-166](../src/main/java/org/jsoup/helper/W3CDom.java#L164-L166). Conversion copies the tree; use the bridge's source-node retrieval when you need to map XPath results back to original objects.

<a id="chapter-11"></a>
# 11. Internals and executable examples

<a id="section-11-1"></a>
## Overview

The internal package provides cross-package implementation support, including buffering/stream control, normalization, query-mode matching, namespace handling, pooled helpers, and shared constants. It is explicitly not supported for application use. The examples package demonstrates actual library workflows and is excluded from the ordinary production jar. Sources: [src/main/java/org/jsoup/internal/package-info.java:L1-8](../src/main/java/org/jsoup/internal/package-info.java#L1-L8), [src/main/java/org/jsoup/internal/SharedConstants.java:L3-7](../src/main/java/org/jsoup/internal/SharedConstants.java#L3-L7), [pom.xml:L181-247](../pom.xml#L181-L247).

<a id="section-11-2"></a>
## Architecture

```plantuml
@startuml
component Examples as E
component "Public jsoup APIs" as A
component "Internal implementation support" as I
E --> A : parse / fetch / query / visit
A --> I : shared helpers
note right of I
Not exported by module org.jsoup.
Not a supported extension contract.
end note
@enduml
```

Evidence: [src/main/java/org/jsoup/examples/ListLinks.java:L19-47](../src/main/java/org/jsoup/examples/ListLinks.java#L19-L47), [src/main/java/org/jsoup/examples/HtmlToPlainText.java:L1-153](../src/main/java/org/jsoup/examples/HtmlToPlainText.java#L1-L153), [src/main/java/org/jsoup/examples/Wikipedia.java:L1-30](../src/main/java/org/jsoup/examples/Wikipedia.java#L1-L30), [src/main/java11/module-info.java:L1-12](../src/main/java11/module-info.java#L1-L12).

<a id="section-11-3"></a>
## Public API

The supported executable entry points are example main methods: link listing, HTML-to-plain-text rendering, and Wikipedia parsing. Their signatures and helper methods are included in chapter 13. Internal classes may contain public declarations for cross-package access; this does not make them supported API. Sources: [src/main/java/org/jsoup/examples/ListLinks.java:L1-60](../src/main/java/org/jsoup/examples/ListLinks.java#L1-L60), [src/main/java/org/jsoup/examples/HtmlToPlainText.java:L1-153](../src/main/java/org/jsoup/examples/HtmlToPlainText.java#L1-L153), [src/main/java/org/jsoup/examples/Wikipedia.java:L1-30](../src/main/java/org/jsoup/examples/Wikipedia.java#L1-L30), [src/main/java/org/jsoup/internal/SharedConstants.java:L3-7](../src/main/java/org/jsoup/internal/SharedConstants.java#L3-L7).

<a id="section-11-4"></a>
## Dependencies

Examples depend on the public facade, nodes, selection/visitor functionality, and validation; they are not dependencies required by application users. Internal helpers are consumed by parser, DOM, selector, helper, and safety code. Evidence: [src/main/java/org/jsoup/examples/ListLinks.java:L3-9](../src/main/java/org/jsoup/examples/ListLinks.java#L3-L9), [src/main/java/org/jsoup/examples/HtmlToPlainText.java:L1-153](../src/main/java/org/jsoup/examples/HtmlToPlainText.java#L1-L153), [src/main/java/org/jsoup/internal/StringUtil.java:L1-455](../src/main/java/org/jsoup/internal/StringUtil.java#L1-L455), [src/main/java/org/jsoup/internal/ControllableInputStream.java:L1-322](../src/main/java/org/jsoup/internal/ControllableInputStream.java#L1-L322).

<a id="section-11-5"></a>
## Configuration

The examples jar has classifier `examples` and a main class for HTML-to-plain-text rendering. Source and ordinary jars exclude example sources/classes as configured in the POM. Sources: [pom.xml:L181-247](../pom.xml#L181-L247). Use the example's URL arguments; there is no example application settings file.

<a id="section-11-6"></a>
## Usage Examples

After packaging, run the link-listing example with the jar name derived from this checkout:

```bash
java -cp target/jsoup-1.24.2-SNAPSHOT-examples.jar org.jsoup.examples.ListLinks https://example.com/
```

This performs an HTTP fetch and prints media, imports, and links. Source and invocation contract: [src/main/java/org/jsoup/examples/ListLinks.java:L11-47](../src/main/java/org/jsoup/examples/ListLinks.java#L11-L47), [pom.xml:L228-245](../pom.xml#L228-L245). Do not copy internal helper usage into application extension code; use supported public APIs instead.

<a id="chapter-12"></a>
# 12. Development, diagnostics, and operational limits

<a id="section-12-1"></a>
## Build and dependency reference

The Maven build compiles Java 8 package metadata/base classes and, on JDK 11+, a Java 11 overlay. It generates an OSGi manifest, a multi-release main jar, examples jar, sources, and Javadoc. Animal Sniffer checks Java 8/Android API compatibility with explicit exclusions; japicmp checks source/binary compatibility against 1.23.2 and excludes unsupported internals/deprecated entries as configured. Sources: [pom.xml:L39-158](../pom.xml#L39-L158), [pom.xml:L199-271](../pom.xml#L199-L271), [pom.xml:L318-365](../pom.xml#L318-L365), [pom.xml:L440-531](../pom.xml#L440-L531).

| Dependency | Version/scope | Checked-in purpose |
|---|---|---|
| JUnit Jupiter | 5.14.4, test | Tests. |
| Gson | 2.14.0, test | Entity-data fetching/generation support noted by the POM. |
| Netty codec HTTP and handler | test; BOM 4.2.19.Final | Web-server integration tests and SSL/channel support. |
| JSpecify | 1.0.1, provided | Nullness annotations, not required as an ordinary runtime dependency. |
| re2j | 1.8, optional compile | Alternative regex engine. |

Sources: [pom.xml:L586-646](../pom.xml#L586-L646). Build-only tools include compiler, Animal Sniffer, Javadoc, source/jar/resource, bundle, release, Surefire/Failsafe, japicmp, Central publication, build-helper, and GPG plugins; their versions and execution phases are in [pom.xml:L47-375](../pom.xml#L47-L375) and [pom.xml:L448-583](../pom.xml#L448-L583). Publication uses server ID `central`; signing is activated by `performRelease=true`. No release credentials are embedded in the listed configuration.

CI checks Windows, Linux, and macOS with JDK 8, 17, and 25. Additional configuration files define CodeQL, fuzzing, dependency updates, funding, Git handling, and contributor/security policies. Sources: [.github/workflows/build.yml:L7-31](../.github/workflows/build.yml#L7-L31), [.github/workflows/codeql.yml:L1-30](../.github/workflows/codeql.yml#L1-L30), [.github/workflows/cifuzz.yml:L1-26](../.github/workflows/cifuzz.yml#L1-L26), [.github/dependabot.yml:L1-20](../.github/dependabot.yml#L1-L20), [.github/FUNDING.yml:L1-1](../.github/FUNDING.yml#L1-L1), [.gitattributes:L1-1](../.gitattributes#L1-L1), [.gitignore:L1-13](../.gitignore#L1-L13).

<a id="section-12-2"></a>
## Testing and contribution workflow

The following commands describe developer workflows; none were run for this assignment:

```bash
mvn test
mvn verify
mvn verify -Plong-running
```

Surefire uses a reduced stack setting; Failsafe runs integration-test/verify and excludes `long-running` by default. The profile clears that exclusion. Java 11 test sources/classpath are activated by the multi-release profile. Evidence: [pom.xml:L281-315](../pom.xml#L281-L315), [pom.xml:L448-465](../pom.xml#L448-L465), [pom.xml:L517-527](../pom.xml#L517-L527), [pom.xml:L559-583](../pom.xml#L559-L583).

Match a change to tests in its corresponding package, include a minimal runnable reproduction for defects, and keep changes focused. The project requires authors' own contributions and prohibits AI-generated code and AI-written submissions to its public Issues/PRs/Discussions. This local generated reference is not a contribution submission. Source: [.github/CONTRIBUTING.md:L3-18](../.github/CONTRIBUTING.md#L3-L18).

<a id="section-12-3"></a>
## Troubleshooting

| Symptom | Source-grounded action |
|---|---|
| Relative URL is empty or form action cannot resolve | Supply the input's base URI and check that the URL attribute exists. |
| First match is absent | Use the nullable first-match API when absence is expected; use expectation methods only when absence should abort processing. |
| Query differs between versions/modes | Run supported string queries in check mode, inspect stderr diagnostics, then choose the intended mode and update selectors. |
| Request fails on status/content type | Inspect the thrown HTTP/MIME exception. Override ignore flags only when intentionally handling that response yourself. |
| Response is incomplete | Review maximum body size and truncation status after reading. Do not assume a partially parsed response is a parser bug. |
| Same request fails concurrently | Create a fresh request from the session per operation. |
| Streaming last-child/only-child is wrong | Complete input before evaluating predicates that require future-sibling knowledge. |
| Unexpected encoding | Distinguish input decoding from output charset; inspect BOM, supplied charset, headers, and metadata. |
| Upload redirect fails | A consumed request stream cannot be automatically replayed; handle redirects and reopen the content explicitly. |
| Sanitized output still contains entities | Cleaning returns HTML, even with no permitted tags. Extract text from a cleaned document if plain text is needed. |
| Build fails compatibility checks | Check the selected JDK profile and the exact Animal Sniffer/japicmp rule before changing target compatibility. |

Evidence: [src/main/java/org/jsoup/nodes/Node.java:L260-266](../src/main/java/org/jsoup/nodes/Node.java#L260-L266), [src/main/java/org/jsoup/nodes/FormElement.java:L90-111](../src/main/java/org/jsoup/nodes/FormElement.java#L90-L111), [src/main/java/org/jsoup/nodes/Element.java:L611-619](../src/main/java/org/jsoup/nodes/Element.java#L611-L619), [src/main/java/org/jsoup/select/Selector.java:L224-235](../src/main/java/org/jsoup/select/Selector.java#L224-L235), [src/main/java/org/jsoup/helper/HttpConnection.java:L928-986](../src/main/java/org/jsoup/helper/HttpConnection.java#L928-L986), [src/main/java/org/jsoup/Connection.java:L1008-1017](../src/main/java/org/jsoup/Connection.java#L1008-L1017), [src/main/java/org/jsoup/Jsoup.java:L115-116](../src/main/java/org/jsoup/Jsoup.java#L115-L116), [src/main/java/org/jsoup/parser/StreamParser.java:L53-56](../src/main/java/org/jsoup/parser/StreamParser.java#L53-L56), [src/main/java/org/jsoup/helper/DataUtil.java:L251-320](../src/main/java/org/jsoup/helper/DataUtil.java#L251-L320), [src/main/java/org/jsoup/Jsoup.java:L357-379](../src/main/java/org/jsoup/Jsoup.java#L357-L379), [pom.xml:L90-158](../pom.xml#L90-L158), [pom.xml:L318-365](../pom.xml#L318-L365).

<a id="section-12-4"></a>
## Optimization and extension boundaries

Reuse compiled evaluators for repeated queries; avoid query check mode in performance-sensitive steady-state execution. Use incremental parsing plus deliberate node removal for large inputs. Buffer a response only if repeated access is needed. Copy parser configurations for parallel processing, and use independent requests with shared session settings. These are implementation-backed trade-offs, not measured throughput or memory guarantees. Sources: [src/main/java/org/jsoup/parser/StreamParser.java:L30-49](../src/main/java/org/jsoup/parser/StreamParser.java#L30-L49), [src/main/java/org/jsoup/parser/StreamParser.java:L240-248](../src/main/java/org/jsoup/parser/StreamParser.java#L240-L248), [src/main/java/org/jsoup/select/Selector.java:L232-235](../src/main/java/org/jsoup/select/Selector.java#L232-L235), [src/main/java/org/jsoup/Connection.java:L991-1006](../src/main/java/org/jsoup/Connection.java#L991-L1006), [src/main/java/org/jsoup/parser/Parser.java:L15-20](../src/main/java/org/jsoup/parser/Parser.java#L15-L20), [src/main/java/org/jsoup/Jsoup.java:L98-116](../src/main/java/org/jsoup/Jsoup.java#L98-L116).

Supported customization includes parser settings/tag sets, evaluator matching, visitors/filters, safelist policy, authentication/progress callbacks, output settings, and W3C/XPath factory configuration. There is no general plugin registry in the documented surface. Sources: [src/main/java/org/jsoup/parser/TagSet.java:L213-219](../src/main/java/org/jsoup/parser/TagSet.java#L213-L219), [src/main/java/org/jsoup/select/Evaluator.java:L1-1240](../src/main/java/org/jsoup/select/Evaluator.java#L1-L1240), [src/main/java/org/jsoup/select/NodeVisitor.java:L1-75](../src/main/java/org/jsoup/select/NodeVisitor.java#L1-L75), [src/main/java/org/jsoup/select/NodeFilter.java:L1-69](../src/main/java/org/jsoup/select/NodeFilter.java#L1-L69), [src/main/java/org/jsoup/safety/Safelist.java:L1-695](../src/main/java/org/jsoup/safety/Safelist.java#L1-L695), [src/main/java/org/jsoup/helper/RequestAuthenticator.java:L1-92](../src/main/java/org/jsoup/helper/RequestAuthenticator.java#L1-L92), [src/main/java/org/jsoup/Progress.java:L1-18](../src/main/java/org/jsoup/Progress.java#L1-L18), [src/main/java/org/jsoup/nodes/Document.java:L335-527](../src/main/java/org/jsoup/nodes/Document.java#L335-L527), [src/main/java/org/jsoup/helper/W3CDom.java:L274-294](../src/main/java/org/jsoup/helper/W3CDom.java#L274-L294).

<a id="section-12-5"></a>
## Security and support

Security fixes are not backported; the security policy asks users to use at least the latest released version. Report suspected vulnerabilities privately through GitHub Security Advisories or `security@jsoup.org`, with reproduction details. The policy excludes application errors, custom unsafe safelist choices, protocol/encoding mismatches, and vulnerabilities dependent on another broken trust boundary. Source: [SECURITY.md:L3-25](../SECURITY.md#L3-L25).

Cleaning protects only within its configured policy and documented use. It does not replace correct application-level trust handling for URLs, encodings, or external systems. Keep reproducible test cases and runtime/version information when requesting support. Sources: [SECURITY.md:L21-25](../SECURITY.md#L21-L25), [.github/CONTRIBUTING.md:L5-8](../.github/CONTRIBUTING.md#L5-L8).


<a id="chapter-13"></a>
# 13. Public interface reference

This source-derived index lists declared public and protected types, constructors, methods, and fields reachable through exported packages, plus executable examples. It omits the unsupported `org.jsoup.internal` package and inaccessible nested implementation types. It includes public cross-package bridge declarations in exported packages; visibility alone is not a stability promise when their source marks them internal. Inherited JDK/library methods, compiler-generated enum methods, and implicit constructors are not expanded. Parameter types and return types are in each exact declaration; declaration-local Javadoc provides parameter, return, and exception details below it. An absent local contract is stated rather than invented. Enum member names remain available through the linked enum source.

Use this chapter for precise signatures after following the module workflows. Protected entries are extension points or subclass implementation contracts, not directly callable methods on arbitrary instances.

<a id="section-13-1"></a>
## Connection

Source: [src/main/java/org/jsoup/Connection.java:L1-1107](../src/main/java/org/jsoup/Connection.java#L1-L1107).

| Declaration (source-linked) | Contract |
|---|---|
| [`Connection: @SuppressWarnings("unused") public interface Connection`](../src/main/java/org/jsoup/Connection.java#L47-L1107) | The Connection interface is a convenient HTTP client and session object to fetch content from the web, and parse them into Documents. |
| [`Connection.Method: enum Method`](../src/main/java/org/jsoup/Connection.java#L53-L79) | GET and POST http methods. |
| [`Connection.Method: public final boolean hasBody()`](../src/main/java/org/jsoup/Connection.java#L76-L78) | Check if this HTTP method has/needs a request body<br>**return:** if body needed |
| [`Connection: Connection newRequest()`](../src/main/java/org/jsoup/Connection.java#L87-L87) | Creates a new request, using this Connection as the session-state and to initialize the connection settings (which may then be independently changed on the returned Connection.Request object).<br>**return:** a new Connection object, with a shared Cookie Store and initialized settings from this Connection and Request |
| [`Connection: default Connection newRequest(String url)`](../src/main/java/org/jsoup/Connection.java#L96-L98) | Creates a new request, using this Connection as the session-state and to initialize the connection settings (which may then be independently changed on the returned Connection.Request object).<br>**return:** a new Connection object, with a shared Cookie Store and initialized settings from this Connection and Request<br>**param:** url URL for the new request |
| [`Connection: default Connection newRequest(URL url)`](../src/main/java/org/jsoup/Connection.java#L107-L109) | Creates a new request, using this Connection as the session-state and to initialize the connection settings (which may then be independently changed on the returned Connection.Request object).<br>**return:** a new Connection object, with a shared Cookie Store and initialized settings from this Connection and Request<br>**param:** url URL for the new request |
| [`Connection: Connection url(URL url)`](../src/main/java/org/jsoup/Connection.java#L116-L116) | Set the request URL to fetch.<br>**param:** url URL to connect to<br>**return:** this Connection, for chaining |
| [`Connection: Connection url(String url)`](../src/main/java/org/jsoup/Connection.java#L123-L123) | Set the request URL to fetch.<br>**param:** url URL to connect to<br>**return:** this Connection, for chaining |
| [`Connection: Connection proxy(@Nullable Proxy proxy)`](../src/main/java/org/jsoup/Connection.java#L130-L130) | Set the proxy to use for this request.<br>**param:** proxy proxy to use<br>**return:** this Connection, for chaining |
| [`Connection: Connection proxy(String host, int port)`](../src/main/java/org/jsoup/Connection.java#L138-L138) | Set the HTTP proxy to use for this request.<br>**param:** host the proxy hostname<br>**param:** port the proxy port<br>**return:** this Connection, for chaining |
| [`Connection: Connection userAgent(String userAgent)`](../src/main/java/org/jsoup/Connection.java#L146-L146) | Set the request user-agent header.<br>**param:** userAgent user-agent to use<br>**return:** this Connection, for chaining |
| [`Connection: Connection timeout(int millis)`](../src/main/java/org/jsoup/Connection.java#L160-L160) | Set the total maximum request duration.<br>**param:** millis number of milliseconds (thousandths of a second) before timing out connects or reads.<br>**return:** this Connection, for chaining |
| [`Connection: Connection maxBodySize(int bytes)`](../src/main/java/org/jsoup/Connection.java#L171-L171) | Set the maximum bytes to read from the (uncompressed) connection into the body, before the connection is closed, and the input truncated (i.e. the body content will be trimmed).<br>**param:** bytes number of bytes to read from the input before truncating<br>**return:** this Connection, for chaining |
| [`Connection: Connection referrer(String referrer)`](../src/main/java/org/jsoup/Connection.java#L178-L178) | Set the request referrer (aka "referer") header.<br>**param:** referrer referrer to use<br>**return:** this Connection, for chaining |
| [`Connection: Connection followRedirects(boolean followRedirects)`](../src/main/java/org/jsoup/Connection.java#L185-L185) | Configures the connection to (not) follow server redirects.<br>**param:** followRedirects true if server redirects should be followed.<br>**return:** this Connection, for chaining |
| [`Connection: Connection method(Method method)`](../src/main/java/org/jsoup/Connection.java#L192-L192) | Set the request method to use, GET or POST.<br>**param:** method HTTP request method<br>**return:** this Connection, for chaining |
| [`Connection: Connection ignoreHttpErrors(boolean ignoreHttpErrors)`](../src/main/java/org/jsoup/Connection.java#L201-L201) | Configures the connection to not throw exceptions when an HTTP error occurs. (4xx - 5xx, e.g. 404 or 500).<br>**param:** ignoreHttpErrors - false (default) if HTTP errors should be ignored.<br>**return:** this Connection, for chaining |
| [`Connection: Connection ignoreContentType(boolean ignoreContentType)`](../src/main/java/org/jsoup/Connection.java#L211-L211) | Ignore the document's Content-Type when parsing the response.<br>**param:** ignoreContentType set to true if you would like the content type ignored on parsing the response into a Document.<br>**return:** this Connection, for chaining |
| [`Connection: default Connection sslContext(SSLContext sslContext)`](../src/main/java/org/jsoup/Connection.java#L222-L224) | Set a custom SSL context for HTTPS connections.<br>**param:** sslContext SSL context<br>**return:** this Connection, for chaining |
| [`Connection: Connection data(String key, String value)`](../src/main/java/org/jsoup/Connection.java#L233-L233) | Add a request data parameter.<br>**param:** key data key<br>**param:** value data value<br>**return:** this Connection, for chaining |
| [`Connection: Connection data(String key, String filename, InputStream inputStream)`](../src/main/java/org/jsoup/Connection.java#L247-L247) | Add an input stream as a request data parameter.<br>**param:** key data key (form item name)<br>**param:** filename the name of the file to present to the remove server. Typically just the name, not path, component.<br>**param:** inputStream the input stream to upload, that you probably obtained from a java.io.FileInputStream. You must close the InputStream in a finally block.<br>**return:** this Connection, for chaining |
| [`Connection: Connection data(String key, String filename, InputStream inputStream, String contentType)`](../src/main/java/org/jsoup/Connection.java#L260-L260) | Add an input stream as a request data parameter.<br>**param:** key data key (form item name)<br>**param:** filename the name of the file to present to the remove server. Typically just the name, not path, component.<br>**param:** inputStream the input stream to upload, that you probably obtained from a java.io.FileInputStream.<br>**param:** contentType the Content Type (aka mimetype) to specify for this file. You must close the InputStream in a finally block.<br>**return:** this Connection, for chaining |
| [`Connection: Connection data(Collection<KeyVal> data)`](../src/main/java/org/jsoup/Connection.java#L267-L267) | Adds all of the supplied data to the request data parameters<br>**param:** data collection of data parameters<br>**return:** this Connection, for chaining |
| [`Connection: Connection data(Map<String, String> data)`](../src/main/java/org/jsoup/Connection.java#L274-L274) | Adds all of the supplied data to the request data parameters<br>**param:** data map of data parameters<br>**return:** this Connection, for chaining |
| [`Connection: Connection data(String... keyvals)`](../src/main/java/org/jsoup/Connection.java#L288-L288) | Add one or more request key, val data parameter pairs.<br>**param:** keyvals a set of key value pairs.<br>**return:** this Connection, for chaining |
| [`Connection: @Nullable KeyVal data(String key)`](../src/main/java/org/jsoup/Connection.java#L295-L295) | Get the data KeyVal for this key, if any<br>**param:** key the data key<br>**return:** null if not set |
| [`Connection: Connection requestBody(String body)`](../src/main/java/org/jsoup/Connection.java#L308-L308) | Set a POST (or PUT) request body.<br>**return:** this Request, for chaining |
| [`Connection: default Connection requestBodyStream(InputStream stream)`](../src/main/java/org/jsoup/Connection.java#L328-L330) | Set the request body.<br>**param:** stream the input stream to send.<br>**return:** this Request, for chaining |
| [`Connection: Connection header(String name, String value)`](../src/main/java/org/jsoup/Connection.java#L340-L340) | Set a request header.<br>**param:** name header name<br>**param:** value header value<br>**return:** this Connection, for chaining |
| [`Connection: Connection headers(Map<String,String> headers)`](../src/main/java/org/jsoup/Connection.java#L349-L349) | Sets each of the supplied headers on the request.<br>**param:** headers map of headers name -&gt; value pairs<br>**return:** this Connection, for chaining |
| [`Connection: Connection cookie(String name, String value)`](../src/main/java/org/jsoup/Connection.java#L357-L357) | Set a cookie to be sent in the request.<br>**param:** name name of cookie<br>**param:** value value of cookie<br>**return:** this Connection, for chaining |
| [`Connection: Connection cookies(Map<String, String> cookies)`](../src/main/java/org/jsoup/Connection.java#L364-L364) | Adds each of the supplied cookies to the request.<br>**param:** cookies map of cookie name -&gt; value pairs<br>**return:** this Connection, for chaining |
| [`Connection: Connection cookieStore(CookieStore cookieStore)`](../src/main/java/org/jsoup/Connection.java#L372-L372) | Provide a custom or pre-filled CookieStore to be used on requests made by this Connection.<br>**param:** cookieStore a cookie store to use for subsequent requests<br>**return:** this Connection, for chaining |
| [`Connection: CookieStore cookieStore()`](../src/main/java/org/jsoup/Connection.java#L379-L379) | Get the cookie store used by this Connection.<br>**return:** the cookie store |
| [`Connection: Connection parser(Parser parser)`](../src/main/java/org/jsoup/Connection.java#L388-L388) | Provide a specific parser to use when parsing the response to a Document.<br>**param:** parser alternate parser<br>**return:** this Connection, for chaining |
| [`Connection: Connection postDataCharset(String charset)`](../src/main/java/org/jsoup/Connection.java#L395-L395) | Set the character-set used to encode the request body.<br>**param:** charset character set to encode the request body<br>**return:** this Connection, for chaining |
| [`Connection: default Connection auth(@Nullable RequestAuthenticator authenticator)`](../src/main/java/org/jsoup/Connection.java#L451-L453) | Set the authenticator to use for this connection, enabling requests to URLs, and via proxies, that require authentication credentials.<br>**param:** authenticator the authenticator to use in this connection<br>**return:** this Connection, for chaining |
| [`Connection: Document get() throws IOException`](../src/main/java/org/jsoup/Connection.java#L464-L464) | Execute the request as a GET, and parse the result.<br>**return:** parsed Document<br>**throws:** java.net.MalformedURLException if the request URL is not an HTTP or HTTPS URL, or is otherwise malformed<br>**throws:** HttpStatusException if the response is not OK and HTTP response errors are not ignored<br>**throws:** UnsupportedMimeTypeException if the response mime type is not supported and those errors are not ignored<br>**throws:** java.net.SocketTimeoutException if the connection times out<br>**throws:** IOException on error |
| [`Connection: Document post() throws IOException`](../src/main/java/org/jsoup/Connection.java#L475-L475) | Execute the request as a POST, and parse the result.<br>**return:** parsed Document<br>**throws:** java.net.MalformedURLException if the request URL is not a HTTP or HTTPS URL, or is otherwise malformed<br>**throws:** HttpStatusException if the response is not OK and HTTP response errors are not ignored<br>**throws:** UnsupportedMimeTypeException if the response mime type is not supported and those errors are not ignored<br>**throws:** java.net.SocketTimeoutException if the connection times out<br>**throws:** IOException on error |
| [`Connection: Response execute() throws IOException`](../src/main/java/org/jsoup/Connection.java#L486-L486) | Execute the request.<br>**return:** the executed Response<br>**throws:** java.net.MalformedURLException if the request URL is not a HTTP or HTTPS URL, or is otherwise malformed<br>**throws:** HttpStatusException if the response is not OK and HTTP response errors are not ignored<br>**throws:** UnsupportedMimeTypeException if the response mime type is not supported and those errors are not ignored<br>**throws:** java.net.SocketTimeoutException if the connection times out<br>**throws:** IOException on error |
| [`Connection: Request request()`](../src/main/java/org/jsoup/Connection.java#L492-L492) | Get the request object associated with this connection<br>**return:** request |
| [`Connection: Connection request(Request request)`](../src/main/java/org/jsoup/Connection.java#L499-L499) | Set the connection's request<br>**param:** request new request object<br>**return:** this Connection, for chaining |
| [`Connection: Response response()`](../src/main/java/org/jsoup/Connection.java#L506-L506) | Get the response, once the request has been executed.<br>**return:** response<br>**throws:** IllegalArgumentException if called before the response has been executed. |
| [`Connection: Connection response(Response response)`](../src/main/java/org/jsoup/Connection.java#L513-L513) | Set the connection's response<br>**param:** response new response<br>**return:** this Connection, for chaining |
| [`Connection: default Connection onResponseProgress(Progress<Response> handler)`](../src/main/java/org/jsoup/Connection.java#L523-L525) | Set the response progress handler, which will be called periodically as the response body is downloaded.<br>**param:** handler the progress handler<br>**return:** this Connection, for chaining |
| [`Connection.Base: @SuppressWarnings("UnusedReturnValue") interface Base<T extends Base<T>>`](../src/main/java/org/jsoup/Connection.java#L531-L679) | Common methods for Requests and Responses<br>**param:** Type of Base, either Request or Response |
| [`Connection.Base: URL url()`](../src/main/java/org/jsoup/Connection.java#L538-L538) | Get the URL of this Request or Response.<br>**return:** URL<br>**throws:** IllegalArgumentException if called on a Request that was created without a URL. |
| [`Connection.Base: T url(URL url)`](../src/main/java/org/jsoup/Connection.java#L545-L545) | Set the URL<br>**param:** url new URL<br>**return:** this, for chaining |
| [`Connection.Base: Method method()`](../src/main/java/org/jsoup/Connection.java#L551-L551) | Get the request method, which defaults to GET<br>**return:** method |
| [`Connection.Base: T method(Method method)`](../src/main/java/org/jsoup/Connection.java#L558-L558) | Set the request method<br>**param:** method new method<br>**return:** this, for chaining |
| [`Connection.Base: @Nullable String header(String name)`](../src/main/java/org/jsoup/Connection.java#L571-L571) | Get the value of a header.<br>**param:** name name of header (case-insensitive)<br>**return:** value of header, or null if not set. |
| [`Connection.Base: List<String> headers(String name)`](../src/main/java/org/jsoup/Connection.java#L578-L578) | Get the values of a header.<br>**param:** name header name, case-insensitive.<br>**return:** a list of values for this header, or an empty list if not set. |
| [`Connection.Base: T header(String name, String value)`](../src/main/java/org/jsoup/Connection.java#L590-L590) | Set a header.<br>**param:** name Name of header<br>**param:** value Value of header<br>**return:** this, for chaining |
| [`Connection.Base: T addHeader(String name, String value)`](../src/main/java/org/jsoup/Connection.java#L600-L600) | Add a header.<br>**param:** name Name of new header<br>**param:** value Value of new header<br>**return:** this, for chaining |
| [`Connection.Base: boolean hasHeader(String name)`](../src/main/java/org/jsoup/Connection.java#L607-L607) | Check if a header is present<br>**param:** name name of header (case-insensitive)<br>**return:** if the header is present in this request/response |
| [`Connection.Base: boolean hasHeaderWithValue(String name, String value)`](../src/main/java/org/jsoup/Connection.java#L615-L615) | Check if a header is present, with the given value<br>**param:** name header name (case-insensitive)<br>**param:** value value (case-insensitive)<br>**return:** if the header and value pair are set in this req/res |
| [`Connection.Base: T removeHeader(String name)`](../src/main/java/org/jsoup/Connection.java#L622-L622) | Remove headers by name.<br>**param:** name name of header to remove (case-insensitive)<br>**return:** this, for chaining |
| [`Connection.Base: Map<String, String> headers()`](../src/main/java/org/jsoup/Connection.java#L633-L633) | Retrieve all of the request/response header names and corresponding values as a map.<br>**return:** headers |
| [`Connection.Base: Map<String, List<String>> multiHeaders()`](../src/main/java/org/jsoup/Connection.java#L639-L639) | Retreive all of the headers, keyed by the header name, and with a list of values per header.<br>**return:** a list of multiple values per header. |
| [`Connection.Base: @Nullable String cookie(String name)`](../src/main/java/org/jsoup/Connection.java#L646-L646) | Get a cookie value by name from this request/response.<br>**param:** name name of cookie to retrieve.<br>**return:** value of cookie, or null if not set |
| [`Connection.Base: T cookie(String name, String value)`](../src/main/java/org/jsoup/Connection.java#L654-L654) | Set a cookie in this request/response.<br>**param:** name name of cookie<br>**param:** value value of cookie<br>**return:** this, for chaining |
| [`Connection.Base: boolean hasCookie(String name)`](../src/main/java/org/jsoup/Connection.java#L661-L661) | Check if a cookie is present<br>**param:** name name of cookie<br>**return:** if the cookie is present in this request/response |
| [`Connection.Base: T removeCookie(String name)`](../src/main/java/org/jsoup/Connection.java#L668-L668) | Remove a cookie by name<br>**param:** name name of cookie to remove<br>**return:** this, for chaining |
| [`Connection.Base: Map<String, String> cookies()`](../src/main/java/org/jsoup/Connection.java#L678-L678) | Retrieve the request/response cookies as a map.<br>**return:** simple cookie map |
| [`Connection.Request: @SuppressWarnings("UnusedReturnValue") interface Request extends Base<Request>`](../src/main/java/org/jsoup/Connection.java#L684-L906) | Represents a HTTP request. |
| [`Connection.Request: @Nullable Proxy proxy()`](../src/main/java/org/jsoup/Connection.java#L690-L690) | Get the proxy used for this request.<br>**return:** the proxy; null if not enabled. |
| [`Connection.Request: Request proxy(@Nullable Proxy proxy)`](../src/main/java/org/jsoup/Connection.java#L697-L697) | Update the proxy for this request.<br>**param:** proxy the proxy ot use; null to disable.<br>**return:** this Request, for chaining |
| [`Connection.Request: Request proxy(String host, int port)`](../src/main/java/org/jsoup/Connection.java#L705-L705) | Set the HTTP proxy to use for this request.<br>**param:** host the proxy hostname<br>**param:** port the proxy port<br>**return:** this Connection, for chaining |
| [`Connection.Request: int timeout()`](../src/main/java/org/jsoup/Connection.java#L711-L711) | Get the request timeout, in milliseconds.<br>**return:** the timeout in milliseconds. |
| [`Connection.Request: Request timeout(int millis)`](../src/main/java/org/jsoup/Connection.java#L718-L718) | Update the request timeout.<br>**param:** millis timeout, in milliseconds<br>**return:** this Request, for chaining |
| [`Connection.Request: int maxBodySize()`](../src/main/java/org/jsoup/Connection.java#L724-L724) | Get the maximum body size, in bytes.<br>**return:** the maximum body size, in bytes. |
| [`Connection.Request: Request maxBodySize(int bytes)`](../src/main/java/org/jsoup/Connection.java#L731-L731) | Update the maximum body size, in bytes.<br>**param:** bytes maximum body size, in bytes.<br>**return:** this Request, for chaining |
| [`Connection.Request: boolean followRedirects()`](../src/main/java/org/jsoup/Connection.java#L737-L737) | Get the current followRedirects configuration.<br>**return:** true if followRedirects is enabled. |
| [`Connection.Request: Request followRedirects(boolean followRedirects)`](../src/main/java/org/jsoup/Connection.java#L744-L744) | Configures the request to (not) follow server redirects.<br>**param:** followRedirects true if server redirects should be followed.<br>**return:** this Request, for chaining |
| [`Connection.Request: boolean ignoreHttpErrors()`](../src/main/java/org/jsoup/Connection.java#L751-L751) | Get the current ignoreHttpErrors configuration.<br>**return:** true if errors will be ignored; false (default) if HTTP errors will cause an IOException to be thrown. |
| [`Connection.Request: Request ignoreHttpErrors(boolean ignoreHttpErrors)`](../src/main/java/org/jsoup/Connection.java#L758-L758) | Configures the request to ignore HTTP errors in the response.<br>**param:** ignoreHttpErrors set to true to ignore HTTP errors.<br>**return:** this Request, for chaining |
| [`Connection.Request: boolean ignoreContentType()`](../src/main/java/org/jsoup/Connection.java#L765-L765) | Get the current ignoreContentType configuration.<br>**return:** true if invalid content-types will be ignored; false (default) if they will cause an IOException to be thrown. |
| [`Connection.Request: Request ignoreContentType(boolean ignoreContentType)`](../src/main/java/org/jsoup/Connection.java#L772-L772) | Configures the request to ignore the Content-Type of the response.<br>**param:** ignoreContentType set to true to ignore the content type.<br>**return:** this Request, for chaining |
| [`Connection.Request: @Nullable SSLSocketFactory sslSocketFactory()`](../src/main/java/org/jsoup/Connection.java#L778-L778) | Get the current custom SSL socket factory, if any.<br>**return:** custom SSL socket factory if set, null otherwise |
| [`Connection.Request: @Nullable default SSLContext sslContext()`](../src/main/java/org/jsoup/Connection.java#L786-L789) | Get the current custom SSL context, if any.<br>**return:** custom SSL context if set, null otherwise |
| [`Connection.Request: default Request sslContext(SSLContext sslContext)`](../src/main/java/org/jsoup/Connection.java#L800-L802) | Set a custom SSL context for HTTPS connections.<br>**param:** sslContext SSL context<br>**return:** this Request, for chaining |
| [`Connection.Request: Request data(KeyVal keyval)`](../src/main/java/org/jsoup/Connection.java#L809-L809) | Add a data parameter to the request<br>**param:** keyval data to add.<br>**return:** this Request, for chaining |
| [`Connection.Request: Collection<KeyVal> data()`](../src/main/java/org/jsoup/Connection.java#L815-L815) | Get all of the request's data parameters<br>**return:** collection of keyvals |
| [`Connection.Request: Request requestBody(@Nullable String body)`](../src/main/java/org/jsoup/Connection.java#L829-L829) | Set a POST (or PUT) request body.<br>**param:** body to use as the request body. Set to null to clear a previously set body.<br>**return:** this Request, for chaining |
| [`Connection.Request: @Nullable String requestBody()`](../src/main/java/org/jsoup/Connection.java#L835-L835) | Get the current request body.<br>**return:** null if not set. |
| [`Connection.Request: default Request requestBodyStream(InputStream stream)`](../src/main/java/org/jsoup/Connection.java#L855-L857) | Set the request body.<br>**param:** stream the input stream to send.<br>**return:** this Request, for chaining |
| [`Connection.Request: Request parser(Parser parser)`](../src/main/java/org/jsoup/Connection.java#L864-L864) | Specify the parser to use when parsing the document.<br>**param:** parser parser to use.<br>**return:** this Request, for chaining |
| [`Connection.Request: Parser parser()`](../src/main/java/org/jsoup/Connection.java#L870-L870) | Get the current parser to use when parsing the document.<br>**return:** current Parser |
| [`Connection.Request: Request postDataCharset(String charset)`](../src/main/java/org/jsoup/Connection.java#L877-L877) | Sets the post data character set for x-www-form-urlencoded post data<br>**param:** charset character set to encode post data<br>**return:** this Request, for chaining |
| [`Connection.Request: String postDataCharset()`](../src/main/java/org/jsoup/Connection.java#L883-L883) | Gets the post data character set for x-www-form-urlencoded post data<br>**return:** character set to encode post data |
| [`Connection.Request: default Request auth(@Nullable RequestAuthenticator authenticator)`](../src/main/java/org/jsoup/Connection.java#L893-L895) | Set the authenticator to use for this request.<br>**param:** authenticator the authenticator<br>**return:** this Request, for chaining. |
| [`Connection.Request: @Nullable default RequestAuthenticator auth()`](../src/main/java/org/jsoup/Connection.java#L902-L905) | Get the RequestAuthenticator, if any, that will be used on this request.<br>**return:** the RequestAuthenticator, or null if not set |
| [`Connection.Response: interface Response extends Base<Response>`](../src/main/java/org/jsoup/Connection.java#L911-L1040) | Represents a HTTP response. |
| [`Connection.Response: int statusCode()`](../src/main/java/org/jsoup/Connection.java#L917-L917) | Get the status code of the response.<br>**return:** status code |
| [`Connection.Response: String statusMessage()`](../src/main/java/org/jsoup/Connection.java#L923-L923) | Get the status message of the response.<br>**return:** status message |
| [`Connection.Response: @Nullable String charset()`](../src/main/java/org/jsoup/Connection.java#L929-L929) | Get the character set name of the response, derived from the content-type header.<br>**return:** character set name if set, null if not |
| [`Connection.Response: Response charset(String charset)`](../src/main/java/org/jsoup/Connection.java#L936-L936) | Set / override the response character set.<br>**param:** charset to decode body as<br>**return:** this Response, for chaining |
| [`Connection.Response: @Nullable String contentType()`](../src/main/java/org/jsoup/Connection.java#L942-L942) | Get the response content type (e.g. "text/html");<br>**return:** the response content type, or null if one was not set |
| [`Connection.Response: Document parse() throws IOException`](../src/main/java/org/jsoup/Connection.java#L952-L952) | Read and parse the body of the response as a Document.<br>**return:** a parsed Document<br>**throws:** IOException if an IO exception occurs whilst reading the body. |
| [`Connection.Response: default String readBody() throws IOException`](../src/main/java/org/jsoup/Connection.java#L961-L963) | Read the response body, and returns it as a plain String.<br>**return:** body<br>**throws:** IOException if an IO exception occurs whilst reading the body. |
| [`Connection.Response: String body()`](../src/main/java/org/jsoup/Connection.java#L977-L977) | Get the body of the response as a plain String.<br>**return:** body<br>**throws:** UncheckedIOException if an IO exception occurs whilst reading the body. |
| [`Connection.Response: byte[] bodyAsBytes()`](../src/main/java/org/jsoup/Connection.java#L989-L989) | Get the body of the response as an array of bytes.<br>**return:** body bytes<br>**throws:** UncheckedIOException if an IO exception occurs whilst reading the body. |
| [`Connection.Response: default Response readFully() throws IOException`](../src/main/java/org/jsoup/Connection.java#L1004-L1006) | Read the body of the response into a local buffer, so that .parse() may be called repeatedly on the same connection response.<br>**return:** this response, for chaining<br>**throws:** IOException if an IO exception occurs during buffering. |
| [`Connection.Response: default boolean isTruncated()`](../src/main/java/org/jsoup/Connection.java#L1015-L1017) | Tests whether the response body was truncated because it exceeded the configured Request.maxBodySize().<br>**return:** true if decoded response content was omitted |
| [`Connection.Response: BufferedInputStream bodyStream()`](../src/main/java/org/jsoup/Connection.java#L1030-L1030) | Get the body of the response as a (buffered) InputStream.<br>**return:** the response body input stream |
| [`Connection.Response: default StreamParser streamParser() throws IOException`](../src/main/java/org/jsoup/Connection.java#L1037-L1039) | Returns a StreamParser that will parse the Response progressively.<br>**return:** a StreamParser, prepared to parse this response.<br>**throws:** IOException if an IO exception occurs preparing the parser. |
| [`Connection.KeyVal: interface KeyVal`](../src/main/java/org/jsoup/Connection.java#L1045-L1106) | A Key:Value tuple(+), used for form data. |
| [`Connection.KeyVal: KeyVal key(String key)`](../src/main/java/org/jsoup/Connection.java#L1052-L1052) | Update the key of a keyval<br>**param:** key new key<br>**return:** this KeyVal, for chaining |
| [`Connection.KeyVal: String key()`](../src/main/java/org/jsoup/Connection.java#L1058-L1058) | Get the key of a keyval<br>**return:** the key |
| [`Connection.KeyVal: KeyVal value(String value)`](../src/main/java/org/jsoup/Connection.java#L1065-L1065) | Update the value of a keyval<br>**param:** value the new value<br>**return:** this KeyVal, for chaining |
| [`Connection.KeyVal: String value()`](../src/main/java/org/jsoup/Connection.java#L1071-L1071) | Get the value of a keyval<br>**return:** the value |
| [`Connection.KeyVal: KeyVal inputStream(InputStream inputStream)`](../src/main/java/org/jsoup/Connection.java#L1078-L1078) | Add or update an input stream to this keyVal<br>**param:** inputStream new input stream<br>**return:** this KeyVal, for chaining |
| [`Connection.KeyVal: @Nullable InputStream inputStream()`](../src/main/java/org/jsoup/Connection.java#L1084-L1084) | Get the input stream associated with this keyval, if any<br>**return:** input stream if set, or null |
| [`Connection.KeyVal: boolean hasInputStream()`](../src/main/java/org/jsoup/Connection.java#L1090-L1090) | Does this keyval have an input stream?<br>**return:** true if this keyval does indeed have an input stream |
| [`Connection.KeyVal: KeyVal contentType(String contentType)`](../src/main/java/org/jsoup/Connection.java#L1099-L1099) | Set the Content Type header used in the MIME body (aka mimetype) when uploading files.<br>**param:** contentType the new content type<br>**return:** this KeyVal |
| [`Connection.KeyVal: @Nullable String contentType()`](../src/main/java/org/jsoup/Connection.java#L1105-L1105) | Get the current Content Type, or null if not set.<br>**return:** the current Content Type. |

<a id="section-13-2"></a>
## examples.HtmlToPlainText

Source: [src/main/java/org/jsoup/examples/HtmlToPlainText.java:L1-153](../src/main/java/org/jsoup/examples/HtmlToPlainText.java#L1-L153).

| Declaration (source-linked) | Contract |
|---|---|
| [`HtmlToPlainText: public class HtmlToPlainText`](../src/main/java/org/jsoup/examples/HtmlToPlainText.java#L29-L153) | HTML to plain-text. |
| [`HtmlToPlainText: public static void main(String... args) throws IOException`](../src/main/java/org/jsoup/examples/HtmlToPlainText.java#L33-L55) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-3"></a>
## examples.ListLinks

Source: [src/main/java/org/jsoup/examples/ListLinks.java:L1-60](../src/main/java/org/jsoup/examples/ListLinks.java#L1-L60).

| Declaration (source-linked) | Contract |
|---|---|
| [`ListLinks: public class ListLinks`](../src/main/java/org/jsoup/examples/ListLinks.java#L18-L60) | Example program to list links from a URL. |
| [`ListLinks: public static void main(String[] args) throws IOException`](../src/main/java/org/jsoup/examples/ListLinks.java#L19-L48) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-4"></a>
## examples.Wikipedia

Source: [src/main/java/org/jsoup/examples/Wikipedia.java:L1-30](../src/main/java/org/jsoup/examples/Wikipedia.java#L1-L30).

| Declaration (source-linked) | Contract |
|---|---|
| [`Wikipedia: public class Wikipedia`](../src/main/java/org/jsoup/examples/Wikipedia.java#L16-L30) | A simple example, used on the jsoup website. |
| [`Wikipedia: public static void main(String[] args) throws IOException`](../src/main/java/org/jsoup/examples/Wikipedia.java#L17-L25) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-5"></a>
## helper.DataUtil

Source: [src/main/java/org/jsoup/helper/DataUtil.java:L1-426](../src/main/java/org/jsoup/helper/DataUtil.java#L1-L426).

| Declaration (source-linked) | Contract |
|---|---|
| [`DataUtil: @SuppressWarnings("CharsetObjectCanBeUsed") public final class DataUtil`](../src/main/java/org/jsoup/helper/DataUtil.java#L45-L426) | Internal static utilities for handling data. |
| [`DataUtil: public static final Charset UTF_8 = Charset.forName("UTF-8")`](../src/main/java/org/jsoup/helper/DataUtil.java#L48-L48) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`DataUtil: public static Document load(File file, @Nullable String charsetName, String baseUri) throws IOException`](../src/main/java/org/jsoup/helper/DataUtil.java#L68-L70) | Loads and parses a file to a Document, with the HtmlParser.<br>**param:** file file to load<br>**param:** charsetName (optional) character set of input; specify null to attempt to autodetect. A BOM in the file will always override this setting.<br>**param:** baseUri base URI of document, to resolve relative links against<br>**return:** Document<br>**throws:** IOException on IO error |
| [`DataUtil: public static Document load(File file, @Nullable String charsetName, String baseUri, Parser parser) throws IOException`](../src/main/java/org/jsoup/helper/DataUtil.java#L86-L88) | Loads and parses a file to a Document.<br>**param:** file file to load<br>**param:** charsetName (optional) character set of input; specify null to attempt to autodetect. A BOM in the file will always override this setting.<br>**param:** baseUri base URI of document, to resolve relative links against<br>**param:** parser alternate Parser.xmlParser() parser to use.<br>**return:** Document<br>**throws:** IOException on IO error |
| [`DataUtil: public static Document load(Path path, @Nullable String charsetName, String baseUri) throws IOException`](../src/main/java/org/jsoup/helper/DataUtil.java#L101-L103) | Loads and parses a file to a Document, with the HtmlParser.<br>**param:** path file to load<br>**param:** charsetName (optional) character set of input; specify null to attempt to autodetect. A BOM in the file will always override this setting.<br>**param:** baseUri base URI of document, to resolve relative links against<br>**return:** Document<br>**throws:** IOException on IO error |
| [`DataUtil: public static Document load(Path path, @Nullable String charsetName, String baseUri, Parser parser) throws IOException`](../src/main/java/org/jsoup/helper/DataUtil.java#L119-L121) | Loads and parses a file to a Document.<br>**param:** path file to load<br>**param:** charsetName (optional) character set of input; specify null to attempt to autodetect. A BOM in the file will always override this setting.<br>**param:** baseUri base URI of document, to resolve relative links against<br>**param:** parser alternate Parser.xmlParser() parser to use.<br>**return:** Document<br>**throws:** IOException on IO error |
| [`DataUtil: public static StreamParser streamParser(Path path, @Nullable Charset charset, String baseUri, Parser parser) throws IOException`](../src/main/java/org/jsoup/helper/DataUtil.java#L139-L151) | Returns a StreamParser that will parse the supplied file progressively.<br>**param:** path file to load<br>**param:** charset (optional) character set of input; specify null to attempt to autodetect from metadata. A BOM in the file will always override this setting.<br>**param:** baseUri base URI of document, to resolve relative links against<br>**param:** parser underlying HTML or XML parser to use.<br>**return:** Document<br>**throws:** IOException on IO error |
| [`DataUtil: public static Document load(InputStream in, @Nullable String charsetName, String baseUri) throws IOException`](../src/main/java/org/jsoup/helper/DataUtil.java#L179-L181) | Parses a Document from an input steam.<br>**param:** in input stream to parse. The stream will be closed after reading.<br>**param:** charsetName character set of input (optional)<br>**param:** baseUri base URI of document, to resolve relative links against<br>**return:** Document<br>**throws:** IOException on IO error |
| [`DataUtil: public static Document load(InputStream in, @Nullable String charsetName, String baseUri, Parser parser) throws IOException`](../src/main/java/org/jsoup/helper/DataUtil.java#L192-L194) | Parses a Document from an input steam, using the provided Parser.<br>**param:** in input stream to parse. The stream will be closed after reading.<br>**param:** charsetName character set of input (optional)<br>**param:** baseUri base URI of document, to resolve relative links against<br>**param:** parser alternate Parser.xmlParser() parser to use.<br>**return:** Document<br>**throws:** IOException on IO error |
| [`DataUtil: public static ByteBuffer readToByteBuffer(InputStream inStream, int maxSize) throws IOException`](../src/main/java/org/jsoup/helper/DataUtil.java#L356-L358) | Read the input stream into a byte buffer.<br>**param:** inStream the input stream to read from<br>**param:** maxSize the maximum size in bytes to read from the stream. Set to 0 to be unlimited.<br>**return:** the filled byte buffer<br>**throws:** IOException if an exception occurs whilst reading from the input stream. |

<a id="section-13-6"></a>
## helper.HttpConnection

Source: [src/main/java/org/jsoup/helper/HttpConnection.java:L1-1473](../src/main/java/org/jsoup/helper/HttpConnection.java#L1-L1473).

| Declaration (source-linked) | Contract |
|---|---|
| [`HttpConnection: @SuppressWarnings("CharsetObjectCanBeUsed") public class HttpConnection implements Connection`](../src/main/java/org/jsoup/helper/HttpConnection.java#L59-L1473) | Implementation of Connection. |
| [`HttpConnection: public static final String CONTENT_ENCODING = "Content-Encoding"`](../src/main/java/org/jsoup/helper/HttpConnection.java#L61-L61) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: public static final String DEFAULT_UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36"`](../src/main/java/org/jsoup/helper/HttpConnection.java#L66-L67) | Many users would get caught by not setting a user-agent and therefore getting different responses on their desktop vs in jsoup, which would otherwise default to Java. |
| [`HttpConnection: public static final String CONTENT_TYPE = "Content-Type"`](../src/main/java/org/jsoup/helper/HttpConnection.java#L69-L69) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: public static final String MULTIPART_FORM_DATA = "multipart/form-data"`](../src/main/java/org/jsoup/helper/HttpConnection.java#L70-L70) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: public static final String FORM_URL_ENCODED = "application/x-www-form-urlencoded"`](../src/main/java/org/jsoup/helper/HttpConnection.java#L71-L71) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: public static Connection connect(String url)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L84-L88) | Create a new Connection, with the request URL specified.<br>**param:** url the URL to fetch from<br>**return:** a new Connection object |
| [`HttpConnection: public static Connection connect(URL url)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L95-L99) | Create a new Connection, with the request URL specified.<br>**param:** url the URL to fetch from<br>**return:** a new Connection object |
| [`HttpConnection: public HttpConnection()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L104-L107) | Create a new, empty HttpConnection. |
| [`HttpConnection: @Override public Connection newRequest()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L130-L134) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection url(URL url)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L142-L146) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection url(String url)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L148-L157) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection proxy(@Nullable Proxy proxy)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L159-L163) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection proxy(String host, int port)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L165-L169) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection userAgent(String userAgent)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L171-L176) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection timeout(int millis)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L178-L182) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection maxBodySize(int bytes)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L184-L188) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection followRedirects(boolean followRedirects)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L190-L194) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection referrer(String referrer)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L196-L201) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection method(Method method)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L203-L207) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection ignoreHttpErrors(boolean ignoreHttpErrors)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L209-L213) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection ignoreContentType(boolean ignoreContentType)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L215-L219) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection data(String key, String value)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L221-L225) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection sslContext(SSLContext sslContext)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L227-L231) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection data(String key, String filename, InputStream inputStream)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L233-L237) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection data(String key, String filename, InputStream inputStream, String contentType)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L239-L243) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection data(Map<String, String> data)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L245-L252) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection data(String... keyvals)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L254-L266) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection data(Collection<Connection.KeyVal> data)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L268-L275) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection.@Nullable KeyVal data(String key)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L277-L285) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection requestBody(String body)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L287-L291) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection requestBodyStream(InputStream stream)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L293-L297) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection header(String name, String value)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L299-L303) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection headers(Map<String,String> headers)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L305-L312) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection cookie(String name, String value)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L314-L318) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection cookies(Map<String, String> cookies)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L320-L327) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection cookieStore(CookieStore cookieStore)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L329-L334) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public CookieStore cookieStore()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L336-L339) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection parser(Parser parser)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L341-L345) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Document get() throws IOException`](../src/main/java/org/jsoup/helper/HttpConnection.java#L347-L353) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Document post() throws IOException`](../src/main/java/org/jsoup/helper/HttpConnection.java#L355-L361) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection.Response execute() throws IOException`](../src/main/java/org/jsoup/helper/HttpConnection.java#L363-L367) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection.Request request()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L369-L372) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection request(Connection.Request request)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L374-L378) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection.Response response()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L380-L386) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection response(Connection.Response response)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L388-L392) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection postDataCharset(String charset)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L394-L398) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection auth(@Nullable RequestAuthenticator authenticator)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L400-L403) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection: @Override public Connection onResponseProgress(Progress<Connection.Response> handler)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L405-L408) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: public static class Request extends HttpConnection.Base<Connection.Request> implements Connection.Request`](../src/main/java/org/jsoup/helper/HttpConnection.java#L608-L830) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override @Nullable public Proxy proxy()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L669-L672) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override public Request proxy(@Nullable Proxy proxy)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L674-L678) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override public Request proxy(String host, int port)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L680-L684) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override public int timeout()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L686-L689) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override public Request timeout(int millis)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L691-L696) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override public int maxBodySize()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L698-L701) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override public Connection.Request maxBodySize(int bytes)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L703-L708) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override public boolean followRedirects()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L710-L713) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override public Connection.Request followRedirects(boolean followRedirects)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L715-L719) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override public boolean ignoreHttpErrors()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L721-L724) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override @Nullable public SSLSocketFactory sslSocketFactory()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L726-L729) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override @Nullable public SSLContext sslContext()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L731-L734) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override public Connection.Request sslContext(SSLContext sslContext)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L736-L740) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override public Connection.Request ignoreHttpErrors(boolean ignoreHttpErrors)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L742-L746) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override public boolean ignoreContentType()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L748-L751) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override public Connection.Request ignoreContentType(boolean ignoreContentType)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L753-L757) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override public Request data(Connection.KeyVal keyval)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L759-L764) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override public Collection<Connection.KeyVal> data()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L766-L769) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override public Connection.Request requestBody(@Nullable String body)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L771-L775) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override @Nullable public String requestBody()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L777-L780) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override public Connection.Request requestBodyStream(InputStream stream)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L782-L786) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override public Request parser(Parser parser)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L793-L798) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override public Parser parser()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L800-L803) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override public Connection.Request postDataCharset(String charset)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L805-L811) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override public String postDataCharset()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L813-L816) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override public Connection.Request auth(@Nullable RequestAuthenticator authenticator)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L822-L825) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Request: @Override @Nullable public RequestAuthenticator auth()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L827-L829) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Response: public static class Response extends HttpConnection.Base<Connection.Response> implements Connection.Response`](../src/main/java/org/jsoup/helper/HttpConnection.java#L832-L1382) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Response: @Override public int statusCode()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1009-L1012) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Response: @Override public String statusMessage()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1014-L1017) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Response: @Override @Nullable public String charset()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1019-L1022) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Response: @Override public Response charset(String charset)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1024-L1028) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Response: @Override @Nullable public String contentType()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1030-L1033) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Response: @Override public Document parse() throws IOException`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1050-L1058) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Response: @Override public StreamParser streamParser() throws IOException`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1060-L1074) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Response: @Override public Connection.Response readFully() throws IOException`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1079-L1093) | Reads the bodyStream into byteData. |
| [`HttpConnection.Response: @Override public String readBody() throws IOException`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1107-L1111) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Response: @Override public String body()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1113-L1122) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Response: @Override public byte[] bodyAsBytes()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1124-L1141) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Response: @Override public BufferedInputStream bodyStream()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1143-L1158) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.Response: @Override public boolean isTruncated()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1160-L1163) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.KeyVal: public static class KeyVal implements Connection.KeyVal`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1393-L1472) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.KeyVal: public static KeyVal create(String key, String value)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1399-L1401) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.KeyVal: public static KeyVal create(String key, String filename, InputStream stream)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1403-L1406) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.KeyVal: @Override public KeyVal key(String key)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1415-L1420) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.KeyVal: @Override public String key()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1422-L1425) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.KeyVal: @Override public KeyVal value(String value)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1427-L1432) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.KeyVal: @Override public String value()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1434-L1437) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.KeyVal: @Override public KeyVal inputStream(InputStream inputStream)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1439-L1444) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.KeyVal: @Override @Nullable public InputStream inputStream()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1446-L1449) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.KeyVal: @Override public boolean hasInputStream()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1451-L1454) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.KeyVal: @Override public Connection.KeyVal contentType(String contentType)`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1456-L1461) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.KeyVal: @Override @Nullable public String contentType()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1463-L1466) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpConnection.KeyVal: @Override public String toString()`](../src/main/java/org/jsoup/helper/HttpConnection.java#L1468-L1471) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-7"></a>
## helper.Regex

Source: [src/main/java/org/jsoup/helper/Regex.java:L1-119](../src/main/java/org/jsoup/helper/Regex.java#L1-L119).

| Declaration (source-linked) | Contract |
|---|---|
| [`Regex: public class Regex`](../src/main/java/org/jsoup/helper/Regex.java#L19-L119) | A regular expression abstraction. |
| [`Regex: public static Regex compile(String regex)`](../src/main/java/org/jsoup/helper/Regex.java#L35-L45) | Compile a regex, using re2j if enabled and available; otherwise JDK regex.<br>**param:** regex the regex to compile<br>**return:** the compiled regex<br>**throws:** ValidationException if the regex is invalid |
| [`Regex: public static Regex fromPattern(Pattern pattern)`](../src/main/java/org/jsoup/helper/Regex.java#L48-L50) | Wraps an existing JDK Pattern (for API compat); doesn't switch |
| [`Regex: public static boolean usingRe2j()`](../src/main/java/org/jsoup/helper/Regex.java#L56-L58) | Checks if re2j is available (on classpath) and enabled (via system property).<br>**return:** true if re2j is available and enabled |
| [`Regex: public Matcher matcher(CharSequence input)`](../src/main/java/org/jsoup/helper/Regex.java#L94-L96) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Regex: @Override public String toString()`](../src/main/java/org/jsoup/helper/Regex.java#L98-L101) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Regex.Matcher: public interface Matcher`](../src/main/java/org/jsoup/helper/Regex.java#L103-L105) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Regex.Matcher: boolean find()`](../src/main/java/org/jsoup/helper/Regex.java#L104-L104) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-8"></a>
## helper.RequestAuthenticator

Source: [src/main/java/org/jsoup/helper/RequestAuthenticator.java:L1-92](../src/main/java/org/jsoup/helper/RequestAuthenticator.java#L1-L92).

| Declaration (source-linked) | Contract |
|---|---|
| [`RequestAuthenticator: @FunctionalInterface public interface RequestAuthenticator`](../src/main/java/org/jsoup/helper/RequestAuthenticator.java#L14-L92) | A RequestAuthenticator is used in Connection to authenticate if required to proxies and web servers. |
| [`RequestAuthenticator: @Nullable PasswordAuthentication authenticate(Context auth)`](../src/main/java/org/jsoup/helper/RequestAuthenticator.java#L23-L24) | Provide authentication credentials for the provided Request Context.<br>**param:** auth the request context including URL, type (Server or Proxy), and realm.<br>**return:** credentials for the request. May return null if they are not applicable -- but the request will likely fail, as this method is only called if the request asked for authentication. |
| [`RequestAuthenticator.Context: class Context`](../src/main/java/org/jsoup/helper/RequestAuthenticator.java#L29-L90) | Provides details for the request, to determine the appropriate credentials to return. |
| [`RequestAuthenticator.Context: public URL url()`](../src/main/java/org/jsoup/helper/RequestAuthenticator.java#L44-L46) | Get the URL that is being requested.<br>**return:** URL |
| [`RequestAuthenticator.Context: public Authenticator.RequestorType type()`](../src/main/java/org/jsoup/helper/RequestAuthenticator.java#L53-L55) | Get the requestor type: Authenticator.RequestorType.PROXY PROXY if a proxy is requesting authentication, or Authenticator.RequestorType.SERVER SERVER if the URL's server is requesting.<br>**return:** requestor type |
| [`RequestAuthenticator.Context: public String realm()`](../src/main/java/org/jsoup/helper/RequestAuthenticator.java#L61-L63) | Get the realm of the authentication request.<br>**return:** realm of the authentication request |
| [`RequestAuthenticator.Context: public boolean isProxy()`](../src/main/java/org/jsoup/helper/RequestAuthenticator.java#L69-L71) | Gets if the authentication request is for a proxy.<br>**return:** true if type==proxy. |
| [`RequestAuthenticator.Context: public boolean isServer()`](../src/main/java/org/jsoup/helper/RequestAuthenticator.java#L77-L79) | Gets if the authentication request is for a server.<br>**return:** true if type==server. |
| [`RequestAuthenticator.Context: public PasswordAuthentication credentials(String username, String password)`](../src/main/java/org/jsoup/helper/RequestAuthenticator.java#L87-L89) | Helper method to return a PasswordAuthentication object.<br>**param:** username username credential<br>**param:** password password credential<br>**return:** a constructed PasswordAuthentication |

<a id="section-13-9"></a>
## helper.Validate

Source: [src/main/java/org/jsoup/helper/Validate.java:L1-208](../src/main/java/org/jsoup/helper/Validate.java#L1-L208).

| Declaration (source-linked) | Contract |
|---|---|
| [`Validate: public final class Validate`](../src/main/java/org/jsoup/helper/Validate.java#L8-L208) | Validators to check that method arguments meet expectations. |
| [`Validate: public static void notNull(@Nullable Object obj)`](../src/main/java/org/jsoup/helper/Validate.java#L17-L20) | Validates that the object is not null<br>**param:** obj object to test<br>**throws:** ValidationException if the object is null |
| [`Validate: public static void notNullParam(@Nullable final Object obj, final String param)`](../src/main/java/org/jsoup/helper/Validate.java#L29-L32) | Validates that the parameter is not null<br>**param:** obj the parameter to test<br>**param:** param the name of the parameter, for presentation in the validation exception.<br>**throws:** ValidationException if the object is null |
| [`Validate: public static void notNull(@Nullable Object obj, String msg)`](../src/main/java/org/jsoup/helper/Validate.java#L40-L43) | Validates that the object is not null<br>**param:** obj object to test<br>**param:** msg message to include in the Exception if validation fails<br>**throws:** ValidationException if the object is null |
| [`Validate: public static <T> T expectNotNull(@Nullable T obj)`](../src/main/java/org/jsoup/helper/Validate.java#L53-L57) | Verifies the input object is not null, and returns that object, maintaining its type.<br>**param:** obj nullable object to cast to not-null<br>**return:** the object, or throws an exception if it is null<br>**throws:** ValidationException if the object is null |
| [`Validate: public static <T> T expectNotNull(@Nullable T obj, String msg, Object... args)`](../src/main/java/org/jsoup/helper/Validate.java#L69-L73) | Verifies the input object is not null, and returns that object, maintaining its type.<br>**param:** obj nullable object to cast to not-null<br>**param:** msg the String format message to include in the validation exception when thrown<br>**param:** args the arguments to the msg<br>**return:** the object, or throws an exception if it is null<br>**throws:** ValidationException if the object is null |
| [`Validate: public static void isTrue(boolean val)`](../src/main/java/org/jsoup/helper/Validate.java#L80-L83) | Validates that the value is true<br>**param:** val object to test<br>**throws:** ValidationException if the object is not true |
| [`Validate: public static void isTrue(boolean val, String msg)`](../src/main/java/org/jsoup/helper/Validate.java#L91-L94) | Validates that the value is true<br>**param:** val object to test<br>**param:** msg message to include in the Exception if validation fails<br>**throws:** ValidationException if the object is not true |
| [`Validate: public static void isFalse(boolean val)`](../src/main/java/org/jsoup/helper/Validate.java#L101-L104) | Validates that the value is false<br>**param:** val object to test<br>**throws:** ValidationException if the object is not false |
| [`Validate: public static void isFalse(boolean val, String msg)`](../src/main/java/org/jsoup/helper/Validate.java#L112-L115) | Validates that the value is false<br>**param:** val object to test<br>**param:** msg message to include in the Exception if validation fails<br>**throws:** ValidationException if the object is not false |
| [`Validate: public static void noNullElements(Object[] objects)`](../src/main/java/org/jsoup/helper/Validate.java#L122-L124) | Validates that the array contains no null elements<br>**param:** objects the array to test<br>**throws:** ValidationException if the array contains a null element |
| [`Validate: public static void noNullElements(Object[] objects, String msg)`](../src/main/java/org/jsoup/helper/Validate.java#L132-L136) | Validates that the array contains no null elements<br>**param:** objects the array to test<br>**param:** msg message to include in the Exception if validation fails<br>**throws:** ValidationException if the array contains a null element |
| [`Validate: public static void notEmpty(@Nullable String string)`](../src/main/java/org/jsoup/helper/Validate.java#L143-L146) | Validates that the string is not null and is not empty<br>**param:** string the string to test<br>**throws:** ValidationException if the string is null or empty |
| [`Validate: public static void notEmptyParam(@Nullable final String string, final String param)`](../src/main/java/org/jsoup/helper/Validate.java#L154-L157) | Validates that the string parameter is not null and is not empty<br>**param:** string the string to test<br>**param:** param the name of the parameter, for presentation in the validation exception.<br>**throws:** ValidationException if the string is null or empty |
| [`Validate: public static void notEmpty(@Nullable String string, String msg)`](../src/main/java/org/jsoup/helper/Validate.java#L165-L168) | Validates that the string is not null and is not empty<br>**param:** string the string to test<br>**param:** msg message to include in the Exception if validation fails<br>**throws:** ValidationException if the string is null or empty |
| [`Validate: public static void wtf(String msg)`](../src/main/java/org/jsoup/helper/Validate.java#L175-L177) | Blow up if we reach an unexpected state.<br>**param:** msg message to think about<br>**throws:** IllegalStateException if we reach this state |
| [`Validate: public static void fail(String msg)`](../src/main/java/org/jsoup/helper/Validate.java#L184-L186) | Cause a failure.<br>**param:** msg message to output.<br>**throws:** IllegalStateException if we reach this state |
| [`Validate: public static void fail(String msg, Object... args)`](../src/main/java/org/jsoup/helper/Validate.java#L205-L207) | Cause a failure.<br>**param:** msg message to output.<br>**param:** args the format arguments to the msg<br>**throws:** IllegalStateException if we reach this state |

<a id="section-13-10"></a>
## helper.ValidationException

Source: [src/main/java/org/jsoup/helper/ValidationException.java:L1-34](../src/main/java/org/jsoup/helper/ValidationException.java#L1-L34).

| Declaration (source-linked) | Contract |
|---|---|
| [`ValidationException: public class ValidationException extends IllegalArgumentException`](../src/main/java/org/jsoup/helper/ValidationException.java#L9-L34) | Validation exceptions, as thrown by the methods in Validate. |
| [`ValidationException: public static final String Validator = Validate.class.getName()`](../src/main/java/org/jsoup/helper/ValidationException.java#L11-L11) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`ValidationException: public ValidationException(String msg)`](../src/main/java/org/jsoup/helper/ValidationException.java#L13-L15) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`ValidationException: @Override public synchronized Throwable fillInStackTrace()`](../src/main/java/org/jsoup/helper/ValidationException.java#L17-L33) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-11"></a>
## helper.W3CDom

Source: [src/main/java/org/jsoup/helper/W3CDom.java:L1-609](../src/main/java/org/jsoup/helper/W3CDom.java#L1-L609).

| Declaration (source-linked) | Contract |
|---|---|
| [`W3CDom: public class W3CDom`](../src/main/java/org/jsoup/helper/W3CDom.java#L55-L609) | Helper class to transform a org.jsoup.nodes.Document to a org.w3c.dom.Document org.w3c.dom.Document, for integration with toolsets that use the W3C DOM. |
| [`W3CDom: public static final String SourceProperty = "jsoupSource"`](../src/main/java/org/jsoup/helper/W3CDom.java#L57-L57) | For W3C Documents created by this class, this property is set on each node to link back to the original jsoup node. |
| [`W3CDom: public static final String XPathFactoryProperty = "javax.xml.xpath.XPathFactory:jsoup"`](../src/main/java/org/jsoup/helper/W3CDom.java#L65-L65) | To get support for XPath versions &gt; 1, set this property to the classname of an alternate XPathFactory implementation. (For e.g. net.sf.saxon.xpath.XPathFactoryImpl). |
| [`W3CDom: protected DocumentBuilderFactory factory`](../src/main/java/org/jsoup/helper/W3CDom.java#L67-L67) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`W3CDom: public W3CDom()`](../src/main/java/org/jsoup/helper/W3CDom.java#L70-L73) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`W3CDom: public boolean namespaceAware()`](../src/main/java/org/jsoup/helper/W3CDom.java#L80-L82) | Returns if this W3C DOM is namespace aware.<br>**return:** the current namespace aware setting. |
| [`W3CDom: public W3CDom namespaceAware(boolean namespaceAware)`](../src/main/java/org/jsoup/helper/W3CDom.java#L91-L95) | Update the namespace aware setting.<br>**param:** namespaceAware the updated setting<br>**return:** this W3CDom, for chaining. |
| [`W3CDom: public static Document convert(org.jsoup.nodes.Document in)`](../src/main/java/org/jsoup/helper/W3CDom.java#L103-L105) | Converts a jsoup DOM to a W3C DOM.<br>**param:** in jsoup Document<br>**return:** W3C Document |
| [`W3CDom: public static String asString(Document doc, @Nullable Map<String, String> properties)`](../src/main/java/org/jsoup/helper/W3CDom.java#L126-L155) | Serialize a W3C document to a String.<br>**param:** doc Document<br>**param:** properties (optional/nullable) the output properties to use. See Transformer.setOutputProperties(Properties) and OutputKeys<br>**return:** Document as string |
| [`W3CDom: public static HashMap<String, String> OutputHtml()`](../src/main/java/org/jsoup/helper/W3CDom.java#L164-L166) | Canned default for HTML output. |
| [`W3CDom: public static HashMap<String, String> OutputXml()`](../src/main/java/org/jsoup/helper/W3CDom.java#L169-L171) | Canned default for XML output. |
| [`W3CDom: public Document fromJsoup(org.jsoup.nodes.Document in)`](../src/main/java/org/jsoup/helper/W3CDom.java#L187-L190) | Convert a jsoup Document to a W3C Document.<br>**param:** in jsoup doc<br>**return:** a W3C DOM Document representing the jsoup Document or Element contents. |
| [`W3CDom: public Document fromJsoup(org.jsoup.nodes.Element in)`](../src/main/java/org/jsoup/helper/W3CDom.java#L203-L219) | Convert a jsoup DOM to a W3C Document.<br>**param:** in jsoup element or doc<br>**return:** a W3C DOM Document representing the jsoup Document or Element contents. |
| [`W3CDom: public void convert(org.jsoup.nodes.Document in, Document out)`](../src/main/java/org/jsoup/helper/W3CDom.java#L229-L232) | Converts a jsoup document into the provided W3C Document.<br>**param:** in jsoup doc<br>**param:** out w3c doc |
| [`W3CDom: public void convert(org.jsoup.nodes.Element in, Document out)`](../src/main/java/org/jsoup/helper/W3CDom.java#L242-L256) | Converts a jsoup element into the provided W3C Document.<br>**param:** in jsoup element<br>**param:** out w3c doc |
| [`W3CDom: public NodeList selectXpath(String xpath, Document doc)`](../src/main/java/org/jsoup/helper/W3CDom.java#L264-L266) | Evaluate an XPath query against the supplied document, and return the results.<br>**param:** xpath an XPath query<br>**param:** doc the document to evaluate against<br>**return:** the matches nodes |
| [`W3CDom: public NodeList selectXpath(String xpath, Node contextNode)`](../src/main/java/org/jsoup/helper/W3CDom.java#L274-L294) | Evaluate an XPath query against the supplied context node, and return the results.<br>**param:** xpath an XPath query<br>**param:** contextNode the context node to evaluate against<br>**return:** the matches nodes |
| [`W3CDom: public <T extends org.jsoup.nodes.Node> List<T> sourceNodes(NodeList nodeList, Class<T> nodeType)`](../src/main/java/org/jsoup/helper/W3CDom.java#L303-L316) | Retrieves the original jsoup DOM nodes from a nodelist created by this convertor.<br>**param:** nodeList the W3C nodes to get the original jsoup nodes from<br>**param:** nodeType the jsoup node type to retrieve (e.g. Element, DataNode, etc)<br>**param:** node type<br>**return:** a list of the original nodes |
| [`W3CDom: public Node contextNode(Document wDoc)`](../src/main/java/org/jsoup/helper/W3CDom.java#L323-L325) | For a Document created by .fromJsoup(org.jsoup.nodes.Element), retrieves the W3C context node.<br>**param:** wDoc Document created by this class<br>**return:** the corresponding W3C Node to the jsoup Element that was used as the creating context. |
| [`W3CDom: public String asString(Document doc)`](../src/main/java/org/jsoup/helper/W3CDom.java#L335-L337) | Serialize a W3C document that was created by .fromJsoup(org.jsoup.nodes.Element) to a String.<br>**param:** doc Document<br>**return:** Document as string |
| [`W3CDom.W3CBuilder: protected static class W3CBuilder implements NodeVisitor`](../src/main/java/org/jsoup/helper/W3CDom.java#L342-L607) | Implements the conversion by walking the input. |
| [`W3CDom.W3CBuilder: public W3CBuilder(Document doc)`](../src/main/java/org/jsoup/helper/W3CDom.java#L352-L358) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`W3CDom.W3CBuilder: @Override public void head(org.jsoup.nodes.Node source, int depth)`](../src/main/java/org/jsoup/helper/W3CDom.java#L371-L390) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`W3CDom.W3CBuilder: @Override public void tail(org.jsoup.nodes.Node source, int depth)`](../src/main/java/org/jsoup/helper/W3CDom.java#L479-L490) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-12"></a>
## HttpStatusException

Source: [src/main/java/org/jsoup/HttpStatusException.java:L1-25](../src/main/java/org/jsoup/HttpStatusException.java#L1-L25).

| Declaration (source-linked) | Contract |
|---|---|
| [`HttpStatusException: public class HttpStatusException extends IOException`](../src/main/java/org/jsoup/HttpStatusException.java#L8-L25) | Signals that a HTTP request resulted in a not OK HTTP response. |
| [`HttpStatusException: public HttpStatusException(String message, int statusCode, String url)`](../src/main/java/org/jsoup/HttpStatusException.java#L12-L16) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpStatusException: public int getStatusCode()`](../src/main/java/org/jsoup/HttpStatusException.java#L18-L20) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HttpStatusException: public String getUrl()`](../src/main/java/org/jsoup/HttpStatusException.java#L22-L24) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-13"></a>
## Jsoup

Source: [src/main/java/org/jsoup/Jsoup.java:L1-437](../src/main/java/org/jsoup/Jsoup.java#L1-L437).

| Declaration (source-linked) | Contract |
|---|---|
| [`Jsoup: public class Jsoup`](../src/main/java/org/jsoup/Jsoup.java#L25-L437) | The core public access point to the jsoup functionality. |
| [`Jsoup: public static Document parse(String html, String baseUri)`](../src/main/java/org/jsoup/Jsoup.java#L36-L38) | Parse HTML into a Document.<br>**param:** html HTML to parse<br>**param:** baseUri The URL where the HTML was retrieved from. Used to resolve relative URLs to absolute URLs, that occur before the HTML declares a tag.<br>**return:** sane HTML |
| [`Jsoup: public static Document parse(String html, String baseUri, Parser parser)`](../src/main/java/org/jsoup/Jsoup.java#L50-L52) | Parse HTML into a Document, using the provided Parser.<br>**param:** html HTML to parse<br>**param:** baseUri The URL where the HTML was retrieved from. Used to resolve relative URLs to absolute URLs, that occur before the HTML declares a tag.<br>**param:** parser alternate Parser.xmlParser() parser to use.<br>**return:** sane HTML |
| [`Jsoup: public static Document parse(String html, Parser parser)`](../src/main/java/org/jsoup/Jsoup.java#L64-L66) | Parse HTML into a Document, using the provided Parser.<br>**param:** html HTML to parse before the HTML declares a tag.<br>**param:** parser alternate Parser.xmlParser() parser to use.<br>**return:** sane HTML |
| [`Jsoup: public static Document parse(String html)`](../src/main/java/org/jsoup/Jsoup.java#L77-L79) | Parse HTML into a Document.<br>**param:** html HTML to parse<br>**return:** sane HTML |
| [`Jsoup: public static Connection connect(String url)`](../src/main/java/org/jsoup/Jsoup.java#L94-L96) | Creates a new Connection (session), with the defined request URL.<br>**param:** url URL to connect to. The protocol must be http or https.<br>**return:** the connection. You can add data, cookies, and headers; set the user-agent, referrer, method; and then execute. |
| [`Jsoup: public static Connection newSession()`](../src/main/java/org/jsoup/Jsoup.java#L121-L123) | Creates a new Connection to use as a session.<br>**return:** a connection |
| [`Jsoup: public static Document parse(File file, @Nullable String charsetName, String baseUri) throws IOException`](../src/main/java/org/jsoup/Jsoup.java#L136-L138) | Parse the contents of a file as HTML.<br>**param:** file file to load HTML from. Supports gzipped files (ending in .z or .gz).<br>**param:** charsetName (optional) character set of file contents. Set to null to determine from http-equiv meta tag, if present, or fall back to UTF-8 (which is often safe to do).<br>**param:** baseUri The URL where the HTML was retrieved from, to resolve relative links against.<br>**return:** sane HTML<br>**throws:** IOException if the file could not be found, or read, or if the charsetName is invalid. |
| [`Jsoup: public static Document parse(File file, @Nullable String charsetName) throws IOException`](../src/main/java/org/jsoup/Jsoup.java#L151-L153) | Parse the contents of a file as HTML.<br>**param:** file file to load HTML from. Supports gzipped files (ending in .z or .gz).<br>**param:** charsetName (optional) character set of file contents. Set to null to determine from http-equiv meta tag, if present, or fall back to UTF-8 (which is often safe to do).<br>**return:** sane HTML<br>**throws:** IOException if the file could not be found, or read, or if the charsetName is invalid. |
| [`Jsoup: public static Document parse(File file) throws IOException`](../src/main/java/org/jsoup/Jsoup.java#L168-L170) | Parse the contents of a file as HTML.<br>**param:** file the file to load HTML from. Supports gzipped files (ending in .z or .gz).<br>**return:** sane HTML<br>**throws:** IOException if the file could not be found or read. |
| [`Jsoup: public static Document parse(File file, @Nullable String charsetName, String baseUri, Parser parser) throws IOException`](../src/main/java/org/jsoup/Jsoup.java#L185-L187) | Parse the contents of a file as HTML.<br>**param:** file file to load HTML from. Supports gzipped files (ending in .z or .gz).<br>**param:** charsetName (optional) character set of file contents. Set to null to determine from http-equiv meta tag, if present, or fall back to UTF-8 (which is often safe to do).<br>**param:** baseUri The URL where the HTML was retrieved from, to resolve relative links against.<br>**param:** parser alternate Parser.xmlParser() parser to use.<br>**return:** sane HTML<br>**throws:** IOException if the file could not be found, or read, or if the charsetName is invalid. |
| [`Jsoup: public static Document parse(Path path, @Nullable String charsetName, String baseUri) throws IOException`](../src/main/java/org/jsoup/Jsoup.java#L201-L203) | Parse the contents of a file as HTML.<br>**param:** path file to load HTML from. Supports gzipped files (ending in .z or .gz).<br>**param:** charsetName (optional) character set of file contents. Set to null to determine from http-equiv meta tag, if present, or fall back to UTF-8 (which is often safe to do).<br>**param:** baseUri The URL where the HTML was retrieved from, to resolve relative links against.<br>**return:** sane HTML<br>**throws:** IOException if the file could not be found, or read, or if the charsetName is invalid. |
| [`Jsoup: public static Document parse(Path path, @Nullable String charsetName) throws IOException`](../src/main/java/org/jsoup/Jsoup.java#L217-L219) | Parse the contents of a file as HTML.<br>**param:** path file to load HTML from. Supports gzipped files (ending in .z or .gz).<br>**param:** charsetName (optional) character set of file contents. Set to null to determine from http-equiv meta tag, if present, or fall back to UTF-8 (which is often safe to do).<br>**return:** sane HTML<br>**throws:** IOException if the file could not be found, or read, or if the charsetName is invalid. |
| [`Jsoup: public static Document parse(Path path) throws IOException`](../src/main/java/org/jsoup/Jsoup.java#L234-L236) | Parse the contents of a file as HTML.<br>**param:** path the file to load HTML from. Supports gzipped files (ending in .z or .gz).<br>**return:** sane HTML<br>**throws:** IOException if the file could not be found or read. |
| [`Jsoup: public static Document parse(Path path, @Nullable String charsetName, String baseUri, Parser parser) throws IOException`](../src/main/java/org/jsoup/Jsoup.java#L251-L253) | Parse the contents of a file as HTML.<br>**param:** path file to load HTML from. Supports gzipped files (ending in .z or .gz).<br>**param:** charsetName (optional) character set of file contents. Set to null to determine from http-equiv meta tag, if present, or fall back to UTF-8 (which is often safe to do).<br>**param:** baseUri The URL where the HTML was retrieved from, to resolve relative links against.<br>**param:** parser alternate Parser.xmlParser() parser to use.<br>**return:** sane HTML<br>**throws:** IOException if the file could not be found, or read, or if the charsetName is invalid. |
| [`Jsoup: public static Document parse(InputStream in, @Nullable String charsetName, String baseUri) throws IOException`](../src/main/java/org/jsoup/Jsoup.java#L266-L268) | Read an input stream, and parse it to a Document.<br>**param:** in input stream to read. The stream will be closed after reading.<br>**param:** charsetName (optional) character set of file contents. Set to null to determine from http-equiv meta tag, if present, or fall back to UTF-8 (which is often safe to do).<br>**param:** baseUri The URL where the HTML was retrieved from, to resolve relative links against.<br>**return:** sane HTML<br>**throws:** IOException if the stream could not be read, or if the charsetName is invalid. |
| [`Jsoup: public static Document parse(InputStream in, @Nullable String charsetName, String baseUri, Parser parser) throws IOException`](../src/main/java/org/jsoup/Jsoup.java#L283-L285) | Read an input stream, and parse it to a Document.<br>**param:** in input stream to read. Make sure to close it after parsing.<br>**param:** charsetName (optional) character set of file contents. Set to null to determine from http-equiv meta tag, if present, or fall back to UTF-8 (which is often safe to do).<br>**param:** baseUri The URL where the HTML was retrieved from, to resolve relative links against.<br>**param:** parser alternate Parser.xmlParser() parser to use.<br>**return:** sane HTML<br>**throws:** IOException if the stream could not be read, or if the charsetName is invalid. |
| [`Jsoup: public static Document parseBodyFragment(String bodyHtml, String baseUri)`](../src/main/java/org/jsoup/Jsoup.java#L296-L298) | Parse a fragment of HTML, with the assumption that it forms the body of the HTML.<br>**param:** bodyHtml body HTML fragment<br>**param:** baseUri URL to resolve relative URLs against.<br>**return:** sane HTML document |
| [`Jsoup: public static Document parseBodyFragment(String bodyHtml)`](../src/main/java/org/jsoup/Jsoup.java#L308-L310) | Parse a fragment of HTML, with the assumption that it forms the body of the HTML.<br>**param:** bodyHtml body HTML fragment<br>**return:** sane HTML document |
| [`Jsoup: public static Document parse(URL url, int timeoutMillis) throws IOException`](../src/main/java/org/jsoup/Jsoup.java#L329-L333) | Fetch a URL, and parse it as HTML.<br>**param:** url URL to fetch (with a GET). The protocol must be http or https.<br>**param:** timeoutMillis Connection and read timeout, in milliseconds. If exceeded, IOException is thrown.<br>**return:** The parsed HTML.<br>**throws:** java.net.MalformedURLException if the request URL is not a HTTP or HTTPS URL, or is otherwise malformed<br>**throws:** HttpStatusException if the response is not OK and HTTP response errors are not ignored<br>**throws:** UnsupportedMimeTypeException if the response mime type is not supported and those errors are not ignored<br>**throws:** java.net.SocketTimeoutException if the connection times out<br>**throws:** IOException if a connection or read error occurs |
| [`Jsoup: public static String clean(String bodyHtml, String baseUri, Safelist safelist)`](../src/main/java/org/jsoup/Jsoup.java#L346-L355) | Get safe HTML from untrusted input HTML, by parsing input HTML and filtering it through an allow-list of safe tags and attributes.<br>**param:** bodyHtml input untrusted HTML (body fragment)<br>**param:** baseUri URL to resolve relative URLs against<br>**param:** safelist list of permitted HTML elements<br>**return:** safe HTML (body fragment) |
| [`Jsoup: public static String clean(String bodyHtml, Safelist safelist)`](../src/main/java/org/jsoup/Jsoup.java#L387-L389) | Get safe HTML from untrusted input HTML, by parsing input HTML and filtering it through a safe-list of permitted tags and attributes.<br>**param:** bodyHtml input untrusted HTML (body fragment)<br>**param:** safelist list of permitted HTML elements<br>**return:** safe HTML (body fragment) |
| [`Jsoup: public static String clean(String bodyHtml, String baseUri, Safelist safelist, Document.OutputSettings outputSettings)`](../src/main/java/org/jsoup/Jsoup.java#L405-L411) | Get safe HTML from untrusted input HTML, by parsing input HTML and filtering it through a safe-list of permitted tags and attributes.<br>**param:** bodyHtml input untrusted HTML (body fragment)<br>**param:** baseUri URL to resolve relative URLs against<br>**param:** safelist list of permitted HTML elements<br>**param:** outputSettings document output settings; use to control pretty-printing and entity escape modes<br>**return:** safe HTML (body fragment) |
| [`Jsoup: public static boolean isValid(String bodyHtml, Safelist safelist)`](../src/main/java/org/jsoup/Jsoup.java#L434-L436) | Test if the input body HTML has only tags and attributes allowed by the Safelist.<br>**param:** bodyHtml HTML to test<br>**param:** safelist safelist to test against<br>**return:** true if no tags or attributes were removed; false otherwise |

<a id="section-13-14"></a>
## nodes.Attribute

Source: [src/main/java/org/jsoup/nodes/Attribute.java:L1-325](../src/main/java/org/jsoup/nodes/Attribute.java#L1-L325).

| Declaration (source-linked) | Contract |
|---|---|
| [`Attribute: public class Attribute implements Map.Entry<String, String>, Cloneable`](../src/main/java/org/jsoup/nodes/Attribute.java#L20-L325) | Represents one attribute as a key/value pair. |
| [`Attribute: public Attribute(String key, @Nullable String value)`](../src/main/java/org/jsoup/nodes/Attribute.java#L38-L40) | Create a new attribute from unencoded (raw) key and value.<br>**param:** key attribute key<br>**param:** value attribute value (may be null) |
| [`Attribute: public Attribute(String key, @Nullable String val, @Nullable Attributes parent)`](../src/main/java/org/jsoup/nodes/Attribute.java#L48-L55) | Create a new attribute from unencoded (raw) key and value.<br>**param:** key attribute key<br>**param:** val attribute value (may be null)<br>**param:** parent the containing Attributes (this Attribute is not automatically added to said Attributes) |
| [`Attribute: @Override public String getKey()`](../src/main/java/org/jsoup/nodes/Attribute.java#L61-L64) | Get the attribute's key (aka name).<br>**return:** the attribute key |
| [`Attribute: public void setKey(String key)`](../src/main/java/org/jsoup/nodes/Attribute.java#L70-L82) | Set the attribute key.<br>**param:** key the new key; must not be null |
| [`Attribute: @Override public String getValue()`](../src/main/java/org/jsoup/nodes/Attribute.java#L88-L91) | Get the attribute value.<br>**return:** the attribute value |
| [`Attribute: public boolean hasDeclaredValue()`](../src/main/java/org/jsoup/nodes/Attribute.java#L97-L99) | Check if this Attribute has a value.<br>**return:** if this is a boolean attribute / attribute without a value |
| [`Attribute: @Override public String setValue(@Nullable String val)`](../src/main/java/org/jsoup/nodes/Attribute.java#L106-L117) | Set the attribute value.<br>**param:** val the new attribute value; may be null (to set an enabled boolean attribute)<br>**return:** the previous value (if was null; an empty string) |
| [`Attribute: public String prefix()`](../src/main/java/org/jsoup/nodes/Attribute.java#L126-L130) | Get this attribute's key prefix, if it has one; else the empty string.<br>**return:** the tag's prefix |
| [`Attribute: public String localName()`](../src/main/java/org/jsoup/nodes/Attribute.java#L139-L143) | Get this attribute's local name.<br>**return:** the tag's local name |
| [`Attribute: public String namespace()`](../src/main/java/org/jsoup/nodes/Attribute.java#L151-L159) | Get this attribute's namespace URI, if the attribute was prefixed with a defined namespace name.<br>**return:** the tag's namespace URI, or empty string if not defined |
| [`Attribute: public String html()`](../src/main/java/org/jsoup/nodes/Attribute.java#L165-L169) | Get the HTML representation of this attribute; e.g. href="index.html".<br>**return:** HTML |
| [`Attribute: public Range.AttributeRange sourceRange()`](../src/main/java/org/jsoup/nodes/Attribute.java#L183-L186) | Get the source ranges (start to end positions) in the original input source from which this attribute's name and value were parsed.<br>**return:** the ranges for the attribute's name and value, or untracked if the attribute does not exist or its range was not tracked. |
| [`Attribute: public static String getValidKey(String key, Syntax syntax)`](../src/main/java/org/jsoup/nodes/Attribute.java#L218-L228) | Get a valid key for the output syntax.<br>**param:** key the input key<br>**param:** syntax HTML or XML<br>**return:** a valid key for the output syntax |
| [`Attribute: @Override public String toString()`](../src/main/java/org/jsoup/nodes/Attribute.java#L267-L270) | Get the string representation of this attribute, implemented as .html().<br>**return:** string |
| [`Attribute: public static Attribute createFromEncoded(String unencodedKey, String encodedValue)`](../src/main/java/org/jsoup/nodes/Attribute.java#L278-L281) | Create a new Attribute from an unencoded key and a HTML attribute encoded value.<br>**param:** unencodedKey assumes the key is not encoded, as can be only run of simple \w chars.<br>**param:** encodedValue HTML attribute encoded value<br>**return:** attribute |
| [`Attribute: protected boolean isDataAttribute()`](../src/main/java/org/jsoup/nodes/Attribute.java#L283-L285) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Attribute: protected static boolean isDataAttribute(String key)`](../src/main/java/org/jsoup/nodes/Attribute.java#L287-L289) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Attribute: protected static boolean shouldCollapseAttribute(final String key, @Nullable final String val, final Document.OutputSettings out)`](../src/main/java/org/jsoup/nodes/Attribute.java#L292-L295) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Attribute: public static boolean isBooleanAttribute(final String key)`](../src/main/java/org/jsoup/nodes/Attribute.java#L300-L302) | Checks if this attribute name is defined as a boolean attribute in HTML5 |
| [`Attribute: @Override public boolean equals(@Nullable Object o)`](../src/main/java/org/jsoup/nodes/Attribute.java#L304-L310) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Attribute: @Override public int hashCode()`](../src/main/java/org/jsoup/nodes/Attribute.java#L312-L315) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Attribute: @Override public Attribute clone()`](../src/main/java/org/jsoup/nodes/Attribute.java#L317-L324) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-15"></a>
## nodes.Attributes

Source: [src/main/java/org/jsoup/nodes/Attributes.java:L1-779](../src/main/java/org/jsoup/nodes/Attributes.java#L1-L779).

| Declaration (source-linked) | Contract |
|---|---|
| [`Attributes: public class Attributes implements Iterable<Attribute>, Cloneable`](../src/main/java/org/jsoup/nodes/Attributes.java#L46-L779) | The attributes of an Element. |
| [`Attributes: protected static final String dataPrefix = "data-"`](../src/main/java/org/jsoup/nodes/Attributes.java#L51-L51) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Attributes: public String get(String key)`](../src/main/java/org/jsoup/nodes/Attributes.java#L139-L142) | Get an attribute value by key.<br>**param:** key the (case-sensitive) attribute key<br>**return:** the attribute value if set; or empty string if not set (or a boolean attribute). |
| [`Attributes: @Nullable public Attribute attribute(String key)`](../src/main/java/org/jsoup/nodes/Attributes.java#L152-L155) | Get an Attribute by key.<br>**param:** key the (case-sensitive) attribute key<br>**return:** the Attribute for this key, or null if not present. |
| [`Attributes: public String getIgnoreCase(String key)`](../src/main/java/org/jsoup/nodes/Attributes.java#L162-L165) | Get an attribute's value by case-insensitive key<br>**param:** key the attribute name<br>**return:** the first matching attribute value if set; or empty string if not set (ora boolean attribute). |
| [`Attributes: public Attributes add(String key, @Nullable String value)`](../src/main/java/org/jsoup/nodes/Attributes.java#L171-L174) | Adds a new attribute. |
| [`Attributes: public Attributes put(String key, @Nullable String value)`](../src/main/java/org/jsoup/nodes/Attributes.java#L189-L197) | Set a new attribute, or replace an existing one by key.<br>**param:** key case sensitive attribute key (not null)<br>**param:** value attribute value (which can be null, to set a true boolean attribute)<br>**return:** these attributes, for chaining |
| [`Attributes: @Nullable public Object userData(String key)`](../src/main/java/org/jsoup/nodes/Attributes.java#L233-L239) | Get an arbitrary user-data object by key.<br>**param:** key case-sensitive key to the object.<br>**return:** the object associated to this key, or null if not found. |
| [`Attributes: public Attributes userData(String key, @Nullable Object value)`](../src/main/java/org/jsoup/nodes/Attributes.java#L249-L256) | Set an arbitrary user-data object by key.<br>**param:** key case-sensitive key<br>**param:** value object value. Providing a null value has the effect of removing the key from the userData map.<br>**return:** these attributes |
| [`Attributes: public Attributes put(String key, boolean value)`](../src/main/java/org/jsoup/nodes/Attributes.java#L309-L315) | Set a new boolean attribute.<br>**param:** key case insensitive attribute key<br>**param:** value attribute value<br>**return:** these attributes, for chaining |
| [`Attributes: public Attributes put(Attribute attribute)`](../src/main/java/org/jsoup/nodes/Attributes.java#L322-L327) | Set a new attribute, or replace an existing one by key.<br>**param:** attribute attribute with case-sensitive key<br>**return:** these attributes, for chaining |
| [`Attributes: public void remove(String key)`](../src/main/java/org/jsoup/nodes/Attributes.java#L352-L356) | Remove an attribute by key.<br>**param:** key attribute key to remove |
| [`Attributes: public void removeIgnoreCase(String key)`](../src/main/java/org/jsoup/nodes/Attributes.java#L362-L366) | Remove an attribute by key.<br>**param:** key attribute key to remove |
| [`Attributes: public boolean hasKey(String key)`](../src/main/java/org/jsoup/nodes/Attributes.java#L373-L375) | Tests if these attributes contain an attribute with this key.<br>**param:** key case-sensitive key to check for<br>**return:** true if key exists, false otherwise |
| [`Attributes: public boolean hasKeyIgnoreCase(String key)`](../src/main/java/org/jsoup/nodes/Attributes.java#L382-L384) | Tests if these attributes contain an attribute with this key.<br>**param:** key key to check for<br>**return:** true if key exists, false otherwise |
| [`Attributes: public boolean hasDeclaredValueForKey(String key)`](../src/main/java/org/jsoup/nodes/Attributes.java#L391-L394) | Check if these attributes contain an attribute with a value for this key.<br>**param:** key key to check for<br>**return:** true if key exists, and it has a value |
| [`Attributes: public boolean hasDeclaredValueForKeyIgnoreCase(String key)`](../src/main/java/org/jsoup/nodes/Attributes.java#L401-L404) | Check if these attributes contain an attribute with a value for this key.<br>**param:** key case-insensitive key to check for<br>**return:** true if key exists, and it has a value |
| [`Attributes: public int size()`](../src/main/java/org/jsoup/nodes/Attributes.java#L413-L420) | Get the number of attributes in this set, excluding any internal-only attributes (e.g. user data).<br>**return:** size |
| [`Attributes: public boolean isEmpty()`](../src/main/java/org/jsoup/nodes/Attributes.java#L426-L428) | Test if this Attributes list is empty. |
| [`Attributes: public void addAll(Attributes incoming)`](../src/main/java/org/jsoup/nodes/Attributes.java#L434-L447) | Add all the attributes from the incoming set to this set.<br>**param:** incoming attributes to add to these attributes. |
| [`Attributes: public Range.AttributeRange sourceRange(String key)`](../src/main/java/org/jsoup/nodes/Attributes.java#L462-L467) | Get the source ranges (start to end position) in the original input source from which this attribute's name and value were parsed.<br>**param:** key the attribute name<br>**return:** the ranges for the attribute's name and value, or untracked if the attribute does not exist or its range was not tracked. |
| [`Attributes: @Override public Iterator<Attribute> iterator()`](../src/main/java/org/jsoup/nodes/Attributes.java#L469-L512) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Attributes: @Override public boolean hasNext()`](../src/main/java/org/jsoup/nodes/Attributes.java#L476-L489) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Attributes: @Override public Attribute next()`](../src/main/java/org/jsoup/nodes/Attributes.java#L491-L500) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Attributes: @Override public void remove()`](../src/main/java/org/jsoup/nodes/Attributes.java#L506-L510) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Attributes: public List<Attribute> asList()`](../src/main/java/org/jsoup/nodes/Attributes.java#L518-L529) | Get the attributes as a List, for iteration.<br>**return:** a view of the attributes as an unmodifiable List. |
| [`Attributes: public Map<String, String> dataset()`](../src/main/java/org/jsoup/nodes/Attributes.java#L536-L538) | Retrieves a filtered view of attributes that are HTML5 custom data attributes; that is, attributes with keys starting with data-.<br>**return:** map of custom data attributes. |
| [`Attributes: public String html()`](../src/main/java/org/jsoup/nodes/Attributes.java#L544-L548) | Get the HTML representation of these attributes.<br>**return:** HTML |
| [`Attributes: @Override public String toString()`](../src/main/java/org/jsoup/nodes/Attributes.java#L593-L596) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Attributes: @Override public boolean equals(@Nullable Object o)`](../src/main/java/org/jsoup/nodes/Attributes.java#L605-L627) | Checks if these attributes have the same names and values as another set, ignoring attribute order.<br>**param:** o attributes to compare with<br>**return:** if both sets of attributes have the same content |
| [`Attributes: @Override public int hashCode()`](../src/main/java/org/jsoup/nodes/Attributes.java#L634-L644) | Calculates an order-independent hash code from attribute names and values, excluding internal attributes.<br>**return:** calculated hashcode |
| [`Attributes: @Override @SuppressWarnings("unchecked") public Attributes clone()`](../src/main/java/org/jsoup/nodes/Attributes.java#L646-L672) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Attributes: public void normalize()`](../src/main/java/org/jsoup/nodes/Attributes.java#L677-L685) | Internal method. |
| [`Attributes: public int deduplicate(ParseSettings settings)`](../src/main/java/org/jsoup/nodes/Attributes.java#L692-L708) | Internal method.<br>**param:** settings case sensitivity<br>**return:** number of removed dupes |

<a id="section-13-16"></a>
## nodes.CDataNode

Source: [src/main/java/org/jsoup/nodes/CDataNode.java:L1-39](../src/main/java/org/jsoup/nodes/CDataNode.java#L1-L39).

| Declaration (source-linked) | Contract |
|---|---|
| [`CDataNode: public class CDataNode extends TextNode`](../src/main/java/org/jsoup/nodes/CDataNode.java#L8-L39) | A Character Data node, to support CDATA sections. |
| [`CDataNode: public CDataNode(String text)`](../src/main/java/org/jsoup/nodes/CDataNode.java#L9-L11) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`CDataNode: @Override public String nodeName()`](../src/main/java/org/jsoup/nodes/CDataNode.java#L13-L16) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`CDataNode: @Override public String text()`](../src/main/java/org/jsoup/nodes/CDataNode.java#L22-L25) | Get the un-encoded, non-normalized text content of this CDataNode.<br>**return:** un-encoded, non-normalized text |
| [`CDataNode: @Override public CDataNode clone()`](../src/main/java/org/jsoup/nodes/CDataNode.java#L35-L38) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-17"></a>
## nodes.Comment

Source: [src/main/java/org/jsoup/nodes/Comment.java:L1-81](../src/main/java/org/jsoup/nodes/Comment.java#L1-L81).

| Declaration (source-linked) | Contract |
|---|---|
| [`Comment: public class Comment extends LeafNode`](../src/main/java/org/jsoup/nodes/Comment.java#L13-L81) | A comment node. |
| [`Comment: public Comment(String data)`](../src/main/java/org/jsoup/nodes/Comment.java#L18-L20) | Create a new comment node.<br>**param:** data The contents of the comment |
| [`Comment: @Override public String nodeName()`](../src/main/java/org/jsoup/nodes/Comment.java#L22-L24) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Comment: public String getData()`](../src/main/java/org/jsoup/nodes/Comment.java#L30-L32) | Get the contents of the comment.<br>**return:** comment content |
| [`Comment: public Comment setData(String data)`](../src/main/java/org/jsoup/nodes/Comment.java#L34-L37) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Comment: @Override public Comment clone()`](../src/main/java/org/jsoup/nodes/Comment.java#L47-L50) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Comment: public boolean isXmlDeclaration()`](../src/main/java/org/jsoup/nodes/Comment.java#L59-L62) | Check if this comment looks like an XML Declaration.<br>**return:** true if it looks like, maybe, it's an XML Declaration. |
| [`Comment: public @Nullable XmlDeclaration asXmlDeclaration()`](../src/main/java/org/jsoup/nodes/Comment.java#L73-L80) | Attempt to cast this comment to an XML Declaration node.<br>**return:** an XML declaration if it could be parsed as one, null otherwise. |

<a id="section-13-18"></a>
## nodes.DataNode

Source: [src/main/java/org/jsoup/nodes/DataNode.java:L1-63](../src/main/java/org/jsoup/nodes/DataNode.java#L1-L63).

| Declaration (source-linked) | Contract |
|---|---|
| [`DataNode: public class DataNode extends LeafNode`](../src/main/java/org/jsoup/nodes/DataNode.java#L9-L63) | A data node, for contents of style, script tags etc, where contents should not show in text(). |
| [`DataNode: public DataNode(String data)`](../src/main/java/org/jsoup/nodes/DataNode.java#L15-L17) | Create a new DataNode.<br>**param:** data data contents |
| [`DataNode: @Override public String nodeName()`](../src/main/java/org/jsoup/nodes/DataNode.java#L19-L21) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`DataNode: public String getWholeData()`](../src/main/java/org/jsoup/nodes/DataNode.java#L27-L29) | Get the data contents of this node.<br>**return:** data |
| [`DataNode: public DataNode setWholeData(String data)`](../src/main/java/org/jsoup/nodes/DataNode.java#L36-L39) | Set the data contents of this node.<br>**param:** data un-encoded data<br>**return:** this node, for chaining |
| [`DataNode: @Override public DataNode clone()`](../src/main/java/org/jsoup/nodes/DataNode.java#L59-L62) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-19"></a>
## nodes.Document

Source: [src/main/java/org/jsoup/nodes/Document.java:L1-595](../src/main/java/org/jsoup/nodes/Document.java#L1-L595).

| Declaration (source-linked) | Contract |
|---|---|
| [`Document: public class Document extends Element`](../src/main/java/org/jsoup/nodes/Document.java#L26-L595) | A HTML Document. |
| [`Document: public Document(String namespace, String baseUri)`](../src/main/java/org/jsoup/nodes/Document.java#L40-L42) | Create a new, empty Document, in the specified namespace.<br>**param:** namespace the namespace of this Document's root node.<br>**param:** baseUri base URI of document |
| [`Document: public Document(String baseUri)`](../src/main/java/org/jsoup/nodes/Document.java#L56-L58) | Create a new, empty Document, in the HTML namespace.<br>**param:** baseUri base URI of document |
| [`Document: public static Document createShell(String baseUri)`](../src/main/java/org/jsoup/nodes/Document.java#L65-L74) | Create a valid, empty shell of an HTML document, suitable for adding more elements to.<br>**param:** baseUri baseUri of document<br>**return:** document with html, head, and body elements. |
| [`Document: public String location()`](../src/main/java/org/jsoup/nodes/Document.java#L82-L84) | Get the URL this Document was parsed from.<br>**return:** location |
| [`Document: public Connection connection()`](../src/main/java/org/jsoup/nodes/Document.java#L92-L97) | Returns the Connection (Request/Response) object that was used to fetch this document, if any; otherwise, a new default Connection object.<br>**return:** the Connection (session) associated with this Document, or an empty one otherwise. |
| [`Document: public @Nullable DocumentType documentType()`](../src/main/java/org/jsoup/nodes/Document.java#L103-L111) | Returns this Document's doctype.<br>**return:** document type, or null if not set |
| [`Document: public Element head()`](../src/main/java/org/jsoup/nodes/Document.java#L135-L144) | Get this document's head element.<br>**return:** head element. |
| [`Document: public Element body()`](../src/main/java/org/jsoup/nodes/Document.java#L155-L164) | Get this document's or element.<br>**return:** body element for documents with a , a new element if the document had no contents, or the outermost element for frameset documents. |
| [`Document: public List<FormElement> forms()`](../src/main/java/org/jsoup/nodes/Document.java#L173-L175) | Get each of the elements contained in this document.<br>**return:** a List of FormElement objects, which will be empty if there are none. |
| [`Document: public FormElement expectForm(String cssQuery)`](../src/main/java/org/jsoup/nodes/Document.java#L185-L192) | Selects the first FormElement in this document that matches the query.<br>**param:** cssQuery a Selector CSS query<br>**return:** the first matching element<br>**throws:** IllegalArgumentException if no match is found |
| [`Document: public String title()`](../src/main/java/org/jsoup/nodes/Document.java#L198-L202) | Get the string contents of the document's title element.<br>**return:** Trimmed title, or empty string if none set. |
| [`Document: public void title(String title)`](../src/main/java/org/jsoup/nodes/Document.java#L210-L216) | Set the document's title element.<br>**param:** title string to set as title |
| [`Document: public Element createElement(String tagName)`](../src/main/java/org/jsoup/nodes/Document.java#L223-L228) | Create a new Element, with this document's base uri.<br>**param:** tagName element tag name (e.g. a)<br>**return:** new element |
| [`Document: @Override protected void outerHtml(QuietAppendable accum)`](../src/main/java/org/jsoup/nodes/Document.java#L231-L234) | Append the HTML of this Document to the supplied QuietAppendable. |
| [`Document: @Override public Element text(String text)`](../src/main/java/org/jsoup/nodes/Document.java#L241-L245) | Set the text of the body of this document.<br>**param:** text un-encoded text<br>**return:** this document |
| [`Document: @Override public String nodeName()`](../src/main/java/org/jsoup/nodes/Document.java#L247-L250) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Document: public void charset(Charset charset)`](../src/main/java/org/jsoup/nodes/Document.java#L270-L273) | Set the output character set of this Document.<br>**param:** charset Charset |
| [`Document: public Charset charset()`](../src/main/java/org/jsoup/nodes/Document.java#L281-L283) | Get the output character set of this Document.<br>**return:** the current Charset |
| [`Document: @Override public Document clone()`](../src/main/java/org/jsoup/nodes/Document.java#L285-L291) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Document: @Override public Document shallowClone()`](../src/main/java/org/jsoup/nodes/Document.java#L293-L299) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Document.OutputSettings: public static class OutputSettings implements Cloneable`](../src/main/java/org/jsoup/nodes/Document.java#L335-L528) | A Document's output settings control the form of the text() and html() methods. |
| [`Document.OutputSettings.Syntax: public enum Syntax`](../src/main/java/org/jsoup/nodes/Document.java#L339-L339) | The output serialization syntax. |
| [`Document.OutputSettings: public OutputSettings()`](../src/main/java/org/jsoup/nodes/Document.java#L352-L353) | Create a new OutputSettings object, with the default settings (UTF-8, HTML, EscapeMode.base, pretty-printing, indent amount of 1). |
| [`Document.OutputSettings: public Entities.EscapeMode escapeMode()`](../src/main/java/org/jsoup/nodes/Document.java#L367-L369) | Get the document's current entity escape mode: xhtml , the minimal named entities in XHTML / XML base , which provides a limited set of named HTML entities and escapes other characters as numbered entities for maximum compatibility extended , which uses the complete set of HTML named entities.<br>**return:** the document's current escape mode |
| [`Document.OutputSettings: public OutputSettings escapeMode(Entities.EscapeMode escapeMode)`](../src/main/java/org/jsoup/nodes/Document.java#L377-L380) | Set the document's escape mode, which determines how characters are escaped when the output character set does not support a given character:- using either a named or a numbered escape.<br>**param:** escapeMode the new escape mode to use<br>**return:** the document's output settings, for chaining |
| [`Document.OutputSettings: public Charset charset()`](../src/main/java/org/jsoup/nodes/Document.java#L390-L392) | Get the document's current output charset, which is used to control which characters are escaped when generating HTML (via the html() methods), and which are kept intact.<br>**return:** the document's current charset. |
| [`Document.OutputSettings: public OutputSettings charset(Charset charset)`](../src/main/java/org/jsoup/nodes/Document.java#L399-L402) | Update the document's output charset.<br>**param:** charset the new charset to use.<br>**return:** the document's output settings, for chaining |
| [`Document.OutputSettings: public OutputSettings charset(String charset)`](../src/main/java/org/jsoup/nodes/Document.java#L409-L412) | Update the document's output charset.<br>**param:** charset the new charset (by name) to use.<br>**return:** the document's output settings, for chaining |
| [`Document.OutputSettings: public Syntax syntax()`](../src/main/java/org/jsoup/nodes/Document.java#L418-L420) | Get the document's current output syntax.<br>**return:** current syntax |
| [`Document.OutputSettings: public OutputSettings syntax(Syntax syntax)`](../src/main/java/org/jsoup/nodes/Document.java#L430-L435) | Set the document's output syntax.<br>**param:** syntax serialization syntax<br>**return:** the document's output settings, for chaining |
| [`Document.OutputSettings: public boolean prettyPrint()`](../src/main/java/org/jsoup/nodes/Document.java#L442-L444) | Get if pretty printing is enabled.<br>**return:** if pretty printing is enabled. |
| [`Document.OutputSettings: public OutputSettings prettyPrint(boolean pretty)`](../src/main/java/org/jsoup/nodes/Document.java#L451-L454) | Enable or disable pretty printing.<br>**param:** pretty new pretty print setting<br>**return:** this, for chaining |
| [`Document.OutputSettings: public boolean outline()`](../src/main/java/org/jsoup/nodes/Document.java#L461-L463) | Get if outline mode is enabled.<br>**return:** if outline mode is enabled. |
| [`Document.OutputSettings: public OutputSettings outline(boolean outlineMode)`](../src/main/java/org/jsoup/nodes/Document.java#L470-L473) | Enable or disable HTML outline mode.<br>**param:** outlineMode new outline setting<br>**return:** this, for chaining |
| [`Document.OutputSettings: public int indentAmount()`](../src/main/java/org/jsoup/nodes/Document.java#L479-L481) | Get the current tag indent amount, used when pretty printing.<br>**return:** the current indent amount |
| [`Document.OutputSettings: public OutputSettings indentAmount(int indentAmount)`](../src/main/java/org/jsoup/nodes/Document.java#L488-L492) | Set the indent amount for pretty printing<br>**param:** indentAmount number of spaces to use for indenting each level. Must be &gt;= 0.<br>**return:** this, for chaining |
| [`Document.OutputSettings: public int maxPaddingWidth()`](../src/main/java/org/jsoup/nodes/Document.java#L499-L501) | Get the current max padding amount, used when pretty printing so very deeply nested nodes don't get insane padding amounts.<br>**return:** the current indent amount |
| [`Document.OutputSettings: public OutputSettings maxPaddingWidth(int maxPaddingWidth)`](../src/main/java/org/jsoup/nodes/Document.java#L509-L513) | Set the max padding amount for pretty printing so very deeply nested nodes don't get insane padding amounts.<br>**param:** maxPaddingWidth number of spaces to use for indenting each level of nested nodes. Must be &gt;= -1. Default is 30 and -1 means unlimited.<br>**return:** this, for chaining |
| [`Document.OutputSettings: @Override public OutputSettings clone()`](../src/main/java/org/jsoup/nodes/Document.java#L515-L527) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Document: public OutputSettings outputSettings()`](../src/main/java/org/jsoup/nodes/Document.java#L534-L536) | Get the document's current output settings.<br>**return:** the document's current output settings. |
| [`Document: public Document outputSettings(OutputSettings outputSettings)`](../src/main/java/org/jsoup/nodes/Document.java#L543-L547) | Set the document's output settings.<br>**param:** outputSettings new output settings.<br>**return:** this document, for chaining. |
| [`Document.QuirksMode: public enum QuirksMode`](../src/main/java/org/jsoup/nodes/Document.java#L549-L551) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Document: public QuirksMode quirksMode()`](../src/main/java/org/jsoup/nodes/Document.java#L553-L555) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Document: public Document quirksMode(QuirksMode quirksMode)`](../src/main/java/org/jsoup/nodes/Document.java#L557-L560) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Document: public Parser parser()`](../src/main/java/org/jsoup/nodes/Document.java#L566-L568) | Get the parser that was used to parse this document.<br>**return:** the parser |
| [`Document: public Document parser(Parser parser)`](../src/main/java/org/jsoup/nodes/Document.java#L576-L579) | Set the parser used to create this document.<br>**param:** parser the configured parser to use when further parsing is required for this document.<br>**return:** this document, for chaining. |
| [`Document: public Document connection(Connection connection)`](../src/main/java/org/jsoup/nodes/Document.java#L590-L594) | Set the Connection used to fetch this document.<br>**param:** connection to set<br>**return:** this document, for chaining |

<a id="section-13-20"></a>
## nodes.DocumentType

Source: [src/main/java/org/jsoup/nodes/DocumentType.java:L1-119](../src/main/java/org/jsoup/nodes/DocumentType.java#L1-L119).

| Declaration (source-linked) | Contract |
|---|---|
| [`DocumentType: public class DocumentType extends LeafNode`](../src/main/java/org/jsoup/nodes/DocumentType.java#L13-L119) | A node. |
| [`DocumentType: public static final String PUBLIC_KEY = "PUBLIC"`](../src/main/java/org/jsoup/nodes/DocumentType.java#L15-L15) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`DocumentType: public static final String SYSTEM_KEY = "SYSTEM"`](../src/main/java/org/jsoup/nodes/DocumentType.java#L16-L16) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`DocumentType: public DocumentType(String name, String publicId, String systemId)`](../src/main/java/org/jsoup/nodes/DocumentType.java#L29-L38) | Create a new doctype element.<br>**param:** name the doctype's name<br>**param:** publicId the doctype's public ID<br>**param:** systemId the doctype's system ID |
| [`DocumentType: public void setPubSysKey(@Nullable String value)`](../src/main/java/org/jsoup/nodes/DocumentType.java#L40-L43) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`DocumentType: public void setInternalSubset(String value)`](../src/main/java/org/jsoup/nodes/DocumentType.java#L49-L51) | Sets the raw XML internal subset for serialization.<br>**param:** value the internal subset contents |
| [`DocumentType: public String name()`](../src/main/java/org/jsoup/nodes/DocumentType.java#L64-L66) | Get this doctype's name (when set, or empty string)<br>**return:** doctype name |
| [`DocumentType: public String publicId()`](../src/main/java/org/jsoup/nodes/DocumentType.java#L72-L74) | Get this doctype's Public ID (when set, or empty string)<br>**return:** doctype Public ID |
| [`DocumentType: public String systemId()`](../src/main/java/org/jsoup/nodes/DocumentType.java#L80-L82) | Get this doctype's System ID (when set, or empty string)<br>**return:** doctype System ID |
| [`DocumentType: @Override public String nodeName()`](../src/main/java/org/jsoup/nodes/DocumentType.java#L84-L87) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-21"></a>
## nodes.Element

Source: [src/main/java/org/jsoup/nodes/Element.java:L1-2205](../src/main/java/org/jsoup/nodes/Element.java#L1-L2205).

| Declaration (source-linked) | Contract |
|---|---|
| [`Element: public class Element extends Node implements Iterable<Element>`](../src/main/java/org/jsoup/nodes/Element.java#L56-L2205) | An HTML Element consists of a tag name, attributes, and child nodes (including text nodes and other elements). |
| [`Element: public Element(String tag, String namespace)`](../src/main/java/org/jsoup/nodes/Element.java#L69-L71) | Create a new, standalone element, in the specified namespace.<br>**param:** tag tag name<br>**param:** namespace namespace for this element |
| [`Element: public Element(String tag)`](../src/main/java/org/jsoup/nodes/Element.java#L78-L80) | Create a new, standalone element, in the HTML namespace.<br>**param:** tag tag name |
| [`Element: public Element(Tag tag, @Nullable String baseUri, @Nullable Attributes attributes)`](../src/main/java/org/jsoup/nodes/Element.java#L91-L97) | Create a new, standalone Element. (Standalone in that it has no parent.)<br>**param:** tag tag of this element<br>**param:** baseUri the base URI (optional, may be null to inherit from parent, or "" to clear parent's)<br>**param:** attributes initial attributes (optional, may be null) |
| [`Element: public Element(Tag tag, @Nullable String baseUri)`](../src/main/java/org/jsoup/nodes/Element.java#L106-L108) | Create a new Element from a Tag and a base URI.<br>**param:** tag element tag<br>**param:** baseUri the base URI of this element. Optional, and will inherit from its parent, if any. |
| [`Element: protected boolean hasChildNodes()`](../src/main/java/org/jsoup/nodes/Element.java#L113-L115) | Internal test to check if a nodelist object has been created. |
| [`Element: @Override protected List<Node> ensureChildNodes()`](../src/main/java/org/jsoup/nodes/Element.java#L117-L122) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Element: @Override protected boolean hasAttributes()`](../src/main/java/org/jsoup/nodes/Element.java#L124-L127) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Element: @Override public Attributes attributes()`](../src/main/java/org/jsoup/nodes/Element.java#L129-L134) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Element: @Override public String baseUri()`](../src/main/java/org/jsoup/nodes/Element.java#L136-L140) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Element: @Override protected void doSetBaseUri(String baseUri)`](../src/main/java/org/jsoup/nodes/Element.java#L153-L156) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Element: @Override public int childNodeSize()`](../src/main/java/org/jsoup/nodes/Element.java#L158-L161) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Element: @Override public String nodeName()`](../src/main/java/org/jsoup/nodes/Element.java#L163-L166) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Element: public String tagName()`](../src/main/java/org/jsoup/nodes/Element.java#L174-L176) | Get the name of the tag for this element.<br>**return:** the tag name |
| [`Element: @Override public String normalName()`](../src/main/java/org/jsoup/nodes/Element.java#L183-L186) | Get the normalized name of this Element's tag.<br>**return:** normal name |
| [`Element: public boolean elementIs(String normalName, String namespace)`](../src/main/java/org/jsoup/nodes/Element.java#L195-L197) | Test if this Element has the specified normalized name, and is in the specified namespace.<br>**param:** normalName a normalized element name (e.g. div).<br>**param:** namespace the namespace<br>**return:** true if the element's normal name matches exactly, and is in the specified namespace |
| [`Element: public Element tagName(String tagName)`](../src/main/java/org/jsoup/nodes/Element.java#L207-L209) | Change (rename) the tag of this element.<br>**param:** tagName new tag name for this element<br>**return:** this element, for chaining |
| [`Element: public Element tagName(String tagName, String namespace)`](../src/main/java/org/jsoup/nodes/Element.java#L220-L226) | Change (rename) the tag of this element.<br>**param:** tagName new tag name for this element<br>**param:** namespace the new namespace for this element<br>**return:** this element, for chaining |
| [`Element: public Tag tag()`](../src/main/java/org/jsoup/nodes/Element.java#L233-L235) | Get the Tag for this element.<br>**return:** the tag object |
| [`Element: public Element tag(Tag tag)`](../src/main/java/org/jsoup/nodes/Element.java#L243-L247) | Change the Tag of this element.<br>**param:** tag the new tag<br>**return:** this element, for chaining |
| [`Element: public boolean isBlock()`](../src/main/java/org/jsoup/nodes/Element.java#L255-L257) | Test if this element is a block-level element. (E.g. == true or an inline element == false).<br>**return:** true if block, false if not (and thus inline) |
| [`Element: public String id()`](../src/main/java/org/jsoup/nodes/Element.java#L264-L266) | Get the id attribute of this element.<br>**return:** The id attribute, if present, or an empty string if not. |
| [`Element: public Element id(String id)`](../src/main/java/org/jsoup/nodes/Element.java#L273-L277) | Set the id attribute of this element.<br>**param:** id the ID value to use<br>**return:** this Element, for chaining |
| [`Element: @Override public Element attr(String attributeKey, String attributeValue)`](../src/main/java/org/jsoup/nodes/Element.java#L285-L288) | Set an attribute value on this element.<br>**return:** this element |
| [`Element: public Element attr(String attributeKey, boolean attributeValue)`](../src/main/java/org/jsoup/nodes/Element.java#L300-L303) | Set a boolean attribute value on this element.<br>**param:** attributeKey the attribute key<br>**param:** attributeValue the attribute value<br>**return:** this element |
| [`Element: @Nullable public Attribute attribute(String key)`](../src/main/java/org/jsoup/nodes/Element.java#L312-L314) | Get an Attribute by key.<br>**param:** key the (case-sensitive) attribute key<br>**return:** the Attribute for this key, or null if not present. |
| [`Element: public Map<String, String> dataset()`](../src/main/java/org/jsoup/nodes/Element.java#L329-L331) | Get this element's HTML5 custom data attributes.<br>**return:** a map of key=value custom data attributes. |
| [`Element: @Override @Nullable public final Element parent()`](../src/main/java/org/jsoup/nodes/Element.java#L333-L336) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Element: public Elements parents()`](../src/main/java/org/jsoup/nodes/Element.java#L342-L350) | Get this element's parent and ancestors, up to the document root.<br>**return:** this element's stack of parents, starting with the closest first. |
| [`Element: public Element child(int index)`](../src/main/java/org/jsoup/nodes/Element.java#L363-L376) | Get a child element of this element, by its 0-based index number.<br>**param:** index the index number of the element to retrieve<br>**return:** the child element, if it exists, otherwise throws an IndexOutOfBoundsException |
| [`Element: public int childrenSize()`](../src/main/java/org/jsoup/nodes/Element.java#L389-L392) | Get the number of child nodes of this element that are elements.<br>**return:** the number of child nodes that are elements |
| [`Element: public Elements children()`](../src/main/java/org/jsoup/nodes/Element.java#L402-L404) | Get this element's child elements.<br>**return:** child elements. If this element has no children, returns an empty list. |
| [`Element: public Stream<Element> stream()`](../src/main/java/org/jsoup/nodes/Element.java#L457-L459) | Returns a Stream of this Element and all of its descendant Elements.<br>**return:** a stream of this element and its descendants. |
| [`Element: public List<TextNode> textNodes()`](../src/main/java/org/jsoup/nodes/Element.java#L484-L486) | Get this element's child text nodes.<br>**return:** child text nodes. If this element has no text nodes, returns an empty list. For example, with the input HTML: One Two Three Four with the p element selected: p.text() = "One Two Three Four" p.ownText() = "One Three Four" p.children() = Elements[ , ] p.childNodes() = List ["One ", , " Three ", , " Four"] p.textNodes() = List ["One ", " Three ", " Four"] |
| [`Element: public List<DataNode> dataNodes()`](../src/main/java/org/jsoup/nodes/Element.java#L497-L499) | Get this element's child data nodes.<br>**return:** child data nodes. If this element has no data nodes, returns an empty list. |
| [`Element: public Elements select(String cssQuery)`](../src/main/java/org/jsoup/nodes/Element.java#L525-L527) | Find elements that match the Selector CSS query, with this element as the starting context.<br>**param:** cssQuery a Selector CSS-like query<br>**return:** an Elements list containing elements that match the query (empty if none match)<br>**throws:** Selector.SelectorParseException (unchecked) on an invalid CSS query. |
| [`Element: public Elements select(Evaluator evaluator)`](../src/main/java/org/jsoup/nodes/Element.java#L537-L539) | Find elements that match the supplied Evaluator.<br>**param:** evaluator an element evaluator<br>**return:** an Elements list containing elements that match the query (empty if none match) |
| [`Element: public Stream<Element> selectStream(String cssQuery)`](../src/main/java/org/jsoup/nodes/Element.java#L559-L561) | Selects elements from the given root that match the specified Selector CSS query, with this element as the starting context, and returns them as a lazy Stream.<br>**param:** cssQuery a Selector CSS-like query<br>**return:** a Stream containing elements that match the query (empty if none match)<br>**throws:** Selector.SelectorParseException (unchecked) on an invalid CSS query. |
| [`Element: public Stream<Element> selectStream(Evaluator evaluator)`](../src/main/java/org/jsoup/nodes/Element.java#L571-L573) | Find a Stream of elements that match the supplied Evaluator.<br>**param:** evaluator an element Evaluator<br>**return:** a Stream containing elements that match the query (empty if none match) |
| [`Element: public @Nullable Element selectFirst(String cssQuery)`](../src/main/java/org/jsoup/nodes/Element.java#L587-L589) | Find the first Element that matches the Selector CSS query, with this element as the starting context.<br>**param:** cssQuery cssQuery a Selector CSS-like query<br>**return:** the first matching element, or null if there is no match. |
| [`Element: public @Nullable Element selectFirst(Evaluator evaluator)`](../src/main/java/org/jsoup/nodes/Element.java#L599-L601) | Finds the first Element that matches the supplied Evaluator, with this element as the starting context, or null if none match.<br>**param:** evaluator an element evaluator<br>**return:** the first matching element (walking down the tree, starting from this element), or null if none match. |
| [`Element: public Element expectFirst(String cssQuery)`](../src/main/java/org/jsoup/nodes/Element.java#L611-L619) | Just like .selectFirst(String), but if there is no match, throws an IllegalArgumentException.<br>**param:** cssQuery a Selector CSS-like query<br>**return:** the first matching element<br>**throws:** IllegalArgumentException if no match is found |
| [`Element: public Nodes<Node> selectNodes(Evaluator evaluator)`](../src/main/java/org/jsoup/nodes/Element.java#L629-L631) | Find nodes that match the supplied Evaluator, with this element as the starting context.<br>**param:** evaluator an evaluator<br>**return:** a list of nodes that match the query (empty if none match) |
| [`Element: public Nodes<Node> selectNodes(String cssQuery)`](../src/main/java/org/jsoup/nodes/Element.java#L643-L645) | Find nodes that match the supplied Selector CSS query, with this element as the starting context.<br>**param:** cssQuery a Selector CSS query<br>**return:** a list of nodes that match the query (empty if none match) |
| [`Element: public <T extends Node> Nodes<T> selectNodes(Evaluator evaluator, Class<T> type)`](../src/main/java/org/jsoup/nodes/Element.java#L657-L660) | Find nodes that match the supplied Evaluator, with this element as the starting context.<br>**param:** evaluator an evaluator<br>**param:** type the type of node to collect (e.g. Element, LeafNode, TextNode etc)<br>**param:** the type of node to collect<br>**return:** a list of nodes that match the query (empty if none match) |
| [`Element: public <T extends Node> Nodes<T> selectNodes(String cssQuery, Class<T> type)`](../src/main/java/org/jsoup/nodes/Element.java#L675-L678) | Find nodes that match the supplied Selector CSS query, with this element as the starting context.<br>**param:** cssQuery a Selector CSS query<br>**param:** type the type of node to collect (e.g. Element, LeafNode, TextNode etc)<br>**param:** the type of node to collect<br>**return:** a list of nodes that match the query (empty if none match) |
| [`Element: public @Nullable <T extends Node> T selectFirstNode(String cssQuery, Class<T> type)`](../src/main/java/org/jsoup/nodes/Element.java#L692-L694) | Find the first Node that matches the Selector CSS query, with this element as the starting context.<br>**param:** cssQuery cssQuery a Selector CSS-like query<br>**return:** the first matching node, or null if there is no match. |
| [`Element: public @Nullable <T extends Node> T selectFirstNode(Evaluator evaluator, Class<T> type)`](../src/main/java/org/jsoup/nodes/Element.java#L705-L707) | Finds the first Node that matches the supplied Evaluator, with this element as the starting context, or null if none match.<br>**param:** evaluator an element evaluator<br>**return:** the first matching node (walking down the tree, starting from this element), or null if none match. |
| [`Element: public <T extends Node> T expectFirstNode(String cssQuery, Class<T> type)`](../src/main/java/org/jsoup/nodes/Element.java#L718-L726) | Just like .selectFirstNode(String, Class), but if there is no match, throws an IllegalArgumentException.<br>**param:** cssQuery a Selector CSS-like query<br>**return:** the first matching node<br>**throws:** IllegalArgumentException if no match is found |
| [`Element: public boolean is(String cssQuery)`](../src/main/java/org/jsoup/nodes/Element.java#L735-L737) | Checks if this element matches the given Selector CSS query.<br>**param:** cssQuery a Selector CSS query<br>**return:** if this element matches the query |
| [`Element: public boolean is(Evaluator evaluator)`](../src/main/java/org/jsoup/nodes/Element.java#L744-L746) | Check if this element matches the given evaluator.<br>**param:** evaluator an element evaluator<br>**return:** if this element matches |
| [`Element: public @Nullable Element closest(String cssQuery)`](../src/main/java/org/jsoup/nodes/Element.java#L755-L757) | Find the closest element up the tree of parents that matches the specified CSS query.<br>**param:** cssQuery a Selector CSS query<br>**return:** the closest ancestor element (possibly itself) that matches the provided evaluator. null if not found. |
| [`Element: public @Nullable Element closest(Evaluator evaluator)`](../src/main/java/org/jsoup/nodes/Element.java#L766-L769) | Find the closest element up the tree of parents that matches the specified evaluator.<br>**param:** evaluator a query evaluator<br>**return:** the closest ancestor element (possibly itself) that matches the provided evaluator. null if not found. |
| [`Element: public Elements selectXpath(String xpath)`](../src/main/java/org/jsoup/nodes/Element.java#L789-L791) | Find Elements that match the supplied {@index XPath} expression.<br>**param:** xpath XPath expression<br>**return:** matching elements, or an empty list if none match. |
| [`Element: public <T extends Node> List<T> selectXpath(String xpath, Class<T> nodeType)`](../src/main/java/org/jsoup/nodes/Element.java#L806-L808) | Find Nodes that match the supplied XPath expression.<br>**param:** xpath XPath expression<br>**param:** nodeType the jsoup node type to return<br>**return:** a list of matching nodes |
| [`Element: public Element appendChild(Node child)`](../src/main/java/org/jsoup/nodes/Element.java#L818-L827) | Insert a node to the end of this Element's children.<br>**param:** child node to add.<br>**return:** this Element, for chaining |
| [`Element: public Element appendChildren(Collection<? extends Node> children)`](../src/main/java/org/jsoup/nodes/Element.java#L836-L839) | Insert the given nodes to the end of this Element's children.<br>**param:** children nodes to add<br>**return:** this Element, for chaining |
| [`Element: public Element appendTo(Element parent)`](../src/main/java/org/jsoup/nodes/Element.java#L847-L851) | Add this element to the supplied parent element, as its next child.<br>**param:** parent element to which this element will be appended<br>**return:** this element, so that you can continue modifying the element |
| [`Element: public Element prependChild(Node child)`](../src/main/java/org/jsoup/nodes/Element.java#L859-L864) | Add a node to the start of this element's children.<br>**param:** child node to add.<br>**return:** this element, so that you can add more child nodes or elements. |
| [`Element: public Element prependChildren(Collection<? extends Node> children)`](../src/main/java/org/jsoup/nodes/Element.java#L873-L876) | Insert the given nodes to the start of this Element's children.<br>**param:** children nodes to add<br>**return:** this Element, for chaining |
| [`Element: public Element insertChildren(int index, Collection<? extends Node> children)`](../src/main/java/org/jsoup/nodes/Element.java#L888-L895) | Inserts the given child nodes into this element at the specified index.<br>**param:** index 0-based index to insert children at. Specify 0 to insert at the start, -1 at the end<br>**param:** children child nodes to insert<br>**return:** this element, for chaining. |
| [`Element: public Element insertChildren(int index, Node... children)`](../src/main/java/org/jsoup/nodes/Element.java#L906-L914) | Inserts the given child nodes into this element at the specified index.<br>**param:** index 0-based index to insert children at. Specify 0 to insert at the start, -1 at the end<br>**param:** children child nodes to insert<br>**return:** this element, for chaining. |
| [`Element: public Element appendElement(String tagName)`](../src/main/java/org/jsoup/nodes/Element.java#L923-L925) | Create a new element by tag name, and add it as this Element's last child.<br>**param:** tagName the name of the tag (e.g. div).<br>**return:** the new element, to allow you to add content to it, e.g.: parent.appendElement("h1").attr("id", "header").text("Welcome"); |
| [`Element: public Element appendElement(String tagName, String namespace)`](../src/main/java/org/jsoup/nodes/Element.java#L934-L939) | Create a new element by tag name and namespace, add it as this Element's last child.<br>**param:** tagName the name of the tag (e.g. div).<br>**param:** namespace the namespace of the tag (e.g. Parser.NamespaceHtml)<br>**return:** the new element, in the specified namespace |
| [`Element: public Element prependElement(String tagName)`](../src/main/java/org/jsoup/nodes/Element.java#L948-L950) | Create a new element by tag name, and add it as this Element's first child.<br>**param:** tagName the name of the tag (e.g. div).<br>**return:** the new element, to allow you to add content to it, e.g.: parent.prependElement("h1").attr("id", "header").text("Welcome"); |
| [`Element: public Element prependElement(String tagName, String namespace)`](../src/main/java/org/jsoup/nodes/Element.java#L959-L964) | Create a new element by tag name and namespace, and add it as this Element's first child.<br>**param:** tagName the name of the tag (e.g. div).<br>**param:** namespace the namespace of the tag (e.g. Parser.NamespaceHtml)<br>**return:** the new element, in the specified namespace |
| [`Element: public Element appendText(String text)`](../src/main/java/org/jsoup/nodes/Element.java#L972-L977) | Create and append a new TextNode to this element.<br>**param:** text the (un-encoded) text to add<br>**return:** this element |
| [`Element: public Element prependText(String text)`](../src/main/java/org/jsoup/nodes/Element.java#L985-L990) | Create and prepend a new TextNode to this element.<br>**param:** text the decoded text to add<br>**return:** this element |
| [`Element: public Element append(String html)`](../src/main/java/org/jsoup/nodes/Element.java#L998-L1003) | Add inner HTML to this element.<br>**param:** html HTML to add inside this element, after the existing HTML<br>**return:** this element |
| [`Element: public Element prepend(String html)`](../src/main/java/org/jsoup/nodes/Element.java#L1011-L1016) | Add inner HTML into this element.<br>**param:** html HTML to add inside this element, before the existing HTML<br>**return:** this element |
| [`Element: @Override public Element before(String html)`](../src/main/java/org/jsoup/nodes/Element.java#L1025-L1028) | Insert the specified HTML into the DOM before this element (as a preceding sibling).<br>**param:** html HTML to add before this element<br>**return:** this element, for chaining |
| [`Element: @Override public Element before(Node node)`](../src/main/java/org/jsoup/nodes/Element.java#L1036-L1039) | Insert the specified node into the DOM before this node (as a preceding sibling).<br>**param:** node to add before this element<br>**return:** this Element, for chaining |
| [`Element: @Override public Element after(String html)`](../src/main/java/org/jsoup/nodes/Element.java#L1048-L1051) | Insert the specified HTML into the DOM after this element (as a following sibling).<br>**param:** html HTML to add after this element<br>**return:** this element, for chaining |
| [`Element: @Override public Element after(Node node)`](../src/main/java/org/jsoup/nodes/Element.java#L1059-L1062) | Insert the specified node into the DOM after this node (as a following sibling).<br>**param:** node to add after this element<br>**return:** this element, for chaining |
| [`Element: @Override public Element empty()`](../src/main/java/org/jsoup/nodes/Element.java#L1069-L1078) | Remove all the element's child nodes.<br>**return:** this element |
| [`Element: @Override public Element wrap(String html)`](../src/main/java/org/jsoup/nodes/Element.java#L1086-L1089) | Wrap the supplied HTML around this element.<br>**param:** html HTML to wrap around this element, e.g. . Can be arbitrarily deep.<br>**return:** this element, for chaining. |
| [`Element: public String cssSelector()`](../src/main/java/org/jsoup/nodes/Element.java#L1119-L1137) | Get a CSS selector that will uniquely select this element.<br>**return:** the CSS Path that can be used to retrieve the element in a selector. |
| [`Element: public Elements siblingElements()`](../src/main/java/org/jsoup/nodes/Element.java#L1164-L1174) | Get sibling elements.<br>**return:** sibling elements |
| [`Element: public Elements nextElementSiblings()`](../src/main/java/org/jsoup/nodes/Element.java#L1183-L1185) | Get each of the sibling elements that come after this element.<br>**return:** each of the element siblings after this element, or an empty list if there are no next sibling elements |
| [`Element: public Elements previousElementSiblings()`](../src/main/java/org/jsoup/nodes/Element.java#L1192-L1194) | Get each of the element siblings before this element.<br>**return:** the previous element siblings, or an empty list if there are none. |
| [`Element: public Element firstElementSibling()`](../src/main/java/org/jsoup/nodes/Element.java#L1208-L1214) | Gets the first Element sibling of this element.<br>**return:** the first sibling that is an element (aka the parent's first element child) |
| [`Element: public int elementSiblingIndex()`](../src/main/java/org/jsoup/nodes/Element.java#L1221-L1224) | Get the list index of this element in its element sibling list.<br>**return:** position in element sibling list |
| [`Element: public Element lastElementSibling()`](../src/main/java/org/jsoup/nodes/Element.java#L1230-L1236) | Gets the last element sibling of this element.<br>**return:** the last sibling that is an element (aka the parent's last element child) |
| [`Element: public @Nullable Element firstElementChild()`](../src/main/java/org/jsoup/nodes/Element.java#L1254-L1261) | Gets the first child of this Element that is an Element, or null if there is none.<br>**return:** the first Element child node, or null. |
| [`Element: public @Nullable Element lastElementChild()`](../src/main/java/org/jsoup/nodes/Element.java#L1270-L1276) | Gets the last child of this Element that is an Element, or @{code null} if there is none.<br>**return:** the last Element child node, or null. |
| [`Element: public Elements getElementsByTag(String tagName)`](../src/main/java/org/jsoup/nodes/Element.java#L1285-L1290) | Finds elements, including and recursively under this element, with the specified tag name.<br>**param:** tagName The tag name to search for (case-insensitive; surrounding whitespace is trimmed).<br>**return:** a matching list of elements. Will be empty if this element and none of its children match. |
| [`Element: public @Nullable Element getElementById(String id)`](../src/main/java/org/jsoup/nodes/Element.java#L1301-L1304) | Find an element by ID, including or under this element.<br>**param:** id The ID to search for.<br>**return:** The first matching element by ID, starting with this element, or null if none found. |
| [`Element: public Elements getElementsByClass(String className)`](../src/main/java/org/jsoup/nodes/Element.java#L1317-L1321) | Find elements that have this class, including or under this element.<br>**param:** className the name of the class to search for.<br>**return:** elements with the supplied class name, empty if none |
| [`Element: public Elements getElementsByAttribute(String key)`](../src/main/java/org/jsoup/nodes/Element.java#L1329-L1334) | Find elements that have a named attribute set.<br>**param:** key name of the attribute, e.g. href<br>**return:** elements that have this attribute, empty if none |
| [`Element: public Elements getElementsByAttributeStarting(String keyPrefix)`](../src/main/java/org/jsoup/nodes/Element.java#L1342-L1347) | Find elements that have an attribute name starting with the supplied prefix.<br>**param:** keyPrefix name prefix of the attribute e.g. data-<br>**return:** elements that have attribute names that start with the prefix, empty if none. |
| [`Element: public Elements getElementsByAttributeValue(String key, String value)`](../src/main/java/org/jsoup/nodes/Element.java#L1356-L1358) | Find elements that have an attribute with the specific value.<br>**param:** key name of the attribute<br>**param:** value value of the attribute<br>**return:** elements that have this attribute with this value, empty if none |
| [`Element: public Elements getElementsByAttributeValueNot(String key, String value)`](../src/main/java/org/jsoup/nodes/Element.java#L1367-L1369) | Find elements that either do not have this attribute, or have it with a different value.<br>**param:** key name of the attribute<br>**param:** value value of the attribute<br>**return:** elements that do not have a matching attribute |
| [`Element: public Elements getElementsByAttributeValueStarting(String key, String valuePrefix)`](../src/main/java/org/jsoup/nodes/Element.java#L1378-L1380) | Find elements that have attributes that start with the value prefix.<br>**param:** key name of the attribute<br>**param:** valuePrefix start of attribute value<br>**return:** elements that have attributes that start with the value prefix |
| [`Element: public Elements getElementsByAttributeValueEnding(String key, String valueSuffix)`](../src/main/java/org/jsoup/nodes/Element.java#L1389-L1391) | Find elements that have attributes that end with the value suffix.<br>**param:** key name of the attribute<br>**param:** valueSuffix end of the attribute value<br>**return:** elements that have attributes that end with the value suffix |
| [`Element: public Elements getElementsByAttributeValueContaining(String key, String match)`](../src/main/java/org/jsoup/nodes/Element.java#L1400-L1402) | Find elements that have attributes whose value contains the match string.<br>**param:** key name of the attribute<br>**param:** match substring of value to search for<br>**return:** elements that have attributes containing this text |
| [`Element: public Elements getElementsByAttributeValueMatching(String key, Pattern pattern)`](../src/main/java/org/jsoup/nodes/Element.java#L1410-L1412) | Find elements that have an attribute whose value matches the supplied regular expression.<br>**param:** key name of the attribute<br>**param:** pattern compiled regular expression to match against attribute values<br>**return:** elements that have attributes matching this regular expression |
| [`Element: public Elements getElementsByAttributeValueMatching(String key, String regex)`](../src/main/java/org/jsoup/nodes/Element.java#L1420-L1428) | Find elements that have attributes whose values match the supplied regular expression.<br>**param:** key name of the attribute<br>**param:** regex regular expression to match against attribute values. You can use embedded flags (such as (?i) and (?m)) to control regex options.<br>**return:** elements that have attributes matching this regular expression |
| [`Element: public Elements getElementsByIndexLessThan(int index)`](../src/main/java/org/jsoup/nodes/Element.java#L1435-L1437) | Find elements whose sibling index is less than the supplied index.<br>**param:** index 0-based index<br>**return:** elements less than index |
| [`Element: public Elements getElementsByIndexGreaterThan(int index)`](../src/main/java/org/jsoup/nodes/Element.java#L1444-L1446) | Find elements whose sibling index is greater than the supplied index.<br>**param:** index 0-based index<br>**return:** elements greater than index |
| [`Element: public Elements getElementsByIndexEquals(int index)`](../src/main/java/org/jsoup/nodes/Element.java#L1453-L1455) | Find elements whose sibling index is equal to the supplied index.<br>**param:** index 0-based index<br>**return:** elements equal to index |
| [`Element: public Elements getElementsContainingText(String searchText)`](../src/main/java/org/jsoup/nodes/Element.java#L1464-L1466) | Find elements that contain the specified string.<br>**param:** searchText to look for in the element's text<br>**return:** elements that contain the string, case-insensitive. |
| [`Element: public Elements getElementsContainingOwnText(String searchText)`](../src/main/java/org/jsoup/nodes/Element.java#L1475-L1477) | Find elements that directly contain the specified string.<br>**param:** searchText to look for in the element's own text<br>**return:** elements that contain the string, case-insensitive. |
| [`Element: public Elements getElementsMatchingText(Pattern pattern)`](../src/main/java/org/jsoup/nodes/Element.java#L1485-L1487) | Find elements whose text matches the supplied regular expression.<br>**param:** pattern regular expression to match text against<br>**return:** elements matching the supplied regular expression. |
| [`Element: public Elements getElementsMatchingText(String regex)`](../src/main/java/org/jsoup/nodes/Element.java#L1495-L1503) | Find elements whose text matches the supplied regular expression.<br>**param:** regex regular expression to match text against. You can use embedded flags (such as (?i) and (?m)) to control regex options.<br>**return:** elements matching the supplied regular expression. |
| [`Element: public Elements getElementsMatchingOwnText(Pattern pattern)`](../src/main/java/org/jsoup/nodes/Element.java#L1511-L1513) | Find elements whose own text matches the supplied regular expression.<br>**param:** pattern regular expression to match text against<br>**return:** elements matching the supplied regular expression. |
| [`Element: public Elements getElementsMatchingOwnText(String regex)`](../src/main/java/org/jsoup/nodes/Element.java#L1521-L1529) | Find elements whose own text matches the supplied regular expression.<br>**param:** regex regular expression to match text against. You can use embedded flags (such as (?i) and (?m)) to control regex options.<br>**return:** elements matching the supplied regular expression. |
| [`Element: public Elements getAllElements()`](../src/main/java/org/jsoup/nodes/Element.java#L1536-L1538) | Find all elements under this element (including self, and children of children).<br>**return:** all elements |
| [`Element: public String text()`](../src/main/java/org/jsoup/nodes/Element.java#L1557-L1561) | Gets the normalized, combined text of this element and all its children.<br>**return:** decoded, normalized text, or empty string if none. |
| [`Element: public String wholeText()`](../src/main/java/org/jsoup/nodes/Element.java#L1628-L1630) | Get the decoded text of this element and its children, preserving source whitespace and newlines from text nodes.<br>**return:** decoded, non-normalized text |
| [`Element: @Override public String nodeValue()`](../src/main/java/org/jsoup/nodes/Element.java#L1635-L1638) | An Element's nodeValue is its whole own text. |
| [`Element: public String wholeOwnText()`](../src/main/java/org/jsoup/nodes/Element.java#L1657-L1659) | Get the non-normalized, decoded text of this element, not including any child elements, including any newlines and spaces present in the original source.<br>**return:** decoded, non-normalized text that is a direct child of this Element |
| [`Element: public String ownText()`](../src/main/java/org/jsoup/nodes/Element.java#L1672-L1676) | Gets the (normalized) text owned by this element only; does not get the combined text of all children.<br>**return:** decoded text, or empty string if none. |
| [`Element: public Element text(String text)`](../src/main/java/org/jsoup/nodes/Element.java#L1720-L1730) | Set the text of this element.<br>**param:** text decoded text<br>**return:** this element |
| [`Element: public boolean hasText()`](../src/main/java/org/jsoup/nodes/Element.java#L1736-L1749) | Checks if the current element or any of its child elements contain non-whitespace text.<br>**return:** true if the element has non-blank text content, false otherwise. |
| [`Element: public String data()`](../src/main/java/org/jsoup/nodes/Element.java#L1759-L1776) | Get the combined data of this element.<br>**return:** the data, or empty string if none |
| [`Element: public String className()`](../src/main/java/org/jsoup/nodes/Element.java#L1783-L1785) | Gets the literal value of this element's "class" attribute, which may include multiple class names, space separated. (E.g. on &lt;div class="header gray"&gt; returns, " header gray ")<br>**return:** The literal class attribute, or empty string if no class attribute set. |
| [`Element: public Set<String> classNames()`](../src/main/java/org/jsoup/nodes/Element.java#L1799-L1814) | Get each of the element's class names.<br>**return:** set of class names, empty if no class attribute |
| [`Element: public List<String> classList()`](../src/main/java/org/jsoup/nodes/Element.java#L1828-L1849) | Get each of the element's class names, in attribute order.<br>**return:** immutable list of class names, empty if no class attribute |
| [`Element: public Element classNames(Set<String> classNames)`](../src/main/java/org/jsoup/nodes/Element.java#L1879-L1887) | Set the element's class attribute to the supplied class names.<br>**param:** classNames set of classes<br>**return:** this element, for chaining |
| [`Element: public boolean hasClass(String className)`](../src/main/java/org/jsoup/nodes/Element.java#L1895-L1899) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Element: public Element addClass(String className)`](../src/main/java/org/jsoup/nodes/Element.java#L1906-L1914) | Add a class name to this element's class attribute.<br>**param:** className class name to add<br>**return:** this element |
| [`Element: public Element removeClass(String className)`](../src/main/java/org/jsoup/nodes/Element.java#L1921-L1929) | Remove a class name from this element's class attribute.<br>**param:** className class name to remove<br>**return:** this element |
| [`Element: public Element toggleClass(String className)`](../src/main/java/org/jsoup/nodes/Element.java#L1936-L1947) | Toggle a class name on this element's class attribute: if present, remove it; otherwise add it.<br>**param:** className class name to toggle<br>**return:** this element |
| [`Element: public String val()`](../src/main/java/org/jsoup/nodes/Element.java#L1953-L1958) | Get the value of a form element (input, textarea, etc).<br>**return:** the value of the form element, or empty string if not set. |
| [`Element: public Element val(String value)`](../src/main/java/org/jsoup/nodes/Element.java#L1965-L1971) | Set the value of a form element (input, textarea, etc).<br>**param:** value value to set<br>**return:** this element (for chaining) |
| [`Element: public Range endSourceRange()`](../src/main/java/org/jsoup/nodes/Element.java#L1982-L1984) | Get the source range (start and end positions) of the end (closing) tag for this Element.<br>**return:** the range of the closing tag for this element, or untracked if its range was not tracked. |
| [`Element: public String html()`](../src/main/java/org/jsoup/nodes/Element.java#L2032-L2037) | Get the inner HTML of this element.<br>**return:** the inner HTML of this element |
| [`Element: @Override public <T extends Appendable> T html(T appendable)`](../src/main/java/org/jsoup/nodes/Element.java#L2049-L2053) | Append the inner HTML of this element to the supplied Appendable.<br>**param:** appendable the Appendable that will receive the HTML<br>**return:** the supplied Appendable, for chaining<br>**throws:** org.jsoup.SerializationException if the appendable throws an IOException |
| [`Element: public Element html(String html)`](../src/main/java/org/jsoup/nodes/Element.java#L2074-L2078) | Set this element's inner HTML.<br>**param:** html HTML to parse and set into this element<br>**return:** this element |
| [`Element: @Override public Element clone()`](../src/main/java/org/jsoup/nodes/Element.java#L2080-L2083) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Element: @Override public Element shallowClone()`](../src/main/java/org/jsoup/nodes/Element.java#L2085-L2091) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Element: @Override protected Element doClone(@Nullable Node parent)`](../src/main/java/org/jsoup/nodes/Element.java#L2093-L2101) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Element: @Override public Element clearAttributes()`](../src/main/java/org/jsoup/nodes/Element.java#L2113-L2122) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Element: @Override public Element removeAttr(String attributeKey)`](../src/main/java/org/jsoup/nodes/Element.java#L2124-L2127) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Element: @Override public Element root()`](../src/main/java/org/jsoup/nodes/Element.java#L2129-L2132) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Element: @Override public Element traverse(NodeVisitor nodeVisitor)`](../src/main/java/org/jsoup/nodes/Element.java#L2134-L2137) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Element: @Override public Element forEachNode(Consumer<? super Node> action)`](../src/main/java/org/jsoup/nodes/Element.java#L2139-L2142) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Element: @Override public void forEach(Consumer<? super Element> action)`](../src/main/java/org/jsoup/nodes/Element.java#L2150-L2153) | Perform the supplied action on this Element and each of its descendant Elements, during a depth-first traversal.<br>**param:** action the function to perform on the element |
| [`Element: @Override public Iterator<Element> iterator()`](../src/main/java/org/jsoup/nodes/Element.java#L2159-L2162) | Returns an Iterator that iterates this Element and each of its descendant Elements, in document order.<br>**return:** an Iterator |
| [`Element: @Override public Element filter(NodeFilter nodeFilter)`](../src/main/java/org/jsoup/nodes/Element.java#L2164-L2167) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-22"></a>
## nodes.Entities

Source: [src/main/java/org/jsoup/nodes/Entities.java:L1-433](../src/main/java/org/jsoup/nodes/Entities.java#L1-L433).

| Declaration (source-linked) | Contract |
|---|---|
| [`Entities: public class Entities`](../src/main/java/org/jsoup/nodes/Entities.java#L26-L433) | HTML entities, and escape routines. |
| [`Entities.EscapeMode: public enum EscapeMode`](../src/main/java/org/jsoup/nodes/Entities.java#L43-L90) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Entities: public static boolean isNamedEntity(final String name)`](../src/main/java/org/jsoup/nodes/Entities.java#L101-L103) | Check if the input is a known named entity<br>**param:** name the possible entity name (e.g. "lt" or "amp")<br>**return:** true if a known named entity |
| [`Entities: public static boolean isBaseNamedEntity(final String name)`](../src/main/java/org/jsoup/nodes/Entities.java#L112-L114) | Check if the input is a known named entity in the base entity set.<br>**param:** name the possible entity name (e.g. "lt" or "amp")<br>**return:** true if a known named entity in the base set |
| [`Entities: public static String getByName(String name)`](../src/main/java/org/jsoup/nodes/Entities.java#L122-L130) | Get the character(s) represented by the named entity<br>**param:** name entity (e.g. "lt" or "amp")<br>**return:** the string value of the character(s) represented by this entity, or "" if not defined |
| [`Entities: public static int codepointsForName(final String name, final int[] codepoints)`](../src/main/java/org/jsoup/nodes/Entities.java#L132-L145) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Entities: public static String findPrefix(String input)`](../src/main/java/org/jsoup/nodes/Entities.java#L152-L158) | Finds the longest base named entity that is a prefix of the input.<br>**return:** longest entity name that is a prefix of the input, or "" if no entity matches |
| [`Entities: public static String escape(String data, OutputSettings out)`](../src/main/java/org/jsoup/nodes/Entities.java#L169-L171) | HTML escape an input string.<br>**param:** data the un-escaped string to escape<br>**param:** out the output settings to use. This configures the character set escaped against (that is, if a character is supported in the output character set, it doesn't have to be escaped), and also HTML or XML settings.<br>**return:** the escaped string |
| [`Entities: public static String escape(String data)`](../src/main/java/org/jsoup/nodes/Entities.java#L180-L182) | HTML escape an input string, using the default settings (UTF-8, base entities).<br>**param:** data the un-escaped string to escape<br>**return:** the escaped string |
| [`Entities: public static String unescape(String string)`](../src/main/java/org/jsoup/nodes/Entities.java#L315-L317) | Un-escape an HTML escaped string.<br>**param:** string the HTML string to un-escape<br>**return:** the unescaped string |

<a id="section-13-23"></a>
## nodes.FormElement

Source: [src/main/java/org/jsoup/nodes/FormElement.java:L1-161](../src/main/java/org/jsoup/nodes/FormElement.java#L1-L161).

| Declaration (source-linked) | Contract |
|---|---|
| [`FormElement: public class FormElement extends Element`](../src/main/java/org/jsoup/nodes/FormElement.java#L22-L161) | An HTML Form Element provides ready access to the form fields/controls that are associated with it. |
| [`FormElement: public FormElement(Tag tag, @Nullable String baseUri, @Nullable Attributes attributes)`](../src/main/java/org/jsoup/nodes/FormElement.java#L34-L36) | Create a new, standalone form element.<br>**param:** tag tag of this element<br>**param:** baseUri the base URI<br>**param:** attributes initial attributes |
| [`FormElement: public Elements elements()`](../src/main/java/org/jsoup/nodes/FormElement.java#L42-L52) | Get the list of form control elements associated with this form.<br>**return:** form controls associated with this element. |
| [`FormElement: public FormElement addElement(Element element)`](../src/main/java/org/jsoup/nodes/FormElement.java#L59-L62) | Add a form control element to this form.<br>**param:** element form control to add<br>**return:** this form element, for chaining |
| [`FormElement: @Override protected void removeChild(Node out)`](../src/main/java/org/jsoup/nodes/FormElement.java#L64-L68) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`FormElement: @Override public Element empty()`](../src/main/java/org/jsoup/nodes/FormElement.java#L76-L81) | Removes all child nodes from this form in the DOM, leaving the form itself in place.<br>**return:** this form |
| [`FormElement: public Connection submit()`](../src/main/java/org/jsoup/nodes/FormElement.java#L100-L111) | Prepare to submit this form.<br>**return:** a connection prepared from the values of this form, in the same session as the one used to request it<br>**throws:** IllegalArgumentException if the form's absolute action URL cannot be determined. Make sure you pass the document's base URI when parsing. |
| [`FormElement: public List<Connection.KeyVal> formData()`](../src/main/java/org/jsoup/nodes/FormElement.java#L118-L155) | Get the data that this form submits.<br>**return:** a list of key vals |
| [`FormElement: @Override public FormElement clone()`](../src/main/java/org/jsoup/nodes/FormElement.java#L157-L160) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-24"></a>
## nodes.LeafNode

Source: [src/main/java/org/jsoup/nodes/LeafNode.java:L1-204](../src/main/java/org/jsoup/nodes/LeafNode.java#L1-L204).

| Declaration (source-linked) | Contract |
|---|---|
| [`LeafNode: public abstract class LeafNode extends Node`](../src/main/java/org/jsoup/nodes/LeafNode.java#L12-L204) | A node that does not hold any children. |
| [`LeafNode: public LeafNode()`](../src/main/java/org/jsoup/nodes/LeafNode.java#L15-L17) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`LeafNode: protected LeafNode(String coreValue)`](../src/main/java/org/jsoup/nodes/LeafNode.java#L19-L22) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`LeafNode: @Override protected final boolean hasAttributes()`](../src/main/java/org/jsoup/nodes/LeafNode.java#L24-L26) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`LeafNode: @Override public final Attributes attributes()`](../src/main/java/org/jsoup/nodes/LeafNode.java#L28-L32) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`LeafNode: @Override @Nullable public Element parent()`](../src/main/java/org/jsoup/nodes/LeafNode.java#L59-L62) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`LeafNode: @Override public String nodeValue()`](../src/main/java/org/jsoup/nodes/LeafNode.java#L64-L67) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`LeafNode: @Override public String attr(String key)`](../src/main/java/org/jsoup/nodes/LeafNode.java#L78-L83) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`LeafNode: @Override public Node attr(String key, String value)`](../src/main/java/org/jsoup/nodes/LeafNode.java#L85-L94) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`LeafNode: @Override public boolean hasAttr(String key)`](../src/main/java/org/jsoup/nodes/LeafNode.java#L96-L100) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`LeafNode: @Override public Node removeAttr(String key)`](../src/main/java/org/jsoup/nodes/LeafNode.java#L102-L106) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`LeafNode: @Override public String absUrl(String key)`](../src/main/java/org/jsoup/nodes/LeafNode.java#L108-L112) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`LeafNode: @Override public String baseUri()`](../src/main/java/org/jsoup/nodes/LeafNode.java#L114-L117) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`LeafNode: @Override protected void doSetBaseUri(String baseUri)`](../src/main/java/org/jsoup/nodes/LeafNode.java#L119-L122) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`LeafNode: @Override public int childNodeSize()`](../src/main/java/org/jsoup/nodes/LeafNode.java#L124-L127) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`LeafNode: @Override public Node empty()`](../src/main/java/org/jsoup/nodes/LeafNode.java#L129-L132) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`LeafNode: @Override protected List<Node> ensureChildNodes()`](../src/main/java/org/jsoup/nodes/LeafNode.java#L134-L137) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`LeafNode: @Override protected LeafNode doClone(Node parent)`](../src/main/java/org/jsoup/nodes/LeafNode.java#L142-L153) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-25"></a>
## nodes.Node

Source: [src/main/java/org/jsoup/nodes/Node.java:L1-1097](../src/main/java/org/jsoup/nodes/Node.java#L1-L1097).

| Declaration (source-linked) | Contract |
|---|---|
| [`Node: public abstract class Node implements Cloneable`](../src/main/java/org/jsoup/nodes/Node.java#L26-L1097) | The base, abstract Node model. |
| [`Node: protected Node()`](../src/main/java/org/jsoup/nodes/Node.java#L35-L36) | Default constructor. |
| [`Node: public abstract String nodeName()`](../src/main/java/org/jsoup/nodes/Node.java#L42-L42) | Get the node name of this node.<br>**return:** node name |
| [`Node: public String normalName()`](../src/main/java/org/jsoup/nodes/Node.java#L50-L52) | Get the normalized name of this node.<br>**return:** normalized node name |
| [`Node: public String nodeValue()`](../src/main/java/org/jsoup/nodes/Node.java#L59-L61) | Get the node's value.<br>**return:** the node's value |
| [`Node: public boolean nameIs(String normalName)`](../src/main/java/org/jsoup/nodes/Node.java#L69-L71) | Test if this node has the specified normalized name, in any namespace.<br>**param:** normalName a normalized element name (e.g. div).<br>**return:** true if the element's normal name matches exactly |
| [`Node: public boolean parentNameIs(String normalName)`](../src/main/java/org/jsoup/nodes/Node.java#L79-L81) | Test if this node's parent has the specified normalized name.<br>**param:** normalName a normalized name (e.g. div).<br>**return:** true if the parent element's normal name matches exactly |
| [`Node: public boolean parentElementIs(String normalName, String namespace)`](../src/main/java/org/jsoup/nodes/Node.java#L90-L93) | Test if this node's parent is an Element with the specified normalized name and namespace.<br>**param:** normalName a normalized element name (e.g. div).<br>**param:** namespace the namespace<br>**return:** true if the parent element's normal name matches exactly, and that element is in the specified namespace |
| [`Node: protected abstract boolean hasAttributes()`](../src/main/java/org/jsoup/nodes/Node.java#L98-L98) | Check if this Node has an actual Attributes object. |
| [`Node: public boolean hasParent()`](../src/main/java/org/jsoup/nodes/Node.java#L105-L107) | Checks if this node has a parent.<br>**return:** if this node has a parent. |
| [`Node: public String attr(String attributeKey)`](../src/main/java/org/jsoup/nodes/Node.java#L124-L135) | Get an attribute's value by its key.<br>**param:** attributeKey The attribute key.<br>**return:** The attribute, or empty string if not present (to avoid nulls). |
| [`Node: public abstract Attributes attributes()`](../src/main/java/org/jsoup/nodes/Node.java#L141-L141) | Get each of the Element's attributes.<br>**return:** attributes (which implements Iterable, with the same order as presented in the original HTML). |
| [`Node: public int attributesSize()`](../src/main/java/org/jsoup/nodes/Node.java#L148-L151) | Get the number of attributes that this Node has.<br>**return:** the number of attributes |
| [`Node: public Node attr(String attributeKey, String attributeValue)`](../src/main/java/org/jsoup/nodes/Node.java#L160-L166) | Set an attribute (key=value).<br>**param:** attributeKey The attribute key.<br>**param:** attributeValue The attribute value.<br>**return:** this (for chaining) |
| [`Node: public boolean hasAttr(String attributeKey)`](../src/main/java/org/jsoup/nodes/Node.java#L173-L184) | Test if this Node has an attribute.<br>**param:** attributeKey The attribute key to check.<br>**return:** true if the attribute exists, false if not. |
| [`Node: public Node removeAttr(String attributeKey)`](../src/main/java/org/jsoup/nodes/Node.java#L191-L196) | Remove an attribute from this node.<br>**param:** attributeKey The attribute to remove.<br>**return:** this (for chaining) |
| [`Node: public Node clearAttributes()`](../src/main/java/org/jsoup/nodes/Node.java#L202-L211) | Clear (remove) each of the attributes in this node.<br>**return:** this, for chaining |
| [`Node: public abstract String baseUri()`](../src/main/java/org/jsoup/nodes/Node.java#L220-L220) | Get the base URI that applies to this node.<br>**return:** base URI |
| [`Node: protected abstract void doSetBaseUri(String baseUri)`](../src/main/java/org/jsoup/nodes/Node.java#L226-L226) | Set the baseUri for just this node (not its descendants), if this Node tracks base URIs.<br>**param:** baseUri new URI |
| [`Node: public void setBaseUri(final String baseUri)`](../src/main/java/org/jsoup/nodes/Node.java#L232-L235) | Update the base URI of this node and all of its descendants.<br>**param:** baseUri base URI to set |
| [`Node: public String absUrl(String attributeKey)`](../src/main/java/org/jsoup/nodes/Node.java#L260-L266) | Get an absolute URL from a URL attribute that may be relative (such as an &lt;a href&gt; or &lt;img src&gt; ).<br>**param:** attributeKey The attribute key<br>**return:** An absolute URL if one could be made, or an empty string (not null) if the attribute was missing or could not be made successfully into a URL. |
| [`Node: protected abstract List<Node> ensureChildNodes()`](../src/main/java/org/jsoup/nodes/Node.java#L268-L268) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Node: public Node childNode(int index)`](../src/main/java/org/jsoup/nodes/Node.java#L276-L278) | Get a child node by its 0-based index.<br>**param:** index index of child node<br>**return:** the child node at this index.<br>**throws:** IndexOutOfBoundsException if the index is out of bounds. |
| [`Node: public List<Node> childNodes()`](../src/main/java/org/jsoup/nodes/Node.java#L285-L293) | Get this node's children.<br>**return:** list of children. If no children, returns an empty list. |
| [`Node: public List<Node> childNodesCopy()`](../src/main/java/org/jsoup/nodes/Node.java#L300-L307) | Returns a deep copy of this node's children.<br>**return:** a deep copy of this node's children |
| [`Node: public abstract int childNodeSize()`](../src/main/java/org/jsoup/nodes/Node.java#L313-L313) | Get the number of child nodes that this node holds.<br>**return:** the number of child nodes that this node holds. |
| [`Node: protected Node[] childNodesAsArray()`](../src/main/java/org/jsoup/nodes/Node.java#L315-L317) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Node: public abstract Node empty()`](../src/main/java/org/jsoup/nodes/Node.java#L323-L323) | Delete all this node's children.<br>**return:** this node, for chaining |
| [`Node: public @Nullable Node parent()`](../src/main/java/org/jsoup/nodes/Node.java#L331-L333) | Gets this node's parent node.<br>**return:** parent node; or null if no parent. |
| [`Node: public @Nullable Element parentElement()`](../src/main/java/org/jsoup/nodes/Node.java#L341-L343) | Gets this node's parent Element.<br>**return:** parent element; or null if this node has no parent. |
| [`Node: public @Nullable final Node parentNode()`](../src/main/java/org/jsoup/nodes/Node.java#L349-L351) | Gets this node's parent node.<br>**return:** parent node; or null if no parent. |
| [`Node: public Node root()`](../src/main/java/org/jsoup/nodes/Node.java#L357-L362) | Get this node's root node; that is, its topmost ancestor.<br>**return:** topmost ancestor. |
| [`Node: public @Nullable Document ownerDocument()`](../src/main/java/org/jsoup/nodes/Node.java#L368-L375) | Gets the Document associated with this Node.<br>**return:** the Document associated with this Node, or null if there is no such Document. |
| [`Node: public void remove()`](../src/main/java/org/jsoup/nodes/Node.java#L381-L384) | Remove (delete) this node from the DOM tree. |
| [`Node: public Node before(String html)`](../src/main/java/org/jsoup/nodes/Node.java#L392-L395) | Insert the specified HTML into the DOM before this node (as a preceding sibling).<br>**param:** html HTML to add before this node<br>**return:** this node, for chaining |
| [`Node: public Node before(Node node)`](../src/main/java/org/jsoup/nodes/Node.java#L403-L413) | Insert the specified node into the DOM before this node (as a preceding sibling).<br>**param:** node to add before this node<br>**return:** this node, for chaining |
| [`Node: public Node after(String html)`](../src/main/java/org/jsoup/nodes/Node.java#L421-L424) | Insert the specified HTML into the DOM after this node (as a following sibling).<br>**param:** html HTML to add after this node<br>**return:** this node, for chaining |
| [`Node: public Node after(Node node)`](../src/main/java/org/jsoup/nodes/Node.java#L432-L442) | Insert the specified node into the DOM after this node (as a following sibling).<br>**param:** node to add after this node<br>**return:** this node, for chaining |
| [`Node: public Node wrap(String html)`](../src/main/java/org/jsoup/nodes/Node.java#L460-L494) | Wrap the supplied HTML around this node.<br>**param:** html HTML to wrap around this node, e.g. . Can be arbitrarily deep. If the input HTML does not parse to a result starting with an Element, this will be a no-op.<br>**return:** this node, for chaining. |
| [`Node: public @Nullable Node unwrap()`](../src/main/java/org/jsoup/nodes/Node.java#L511-L518) | Removes this node from the DOM, and moves its children up into the node's parent.<br>**return:** the first child of this node, after the node has been unwrapped. @{code Null} if the node had no children. |
| [`Node: public void replaceWith(Node in)`](../src/main/java/org/jsoup/nodes/Node.java#L533-L538) | Replace this node in the DOM with the supplied node.<br>**param:** in the node that will replace the existing node. |
| [`Node: protected void setParentNode(Node parentNode)`](../src/main/java/org/jsoup/nodes/Node.java#L540-L545) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Node: protected void replaceChild(Node out, Node in)`](../src/main/java/org/jsoup/nodes/Node.java#L574-L589) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Node: protected void removeChild(Node out)`](../src/main/java/org/jsoup/nodes/Node.java#L591-L601) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Node: protected void addChildren(Node... children)`](../src/main/java/org/jsoup/nodes/Node.java#L603-L616) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Node: protected void addChildren(int index, Node... children)`](../src/main/java/org/jsoup/nodes/Node.java#L618-L661) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Node: protected void reparentChild(Node child)`](../src/main/java/org/jsoup/nodes/Node.java#L663-L665) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Node: public List<Node> siblingNodes()`](../src/main/java/org/jsoup/nodes/Node.java#L672-L682) | Retrieves this node's sibling nodes.<br>**return:** node siblings. If the node has no parent, returns an empty list. |
| [`Node: public @Nullable Node nextSibling()`](../src/main/java/org/jsoup/nodes/Node.java#L688-L700) | Get this node's next sibling.<br>**return:** next sibling, or null if this is the last sibling |
| [`Node: public @Nullable Node previousSibling()`](../src/main/java/org/jsoup/nodes/Node.java#L706-L714) | Get this node's previous sibling.<br>**return:** the previous sibling, or @{code null} if this is the first sibling |
| [`Node: public int siblingIndex()`](../src/main/java/org/jsoup/nodes/Node.java#L722-L732) | Get the list index of this node in its node sibling list.<br>**return:** position in node sibling list |
| [`Node: protected void setSiblingIndex(int siblingIndex)`](../src/main/java/org/jsoup/nodes/Node.java#L734-L736) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Node: public @Nullable Node firstChild()`](../src/main/java/org/jsoup/nodes/Node.java#L746-L749) | Gets the first child node of this node, or null if there is none.<br>**return:** the first child node, or null if there are no children. |
| [`Node: public @Nullable Node lastChild()`](../src/main/java/org/jsoup/nodes/Node.java#L758-L763) | Gets the last child node of this node, or null if there is none.<br>**return:** the last child node, or null if there are no children. |
| [`Node: public Node firstSibling()`](../src/main/java/org/jsoup/nodes/Node.java#L771-L777) | Gets the first sibling of this node.<br>**return:** the first sibling node |
| [`Node: public Node lastSibling()`](../src/main/java/org/jsoup/nodes/Node.java#L785-L791) | Gets the last sibling of this node.<br>**return:** the last sibling (aka the parent's last child) |
| [`Node: public @Nullable Element nextElementSibling()`](../src/main/java/org/jsoup/nodes/Node.java#L801-L807) | Gets the next sibling Element of this node.<br>**return:** the next element, or null if there is no next element |
| [`Node: public @Nullable Element previousElementSibling()`](../src/main/java/org/jsoup/nodes/Node.java#L815-L821) | Gets the previous Element sibling of this node.<br>**return:** the previous element, or null if there is no previous element |
| [`Node: public Node traverse(NodeVisitor nodeVisitor)`](../src/main/java/org/jsoup/nodes/Node.java#L828-L832) | Perform a depth-first traversal through this node and its descendants.<br>**param:** nodeVisitor the visitor callbacks to perform on each node<br>**return:** this node, for chaining |
| [`Node: public Node forEachNode(Consumer<? super Node> action)`](../src/main/java/org/jsoup/nodes/Node.java#L841-L845) | Perform the supplied action on this Node and each of its descendants, during a depth-first traversal.<br>**param:** action the function to perform on the node<br>**return:** this Node, for chaining |
| [`Node: public Node filter(NodeFilter nodeFilter)`](../src/main/java/org/jsoup/nodes/Node.java#L852-L856) | Perform a depth-first controllable traversal through this node and its descendants.<br>**param:** nodeFilter the filter callbacks to perform on each node<br>**return:** this node, for chaining |
| [`Node: public Stream<Node> nodeStream()`](../src/main/java/org/jsoup/nodes/Node.java#L864-L866) | Returns a Stream of this Node and all of its descendant Nodes.<br>**return:** a stream of all nodes. |
| [`Node: public <T extends Node> Stream<T> nodeStream(Class<T> type)`](../src/main/java/org/jsoup/nodes/Node.java#L875-L877) | Returns a Stream of this and descendant nodes, containing only nodes of the specified type.<br>**return:** a stream of nodes filtered by type. |
| [`Node: public String outerHtml()`](../src/main/java/org/jsoup/nodes/Node.java#L886-L890) | Get the outer HTML of this node.<br>**return:** the outer HTML of this node |
| [`Node: public <T extends Appendable> T outerHtml(T appendable)`](../src/main/java/org/jsoup/nodes/Node.java#L904-L907) | Append the outer HTML of this node to the supplied Appendable.<br>**param:** appendable the Appendable that will receive the HTML.<br>**return:** the supplied Appendable, for chaining.<br>**throws:** org.jsoup.SerializationException if the appendable throws an IOException. |
| [`Node: protected void outerHtml(QuietAppendable accum)`](../src/main/java/org/jsoup/nodes/Node.java#L910-L913) | Append the outer HTML of this node to the internal output. |
| [`Node: public <T extends Appendable> T html(T appendable)`](../src/main/java/org/jsoup/nodes/Node.java#L939-L942) | Append the HTML of this node to the supplied Appendable.<br>**param:** appendable the Appendable that will receive the HTML.<br>**return:** the supplied Appendable, for chaining.<br>**throws:** org.jsoup.SerializationException if the appendable throws an IOException. |
| [`Node: public Range sourceRange()`](../src/main/java/org/jsoup/nodes/Node.java#L955-L957) | Get the source range (start and end positions) in the original input source from which this node was parsed.<br>**return:** the range for the start of the node, or untracked if its range was not tracked. |
| [`Node: @Override public String toString()`](../src/main/java/org/jsoup/nodes/Node.java#L979-L982) | Gets this node's outer HTML.<br>**return:** outer HTML. |
| [`Node: @Override public boolean equals(@Nullable Object o)`](../src/main/java/org/jsoup/nodes/Node.java#L991-L995) | Check if this node is the same instance of another (object identity test).<br>**param:** o other object to compare to<br>**return:** true if the content of this node is the same as the other |
| [`Node: @Override public int hashCode()`](../src/main/java/org/jsoup/nodes/Node.java#L1002-L1006) | Provides a hashCode for this Node, based on its object identity.<br>**return:** an object identity based hashcode for this Node |
| [`Node: public boolean hasSameValue(@Nullable Object o)`](../src/main/java/org/jsoup/nodes/Node.java#L1014-L1019) | Check if this node has the same content as another node.<br>**param:** o other object to compare to<br>**return:** true if the content of this node is the same as the other |
| [`Node: @SuppressWarnings("MethodDoesntCallSuperMethod") // because it does call super.clone in doClone - analysis just isn't following @Override public Node clone()`](../src/main/java/org/jsoup/nodes/Node.java#L1034-L1057) | Create a stand-alone, deep copy of this node, and all of its children.<br>**return:** a stand-alone cloned node, including clones of any children |
| [`Node: public Node shallowClone()`](../src/main/java/org/jsoup/nodes/Node.java#L1065-L1067) | Create a stand-alone, shallow copy of this node.<br>**return:** a single independent copy of this node |
| [`Node: protected Node doClone(@Nullable Node parent)`](../src/main/java/org/jsoup/nodes/Node.java#L1073-L1096) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-26"></a>
## nodes.NodeInternals

Source: [src/main/java/org/jsoup/nodes/NodeInternals.java:L1-76](../src/main/java/org/jsoup/nodes/NodeInternals.java#L1-L76).

| Declaration (source-linked) | Contract |
|---|---|
| [`NodeInternals: public final class NodeInternals`](../src/main/java/org/jsoup/nodes/NodeInternals.java#L11-L76) | Internal hooks used by the parser and cleaner to attach source ranges to nodes and attributes. |
| [`NodeInternals: public static void sourceRange(Node node, LineMap lineMap, int startPos, int endPos)`](../src/main/java/org/jsoup/nodes/NodeInternals.java#L17-L20) | Sets the source range for a node's start. |
| [`NodeInternals: public static void endSourceRange(Element element, LineMap lineMap, int startPos, int endPos)`](../src/main/java/org/jsoup/nodes/NodeInternals.java#L25-L28) | Sets the source range for an element's end tag. |
| [`NodeInternals: public static void clearEndSourceRange(Element element)`](../src/main/java/org/jsoup/nodes/NodeInternals.java#L33-L38) | Clears a copied end-tag range so a parser-recreated element can track its own close. |
| [`NodeInternals: public static void sourceDataStart(ProcessingInstruction pi, int pos)`](../src/main/java/org/jsoup/nodes/NodeInternals.java#L41-L44) | Records where this processing instruction's data starts in the original input. |
| [`NodeInternals: public static void attributeRange( Attributes attributes, String key, LineMap lineMap, int nameStart, int nameEnd, int valueStart, int valueEnd )`](../src/main/java/org/jsoup/nodes/NodeInternals.java#L49-L63) | Sets parser-tracked source offsets for an attribute. |
| [`NodeInternals: public static void attributeRange(Attributes attributes, String key, Range.AttributeRange range)`](../src/main/java/org/jsoup/nodes/NodeInternals.java#L68-L75) | Copies an existing tracked attribute range onto another attribute set. |

<a id="section-13-27"></a>
## nodes.NodeIterator

Source: [src/main/java/org/jsoup/nodes/NodeIterator.java:L1-122](../src/main/java/org/jsoup/nodes/NodeIterator.java#L1-L122).

| Declaration (source-linked) | Contract |
|---|---|
| [`NodeIterator: public class NodeIterator<T extends Node> implements Iterator<T>`](../src/main/java/org/jsoup/nodes/NodeIterator.java#L17-L122) | Iterate through a Node and its tree of descendants, in document order, and returns nodes of the specified type. |
| [`NodeIterator: public NodeIterator(Node start, Class<T> type)`](../src/main/java/org/jsoup/nodes/NodeIterator.java#L31-L37) | Create a NoteIterator that will iterate the supplied node, and all of its descendants.<br>**param:** start initial node<br>**param:** type node type to filter for |
| [`NodeIterator: public static NodeIterator<Node> from(Node start)`](../src/main/java/org/jsoup/nodes/NodeIterator.java#L44-L46) | Create a NoteIterator that will iterate the supplied node, and all of its descendants.<br>**param:** start initial node |
| [`NodeIterator: public void restart(Node start)`](../src/main/java/org/jsoup/nodes/NodeIterator.java#L53-L59) | Restart this Iterator from the specified start node.<br>**param:** start the new start node. |
| [`NodeIterator: @Override public boolean hasNext()`](../src/main/java/org/jsoup/nodes/NodeIterator.java#L61-L64) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`NodeIterator: @Override public T next()`](../src/main/java/org/jsoup/nodes/NodeIterator.java#L66-L76) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`NodeIterator: @Override public void remove()`](../src/main/java/org/jsoup/nodes/NodeIterator.java#L119-L121) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-28"></a>
## nodes.ProcessingInstruction

Source: [src/main/java/org/jsoup/nodes/ProcessingInstruction.java:L1-147](../src/main/java/org/jsoup/nodes/ProcessingInstruction.java#L1-L147).

| Declaration (source-linked) | Contract |
|---|---|
| [`ProcessingInstruction: public class ProcessingInstruction extends LeafNode`](../src/main/java/org/jsoup/nodes/ProcessingInstruction.java#L16-L147) | A processing instruction with a target and data, such as . |
| [`ProcessingInstruction: public ProcessingInstruction(String target, String data)`](../src/main/java/org/jsoup/nodes/ProcessingInstruction.java#L25-L29) | Creates a processing instruction with the supplied target and data.<br>**param:** target the target following &lt;?<br>**param:** data the data following the target, without the separating whitespace or closing ?&gt; |
| [`ProcessingInstruction: @Override public String nodeName()`](../src/main/java/org/jsoup/nodes/ProcessingInstruction.java#L32-L34) | Returns the node name #processing-instruction. |
| [`ProcessingInstruction: public String target()`](../src/main/java/org/jsoup/nodes/ProcessingInstruction.java#L40-L42) | Returns the instruction target.<br>**return:** the target following &lt;? |
| [`ProcessingInstruction: public String data()`](../src/main/java/org/jsoup/nodes/ProcessingInstruction.java#L49-L55) | Returns the data following the target.<br>**return:** the instruction data |
| [`ProcessingInstruction: public ProcessingInstruction data(String data)`](../src/main/java/org/jsoup/nodes/ProcessingInstruction.java#L72-L83) | Replaces the instruction data.<br>**param:** data the new data, without the separating whitespace or closing ?&gt;<br>**return:** this node, for chaining |
| [`ProcessingInstruction: @Override public String nodeValue()`](../src/main/java/org/jsoup/nodes/ProcessingInstruction.java#L86-L88) | Returns the instruction data as this node's value. |
| [`ProcessingInstruction: @Override public String attr(String key)`](../src/main/java/org/jsoup/nodes/ProcessingInstruction.java#L115-L118) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`ProcessingInstruction: @Override public ProcessingInstruction attr(String key, String value)`](../src/main/java/org/jsoup/nodes/ProcessingInstruction.java#L120-L124) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`ProcessingInstruction: @Override public int attributesSize()`](../src/main/java/org/jsoup/nodes/ProcessingInstruction.java#L126-L128) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`ProcessingInstruction: @Override public ProcessingInstruction clearAttributes()`](../src/main/java/org/jsoup/nodes/ProcessingInstruction.java#L130-L134) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`ProcessingInstruction: @Override public ProcessingInstruction clone()`](../src/main/java/org/jsoup/nodes/ProcessingInstruction.java#L144-L146) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-29"></a>
## nodes.Range

Source: [src/main/java/org/jsoup/nodes/Range.java:L1-538](../src/main/java/org/jsoup/nodes/Range.java#L1-L538).

| Declaration (source-linked) | Contract |
|---|---|
| [`Range: public class Range`](../src/main/java/org/jsoup/nodes/Range.java#L16-L538) | A Range tracks the source offsets where a Node starts or ends. |
| [`Range: public Position start()`](../src/main/java/org/jsoup/nodes/Range.java#L51-L53) | Get the start position of this range, with 1-based line and column coordinates.<br>**return:** the start position. |
| [`Range: public int startPos()`](../src/main/java/org/jsoup/nodes/Range.java#L60-L62) | Get the starting source offset of this range.<br>**return:** the 0-based start source offset. |
| [`Range: public Position end()`](../src/main/java/org/jsoup/nodes/Range.java#L68-L70) | Get the end position of this range, with 1-based line and column coordinates.<br>**return:** the end position. |
| [`Range: public int endPos()`](../src/main/java/org/jsoup/nodes/Range.java#L77-L79) | Get the ending source offset of this range.<br>**return:** the 0-based ending source offset. |
| [`Range: public boolean isTracked()`](../src/main/java/org/jsoup/nodes/Range.java#L85-L87) | Test if this range has source offsets available.<br>**return:** true if this range has source offsets, false otherwise (and all fields will be -1). |
| [`Range: public boolean isImplicit()`](../src/main/java/org/jsoup/nodes/Range.java#L98-L100) | Checks if the range represents a node that was implicitly created / closed.<br>**return:** true if the range is tracked and its start and end positions are the same, false otherwise. |
| [`Range: @Override public boolean equals(Object o)`](../src/main/java/org/jsoup/nodes/Range.java#L129-L137) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Range: @Override public int hashCode()`](../src/main/java/org/jsoup/nodes/Range.java#L139-L144) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Range: @Override public String toString()`](../src/main/java/org/jsoup/nodes/Range.java#L150-L157) | Gets a String representation of this Range, in the format line,column:pos-line,column:pos.<br>**return:** a String |
| [`Range.Position: public static class Position`](../src/main/java/org/jsoup/nodes/Range.java#L164-L239) | A Position describes a source offset and its line and column coordinates. |
| [`Range.Position: public int pos()`](../src/main/java/org/jsoup/nodes/Range.java#L181-L183) | Gets the position index (0-based) of the original input source that this Position was read at.<br>**return:** the position, or -1 if untracked. |
| [`Range.Position: public int lineNumber()`](../src/main/java/org/jsoup/nodes/Range.java#L189-L191) | Gets the line number (1-based) of the original input source that this Position was read at.<br>**return:** the line number, or -1 if untracked. |
| [`Range.Position: public int columnNumber()`](../src/main/java/org/jsoup/nodes/Range.java#L198-L200) | Gets the cursor number (1-based) of the original input source that this Position was read at.<br>**return:** the cursor number, or -1 if untracked. |
| [`Range.Position: public boolean isTracked()`](../src/main/java/org/jsoup/nodes/Range.java#L206-L208) | Test if this position was tracked during parsing.<br>**return:** true if this was tracked during parsing, false otherwise (and all fields will be -1). |
| [`Range.Position: @Override public String toString()`](../src/main/java/org/jsoup/nodes/Range.java#L214-L223) | Gets a String presentation of this Position, in the format line,column:pos.<br>**return:** a String |
| [`Range.Position: @Override public boolean equals(Object o)`](../src/main/java/org/jsoup/nodes/Range.java#L225-L233) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Range.Position: @Override public int hashCode()`](../src/main/java/org/jsoup/nodes/Range.java#L235-L238) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Range.AttributeRange: public static class AttributeRange`](../src/main/java/org/jsoup/nodes/Range.java#L241-L322) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Range.AttributeRange: public Range nameRange()`](../src/main/java/org/jsoup/nodes/Range.java#L272-L274) | Get the source range for the attribute's name. |
| [`Range.AttributeRange: public Range valueRange()`](../src/main/java/org/jsoup/nodes/Range.java#L277-L279) | Get the source range for the attribute's value. |
| [`Range.AttributeRange: public boolean isTracked()`](../src/main/java/org/jsoup/nodes/Range.java#L286-L288) | Tests if this attribute range has tracked name and value offsets.<br>**return:** true if the attribute's name and value ranges were tracked; false otherwise. |
| [`Range.AttributeRange: @Override public String toString()`](../src/main/java/org/jsoup/nodes/Range.java#L294-L301) | Get a String representation of this Attribute range, in the form line,column:pos-line,column:pos=line,column:pos-line,column:pos (name start - name end = val start - val end) |
| [`Range.AttributeRange: @Override public boolean equals(Object o)`](../src/main/java/org/jsoup/nodes/Range.java#L303-L313) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Range.AttributeRange: @Override public int hashCode()`](../src/main/java/org/jsoup/nodes/Range.java#L315-L321) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-30"></a>
## nodes.TextNode

Source: [src/main/java/org/jsoup/nodes/TextNode.java:L1-120](../src/main/java/org/jsoup/nodes/TextNode.java#L1-L120).

| Declaration (source-linked) | Contract |
|---|---|
| [`TextNode: public class TextNode extends LeafNode`](../src/main/java/org/jsoup/nodes/TextNode.java#L12-L120) | A text node. |
| [`TextNode: public TextNode(String text)`](../src/main/java/org/jsoup/nodes/TextNode.java#L19-L21) | Create a new TextNode representing the supplied (unencoded) text).<br>**param:** text raw text |
| [`TextNode: @Override public String nodeName()`](../src/main/java/org/jsoup/nodes/TextNode.java#L23-L25) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`TextNode: public String text()`](../src/main/java/org/jsoup/nodes/TextNode.java#L32-L34) | Get the text content of this text node.<br>**return:** Unencoded, normalised text. |
| [`TextNode: public TextNode text(String text)`](../src/main/java/org/jsoup/nodes/TextNode.java#L41-L44) | Set the text content of this text node.<br>**param:** text unencoded text<br>**return:** this, for chaining |
| [`TextNode: public String getWholeText()`](../src/main/java/org/jsoup/nodes/TextNode.java#L50-L52) | Get the (unencoded) text of this text node, including any newlines and spaces present in the original.<br>**return:** text |
| [`TextNode: public boolean isBlank()`](../src/main/java/org/jsoup/nodes/TextNode.java#L58-L60) | Test if this text node is blank -- that is, empty or only whitespace (including newlines).<br>**return:** true if this document is empty or only whitespace, false if it contains any text content. |
| [`TextNode: public TextNode splitText(int offset)`](../src/main/java/org/jsoup/nodes/TextNode.java#L68-L81) | Split this text node into two nodes at the specified string offset.<br>**param:** offset string offset point to split node at.<br>**return:** the newly created text node containing the text after the offset. |
| [`TextNode: @Override public String toString()`](../src/main/java/org/jsoup/nodes/TextNode.java#L88-L91) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`TextNode: @Override public TextNode clone()`](../src/main/java/org/jsoup/nodes/TextNode.java#L93-L96) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`TextNode: public static TextNode createFromEncoded(String encodedText)`](../src/main/java/org/jsoup/nodes/TextNode.java#L103-L106) | Create a new TextNode from HTML encoded (aka escaped) data.<br>**param:** encodedText Text containing encoded HTML (e.g. &lt;)<br>**return:** TextNode containing unencoded data (e.g. &lt;) |

<a id="section-13-31"></a>
## nodes.XmlDeclaration

Source: [src/main/java/org/jsoup/nodes/XmlDeclaration.java:L1-91](../src/main/java/org/jsoup/nodes/XmlDeclaration.java#L1-L91).

| Declaration (source-linked) | Contract |
|---|---|
| [`XmlDeclaration: public class XmlDeclaration extends LeafNode`](../src/main/java/org/jsoup/nodes/XmlDeclaration.java#L12-L91) | An XML declaration, such as , or a markup declaration, such as . |
| [`XmlDeclaration: public XmlDeclaration(String name, boolean isMarkupDeclaration)`](../src/main/java/org/jsoup/nodes/XmlDeclaration.java#L22-L25) | Creates an XML declaration or markup declaration.<br>**param:** name the declaration name, such as xml or ELEMENT<br>**param:** isMarkupDeclaration true to create ; false to create |
| [`XmlDeclaration: @Override public String nodeName()`](../src/main/java/org/jsoup/nodes/XmlDeclaration.java#L27-L29) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`XmlDeclaration: public String name()`](../src/main/java/org/jsoup/nodes/XmlDeclaration.java#L35-L37) | Gets the declaration name.<br>**return:** the declaration name |
| [`XmlDeclaration: public String getWholeDeclaration()`](../src/main/java/org/jsoup/nodes/XmlDeclaration.java#L43-L47) | Gets the declaration data, without its name or delimiters.<br>**return:** the declaration data |
| [`XmlDeclaration: @Override public String toString()`](../src/main/java/org/jsoup/nodes/XmlDeclaration.java#L82-L85) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`XmlDeclaration: @Override public XmlDeclaration clone()`](../src/main/java/org/jsoup/nodes/XmlDeclaration.java#L87-L90) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-32"></a>
## parser.CharacterReader

Source: [src/main/java/org/jsoup/parser/CharacterReader.java:L1-768](../src/main/java/org/jsoup/parser/CharacterReader.java#L1-L768).

| Declaration (source-linked) | Contract |
|---|---|
| [`CharacterReader: public final class CharacterReader implements AutoCloseable`](../src/main/java/org/jsoup/parser/CharacterReader.java#L22-L768) | CharacterReader consumes tokens off a string. |
| [`CharacterReader: public CharacterReader(Reader input, int sz)`](../src/main/java/org/jsoup/parser/CharacterReader.java#L46-L48) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`CharacterReader: public CharacterReader(Reader input)`](../src/main/java/org/jsoup/parser/CharacterReader.java#L50-L56) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`CharacterReader: public CharacterReader(String input)`](../src/main/java/org/jsoup/parser/CharacterReader.java#L58-L60) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`CharacterReader: @Override public void close()`](../src/main/java/org/jsoup/parser/CharacterReader.java#L62-L78) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`CharacterReader: public int pos()`](../src/main/java/org/jsoup/parser/CharacterReader.java#L155-L158) | Gets the position currently read to in the content.<br>**return:** current position |
| [`CharacterReader: public void trackNewlines(boolean track)`](../src/main/java/org/jsoup/parser/CharacterReader.java#L168-L175) | Enables or disables line number tracking.<br>**param:** track set tracking on\|off |
| [`CharacterReader: public boolean isTrackNewlines()`](../src/main/java/org/jsoup/parser/CharacterReader.java#L182-L184) | Check if the tracking of newlines is enabled.<br>**return:** the current newline tracking state |
| [`CharacterReader: public int lineNumber()`](../src/main/java/org/jsoup/parser/CharacterReader.java#L200-L202) | Get the current line number (that the reader has consumed to).<br>**return:** the current line number, or 1 if line tracking is not enabled. |
| [`CharacterReader: public int columnNumber()`](../src/main/java/org/jsoup/parser/CharacterReader.java#L217-L219) | Get the current column number (that the reader has consumed to).<br>**return:** the current column number |
| [`CharacterReader: public boolean isEmpty()`](../src/main/java/org/jsoup/parser/CharacterReader.java#L258-L261) | Tests if all the content has been read.<br>**return:** true if nothing left to read. |
| [`CharacterReader: public char current()`](../src/main/java/org/jsoup/parser/CharacterReader.java#L271-L274) | Get the char at the current position.<br>**return:** char |
| [`CharacterReader: public char consume()`](../src/main/java/org/jsoup/parser/CharacterReader.java#L280-L285) | Consume one character off the queue.<br>**return:** first character on queue, or EOF if the queue is empty. |
| [`CharacterReader: public void advance()`](../src/main/java/org/jsoup/parser/CharacterReader.java#L300-L302) | Moves the current position by one. |
| [`CharacterReader: public String consumeTo(char c)`](../src/main/java/org/jsoup/parser/CharacterReader.java#L349-L358) | Reads characters up to the specific char.<br>**param:** c the delimiter<br>**return:** the chars read |
| [`CharacterReader: public String consumeTo(String seq)`](../src/main/java/org/jsoup/parser/CharacterReader.java#L367-L384) | Reads the characters up to (but not including) the specified case-sensitive string.<br>**param:** seq the delimiter<br>**return:** the chars read |
| [`CharacterReader: public String consumeToAny(final char... chars)`](../src/main/java/org/jsoup/parser/CharacterReader.java#L420-L436) | Read characters until the first of any delimiters is found.<br>**param:** chars delimiters to scan for<br>**return:** characters read up to the matched delimiter. |
| [`CharacterReader: @Override public String toString()`](../src/main/java/org/jsoup/parser/CharacterReader.java#L703-L707) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-33"></a>
## parser.HtmlTreeBuilder

Source: [src/main/java/org/jsoup/parser/HtmlTreeBuilder.java:L1-1328](../src/main/java/org/jsoup/parser/HtmlTreeBuilder.java#L1-L1328).

| Declaration (source-linked) | Contract |
|---|---|
| [`HtmlTreeBuilder: public class HtmlTreeBuilder extends TreeBuilder`](../src/main/java/org/jsoup/parser/HtmlTreeBuilder.java#L33-L1328) | HTML Tree Builder; creates a DOM from Tokens. |
| [`HtmlTreeBuilder: @Override protected void initialiseParse(Reader input, String baseUri, Parser parser)`](../src/main/java/org/jsoup/parser/HtmlTreeBuilder.java#L67-L87) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HtmlTreeBuilder: @Override protected boolean process(Token token)`](../src/main/java/org/jsoup/parser/HtmlTreeBuilder.java#L175-L181) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`HtmlTreeBuilder: @Override public String toString()`](../src/main/java/org/jsoup/parser/HtmlTreeBuilder.java#L1319-L1326) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-34"></a>
## parser.ParseError

Source: [src/main/java/org/jsoup/parser/ParseError.java:L1-63](../src/main/java/org/jsoup/parser/ParseError.java#L1-L63).

| Declaration (source-linked) | Contract |
|---|---|
| [`ParseError: public class ParseError`](../src/main/java/org/jsoup/parser/ParseError.java#L6-L63) | A Parse Error records an error in the input HTML that occurs in either the tokenisation or the tree building phase. |
| [`ParseError: public String getErrorMessage()`](../src/main/java/org/jsoup/parser/ParseError.java#L39-L41) | Retrieve the error message.<br>**return:** the error message. |
| [`ParseError: public int getPosition()`](../src/main/java/org/jsoup/parser/ParseError.java#L47-L49) | Retrieves the offset of the error.<br>**return:** error offset within input |
| [`ParseError: public String getCursorPos()`](../src/main/java/org/jsoup/parser/ParseError.java#L55-L57) | Get the formatted line:column cursor position where the error occurred.<br>**return:** line:number cursor position |
| [`ParseError: @Override public String toString()`](../src/main/java/org/jsoup/parser/ParseError.java#L59-L62) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-35"></a>
## parser.ParseErrorList

Source: [src/main/java/org/jsoup/parser/ParseErrorList.java:L1-50](../src/main/java/org/jsoup/parser/ParseErrorList.java#L1-L50).

| Declaration (source-linked) | Contract |
|---|---|
| [`ParseErrorList: public class ParseErrorList extends ArrayList<ParseError>`](../src/main/java/org/jsoup/parser/ParseErrorList.java#L10-L50) | A container for ParseErrors. |
| [`ParseErrorList: public static ParseErrorList noTracking()`](../src/main/java/org/jsoup/parser/ParseErrorList.java#L37-L39) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`ParseErrorList: public static ParseErrorList tracking(int maxSize)`](../src/main/java/org/jsoup/parser/ParseErrorList.java#L41-L43) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`ParseErrorList: @Override public Object clone()`](../src/main/java/org/jsoup/parser/ParseErrorList.java#L45-L49) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-36"></a>
## parser.Parser

Source: [src/main/java/org/jsoup/parser/Parser.java:L1-399](../src/main/java/org/jsoup/parser/Parser.java#L1-L399).

| Declaration (source-linked) | Contract |
|---|---|
| [`Parser: public class Parser implements Cloneable`](../src/main/java/org/jsoup/parser/Parser.java#L22-L399) | Parses HTML or XML into a org.jsoup.nodes.Document. |
| [`Parser: public static final String NamespaceHtml = "http://www.w3.org/1999/xhtml"`](../src/main/java/org/jsoup/parser/Parser.java#L23-L23) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Parser: public static final String NamespaceXml = "http://www.w3.org/XML/1998/namespace"`](../src/main/java/org/jsoup/parser/Parser.java#L24-L24) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Parser: public static final String NamespaceMathml = "http://www.w3.org/1998/Math/MathML"`](../src/main/java/org/jsoup/parser/Parser.java#L25-L25) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Parser: public static final String NamespaceSvg = "http://www.w3.org/2000/svg"`](../src/main/java/org/jsoup/parser/Parser.java#L26-L26) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Parser: public Parser(TreeBuilder treeBuilder)`](../src/main/java/org/jsoup/parser/Parser.java#L40-L45) | Create a new Parser, using the specified TreeBuilder<br>**param:** treeBuilder TreeBuilder to use to parse input into Documents. |
| [`Parser: public Parser newInstance()`](../src/main/java/org/jsoup/parser/Parser.java#L51-L53) | Creates a new Parser as a deep copy of this; including initializing a new TreeBuilder.<br>**return:** a copied parser |
| [`Parser: @SuppressWarnings("MethodDoesntCallSuperMethod") // because we use the copy constructor instead @Override public Parser clone()`](../src/main/java/org/jsoup/parser/Parser.java#L55-L59) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Parser: public Document parseInput(String html, String baseUri)`](../src/main/java/org/jsoup/parser/Parser.java#L77-L79) | Parse the contents of a String.<br>**param:** html HTML to parse<br>**param:** baseUri base URI of document (i.e. original fetch location), for resolving relative URLs.<br>**return:** parsed Document |
| [`Parser: public Document parseInput(Reader inputHtml, String baseUri)`](../src/main/java/org/jsoup/parser/Parser.java#L89-L96) | Parse the contents of Reader.<br>**param:** inputHtml HTML to parse<br>**param:** baseUri base URI of document (i.e. original fetch location), for resolving relative URLs.<br>**return:** parsed Document<br>**throws:** java.io.UncheckedIOException if an I/O error occurs in the Reader |
| [`Parser: public Attributes parseAttributes(String input)`](../src/main/java/org/jsoup/parser/Parser.java#L107-L114) | Parses attribute names and values without a surrounding tag, using this parser's settings.<br>**param:** input the attribute string to parse<br>**return:** the parsed attributes |
| [`Parser: public List<Node> parseFragmentInput(String fragment, @Nullable Element context, String baseUri)`](../src/main/java/org/jsoup/parser/Parser.java#L124-L126) | Parse a fragment of HTML into a list of nodes.<br>**param:** fragment the fragment of HTML to parse<br>**param:** context (optional) the element that this HTML fragment is being parsed for (i.e. for inner HTML).<br>**param:** baseUri base URI of document (i.e. original fetch location), for resolving relative URLs.<br>**return:** list of nodes parsed from the input HTML. |
| [`Parser: public List<Node> parseFragmentInput(Reader fragment, @Nullable Element context, String baseUri)`](../src/main/java/org/jsoup/parser/Parser.java#L137-L144) | Parse a fragment of HTML into a list of nodes.<br>**param:** fragment the fragment of HTML to parse<br>**param:** context (optional) the element that this HTML fragment is being parsed for (i.e. for inner HTML).<br>**param:** baseUri base URI of document (i.e. original fetch location), for resolving relative URLs.<br>**return:** list of nodes parsed from the input HTML.<br>**throws:** java.io.UncheckedIOException if an I/O error occurs in the Reader |
| [`Parser: public TreeBuilder getTreeBuilder()`](../src/main/java/org/jsoup/parser/Parser.java#L151-L153) | Get the TreeBuilder currently in use.<br>**return:** current TreeBuilder. |
| [`Parser: public boolean isTrackErrors()`](../src/main/java/org/jsoup/parser/Parser.java#L159-L161) | Check if parse error tracking is enabled.<br>**return:** current track error state. |
| [`Parser: public Parser setTrackErrors(int maxErrors)`](../src/main/java/org/jsoup/parser/Parser.java#L168-L171) | Enable or disable parse error tracking for the next parse.<br>**param:** maxErrors the maximum number of errors to track. Set to 0 to disable.<br>**return:** this, for chaining |
| [`Parser: public ParseErrorList getErrors()`](../src/main/java/org/jsoup/parser/Parser.java#L178-L180) | Retrieve the parse errors, if any, from the last parse.<br>**return:** list of parse errors, up to the size of the maximum errors tracked. |
| [`Parser: public boolean isTrackPosition()`](../src/main/java/org/jsoup/parser/Parser.java#L187-L189) | Test if position tracking is enabled.<br>**return:** current track position setting |
| [`Parser: public Parser setTrackPosition(boolean trackPosition)`](../src/main/java/org/jsoup/parser/Parser.java#L197-L200) | Enable or disable source position tracking.<br>**param:** trackPosition position tracking setting; true to enable<br>**return:** this Parser, for chaining |
| [`Parser: public Parser settings(ParseSettings settings)`](../src/main/java/org/jsoup/parser/Parser.java#L207-L210) | Update the ParseSettings of this Parser, to control the case sensitivity of tags and attributes.<br>**param:** settings the new settings<br>**return:** this Parser |
| [`Parser: public ParseSettings settings()`](../src/main/java/org/jsoup/parser/Parser.java#L216-L218) | Gets the current ParseSettings for this Parser<br>**return:** current ParseSettings |
| [`Parser: public Parser setMaxDepth(int maxDepth)`](../src/main/java/org/jsoup/parser/Parser.java#L227-L231) | Set the parser's maximum stack depth (maximum number of open elements).<br>**param:** maxDepth maximum parser depth; must be &gt;= 1<br>**return:** this Parser, for chaining |
| [`Parser: public int getMaxDepth()`](../src/main/java/org/jsoup/parser/Parser.java#L237-L239) | Get the maximum parser depth (maximum number of open elements).<br>**return:** the current max parser depth |
| [`Parser: public Parser tagSet(TagSet tagSet)`](../src/main/java/org/jsoup/parser/Parser.java#L250-L254) | Set a custom TagSet to use for this Parser.<br>**param:** tagSet the TagSet to use. This gets copied, so that changes that the parse makes (tags found in the document will be added) do not clobber the original TagSet.<br>**return:** this Parser |
| [`Parser: public TagSet tagSet()`](../src/main/java/org/jsoup/parser/Parser.java#L261-L265) | Get the current TagSet for this Parser, which will be either this parser's default, or one that you have set.<br>**return:** the current TagSet. After the parse, this will contain any new tags that were found in the document. |
| [`Parser: public String defaultNamespace()`](../src/main/java/org/jsoup/parser/Parser.java#L267-L269) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Parser: public static Document parse(String html, String baseUri)`](../src/main/java/org/jsoup/parser/Parser.java#L280-L283) | Parse HTML into a Document.<br>**param:** html HTML to parse<br>**param:** baseUri base URI of document (i.e. original fetch location), for resolving relative URLs.<br>**return:** parsed Document |
| [`Parser: public static List<Node> parseFragment(String fragmentHtml, Element context, String baseUri)`](../src/main/java/org/jsoup/parser/Parser.java#L295-L298) | Parse a fragment of HTML into a list of nodes.<br>**param:** fragmentHtml the fragment of HTML to parse<br>**param:** context (optional) the element that this HTML fragment is being parsed for (i.e. for inner HTML). This provides stack context (for implicit element creation).<br>**param:** baseUri base URI of document (i.e. original fetch location), for resolving relative URLs.<br>**return:** list of nodes parsed from the input HTML. Note that the context element, if supplied, is not modified. |
| [`Parser: public static List<Node> parseFragment(String fragmentHtml, Element context, String baseUri, ParseErrorList errorList)`](../src/main/java/org/jsoup/parser/Parser.java#L311-L316) | Parse a fragment of HTML into a list of nodes.<br>**param:** fragmentHtml the fragment of HTML to parse<br>**param:** context (optional) the element that this HTML fragment is being parsed for (i.e. for inner HTML). This provides stack context (for implicit element creation).<br>**param:** baseUri base URI of document (i.e. original fetch location), for resolving relative URLs.<br>**param:** errorList list to add errors to<br>**return:** list of nodes parsed from the input HTML. Note that the context element, if supplied, is not modified. |
| [`Parser: public static List<Node> parseXmlFragment(String fragmentXml, String baseUri)`](../src/main/java/org/jsoup/parser/Parser.java#L325-L328) | Parse a fragment of XML into a list of nodes.<br>**param:** fragmentXml the fragment of XML to parse<br>**param:** baseUri base URI of document (i.e. original fetch location), for resolving relative URLs.<br>**return:** list of nodes parsed from the input XML. |
| [`Parser: public static Document parseBodyFragment(String bodyHtml, String baseUri)`](../src/main/java/org/jsoup/parser/Parser.java#L338-L344) | Parse a fragment of HTML into the body of a Document.<br>**param:** bodyHtml fragment of HTML<br>**param:** baseUri base URI of document (i.e. original fetch location), for resolving relative URLs.<br>**return:** Document, with empty head, and HTML parsed into body |
| [`Parser: public static String unescapeEntities(String string, boolean inAttribute)`](../src/main/java/org/jsoup/parser/Parser.java#L356-L360) | Utility method to unescape HTML entities from a string.<br>**param:** string HTML escaped string<br>**param:** inAttribute if the string is to be escaped in strict mode (as attributes are)<br>**return:** an unescaped string |
| [`Parser: public String unescape(String string, boolean inAttribute)`](../src/main/java/org/jsoup/parser/Parser.java#L372-L378) | Utility method to unescape HTML entities from a string, using this Parser's configuration (for example, to collect errors while unescaping).<br>**param:** string HTML escaped string<br>**param:** inAttribute if the string is to be escaped in strict mode (as attributes are)<br>**return:** an unescaped string |
| [`Parser: public static Parser htmlParser()`](../src/main/java/org/jsoup/parser/Parser.java#L387-L389) | Create a new HTML parser.<br>**return:** a new HTML parser. |
| [`Parser: public static Parser xmlParser()`](../src/main/java/org/jsoup/parser/Parser.java#L396-L398) | Create a new XML parser.<br>**return:** a new simple XML parser. |

<a id="section-13-37"></a>
## parser.ParseSettings

Source: [src/main/java/org/jsoup/parser/ParseSettings.java:L1-84](../src/main/java/org/jsoup/parser/ParseSettings.java#L1-L84).

| Declaration (source-linked) | Contract |
|---|---|
| [`ParseSettings: public class ParseSettings`](../src/main/java/org/jsoup/parser/ParseSettings.java#L13-L84) | Controls parser case settings, to optionally preserve tag and/or attribute name case. |
| [`ParseSettings: public static final ParseSettings htmlDefault`](../src/main/java/org/jsoup/parser/ParseSettings.java#L17-L17) | HTML defaults: lower-case tag and attribute names. |
| [`ParseSettings: public static final ParseSettings preserveCase`](../src/main/java/org/jsoup/parser/ParseSettings.java#L21-L21) | Preserve both tag and attribute case. |
| [`ParseSettings: public boolean preserveTagCase()`](../src/main/java/org/jsoup/parser/ParseSettings.java#L34-L36) | Returns true if preserving tag name case. |
| [`ParseSettings: public boolean preserveAttributeCase()`](../src/main/java/org/jsoup/parser/ParseSettings.java#L41-L43) | Returns true if preserving attribute case. |
| [`ParseSettings: public ParseSettings(boolean tag, boolean attribute)`](../src/main/java/org/jsoup/parser/ParseSettings.java#L50-L53) | Define parse settings.<br>**param:** tag preserve tag case?<br>**param:** attribute preserve attribute name case? |
| [`ParseSettings: public String normalizeTag(String name)`](../src/main/java/org/jsoup/parser/ParseSettings.java#L62-L67) | Normalizes a tag name according to these settings. |
| [`ParseSettings: public String normalizeAttribute(String name)`](../src/main/java/org/jsoup/parser/ParseSettings.java#L72-L77) | Normalizes an attribute name according to these settings. |

<a id="section-13-38"></a>
## parser.StreamParser

Source: [src/main/java/org/jsoup/parser/StreamParser.java:L1-451](../src/main/java/org/jsoup/parser/StreamParser.java#L1-L451).

| Declaration (source-linked) | Contract |
|---|---|
| [`StreamParser: public class StreamParser implements Closeable`](../src/main/java/org/jsoup/parser/StreamParser.java#L59-L451) | A StreamParser provides a progressive parse of its input. |
| [`StreamParser: public StreamParser(Parser parser)`](../src/main/java/org/jsoup/parser/StreamParser.java#L71-L75) | Construct a new StreamParser, using the supplied base Parser.<br>**param:** parser the configured base parser |
| [`StreamParser: public StreamParser parse(Reader input, String baseUri)`](../src/main/java/org/jsoup/parser/StreamParser.java#L83-L89) | Provide the input for a Document parse.<br>**param:** input the input to be read.<br>**param:** baseUri the URL of this input, for absolute link resolution<br>**return:** this parser, for chaining |
| [`StreamParser: public StreamParser parse(String input, String baseUri)`](../src/main/java/org/jsoup/parser/StreamParser.java#L97-L99) | Provide the input for a Document parse.<br>**param:** input the input to be read<br>**param:** baseUri the URL of this input, for absolute link resolution<br>**return:** this parser |
| [`StreamParser: public StreamParser parseFragment(Reader input, @Nullable Element context, String baseUri)`](../src/main/java/org/jsoup/parser/StreamParser.java#L109-L113) | Provide the input for a fragment parse.<br>**param:** input the input to be read<br>**param:** context the optional fragment context element<br>**param:** baseUri the URL of this input, for absolute link resolution<br>**return:** this parser |
| [`StreamParser: public StreamParser parseFragment(String input, @Nullable Element context, String baseUri)`](../src/main/java/org/jsoup/parser/StreamParser.java#L123-L125) | Provide the input for a fragment parse.<br>**param:** input the input to be read<br>**param:** context the optional fragment context element<br>**param:** baseUri the URL of this input, for absolute link resolution<br>**return:** this parser |
| [`StreamParser: public Stream<Element> stream()`](../src/main/java/org/jsoup/parser/StreamParser.java#L138-L143) | Creates a Stream of Elements, with the input being parsed as each element is consumed.<br>**return:** a stream of Element objects<br>**throws:** UncheckedIOException if the underlying Reader excepts during a read (in stream consuming methods) |
| [`StreamParser: public Iterator<Element> iterator()`](../src/main/java/org/jsoup/parser/StreamParser.java#L154-L157) | Returns an Iterator of Elements, with the input being parsed as each element is consumed.<br>**return:** a stream of Element objects |
| [`StreamParser: public StreamParser stop()`](../src/main/java/org/jsoup/parser/StreamParser.java#L163-L166) | Flags that the parse should be stopped; the backing iterator will not return any more Elements.<br>**return:** this parser |
| [`StreamParser: @Override public void close()`](../src/main/java/org/jsoup/parser/StreamParser.java#L173-L177) | Closes the input and releases resources including the underlying parser and reader. |
| [`StreamParser: public Document document()`](../src/main/java/org/jsoup/parser/StreamParser.java#L184-L187) | Get the current Document as it is being parsed.<br>**return:** the (partial) Document |
| [`StreamParser: public Document complete() throws IOException`](../src/main/java/org/jsoup/parser/StreamParser.java#L194-L198) | Runs the parser until the input is fully read, and returns the completed Document.<br>**return:** the completed Document<br>**throws:** IOException if an I/O error occurs |
| [`StreamParser: public List<Node> completeFragment() throws IOException`](../src/main/java/org/jsoup/parser/StreamParser.java#L207-L210) | When initialized as a fragment parse, runs the parser until the input is fully read, and returns the completed fragment child nodes.<br>**return:** the completed child nodes<br>**throws:** IOException if an I/O error occurs |
| [`StreamParser: public @Nullable Element selectFirst(String query) throws IOException`](../src/main/java/org/jsoup/parser/StreamParser.java#L220-L222) | Finds the first Element that matches the provided query.<br>**param:** query the org.jsoup.select.Selector query.<br>**return:** the first matching Element, or null if there's no match<br>**throws:** IOException if an I/O error occurs |
| [`StreamParser: public Element expectFirst(String query) throws IOException`](../src/main/java/org/jsoup/parser/StreamParser.java#L232-L238) | Just like .selectFirst(String), but if there is no match, throws an IllegalArgumentException.<br>**param:** query the org.jsoup.select.Selector query.<br>**return:** the first matching element<br>**throws:** IllegalArgumentException if no match is found<br>**throws:** IOException if an I/O error occurs |
| [`StreamParser: public @Nullable Element selectFirst(Evaluator eval) throws IOException`](../src/main/java/org/jsoup/parser/StreamParser.java#L250-L273) | Finds the first Element that matches the provided query.<br>**param:** eval the org.jsoup.select.Selector evaluator.<br>**return:** the first matching Element, or null if there's no match<br>**throws:** IOException if an I/O error occurs |
| [`StreamParser: public @Nullable Element selectNext(String query) throws IOException`](../src/main/java/org/jsoup/parser/StreamParser.java#L283-L285) | Finds the next Element that matches the provided query.<br>**param:** query the org.jsoup.select.Selector query.<br>**return:** the next matching Element, or null if there's no match<br>**throws:** IOException if an I/O error occurs |
| [`StreamParser: public Element expectNext(String query) throws IOException`](../src/main/java/org/jsoup/parser/StreamParser.java#L295-L301) | Just like .selectFirst(String), but if there is no match, throws an IllegalArgumentException.<br>**param:** query the org.jsoup.select.Selector query.<br>**return:** the first matching element<br>**throws:** IllegalArgumentException if no match is found<br>**throws:** IOException if an I/O error occurs |
| [`StreamParser: public @Nullable Element selectNext(Evaluator eval) throws IOException`](../src/main/java/org/jsoup/parser/StreamParser.java#L313-L323) | Finds the next Element that matches the provided query.<br>**param:** eval the org.jsoup.select.Selector evaluator.<br>**return:** the next matching Element, or null if there's no match<br>**throws:** IOException if an I/O error occurs |

<a id="section-13-39"></a>
## parser.Tag

Source: [src/main/java/org/jsoup/parser/Tag.java:L1-413](../src/main/java/org/jsoup/parser/Tag.java#L1-L413).

| Declaration (source-linked) | Contract |
|---|---|
| [`Tag: public class Tag implements Cloneable`](../src/main/java/org/jsoup/parser/Tag.java#L19-L413) | A Tag represents an Element's name and configured options, common throughout the Document. |
| [`Tag: public static int Known = 1`](../src/main/java/org/jsoup/parser/Tag.java#L22-L22) | Tag option: the tag is known (specifically defined). |
| [`Tag: public static int Void = 1 << 1`](../src/main/java/org/jsoup/parser/Tag.java#L24-L24) | Tag option: the tag is a void tag (e.g., ), that can contain no children, and in HTML does not require closing. |
| [`Tag: public static int Block = 1 << 2`](../src/main/java/org/jsoup/parser/Tag.java#L26-L26) | Tag option: the tag is a block tag (e.g., , ). |
| [`Tag: public static int InlineContainer = 1 << 3`](../src/main/java/org/jsoup/parser/Tag.java#L28-L28) | Tag option: pretty-print hint for block tags whose inline children should stay inline. (Must also set Block.) |
| [`Tag: public static int SelfClose = 1 << 4`](../src/main/java/org/jsoup/parser/Tag.java#L30-L30) | Tag option: the tag can self-close (e.g., ). |
| [`Tag: public static int SeenSelfClose = 1 << 5`](../src/main/java/org/jsoup/parser/Tag.java#L32-L32) | Tag option: the tag has been seen self-closing in this parse. |
| [`Tag: public static int PreserveWhitespace = 1 << 6`](../src/main/java/org/jsoup/parser/Tag.java#L34-L34) | Tag option: the tag preserves whitespace (e.g., ). |
| [`Tag: public static int RcData = 1 << 7`](../src/main/java/org/jsoup/parser/Tag.java#L36-L36) | Tag option: the tag is an RCDATA element that can have text and character references (e.g., , ). |
| [`Tag: public static int Data = 1 << 8`](../src/main/java/org/jsoup/parser/Tag.java#L38-L38) | Tag option: the tag is a Data element that can have text but not character references (e.g., , ). |
| [`Tag: public static int FormSubmittable = 1 << 9`](../src/main/java/org/jsoup/parser/Tag.java#L40-L40) | Tag option: the tag's value will be included when submitting a form (e.g., ). |
| [`Tag: public static int TextBoundary = 1 << 10`](../src/main/java/org/jsoup/parser/Tag.java#L42-L42) | Tag option: readable text boundary for Element.text(), used for controls, widgets, and embedded objects. |
| [`Tag: public static int RcDataRecover = 1 << 11`](../src/main/java/org/jsoup/parser/Tag.java#L63-L63) | Tag option: recover markup after a missing RCDATA closing tag, such as or . |
| [`Tag: public Tag(String tagName, String namespace)`](../src/main/java/org/jsoup/parser/Tag.java#L79-L81) | Create a new Tag, with the given name and namespace.<br>**param:** tagName the name of the tag. Case-sensitive.<br>**param:** namespace the namespace for the tag. |
| [`Tag: public Tag(String tagName)`](../src/main/java/org/jsoup/parser/Tag.java#L90-L92) | Create a new Tag, with the given name, in the HTML namespace.<br>**param:** tagName the name of the tag. Case-sensitive. |
| [`Tag: public String getName()`](../src/main/java/org/jsoup/parser/Tag.java#L107-L109) | Get this tag's name.<br>**return:** the tag's name |
| [`Tag: public String name()`](../src/main/java/org/jsoup/parser/Tag.java#L115-L117) | Get this tag's name.<br>**return:** the tag's name |
| [`Tag: public Tag name(String tagName)`](../src/main/java/org/jsoup/parser/Tag.java#L126-L132) | Change the tag's name.<br>**param:** tagName the new name of the tag. Case-sensitive.<br>**return:** this tag<br>**throws:** IllegalArgumentException if this is a Data or RcData tag and the name cannot form a recognizable end tag |
| [`Tag: public String prefix()`](../src/main/java/org/jsoup/parser/Tag.java#L140-L144) | Get this tag's prefix, if it has one; else the empty string.<br>**return:** the tag's prefix |
| [`Tag: public String localName()`](../src/main/java/org/jsoup/parser/Tag.java#L152-L156) | Get this tag's local name.<br>**return:** the tag's local name |
| [`Tag: public String normalName()`](../src/main/java/org/jsoup/parser/Tag.java#L162-L164) | Get this tag's normalized name.<br>**return:** the tag's normal name. |
| [`Tag: public String namespace()`](../src/main/java/org/jsoup/parser/Tag.java#L170-L172) | Get this tag's namespace.<br>**return:** the tag's namespace |
| [`Tag: public Tag namespace(String namespace)`](../src/main/java/org/jsoup/parser/Tag.java#L180-L184) | Set the tag's namespace.<br>**param:** namespace the new namespace of the tag.<br>**return:** this tag |
| [`Tag: public Tag set(int option)`](../src/main/java/org/jsoup/parser/Tag.java#L194-L199) | Set an option on this tag.<br>**param:** option the option to set<br>**return:** this tag<br>**throws:** IllegalArgumentException if setting Data or RcData on a tag whose name cannot form a recognizable end tag |
| [`Tag: public boolean is(int option)`](../src/main/java/org/jsoup/parser/Tag.java#L218-L220) | Test if an option is set on this tag.<br>**param:** option the option to test<br>**return:** true if the option is set |
| [`Tag: public Tag clear(int option)`](../src/main/java/org/jsoup/parser/Tag.java#L228-L233) | Clear (unset) an option from this tag.<br>**param:** option the option to clear<br>**return:** this tag |
| [`Tag: public static Tag valueOf(String tagName, String namespace, ParseSettings settings)`](../src/main/java/org/jsoup/parser/Tag.java#L261-L263) | Get a Tag by name.<br>**param:** tagName Name of tag, e.g. "p". Case-insensitive.<br>**param:** namespace the namespace for the tag.<br>**param:** settings used to control tag name sensitivity<br>**return:** The tag, either defined or new generic. |
| [`Tag: public static Tag valueOf(String tagName)`](../src/main/java/org/jsoup/parser/Tag.java#L275-L277) | Get a Tag by name.<br>**param:** tagName Name of tag, e.g. "p". Case sensitive .<br>**return:** The tag, either defined or new generic. |
| [`Tag: public static Tag valueOf(String tagName, ParseSettings settings)`](../src/main/java/org/jsoup/parser/Tag.java#L290-L292) | Get a Tag by name.<br>**param:** tagName Name of tag, e.g. "p". Case sensitive .<br>**param:** settings used to control tag name sensitivity<br>**return:** The tag, either defined or new generic. |
| [`Tag: public boolean isBlock()`](../src/main/java/org/jsoup/parser/Tag.java#L299-L301) | Gets if this is a block tag.<br>**return:** if block tag |
| [`Tag: public boolean isInline()`](../src/main/java/org/jsoup/parser/Tag.java#L308-L310) | Gets if this tag is an inline tag.<br>**return:** if this tag is an inline tag. |
| [`Tag: public boolean isEmpty()`](../src/main/java/org/jsoup/parser/Tag.java#L317-L319) | Get if this is void (aka empty) tag.<br>**return:** true if this is a void tag |
| [`Tag: public boolean isSelfClosing()`](../src/main/java/org/jsoup/parser/Tag.java#L326-L328) | Get if this tag is self-closing.<br>**return:** if this tag should be output as self-closing. |
| [`Tag: public boolean isKnownTag()`](../src/main/java/org/jsoup/parser/Tag.java#L335-L337) | Get if this is a pre-defined tag in the TagSet, or was auto created on parsing.<br>**return:** if a known tag |
| [`Tag: public static boolean isKnownTag(String tagName)`](../src/main/java/org/jsoup/parser/Tag.java#L345-L347) | Check if this tag name is a known HTML tag.<br>**param:** tagName name of tag<br>**return:** if known HTML tag |
| [`Tag: public boolean preserveWhitespace()`](../src/main/java/org/jsoup/parser/Tag.java#L354-L356) | Get if this tag should preserve whitespace within child text nodes.<br>**return:** if preserve whitespace |
| [`Tag: public boolean isFormSubmittable()`](../src/main/java/org/jsoup/parser/Tag.java#L362-L364) | Get if this tag represents an element that should be submitted with a form.<br>**return:** if submittable with a form |
| [`Tag: @Override public boolean equals(Object o)`](../src/main/java/org/jsoup/parser/Tag.java#L379-L388) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Tag: @Override public int hashCode()`](../src/main/java/org/jsoup/parser/Tag.java#L393-L396) | Hashcode of this Tag, consisting of the tag name and namespace. |
| [`Tag: @Override public String toString()`](../src/main/java/org/jsoup/parser/Tag.java#L398-L401) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Tag: @Override protected Tag clone()`](../src/main/java/org/jsoup/parser/Tag.java#L403-L410) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-40"></a>
## parser.TagSet

Source: [src/main/java/org/jsoup/parser/TagSet.java:L1-313](../src/main/java/org/jsoup/parser/TagSet.java#L1-L313).

| Declaration (source-linked) | Contract |
|---|---|
| [`TagSet: public class TagSet`](../src/main/java/org/jsoup/parser/TagSet.java#L26-L313) | A TagSet controls the Tag configuration for a Document's parse, and its serialization. |
| [`TagSet: public static TagSet Html()`](../src/main/java/org/jsoup/parser/TagSet.java#L36-L38) | Returns a mutable copy of the default HTML tag set. |
| [`TagSet: public TagSet()`](../src/main/java/org/jsoup/parser/TagSet.java#L45-L47) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`TagSet: public TagSet(TagSet template)`](../src/main/java/org/jsoup/parser/TagSet.java#L54-L67) | Creates a new TagSet by copying the current tags and customizers from the provided source TagSet.<br>**param:** template the TagSet to copy |
| [`TagSet: public TagSet add(Tag tag)`](../src/main/java/org/jsoup/parser/TagSet.java#L82-L86) | Insert a tag into this TagSet.<br>**param:** tag the tag to add<br>**return:** this TagSet |
| [`TagSet: public @Nullable Tag get(String tagName, String namespace)`](../src/main/java/org/jsoup/parser/TagSet.java#L109-L133) | Get an existing Tag from this TagSet by tagName and namespace.<br>**param:** tagName the case-sensitive tag name<br>**param:** namespace the namespace<br>**return:** the tag, or null if not found |
| [`TagSet: public Tag valueOf(String tagName, String namespace, ParseSettings settings)`](../src/main/java/org/jsoup/parser/TagSet.java#L176-L178) | Get a Tag by name from this TagSet.<br>**param:** tagName Name of tag, e.g. "p".<br>**param:** namespace the namespace for the tag.<br>**param:** settings used to control tag name sensitivity<br>**return:** The tag, either defined or new generic. |
| [`TagSet: public Tag valueOf(String tagName, String namespace)`](../src/main/java/org/jsoup/parser/TagSet.java#L189-L191) | Get a Tag by name from this TagSet.<br>**param:** tagName Name of tag, e.g. "p". Case-sensitive .<br>**param:** namespace the namespace for the tag.<br>**return:** The tag, either defined or new generic. |
| [`TagSet: public TagSet onNewTag(Consumer<Tag> customizer)`](../src/main/java/org/jsoup/parser/TagSet.java#L213-L219) | Register a callback to customize each Tag as it's added to this TagSet.<br>**param:** customizer a Consumer that will be called for each newly added or cloned Tag; callers can inspect and modify the Tag's state (e.g. set options)<br>**return:** this TagSet, to allow method chaining |
| [`TagSet: @Override public boolean equals(Object o)`](../src/main/java/org/jsoup/parser/TagSet.java#L221-L226) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`TagSet: @Override public int hashCode()`](../src/main/java/org/jsoup/parser/TagSet.java#L228-L231) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-41"></a>
## parser.TokenQueue

Source: [src/main/java/org/jsoup/parser/TokenQueue.java:L1-574](../src/main/java/org/jsoup/parser/TokenQueue.java#L1-L574).

| Declaration (source-linked) | Contract |
|---|---|
| [`TokenQueue: public class TokenQueue implements AutoCloseable`](../src/main/java/org/jsoup/parser/TokenQueue.java#L10-L574) | A character reader with helpers focusing on parsing CSS selectors. |
| [`TokenQueue: public TokenQueue(String data)`](../src/main/java/org/jsoup/parser/TokenQueue.java#L22-L24) | Create a new TokenQueue.<br>**param:** data string of data to back queue. |
| [`TokenQueue: public boolean isEmpty()`](../src/main/java/org/jsoup/parser/TokenQueue.java#L30-L32) | Is the queue empty?<br>**return:** true if no data left in queue. |
| [`TokenQueue: public int pos()`](../src/main/java/org/jsoup/parser/TokenQueue.java#L39-L41) | Get the current zero-based character offset in the input. |
| [`TokenQueue: public char consume()`](../src/main/java/org/jsoup/parser/TokenQueue.java#L47-L49) | Consume one character off queue.<br>**return:** first character on queue. |
| [`TokenQueue: public void advance()`](../src/main/java/org/jsoup/parser/TokenQueue.java#L54-L56) | Drops the next character off the queue. |
| [`TokenQueue: public boolean matches(String seq)`](../src/main/java/org/jsoup/parser/TokenQueue.java#L67-L69) | Tests if the next characters on the queue match the sequence, case-insensitively.<br>**param:** seq String to check queue for.<br>**return:** true if the next characters match. |
| [`TokenQueue: public boolean matches(char c)`](../src/main/java/org/jsoup/parser/TokenQueue.java#L72-L74) | Tests if the next character on the queue matches the character, case-sensitively. |
| [`TokenQueue: public boolean matchesAny(char... seq)`](../src/main/java/org/jsoup/parser/TokenQueue.java#L81-L83) | Tests if the next characters match any of the sequences, case- sensitively .<br>**param:** seq list of chars to case-sensitively check for<br>**return:** true of any matched, false if none did |
| [`TokenQueue: public boolean matchChomp(String seq)`](../src/main/java/org/jsoup/parser/TokenQueue.java#L90-L92) | If the queue case-insensitively matches the supplied string, consume it off the queue.<br>**param:** seq String to search for, and if found, remove from queue.<br>**return:** true if found and removed, false if not found. |
| [`TokenQueue: public boolean matchChomp(char c)`](../src/main/java/org/jsoup/parser/TokenQueue.java#L95-L101) | If the queue matches the supplied (case-sensitive) character, consume it off the queue. |
| [`TokenQueue: public boolean matchesWhitespace()`](../src/main/java/org/jsoup/parser/TokenQueue.java#L107-L109) | Tests if queue starts with a whitespace character.<br>**return:** if starts with whitespace |
| [`TokenQueue: public boolean matchesWord()`](../src/main/java/org/jsoup/parser/TokenQueue.java#L115-L117) | Test if the queue matches a tag word character (letter or digit).<br>**return:** if matches a word character |
| [`TokenQueue: public void consume(String seq)`](../src/main/java/org/jsoup/parser/TokenQueue.java#L125-L128) | Consumes the supplied sequence of the queue, case-insensitively.<br>**param:** seq sequence to remove from head of queue. |
| [`TokenQueue: public String consumeTo(String seq)`](../src/main/java/org/jsoup/parser/TokenQueue.java#L135-L137) | Pulls a string off the queue, up to but exclusive of the match sequence, or to the queue running out.<br>**param:** seq String to end on (and not include in return, but leave on queue). Case-sensitive.<br>**return:** The matched data consumed from queue. |
| [`TokenQueue: public String consumeToAny(String... seq)`](../src/main/java/org/jsoup/parser/TokenQueue.java#L144-L153) | Consumes to the first sequence provided, or to the end of the queue.<br>**param:** seq any number of terminators to consume to. Case-insensitive.<br>**return:** consumed string |
| [`TokenQueue: public String chompBalanced(char open, char close)`](../src/main/java/org/jsoup/parser/TokenQueue.java#L165-L167) | Pulls a balanced string off the queue.<br>**param:** open opener<br>**param:** close closer<br>**return:** data matched from the queue |
| [`TokenQueue: public String chompBalancedRemainder(char open, char close)`](../src/main/java/org/jsoup/parser/TokenQueue.java#L180-L182) | Consume the remainder of a group whose opening delimiter has already been consumed.<br>**param:** open opener<br>**param:** close closer<br>**return:** remaining group contents, excluding the closing delimiter<br>**throws:** IllegalArgumentException if the group is unbalanced |
| [`TokenQueue: public static String unescape(String in)`](../src/main/java/org/jsoup/parser/TokenQueue.java#L231-L248) | Unescape a \ escaped string.<br>**param:** in backslash escaped string<br>**return:** unescaped string |
| [`TokenQueue: public static String escapeCssIdentifier(String in)`](../src/main/java/org/jsoup/parser/TokenQueue.java#L256-L309) | Given a CSS identifier (such as a tag, ID, or class), escape any CSS special characters that would otherwise not be valid in a selector. |
| [`TokenQueue: public boolean consumeWhitespace()`](../src/main/java/org/jsoup/parser/TokenQueue.java#L323-L330) | Pulls the next run of whitespace characters of the queue.<br>**return:** Whether consuming whitespace or not |
| [`TokenQueue: public String consumeElementSelector()`](../src/main/java/org/jsoup/parser/TokenQueue.java#L337-L339) | Consume a CSS element selector (tag name, but \| instead of : for namespaces (or *\| for wildcard namespace), to not conflict with :pseudo selects).<br>**return:** tag name |
| [`TokenQueue: public String consumeCssIdentifier()`](../src/main/java/org/jsoup/parser/TokenQueue.java#L353-L395) | Consume a CSS identifier (ID or class) off the queue.<br>**return:** The unescaped identifier.<br>**throws:** IllegalArgumentException if an invalid escape sequence was found. Afterward, the state of the TokenQueue is undefined. |
| [`TokenQueue: public String consumeCssValue()`](../src/main/java/org/jsoup/parser/TokenQueue.java#L404-L420) | Consume a quoted CSS string or an unquoted CSS identifier, resolving escapes and removing surrounding quotes.<br>**return:** the decoded value<br>**throws:** IllegalArgumentException if a valid value is not at the current position |
| [`TokenQueue: public String consumeCssValue(boolean extended)`](../src/main/java/org/jsoup/parser/TokenQueue.java#L430-L444) | When extended is true, consume unquoted text up to unescaped whitespace or the end of input.<br>**param:** extended whether to allow unquoted text beyond CSS identifiers<br>**return:** the decoded value |
| [`TokenQueue: public String remainder()`](../src/main/java/org/jsoup/parser/TokenQueue.java#L561-L563) | Consume and return whatever is left on the queue.<br>**return:** remainder of queue. |
| [`TokenQueue: @Override public String toString()`](../src/main/java/org/jsoup/parser/TokenQueue.java#L565-L568) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`TokenQueue: @Override public void close()`](../src/main/java/org/jsoup/parser/TokenQueue.java#L570-L573) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-42"></a>
## parser.XmlTreeBuilder

Source: [src/main/java/org/jsoup/parser/XmlTreeBuilder.java:L1-278](../src/main/java/org/jsoup/parser/XmlTreeBuilder.java#L1-L278).

| Declaration (source-linked) | Contract |
|---|---|
| [`XmlTreeBuilder: public class XmlTreeBuilder extends TreeBuilder`](../src/main/java/org/jsoup/parser/XmlTreeBuilder.java#L40-L278) | Use the XmlTreeBuilder when you want to parse XML without any of the HTML DOM rules being applied to the document. |
| [`XmlTreeBuilder: @Override protected void initialiseParse(Reader input, String baseUri, Parser parser)`](../src/main/java/org/jsoup/parser/XmlTreeBuilder.java#L47-L58) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`XmlTreeBuilder: @Override public String defaultNamespace()`](../src/main/java/org/jsoup/parser/XmlTreeBuilder.java#L97-L99) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`XmlTreeBuilder: @Override protected boolean process(Token token)`](../src/main/java/org/jsoup/parser/XmlTreeBuilder.java#L106-L136) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`XmlTreeBuilder: protected void popStackToClose(Token.EndTag endTag)`](../src/main/java/org/jsoup/parser/XmlTreeBuilder.java#L257-L277) | If the stack contains an element with this tag's name, pop up the stack to remove the first occurrence.<br>**param:** endTag tag to close |

<a id="section-13-43"></a>
## Progress

Source: [src/main/java/org/jsoup/Progress.java:L1-18](../src/main/java/org/jsoup/Progress.java#L1-L18).

| Declaration (source-linked) | Contract |
|---|---|
| [`Progress: @FunctionalInterface public interface Progress<ProgressContext>`](../src/main/java/org/jsoup/Progress.java#L3-L18) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Progress: void onProgress(int processed, int total, float percent, ProgressContext context)`](../src/main/java/org/jsoup/Progress.java#L17-L17) | Called to report progress.<br>**param:** processed the number of bytes processed so far.<br>**param:** total the total number of expected bytes, or -1 if unknown.<br>**param:** percent the percentage of completion, 0.0..100.0. If the expected total is unknown, % will remain at zero until complete.<br>**param:** context the object that progress was made on. |

<a id="section-13-44"></a>
## safety.Cleaner

Source: [src/main/java/org/jsoup/safety/Cleaner.java:L1-247](../src/main/java/org/jsoup/safety/Cleaner.java#L1-L247).

| Declaration (source-linked) | Contract |
|---|---|
| [`Cleaner: public class Cleaner`](../src/main/java/org/jsoup/safety/Cleaner.java#L43-L247) | The Safelist-based HTML cleaner. |
| [`Cleaner: public Cleaner(Safelist safelist)`](../src/main/java/org/jsoup/safety/Cleaner.java#L50-L53) | Create a new cleaner, that sanitizes documents using the supplied safelist.<br>**param:** safelist safe-list to clean with |
| [`Cleaner: public Document clean(Document dirtyDocument)`](../src/main/java/org/jsoup/safety/Cleaner.java#L62-L70) | Creates a new, clean document, from the original dirty document, containing only elements allowed by the safelist.<br>**param:** dirtyDocument Untrusted base document to clean.<br>**return:** cleaned document. |
| [`Cleaner: public boolean isValid(Document dirtyDocument)`](../src/main/java/org/jsoup/safety/Cleaner.java#L94-L101) | Determines if the input document's body is valid, against the safelist.<br>**param:** dirtyDocument document to test<br>**return:** true if no tags or attributes need to be removed; false if they do |
| [`Cleaner: public boolean isValidBodyHtml(String bodyHtml)`](../src/main/java/org/jsoup/safety/Cleaner.java#L124-L133) | Determines if the input document's body HTML is valid, against the safelist.<br>**param:** bodyHtml HTML fragment to test<br>**return:** true if no tags or attributes need to be removed; false if they do |

<a id="section-13-45"></a>
## safety.Safelist

Source: [src/main/java/org/jsoup/safety/Safelist.java:L1-695](../src/main/java/org/jsoup/safety/Safelist.java#L1-L695).

| Declaration (source-linked) | Contract |
|---|---|
| [`Safelist: public class Safelist`](../src/main/java/org/jsoup/safety/Safelist.java#L73-L695) | Safelists define what HTML (elements and attributes) to allow through a Cleaner. |
| [`Safelist: public static Safelist none()`](../src/main/java/org/jsoup/safety/Safelist.java#L103-L105) | This safelist allows only text nodes: any HTML Element or any Node other than a TextNode will be removed.<br>**return:** safelist |
| [`Safelist: public static Safelist simpleText()`](../src/main/java/org/jsoup/safety/Safelist.java#L113-L117) | This safelist allows only simple text formatting: b, em, i, strong, u .<br>**return:** safelist |
| [`Safelist: public static Safelist basic()`](../src/main/java/org/jsoup/safety/Safelist.java#L134-L152) | This safelist allows a fuller range of text nodes: a, b, blockquote, br, cite, code, dd, dl, dt, em, i, li, ol, p, pre, q, small, span, strike, strong, sub, sup, u, ul , and appropriate attributes.<br>**return:** safelist |
| [`Safelist: public static Safelist basicWithImages()`](../src/main/java/org/jsoup/safety/Safelist.java#L160-L166) | This safelist allows the same text tags as .basic, and also allows img tags, with appropriate attributes, with src pointing to http or https .<br>**return:** safelist |
| [`Safelist: public static Safelist relaxed()`](../src/main/java/org/jsoup/safety/Safelist.java#L178-L207) | This safelist allows a full range of text and structural body HTML: a, b, blockquote, br, caption, cite, code, col, colgroup, dd, div, dl, dt, em, h1, h2, h3, h4, h5, h6, i, img, li, ol, p, pre, q, small, span, strike, strong, sub, sup, table, tbody, td, tfoot, th, thead, tr, u, ul Links do not have an enforced rel=nofollow attribute, but you can add that if desired.<br>**return:** safelist |
| [`Safelist: public Safelist()`](../src/main/java/org/jsoup/safety/Safelist.java#L217-L223) | Create a new, empty safelist. |
| [`Safelist: public Safelist(Safelist copy)`](../src/main/java/org/jsoup/safety/Safelist.java#L229-L246) | Deep copy an existing Safelist to a new Safelist.<br>**param:** copy the Safelist to copy |
| [`Safelist: public Safelist addTags(String... tags)`](../src/main/java/org/jsoup/safety/Safelist.java#L254-L264) | Add a list of allowed elements to a safelist. (If a tag is not allowed, it will be removed from the HTML.)<br>**param:** tags tag names to allow<br>**return:** this (for chaining) |
| [`Safelist: public Safelist removeTags(String... tags)`](../src/main/java/org/jsoup/safety/Safelist.java#L272-L286) | Remove a list of allowed elements from a safelist. (If a tag is not allowed, it will be removed from the HTML.)<br>**param:** tags tag names to disallow<br>**return:** this (for chaining) |
| [`Safelist: public Safelist addAttributes(String tag, String... attributes)`](../src/main/java/org/jsoup/safety/Safelist.java#L303-L318) | Add a list of allowed attributes to a tag. (If an attribute is not allowed on an element, it will be removed.) E.g.: addAttributes("a", "href", "class") allows href and class attributes on a tags.<br>**param:** tag The tag the attributes are for. The tag will be added to the allowed tag list if necessary.<br>**param:** attributes List of valid attributes for the tag<br>**return:** this (for chaining) |
| [`Safelist: public Safelist removeAttributes(String tag, String... attributes)`](../src/main/java/org/jsoup/safety/Safelist.java#L335-L364) | Remove a list of allowed attributes from a tag. (If an attribute is not allowed on an element, it will be removed.) E.g.: removeAttributes("a", "href", "class") disallows href and class attributes on a tags.<br>**param:** tag The tag the attributes are for.<br>**param:** attributes List of invalid attributes for the tag<br>**return:** this (for chaining) |
| [`Safelist: public Safelist addEnforcedAttribute(String tag, String attribute, String value)`](../src/main/java/org/jsoup/safety/Safelist.java#L379-L392) | Add an enforced attribute to a tag.<br>**param:** tag The tag the enforced attribute is for. The tag will be added to the allowed tag list if necessary.<br>**param:** attribute The attribute name<br>**param:** value The enforced attribute value<br>**return:** this (for chaining) |
| [`Safelist: public Safelist removeEnforcedAttribute(String tag, String attribute)`](../src/main/java/org/jsoup/safety/Safelist.java#L401-L415) | Remove a previously configured enforced attribute from a tag.<br>**param:** tag The tag the enforced attribute is for.<br>**param:** attribute The attribute name<br>**return:** this (for chaining) |
| [`Safelist: public Safelist preserveRelativeLinks(boolean preserve)`](../src/main/java/org/jsoup/safety/Safelist.java#L426-L429) | Configure this Safelist to preserve relative links in an element's URL attribute, or convert them to absolute links.<br>**param:** preserve true to allow relative links, false (default) to deny<br>**return:** this Safelist, for chaining. |
| [`Safelist: public boolean preserveRelativeLinks()`](../src/main/java/org/jsoup/safety/Safelist.java#L435-L437) | Get the current setting for preserving relative links.<br>**return:** true if relative links are preserved, false if they are converted to absolute. |
| [`Safelist: public Safelist addProtocols(String tag, String attribute, String... protocols)`](../src/main/java/org/jsoup/safety/Safelist.java#L455-L471) | Add allowed URL protocols for an element's URL attribute.<br>**param:** tag Tag the URL protocol is for<br>**param:** attribute Attribute name<br>**param:** protocols List of valid protocols<br>**return:** this, for chaining |
| [`Safelist: public Safelist removeProtocols(String tag, String attribute, String... removeProtocols)`](../src/main/java/org/jsoup/safety/Safelist.java#L485-L511) | Remove allowed URL protocols for an element's URL attribute.<br>**param:** tag Tag the URL protocol is for<br>**param:** attribute Attribute name<br>**param:** removeProtocols List of invalid protocols<br>**return:** this, for chaining |
| [`Safelist: public boolean isSafeTag(String tag)`](../src/main/java/org/jsoup/safety/Safelist.java#L518-L520) | Test if the supplied tag is allowed by this safelist.<br>**param:** tag test tag<br>**return:** true if allowed |
| [`Safelist: public boolean isSafeAttribute(String tagName, Element el, Attribute attr)`](../src/main/java/org/jsoup/safety/Safelist.java#L530-L552) | Test if the supplied attribute is allowed by this safelist for this tag.<br>**param:** tagName tag to consider allowing the attribute in<br>**param:** el element under test, to confirm protocol<br>**param:** attr attribute under test<br>**return:** true if allowed |
| [`Safelist: public Attributes getEnforcedAttributes(String tagName)`](../src/main/java/org/jsoup/safety/Safelist.java#L615-L625) | Gets the Attributes that should be enforced for a given tag<br>**param:** tagName the tag<br>**return:** the attributes that will be enforced; empty if none are set for the given tag |

<a id="section-13-46"></a>
## select.Collector

Source: [src/main/java/org/jsoup/select/Collector.java:L1-107](../src/main/java/org/jsoup/select/Collector.java#L1-L107).

| Declaration (source-linked) | Contract |
|---|---|
| [`Collector: public class Collector`](../src/main/java/org/jsoup/select/Collector.java#L19-L107) | Collects elements and nodes that match an evaluator. |
| [`Collector: public static Elements collect(Evaluator eval, Element root)`](../src/main/java/org/jsoup/select/Collector.java#L29-L36) | Build a list of elements, by visiting the root and every descendant of root, and testing it against the Evaluator.<br>**param:** eval Evaluator to test elements against<br>**param:** root root of tree to descend<br>**return:** list of matches; empty if none |
| [`Collector: public static Stream<Element> stream(Evaluator evaluator, Element root)`](../src/main/java/org/jsoup/select/Collector.java#L46-L48) | Obtain a Stream of elements by visiting the root and every descendant of root and testing it against the evaluator.<br>**param:** evaluator Evaluator to test elements against<br>**param:** root root of tree to descend<br>**return:** A Stream of matches |
| [`Collector: public static <T extends Node> Stream<T> streamNodes(Evaluator evaluator, Element root, Class<T> type)`](../src/main/java/org/jsoup/select/Collector.java#L61-L63) | Obtain a Stream of nodes, of the specified type, by visiting the root and every descendant of root and testing it against the evaluator.<br>**param:** evaluator Evaluator to test elements against<br>**param:** root root of tree to descend<br>**param:** type the type of node to collect (e.g. Element, LeafNode, TextNode etc)<br>**param:** the type of node to collect<br>**return:** A Stream of matches |
| [`Collector: public static @Nullable Element findFirst(Evaluator eval, Element root)`](../src/main/java/org/jsoup/select/Collector.java#L72-L76) | Finds the first Element that matches the Evaluator that descends from the root, and stops the query once that first match is found.<br>**param:** eval Evaluator to test elements against<br>**param:** root root of tree to descend<br>**return:** the first match; null if none |
| [`Collector: public static <T extends Node> @Nullable T findFirstNode(Evaluator eval, Element root, Class<T> type)`](../src/main/java/org/jsoup/select/Collector.java#L88-L92) | Finds the first Node that matches the Evaluator that descends from the root, and stops the query once that first match is found.<br>**param:** eval Evaluator to test elements against<br>**param:** root root of tree to descend<br>**param:** type the type of node to collect (e.g. Element, LeafNode, TextNode etc)<br>**return:** the first match; null if none |
| [`Collector: public static <T extends Node> Nodes<T> collectNodes(Evaluator evaluator, Element root, Class<T> type)`](../src/main/java/org/jsoup/select/Collector.java#L104-L106) | Build a list of nodes that match the supplied criteria, by visiting the root and every descendant of root, and testing it against the Evaluator.<br>**param:** evaluator Evaluator to test elements against<br>**param:** root root of tree to descend<br>**param:** type the type of node to collect (e.g. Element, LeafNode, TextNode etc)<br>**param:** the type of node to collect<br>**return:** list of matches; empty if none |

<a id="section-13-47"></a>
## select.CombiningEvaluator

Source: [src/main/java/org/jsoup/select/CombiningEvaluator.java:L1-175](../src/main/java/org/jsoup/select/CombiningEvaluator.java#L1-L175).

| Declaration (source-linked) | Contract |
|---|---|
| [`CombiningEvaluator: public abstract class CombiningEvaluator extends Evaluator`](../src/main/java/org/jsoup/select/CombiningEvaluator.java#L17-L175) | Base combining (and, or) evaluator. |
| [`CombiningEvaluator: public void add(Evaluator e)`](../src/main/java/org/jsoup/select/CombiningEvaluator.java#L34-L37) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`CombiningEvaluator: @Override protected void reset()`](../src/main/java/org/jsoup/select/CombiningEvaluator.java#L39-L44) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`CombiningEvaluator: @Override protected int cost()`](../src/main/java/org/jsoup/select/CombiningEvaluator.java#L46-L48) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`CombiningEvaluator.And: public static final class And extends CombiningEvaluator`](../src/main/java/org/jsoup/select/CombiningEvaluator.java#L77-L124) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`CombiningEvaluator.And: public And(Collection<Evaluator> evaluators)`](../src/main/java/org/jsoup/select/CombiningEvaluator.java#L79-L81) | Creates an evaluator that requires every supplied evaluator to match. |
| [`CombiningEvaluator.And: @Override public boolean matches(Element root, Element el)`](../src/main/java/org/jsoup/select/CombiningEvaluator.java#L91-L99) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`CombiningEvaluator.And: @Override public boolean matches(Element root, LeafNode leaf)`](../src/main/java/org/jsoup/select/CombiningEvaluator.java#L101-L109) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`CombiningEvaluator.And: @Override public String toString()`](../src/main/java/org/jsoup/select/CombiningEvaluator.java#L120-L123) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`CombiningEvaluator.Or: public static final class Or extends CombiningEvaluator`](../src/main/java/org/jsoup/select/CombiningEvaluator.java#L126-L174) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`CombiningEvaluator.Or: public Or(Collection<Evaluator> evaluators)`](../src/main/java/org/jsoup/select/CombiningEvaluator.java#L131-L133) | Creates an evaluator that requires at least one supplied evaluator to match.<br>**param:** evaluators alternative evaluators |
| [`CombiningEvaluator.Or: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/CombiningEvaluator.java#L141-L149) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`CombiningEvaluator.Or: @Override public boolean matches(Element root, LeafNode leaf)`](../src/main/java/org/jsoup/select/CombiningEvaluator.java#L151-L159) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`CombiningEvaluator.Or: @Override public String toString()`](../src/main/java/org/jsoup/select/CombiningEvaluator.java#L170-L173) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-48"></a>
## select.Elements

Source: [src/main/java/org/jsoup/select/Elements.java:L1-804](../src/main/java/org/jsoup/select/Elements.java#L1-L804).

| Declaration (source-linked) | Contract |
|---|---|
| [`Elements: public class Elements extends Nodes<Element>`](../src/main/java/org/jsoup/select/Elements.java#L29-L804) | A list of Elements, with methods that act on every element in the list. |
| [`Elements: public Elements()`](../src/main/java/org/jsoup/select/Elements.java#L30-L31) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Elements: public Elements(int initialCapacity)`](../src/main/java/org/jsoup/select/Elements.java#L33-L35) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Elements: public Elements(Collection<Element> elements)`](../src/main/java/org/jsoup/select/Elements.java#L37-L39) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Elements: public Elements(List<Element> elements)`](../src/main/java/org/jsoup/select/Elements.java#L41-L43) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Elements: public Elements(Element... elements)`](../src/main/java/org/jsoup/select/Elements.java#L45-L47) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Elements: @Override public Elements clone()`](../src/main/java/org/jsoup/select/Elements.java#L53-L59) | Creates a deep copy of these elements.<br>**return:** a deep copy |
| [`Elements: @Override public ArrayList<Element> asList()`](../src/main/java/org/jsoup/select/Elements.java#L71-L74) | Convenience method to get the Elements as a plain ArrayList.<br>**return:** a new ArrayList containing the elements in this list |
| [`Elements: public String attr(String attributeKey)`](../src/main/java/org/jsoup/select/Elements.java#L84-L90) | Get an attribute value from the first matched element that has the attribute.<br>**param:** attributeKey The attribute key.<br>**return:** The attribute value from the first matched element that has the attribute. If no elements were matched (isEmpty() == true), or if the no elements have the attribute, returns empty string. |
| [`Elements: public boolean hasAttr(String attributeKey)`](../src/main/java/org/jsoup/select/Elements.java#L97-L103) | Checks if any of the matched elements have this attribute defined.<br>**param:** attributeKey attribute key<br>**return:** true if any of the elements have the attribute; false if none do. |
| [`Elements: public List<String> eachAttr(String attributeKey)`](../src/main/java/org/jsoup/select/Elements.java#L112-L119) | Get the attribute value for each of the matched elements.<br>**param:** attributeKey the attribute name to return values for. You can add the abs: prefix to the key to get absolute URLs from relative URLs, e.g.: doc.select("a").eachAttr("abs:href") .<br>**return:** a list of each element's attribute value for the attribute |
| [`Elements: public Elements attr(String attributeKey, String attributeValue)`](../src/main/java/org/jsoup/select/Elements.java#L127-L132) | Set an attribute on all matched elements.<br>**param:** attributeKey attribute key<br>**param:** attributeValue attribute value<br>**return:** this |
| [`Elements: public Elements removeAttr(String attributeKey)`](../src/main/java/org/jsoup/select/Elements.java#L139-L144) | Remove an attribute from every matched element.<br>**param:** attributeKey The attribute to remove.<br>**return:** this (for chaining) |
| [`Elements: public Elements addClass(String className)`](../src/main/java/org/jsoup/select/Elements.java#L151-L156) | Add the class name to every matched element's class attribute.<br>**param:** className class name to add<br>**return:** this |
| [`Elements: public Elements removeClass(String className)`](../src/main/java/org/jsoup/select/Elements.java#L163-L168) | Remove the class name from every matched element's class attribute, if present.<br>**param:** className class name to remove<br>**return:** this |
| [`Elements: public Elements toggleClass(String className)`](../src/main/java/org/jsoup/select/Elements.java#L175-L180) | Toggle the class name on every matched element's class attribute.<br>**param:** className class name to add if missing, or remove if present, from every element.<br>**return:** this |
| [`Elements: public boolean hasClass(String className)`](../src/main/java/org/jsoup/select/Elements.java#L187-L193) | Determine if any of the matched elements have this class name set in their class attribute.<br>**param:** className class name to check for<br>**return:** true if any do, false if none do |
| [`Elements: public String val()`](../src/main/java/org/jsoup/select/Elements.java#L200-L206) | Get the form element's value of the first matched element.<br>**return:** The form element's value, or empty if not set. |
| [`Elements: public Elements val(String value)`](../src/main/java/org/jsoup/select/Elements.java#L213-L217) | Set the form element's value in each of the matched elements.<br>**param:** value The value to set into each matched element<br>**return:** this (for chaining) |
| [`Elements: public String text()`](../src/main/java/org/jsoup/select/Elements.java#L228-L232) | Get the combined text of all the matched elements.<br>**return:** string of all text: unescaped and no HTML. |
| [`Elements: public boolean hasText()`](../src/main/java/org/jsoup/select/Elements.java#L239-L245) | Test if any matched Element has any text content, that is not just whitespace.<br>**return:** true if any element has non-blank text content. |
| [`Elements: public List<String> eachText()`](../src/main/java/org/jsoup/select/Elements.java#L255-L262) | Get the text content of each of the matched elements.<br>**return:** A list of each matched element's text content. |
| [`Elements: public String html()`](../src/main/java/org/jsoup/select/Elements.java#L270-L274) | Get the combined inner HTML of all matched elements.<br>**return:** string of all element's inner HTML. |
| [`Elements: public Elements tagName(String tagName)`](../src/main/java/org/jsoup/select/Elements.java#L284-L289) | Update (rename) the tag name of each matched element.<br>**param:** tagName the new tag name<br>**return:** this, for chaining |
| [`Elements: public Elements html(String html)`](../src/main/java/org/jsoup/select/Elements.java#L297-L302) | Set the inner HTML of each matched element.<br>**param:** html HTML to parse and set into each matched element.<br>**return:** this, for chaining |
| [`Elements: public Elements prepend(String html)`](../src/main/java/org/jsoup/select/Elements.java#L310-L315) | Add the supplied HTML to the start of each matched element's inner HTML.<br>**param:** html HTML to add inside each element, before the existing HTML<br>**return:** this, for chaining |
| [`Elements: public Elements prepend(Node node)`](../src/main/java/org/jsoup/select/Elements.java#L324-L326) | Add the supplied node to the start of each matched element's inner HTML.<br>**param:** node the node to add inside each element, before the existing HTML<br>**return:** this, for chaining |
| [`Elements: public Elements append(String html)`](../src/main/java/org/jsoup/select/Elements.java#L334-L339) | Add the supplied HTML to the end of each matched element's inner HTML.<br>**param:** html HTML to add inside each element, after the existing HTML<br>**return:** this, for chaining |
| [`Elements: public Elements append(Node node)`](../src/main/java/org/jsoup/select/Elements.java#L348-L350) | Add the supplied node to the end of each matched element's inner HTML.<br>**param:** node the node to add inside each element, after the existing HTML<br>**return:** this, for chaining |
| [`Elements: @Override public Elements before(String html)`](../src/main/java/org/jsoup/select/Elements.java#L359-L363) | Insert the supplied HTML before each matched element's outer HTML.<br>**param:** html HTML to insert before each element<br>**return:** this, for chaining |
| [`Elements: public Elements before(Node node)`](../src/main/java/org/jsoup/select/Elements.java#L372-L374) | Insert the supplied node before each matched element's outer HTML.<br>**param:** node the node to insert before each element<br>**return:** this, for chaining |
| [`Elements: @Override public Elements after(String html)`](../src/main/java/org/jsoup/select/Elements.java#L383-L387) | Insert the supplied HTML after each matched element's outer HTML.<br>**param:** html HTML to insert after each element<br>**return:** this, for chaining |
| [`Elements: public Elements after(Node node)`](../src/main/java/org/jsoup/select/Elements.java#L396-L398) | Insert the supplied node after each matched element's outer HTML.<br>**param:** node the node to insert after each element<br>**return:** this, for chaining |
| [`Elements: @Override public Elements wrap(String html)`](../src/main/java/org/jsoup/select/Elements.java#L424-L428) | Wrap the supplied HTML around each matched elements.<br>**param:** html HTML to wrap around each element, e.g. . Can be arbitrarily deep.<br>**return:** this (for chaining) |
| [`Elements: public Elements unwrap()`](../src/main/java/org/jsoup/select/Elements.java#L444-L449) | Removes the matched elements from the DOM, and moves their children up into their parents.<br>**return:** this (for chaining) |
| [`Elements: public Elements empty()`](../src/main/java/org/jsoup/select/Elements.java#L462-L467) | Empty (remove all child nodes from) each matched element.<br>**return:** this, for chaining |
| [`Elements: @Override public Elements remove()`](../src/main/java/org/jsoup/select/Elements.java#L483-L487) | Remove each matched element from the DOM.<br>**return:** this, for chaining |
| [`Elements: public Elements select(String query)`](../src/main/java/org/jsoup/select/Elements.java#L497-L499) | Find matching elements within this element list.<br>**param:** query A Selector query<br>**return:** the filtered list of elements, or an empty list if none match. |
| [`Elements: public @Nullable Element selectFirst(String cssQuery)`](../src/main/java/org/jsoup/select/Elements.java#L511-L513) | Find the first Element that matches the Selector CSS query within this element list.<br>**param:** cssQuery a Selector query<br>**return:** the first matching element, or null if there is no match. |
| [`Elements: public Element expectFirst(String cssQuery)`](../src/main/java/org/jsoup/select/Elements.java#L523-L528) | Just like .selectFirst(String), but if there is no match, throws an IllegalArgumentException.<br>**param:** cssQuery a Selector query<br>**return:** the first matching element<br>**throws:** IllegalArgumentException if no match is found |
| [`Elements: public Elements not(String query)`](../src/main/java/org/jsoup/select/Elements.java#L541-L552) | Remove elements from this list that match the Selector query.<br>**param:** query the selector query whose results should be removed from these elements<br>**return:** a new elements list that contains only the filtered results |
| [`Elements: public Elements eq(int index)`](../src/main/java/org/jsoup/select/Elements.java#L561-L563) | Get the nth matched element as an Elements object.<br>**param:** index the (zero-based) index of the element in the list to retain<br>**return:** Elements containing only the specified element, or, if that element did not exist, an empty list. |
| [`Elements: public boolean is(String query)`](../src/main/java/org/jsoup/select/Elements.java#L571-L578) | Test if any of the matched elements match the supplied query.<br>**param:** query A selector<br>**return:** true if at least one element in the list matches the query. |
| [`Elements: public Elements next()`](../src/main/java/org/jsoup/select/Elements.java#L584-L586) | Get the immediate next element sibling of each element in this list.<br>**return:** next element siblings. |
| [`Elements: public Elements next(String query)`](../src/main/java/org/jsoup/select/Elements.java#L593-L595) | Get the immediate next element sibling of each element in this list, filtered by the query.<br>**param:** query CSS query to match siblings against<br>**return:** next element siblings. |
| [`Elements: public Elements nextAll()`](../src/main/java/org/jsoup/select/Elements.java#L601-L603) | Get each of the following element siblings of each element in this list.<br>**return:** all following element siblings. |
| [`Elements: public Elements nextAll(String query)`](../src/main/java/org/jsoup/select/Elements.java#L610-L612) | Get each of the following element siblings of each element in this list, that match the query.<br>**param:** query CSS query to match siblings against<br>**return:** all following element siblings. |
| [`Elements: public Elements prev()`](../src/main/java/org/jsoup/select/Elements.java#L618-L620) | Get the immediate previous element sibling of each element in this list.<br>**return:** previous element siblings. |
| [`Elements: public Elements prev(String query)`](../src/main/java/org/jsoup/select/Elements.java#L627-L629) | Get the immediate previous element sibling of each element in this list, filtered by the query.<br>**param:** query CSS query to match siblings against<br>**return:** previous element siblings. |
| [`Elements: public Elements prevAll()`](../src/main/java/org/jsoup/select/Elements.java#L635-L637) | Get each of the previous element siblings of each element in this list.<br>**return:** all previous element siblings. |
| [`Elements: public Elements prevAll(String query)`](../src/main/java/org/jsoup/select/Elements.java#L644-L646) | Get each of the previous element siblings of each element in this list, that match the query.<br>**param:** query CSS query to match siblings against<br>**return:** all previous element siblings. |
| [`Elements: public Elements parents()`](../src/main/java/org/jsoup/select/Elements.java#L666-L672) | Get all of the parents and ancestor elements of the matched elements.<br>**return:** all of the parents and ancestor elements of the matched elements |
| [`Elements: @Override public @Nullable Element first()`](../src/main/java/org/jsoup/select/Elements.java#L679-L682) | Get the first matched element.<br>**return:** The first matched element, or null if contents is empty. |
| [`Elements: @Override public @Nullable Element last()`](../src/main/java/org/jsoup/select/Elements.java#L688-L691) | Get the last matched element.<br>**return:** The last matched element, or null if contents is empty. |
| [`Elements: public Elements traverse(NodeVisitor nodeVisitor)`](../src/main/java/org/jsoup/select/Elements.java#L698-L701) | Perform a depth-first traversal on each of the selected elements.<br>**param:** nodeVisitor the visitor callbacks to perform on each node<br>**return:** this, for chaining |
| [`Elements: public Elements filter(NodeFilter nodeFilter)`](../src/main/java/org/jsoup/select/Elements.java#L708-L711) | Perform a depth-first filtering on each of the selected elements.<br>**param:** nodeFilter the filter callbacks to perform on each node<br>**return:** this, for chaining |
| [`Elements: public List<FormElement> forms()`](../src/main/java/org/jsoup/select/Elements.java#L718-L724) | Get the FormElement forms from the selected elements, if any.<br>**return:** a list of FormElements pulled from the matched elements. The list will be empty if the elements contain no forms. |
| [`Elements: public List<Comment> comments()`](../src/main/java/org/jsoup/select/Elements.java#L730-L732) | Get Comment nodes that are direct child nodes of the selected elements.<br>**return:** Comment nodes, or an empty list if none. |
| [`Elements: public List<TextNode> textNodes()`](../src/main/java/org/jsoup/select/Elements.java#L738-L740) | Get TextNode nodes that are direct child nodes of the selected elements.<br>**return:** TextNode nodes, or an empty list if none. |
| [`Elements: public List<DataNode> dataNodes()`](../src/main/java/org/jsoup/select/Elements.java#L747-L749) | Get DataNode nodes that are direct child nodes of the selected elements.<br>**return:** Comment nodes, or an empty list if none. |
| [`Elements: @Override public Element set(int index, Element element)`](../src/main/java/org/jsoup/select/Elements.java#L773-L776) | Replace the Element at the specified index in this list, and in the DOM.<br>**param:** index index of the element to replace<br>**param:** element element to be stored at the specified position<br>**return:** the old Element at this index |
| [`Elements: @Override public Element remove(int index)`](../src/main/java/org/jsoup/select/Elements.java#L786-L789) | Remove the Element at the specified index in this ist, and from the DOM.<br>**param:** index the index of the element to be removed<br>**return:** the old element at this index |
| [`Elements: @Override public Element deselect(int index)`](../src/main/java/org/jsoup/select/Elements.java#L800-L803) | Remove the Element at the specified index in this list, but not from the DOM.<br>**param:** index the index of the element to be removed<br>**return:** the old element at this index |

<a id="section-13-49"></a>
## select.Evaluator

Source: [src/main/java/org/jsoup/select/Evaluator.java:L1-1240](../src/main/java/org/jsoup/select/Evaluator.java#L1-L1240).

| Declaration (source-linked) | Contract |
|---|---|
| [`Evaluator: public abstract class Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L45-L1240) | An Evaluator tests if an element (or a node) meets the selector's requirements. |
| [`Evaluator: protected Evaluator()`](../src/main/java/org/jsoup/select/Evaluator.java#L72-L75) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator: public Predicate<Element> asPredicate(Element root)`](../src/main/java/org/jsoup/select/Evaluator.java#L83-L85) | Provides a Predicate for this Evaluator, matching the test Element.<br>**param:** root the element the query starts from; see .matches(Element, Element)<br>**return:** a predicate that accepts an Element to test for matches with this Evaluator |
| [`Evaluator: public abstract boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L98-L98) | Tests whether the element matches this evaluator.<br>**param:** root the query context, used by :scope; for a Document, :scope matches its document element<br>**param:** element the element to test<br>**return:** whether the element matches |
| [`Evaluator: protected void reset()`](../src/main/java/org/jsoup/select/Evaluator.java#L136-L137) | Reset any internal state in this Evaluator before executing a new Collector evaluation. |
| [`Evaluator: protected int cost()`](../src/main/java/org/jsoup/select/Evaluator.java#L147-L149) | A relative evaluator cost function.<br>**return:** the relative cost of this Evaluator |
| [`Evaluator.Tag: public static final class Tag extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L154-L176) | Evaluator for tag name |
| [`Evaluator.Tag: public Tag(String tagName)`](../src/main/java/org/jsoup/select/Evaluator.java#L157-L159) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.Tag: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L161-L166) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.Tag: @Override protected int cost()`](../src/main/java/org/jsoup/select/Evaluator.java#L168-L170) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.Tag: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L172-L175) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.TagStartsWith: public static final class TagStartsWith extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L181-L199) | Evaluator for tag name that starts with prefix; used for ns\|* |
| [`Evaluator.TagStartsWith: public TagStartsWith(String tagName)`](../src/main/java/org/jsoup/select/Evaluator.java#L184-L186) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.TagStartsWith: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L188-L193) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.TagStartsWith: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L195-L198) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.TagEndsWith: public static final class TagEndsWith extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L205-L223) | Evaluator for tag name that ends with suffix; used for *\|el |
| [`Evaluator.TagEndsWith: public TagEndsWith(String tagName)`](../src/main/java/org/jsoup/select/Evaluator.java#L208-L210) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.TagEndsWith: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L212-L217) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.TagEndsWith: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L219-L222) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.Id: public static final class Id extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L228-L249) | Evaluator for element id |
| [`Evaluator.Id: public Id(String id)`](../src/main/java/org/jsoup/select/Evaluator.java#L231-L233) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.Id: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L235-L240) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.Id: @Override protected int cost()`](../src/main/java/org/jsoup/select/Evaluator.java#L242-L244) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.Id: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L245-L248) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.Class: public static final class Class extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L254-L276) | Evaluator for element class |
| [`Evaluator.Class: public Class(String className)`](../src/main/java/org/jsoup/select/Evaluator.java#L257-L259) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.Class: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L261-L265) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.Class: @Override protected int cost()`](../src/main/java/org/jsoup/select/Evaluator.java#L267-L269) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.Class: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L271-L274) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.Attribute: public static final class Attribute extends AttributeEvaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L309-L328) | Evaluator for attribute name matching |
| [`Evaluator.Attribute: public Attribute(String key)`](../src/main/java/org/jsoup/select/Evaluator.java#L312-L314) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.Attribute: @Override protected int cost()`](../src/main/java/org/jsoup/select/Evaluator.java#L320-L322) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.Attribute: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L324-L327) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeStarting: public static final class AttributeStarting extends AttributeEvaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L333-L361) | Evaluator for attribute name prefix matching |
| [`Evaluator.AttributeStarting: public AttributeStarting(String keyPrefix)`](../src/main/java/org/jsoup/select/Evaluator.java#L336-L339) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeStarting: @Override protected int cost()`](../src/main/java/org/jsoup/select/Evaluator.java#L352-L354) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeStarting: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L356-L359) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeWithValue: public static final class AttributeWithValue extends AttributeKeyPair`](../src/main/java/org/jsoup/select/Evaluator.java#L366-L388) | Evaluator for attribute name/value matching |
| [`Evaluator.AttributeWithValue: public AttributeWithValue(String key, String value)`](../src/main/java/org/jsoup/select/Evaluator.java#L367-L369) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeWithValue: @Override protected int cost()`](../src/main/java/org/jsoup/select/Evaluator.java#L379-L381) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeWithValue: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L383-L386) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeWithValueNot: public static final class AttributeWithValueNot extends AttributeKeyPair`](../src/main/java/org/jsoup/select/Evaluator.java#L393-L415) | Evaluator for attribute name != value matching |
| [`Evaluator.AttributeWithValueNot: public AttributeWithValueNot(String key, String value)`](../src/main/java/org/jsoup/select/Evaluator.java#L394-L396) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeWithValueNot: @Override protected int cost()`](../src/main/java/org/jsoup/select/Evaluator.java#L406-L408) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeWithValueNot: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L410-L413) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeWithValueStarting: public static final class AttributeWithValueStarting extends AttributeKeyPair`](../src/main/java/org/jsoup/select/Evaluator.java#L420-L441) | Evaluator for attribute name/value matching (value prefix) |
| [`Evaluator.AttributeWithValueStarting: public AttributeWithValueStarting(String key, String value)`](../src/main/java/org/jsoup/select/Evaluator.java#L421-L423) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeWithValueStarting: @Override protected int cost()`](../src/main/java/org/jsoup/select/Evaluator.java#L433-L435) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeWithValueStarting: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L437-L440) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeWithValueEnding: public static final class AttributeWithValueEnding extends AttributeKeyPair`](../src/main/java/org/jsoup/select/Evaluator.java#L446-L467) | Evaluator for attribute name/value matching (value ending) |
| [`Evaluator.AttributeWithValueEnding: public AttributeWithValueEnding(String key, String value)`](../src/main/java/org/jsoup/select/Evaluator.java#L447-L449) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeWithValueEnding: @Override protected int cost()`](../src/main/java/org/jsoup/select/Evaluator.java#L459-L461) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeWithValueEnding: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L463-L466) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeWithValueContaining: public static final class AttributeWithValueContaining extends AttributeKeyPair`](../src/main/java/org/jsoup/select/Evaluator.java#L472-L494) | Evaluator for attribute name/value matching (value containing) |
| [`Evaluator.AttributeWithValueContaining: public AttributeWithValueContaining(String key, String value)`](../src/main/java/org/jsoup/select/Evaluator.java#L473-L475) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeWithValueContaining: @Override protected int cost()`](../src/main/java/org/jsoup/select/Evaluator.java#L485-L487) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeWithValueContaining: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L489-L492) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeWithValueMatching: public static final class AttributeWithValueMatching extends AttributeEvaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L537-L568) | Evaluator for attribute name/value matching (value regex matching) |
| [`Evaluator.AttributeWithValueMatching: public AttributeWithValueMatching(String key, Regex pattern)`](../src/main/java/org/jsoup/select/Evaluator.java#L541-L544) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeWithValueMatching: public AttributeWithValueMatching(String key, Pattern pattern)`](../src/main/java/org/jsoup/select/Evaluator.java#L546-L548) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeWithValueMatching: @Override protected int cost()`](../src/main/java/org/jsoup/select/Evaluator.java#L555-L557) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeWithValueMatching: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L559-L566) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AttributeKeyPair: public abstract static class AttributeKeyPair extends AttributeEvaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L573-L621) | Abstract evaluator for attribute name/value matching |
| [`Evaluator.AttributeKeyPair: public AttributeKeyPair(String key, String value)`](../src/main/java/org/jsoup/select/Evaluator.java#L580-L597) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AllElements: public static final class AllElements extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L626-L641) | Evaluator for any / all element matching |
| [`Evaluator.AllElements: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L628-L631) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AllElements: @Override protected int cost()`](../src/main/java/org/jsoup/select/Evaluator.java#L633-L635) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.AllElements: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L637-L640) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IndexLessThan: public static final class IndexLessThan extends IndexEvaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L646-L661) | Evaluator for matching by sibling index number (e &lt; idx) |
| [`Evaluator.IndexLessThan: public IndexLessThan(int index)`](../src/main/java/org/jsoup/select/Evaluator.java#L647-L649) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IndexLessThan: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L651-L654) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IndexLessThan: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L656-L659) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IndexGreaterThan: public static final class IndexGreaterThan extends IndexEvaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L666-L681) | Evaluator for matching by sibling index number (e &gt; idx) |
| [`Evaluator.IndexGreaterThan: public IndexGreaterThan(int index)`](../src/main/java/org/jsoup/select/Evaluator.java#L667-L669) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IndexGreaterThan: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L671-L674) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IndexGreaterThan: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L676-L679) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IndexEquals: public static final class IndexEquals extends IndexEvaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L686-L701) | Evaluator for matching by sibling index number (e = idx) |
| [`Evaluator.IndexEquals: public IndexEquals(int index)`](../src/main/java/org/jsoup/select/Evaluator.java#L687-L689) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IndexEquals: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L691-L694) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IndexEquals: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L696-L699) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsLastChild: public static final class IsLastChild extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L706-L717) | Evaluator for matching the last sibling (css :last-child) |
| [`Evaluator.IsLastChild: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L707-L711) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsLastChild: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L713-L716) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsFirstOfType: public static final class IsFirstOfType extends IsNthOfType`](../src/main/java/org/jsoup/select/Evaluator.java#L719-L728) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsFirstOfType: public IsFirstOfType()`](../src/main/java/org/jsoup/select/Evaluator.java#L720-L722) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsFirstOfType: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L724-L727) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsLastOfType: public static final class IsLastOfType extends IsNthLastOfType`](../src/main/java/org/jsoup/select/Evaluator.java#L730-L739) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsLastOfType: public IsLastOfType()`](../src/main/java/org/jsoup/select/Evaluator.java#L731-L733) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsLastOfType: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L735-L738) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.CssNthEvaluator: public static abstract class CssNthEvaluator extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L742-L780) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.CssNthEvaluator: protected final int a`](../src/main/java/org/jsoup/select/Evaluator.java#L744-L744) | Step |
| [`Evaluator.CssNthEvaluator: protected final int b`](../src/main/java/org/jsoup/select/Evaluator.java#L746-L746) | Offset |
| [`Evaluator.CssNthEvaluator: public CssNthEvaluator(int step, int offset)`](../src/main/java/org/jsoup/select/Evaluator.java#L748-L751) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.CssNthEvaluator: public CssNthEvaluator(int offset)`](../src/main/java/org/jsoup/select/Evaluator.java#L753-L755) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.CssNthEvaluator: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L757-L766) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.CssNthEvaluator: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L768-L775) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.CssNthEvaluator: protected abstract String getPseudoClass()`](../src/main/java/org/jsoup/select/Evaluator.java#L777-L777) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.CssNthEvaluator: protected abstract int calculatePosition(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L779-L779) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsNthChild: public static final class IsNthChild extends CssNthEvaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L788-L802) | css-compatible Evaluator for :eq (css :nth-child) |
| [`Evaluator.IsNthChild: public IsNthChild(int step, int offset)`](../src/main/java/org/jsoup/select/Evaluator.java#L789-L791) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsNthChild: @Override protected int calculatePosition(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L793-L796) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsNthChild: @Override protected String getPseudoClass()`](../src/main/java/org/jsoup/select/Evaluator.java#L798-L801) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsNthLastChild: public static final class IsNthLastChild extends CssNthEvaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L809-L824) | css pseudo class :nth-last-child) |
| [`Evaluator.IsNthLastChild: public IsNthLastChild(int step, int offset)`](../src/main/java/org/jsoup/select/Evaluator.java#L810-L812) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsNthLastChild: @Override protected int calculatePosition(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L814-L818) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsNthLastChild: @Override protected String getPseudoClass()`](../src/main/java/org/jsoup/select/Evaluator.java#L820-L823) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsNthOfType: public static class IsNthOfType extends CssNthEvaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L830-L854) | css pseudo class nth-of-type |
| [`Evaluator.IsNthOfType: public IsNthOfType(int step, int offset)`](../src/main/java/org/jsoup/select/Evaluator.java#L831-L833) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsNthOfType: @Override protected int calculatePosition(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L835-L848) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsNthOfType: @Override protected String getPseudoClass()`](../src/main/java/org/jsoup/select/Evaluator.java#L850-L853) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsNthLastOfType: public static class IsNthLastOfType extends CssNthEvaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L856-L881) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsNthLastOfType: public IsNthLastOfType(int step, int offset)`](../src/main/java/org/jsoup/select/Evaluator.java#L857-L859) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsNthLastOfType: @Override protected int calculatePosition(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L861-L875) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsNthLastOfType: @Override protected String getPseudoClass()`](../src/main/java/org/jsoup/select/Evaluator.java#L877-L880) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsFirstChild: public static final class IsFirstChild extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L886-L897) | Evaluator for matching the first sibling (css :first-child) |
| [`Evaluator.IsFirstChild: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L887-L891) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsFirstChild: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L893-L896) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsRoot: public static final class IsRoot extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L904-L918) | css3 pseudo-class :root |
| [`Evaluator.IsRoot: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L905-L908) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsRoot: @Override protected int cost()`](../src/main/java/org/jsoup/select/Evaluator.java#L910-L912) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsRoot: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L914-L917) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsOnlyChild: public static final class IsOnlyChild extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L937-L947) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsOnlyChild: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L938-L942) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsOnlyChild: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L943-L946) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsOnlyOfType: public static final class IsOnlyOfType extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L949-L970) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsOnlyOfType: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L950-L965) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsOnlyOfType: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L966-L969) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsEmpty: public static final class IsEmpty extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L972-L990) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsEmpty: @Override public boolean matches(Element root, Element el)`](../src/main/java/org/jsoup/select/Evaluator.java#L973-L984) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IsEmpty: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L986-L989) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.IndexEvaluator: public abstract static class IndexEvaluator extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L997-L1003) | Abstract evaluator for sibling index matching |
| [`Evaluator.IndexEvaluator: public IndexEvaluator(int index)`](../src/main/java/org/jsoup/select/Evaluator.java#L1000-L1002) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.ContainsText: public static final class ContainsText extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L1008-L1028) | Evaluator for matching Element (and its descendants) text |
| [`Evaluator.ContainsText: public ContainsText(String searchText)`](../src/main/java/org/jsoup/select/Evaluator.java#L1011-L1013) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.ContainsText: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L1015-L1018) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.ContainsText: @Override protected int cost()`](../src/main/java/org/jsoup/select/Evaluator.java#L1020-L1022) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.ContainsText: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L1024-L1027) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.ContainsWholeText: public static final class ContainsWholeText extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L1035-L1055) | Evaluator for matching Element (and its descendants) wholeText. |
| [`Evaluator.ContainsWholeText: public ContainsWholeText(String searchText)`](../src/main/java/org/jsoup/select/Evaluator.java#L1038-L1040) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.ContainsWholeText: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L1042-L1045) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.ContainsWholeText: @Override protected int cost()`](../src/main/java/org/jsoup/select/Evaluator.java#L1047-L1049) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.ContainsWholeText: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L1051-L1054) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.ContainsWholeOwnText: public static final class ContainsWholeOwnText extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L1062-L1078) | Evaluator for matching Element (but not its descendants) wholeText. |
| [`Evaluator.ContainsWholeOwnText: public ContainsWholeOwnText(String searchText)`](../src/main/java/org/jsoup/select/Evaluator.java#L1065-L1067) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.ContainsWholeOwnText: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L1069-L1072) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.ContainsWholeOwnText: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L1074-L1077) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.ContainsData: public static final class ContainsData extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L1083-L1099) | Evaluator for matching Element (and its descendants) data |
| [`Evaluator.ContainsData: public ContainsData(String searchText)`](../src/main/java/org/jsoup/select/Evaluator.java#L1086-L1088) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.ContainsData: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L1090-L1093) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.ContainsData: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L1095-L1098) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.ContainsOwnText: public static final class ContainsOwnText extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L1104-L1120) | Evaluator for matching Element's own text |
| [`Evaluator.ContainsOwnText: public ContainsOwnText(String searchText)`](../src/main/java/org/jsoup/select/Evaluator.java#L1107-L1109) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.ContainsOwnText: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L1111-L1114) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.ContainsOwnText: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L1116-L1119) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.Matches: public static final class Matches extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L1125-L1149) | Evaluator for matching Element (and its descendants) text with regex |
| [`Evaluator.Matches: public Matches(Regex pattern)`](../src/main/java/org/jsoup/select/Evaluator.java#L1128-L1130) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.Matches: public Matches(Pattern pattern)`](../src/main/java/org/jsoup/select/Evaluator.java#L1132-L1134) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.Matches: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L1136-L1139) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.Matches: @Override protected int cost()`](../src/main/java/org/jsoup/select/Evaluator.java#L1141-L1143) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.Matches: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L1145-L1148) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.MatchesOwn: public static final class MatchesOwn extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L1154-L1178) | Evaluator for matching Element's own text with regex |
| [`Evaluator.MatchesOwn: public MatchesOwn(Regex pattern)`](../src/main/java/org/jsoup/select/Evaluator.java#L1157-L1159) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.MatchesOwn: public MatchesOwn(Pattern pattern)`](../src/main/java/org/jsoup/select/Evaluator.java#L1161-L1163) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.MatchesOwn: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L1165-L1168) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.MatchesOwn: @Override protected int cost()`](../src/main/java/org/jsoup/select/Evaluator.java#L1170-L1172) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.MatchesOwn: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L1174-L1177) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.MatchesWholeText: public static final class MatchesWholeText extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L1184-L1208) | Evaluator for matching Element (and its descendants) whole text with regex. |
| [`Evaluator.MatchesWholeText: public MatchesWholeText(Regex pattern)`](../src/main/java/org/jsoup/select/Evaluator.java#L1187-L1189) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.MatchesWholeText: public MatchesWholeText(Pattern pattern)`](../src/main/java/org/jsoup/select/Evaluator.java#L1191-L1193) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.MatchesWholeText: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L1195-L1198) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.MatchesWholeText: @Override protected int cost()`](../src/main/java/org/jsoup/select/Evaluator.java#L1200-L1202) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.MatchesWholeText: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L1204-L1207) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.MatchesWholeOwnText: public static final class MatchesWholeOwnText extends Evaluator`](../src/main/java/org/jsoup/select/Evaluator.java#L1214-L1239) | Evaluator for matching Element's own whole text with regex. |
| [`Evaluator.MatchesWholeOwnText: public MatchesWholeOwnText(Regex pattern)`](../src/main/java/org/jsoup/select/Evaluator.java#L1217-L1219) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.MatchesWholeOwnText: public MatchesWholeOwnText(Pattern pattern)`](../src/main/java/org/jsoup/select/Evaluator.java#L1221-L1223) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.MatchesWholeOwnText: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/Evaluator.java#L1225-L1229) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.MatchesWholeOwnText: @Override protected int cost()`](../src/main/java/org/jsoup/select/Evaluator.java#L1231-L1233) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Evaluator.MatchesWholeOwnText: @Override public String toString()`](../src/main/java/org/jsoup/select/Evaluator.java#L1235-L1238) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-50"></a>
## select.EvaluatorInternals

Source: [src/main/java/org/jsoup/select/EvaluatorInternals.java:L1-108](../src/main/java/org/jsoup/select/EvaluatorInternals.java#L1-L108).

| Declaration (source-linked) | Contract |
|---|---|
| [`EvaluatorInternals: public final class EvaluatorInternals`](../src/main/java/org/jsoup/select/EvaluatorInternals.java#L17-L108) | Shared query operations for Element, Collector, and org.jsoup.parser.StreamParser. |
| [`EvaluatorInternals: public static Stream<Element> stream(Evaluator evaluator, Element root, Stream<Element> candidates)`](../src/main/java/org/jsoup/select/EvaluatorInternals.java#L23-L25) | Filters candidates using the evaluator's captured query mode, excluding root in Web mode. |
| [`EvaluatorInternals: public static Evaluator byId(String id)`](../src/main/java/org/jsoup/select/EvaluatorInternals.java#L48-L57) | Matches ID values exactly for Element.getElementById(String), even in quirks mode. |
| [`EvaluatorInternals: @Override public boolean matches(Element root, Element element)`](../src/main/java/org/jsoup/select/EvaluatorInternals.java#L50-L55) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`EvaluatorInternals: public static boolean matches(String query, Element element)`](../src/main/java/org/jsoup/select/EvaluatorInternals.java#L62-L68) | Tests whether the supplied element matches the query. |
| [`EvaluatorInternals: public static @Nullable Element closest(String query, Element element)`](../src/main/java/org/jsoup/select/EvaluatorInternals.java#L73-L79) | Returns the element if it matches the query, or its nearest matching ancestor. |
| [`EvaluatorInternals: public static boolean matches(Evaluator evaluator, Element element)`](../src/main/java/org/jsoup/select/EvaluatorInternals.java#L84-L92) | Tests the element itself, using it as :scope in Web mode. |
| [`EvaluatorInternals: public static @Nullable Element closest(Evaluator evaluator, Element element)`](../src/main/java/org/jsoup/select/EvaluatorInternals.java#L98-L107) | Returns the element if it matches the evaluator, or its nearest matching ancestor. |

<a id="section-13-51"></a>
## select.NodeFilter

Source: [src/main/java/org/jsoup/select/NodeFilter.java:L1-69](../src/main/java/org/jsoup/select/NodeFilter.java#L1-L69).

| Declaration (source-linked) | Contract |
|---|---|
| [`NodeFilter: public interface NodeFilter`](../src/main/java/org/jsoup/select/NodeFilter.java#L25-L69) | A controllable Node visitor interface. |
| [`NodeFilter.FilterResult: enum FilterResult`](../src/main/java/org/jsoup/select/NodeFilter.java#L29-L40) | Traversal action. |
| [`NodeFilter: FilterResult head(Node node, int depth)`](../src/main/java/org/jsoup/select/NodeFilter.java#L48-L48) | Callback for when a node is first visited.<br>**param:** node the node being visited.<br>**param:** depth the depth of the node, relative to the root node. E.g., the root node has depth 0, and a child node of that will have depth 1.<br>**return:** Traversal action |
| [`NodeFilter: default FilterResult tail(Node node, int depth)`](../src/main/java/org/jsoup/select/NodeFilter.java#L57-L59) | Callback for when a node is last visited, after all of its descendants have been visited.<br>**param:** node the node being visited.<br>**param:** depth the depth of the node, relative to the root node. E.g., the root node has depth 0, and a child node of that will have depth 1.<br>**return:** Traversal action |
| [`NodeFilter: default void traverse(Node root)`](../src/main/java/org/jsoup/select/NodeFilter.java#L66-L68) | Run a depth-first controlled traverse of the root and all of its descendants.<br>**param:** root the initial node point to traverse. |

<a id="section-13-52"></a>
## select.Nodes

Source: [src/main/java/org/jsoup/select/Nodes.java:L1-345](../src/main/java/org/jsoup/select/Nodes.java#L1-L345).

| Declaration (source-linked) | Contract |
|---|---|
| [`Nodes: public class Nodes<T extends Node> extends ArrayList<T>`](../src/main/java/org/jsoup/select/Nodes.java#L29-L345) | A list of Node objects, with methods that act on every node in the list. |
| [`Nodes: public Nodes()`](../src/main/java/org/jsoup/select/Nodes.java#L30-L31) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Nodes: public Nodes(int initialCapacity)`](../src/main/java/org/jsoup/select/Nodes.java#L33-L35) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Nodes: public Nodes(Collection<T> nodes)`](../src/main/java/org/jsoup/select/Nodes.java#L37-L39) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Nodes: public Nodes(List<T> nodes)`](../src/main/java/org/jsoup/select/Nodes.java#L41-L43) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Nodes: @SafeVarargs public Nodes(T... nodes)`](../src/main/java/org/jsoup/select/Nodes.java#L45-L48) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Nodes: @Override @SuppressWarnings("unchecked") public Nodes<T> clone()`](../src/main/java/org/jsoup/select/Nodes.java#L54-L61) | Creates a deep copy of these nodes.<br>**return:** a deep copy |
| [`Nodes: public ArrayList<T> asList()`](../src/main/java/org/jsoup/select/Nodes.java#L72-L74) | Convenience method to get the Nodes as a plain ArrayList.<br>**return:** a new ArrayList containing the nodes in this list |
| [`Nodes: public Nodes<T> remove()`](../src/main/java/org/jsoup/select/Nodes.java#L92-L97) | Remove each matched node from the DOM.<br>**return:** this, for chaining |
| [`Nodes: public String outerHtml()`](../src/main/java/org/jsoup/select/Nodes.java#L106-L110) | Get the combined outer HTML of all matched nodes.<br>**return:** string of all node's outer HTML. |
| [`Nodes: @Override public String toString()`](../src/main/java/org/jsoup/select/Nodes.java#L119-L122) | Get the combined outer HTML of all matched nodes.<br>**return:** string of all the node's outer HTML. |
| [`Nodes: public Nodes<T> before(String html)`](../src/main/java/org/jsoup/select/Nodes.java#L131-L136) | Insert the supplied HTML before each matched node's outer HTML.<br>**param:** html HTML to insert before each node<br>**return:** this, for chaining |
| [`Nodes: public Nodes<T> after(String html)`](../src/main/java/org/jsoup/select/Nodes.java#L145-L150) | Insert the supplied HTML after each matched nodes's outer HTML.<br>**param:** html HTML to insert after each node<br>**return:** this, for chaining |
| [`Nodes: public Nodes<T> wrap(String html)`](../src/main/java/org/jsoup/select/Nodes.java#L161-L167) | Wrap the supplied HTML around each matched node.<br>**param:** html HTML to wrap around each node, e.g. . Can be arbitrarily deep.<br>**return:** this (for chaining) |
| [`Nodes: public @Nullable T first()`](../src/main/java/org/jsoup/select/Nodes.java#L174-L176) | Get the first matched element.<br>**return:** The first matched element, or null if contents is empty. |
| [`Nodes: public @Nullable T last()`](../src/main/java/org/jsoup/select/Nodes.java#L182-L184) | Get the last matched element.<br>**return:** The last matched element, or null if contents is empty. |
| [`Nodes: @Override public T set(int index, T node)`](../src/main/java/org/jsoup/select/Nodes.java#L195-L201) | Replace the node at the specified index in this list, and in the DOM.<br>**param:** index index of the node to replace<br>**param:** node node to be stored at the specified position<br>**return:** the old Node at this index |
| [`Nodes: @Override public T remove(int index)`](../src/main/java/org/jsoup/select/Nodes.java#L210-L215) | Remove the node at the specified index in this list, and from the DOM.<br>**param:** index the index of the node to be removed<br>**return:** the old node at this index |
| [`Nodes: @Override public boolean remove(Object o)`](../src/main/java/org/jsoup/select/Nodes.java#L224-L233) | Remove the specified node from this list, and from the DOM.<br>**param:** o node to be removed from this list, if present<br>**return:** if this list contained the Node |
| [`Nodes: public T deselect(int index)`](../src/main/java/org/jsoup/select/Nodes.java#L242-L244) | Remove the node at the specified index in this list, but not from the DOM.<br>**param:** index the index of the node to be removed<br>**return:** the old node at this index |
| [`Nodes: public boolean deselect(Object o)`](../src/main/java/org/jsoup/select/Nodes.java#L253-L255) | Remove the specified node from this list, but not from the DOM.<br>**param:** o node to be removed from this list, if present<br>**return:** if this list contained the Node |
| [`Nodes: @Override public void clear()`](../src/main/java/org/jsoup/select/Nodes.java#L262-L266) | Removes all the nodes from this list, and each of them from the DOM. |
| [`Nodes: public void deselectAll()`](../src/main/java/org/jsoup/select/Nodes.java#L273-L275) | Like .clear(), removes all the nodes from this list, but not from the DOM. |
| [`Nodes: @Override public boolean removeAll(Collection<?> c)`](../src/main/java/org/jsoup/select/Nodes.java#L284-L291) | Removes from this list, and from the DOM, each of the nodes that are contained in the specified collection and are in this list.<br>**param:** c collection containing nodes to be removed from this list<br>**return:** true if nodes were removed from this list |
| [`Nodes: @Override public boolean retainAll(Collection<?> toRemove)`](../src/main/java/org/jsoup/select/Nodes.java#L302-L313) | Retain in this list, and in the DOM, only the nodes that are in the specified collection and are in this list.<br>**param:** toRemove collection containing nodes to be retained in this list<br>**return:** true if nodes were removed from this list |
| [`Nodes: @Override public boolean removeIf(Predicate<? super T> filter)`](../src/main/java/org/jsoup/select/Nodes.java#L321-L332) | Remove from the list, and from the DOM, all nodes in this list that mach the given predicate.<br>**param:** filter a predicate which returns true for nodes to be removed<br>**return:** true if nodes were removed from this list |
| [`Nodes: @Override public void replaceAll(UnaryOperator<T> operator)`](../src/main/java/org/jsoup/select/Nodes.java#L339-L344) | Replace each node in this list with the result of the operator, and update the DOM.<br>**param:** operator the operator to apply to each node |

<a id="section-13-53"></a>
## select.NodeTraversor

Source: [src/main/java/org/jsoup/select/NodeTraversor.java:L1-175](../src/main/java/org/jsoup/select/NodeTraversor.java#L1-L175).

| Declaration (source-linked) | Contract |
|---|---|
| [`NodeTraversor: public class NodeTraversor`](../src/main/java/org/jsoup/select/NodeTraversor.java#L18-L175) | A depth-first node traversor. |
| [`NodeTraversor: public static void traverse(NodeVisitor visitor, Node root)`](../src/main/java/org/jsoup/select/NodeTraversor.java#L30-L93) | Run a depth-first traverse of the root and all of its descendants.<br>**param:** visitor Node visitor.<br>**param:** root the initial node point to traverse. |
| [`NodeTraversor: public static void traverse(NodeVisitor visitor, Elements elements)`](../src/main/java/org/jsoup/select/NodeTraversor.java#L100-L105) | Run a depth-first traversal of each Element.<br>**param:** visitor Node visitor.<br>**param:** elements Elements to traverse. |
| [`NodeTraversor: public static FilterResult filter(NodeFilter filter, Node root)`](../src/main/java/org/jsoup/select/NodeTraversor.java#L115-L161) | Run a depth-first controllable traversal of the root and all of its descendants.<br>**param:** filter NodeFilter visitor.<br>**param:** root the root node point to traverse.<br>**return:** The filter result of the root node, or FilterResult.STOP. |
| [`NodeTraversor: public static void filter(NodeFilter filter, Elements elements)`](../src/main/java/org/jsoup/select/NodeTraversor.java#L168-L174) | Run a depth-first controllable traversal of each Element.<br>**param:** filter NodeFilter visitor. |

<a id="section-13-54"></a>
## select.NodeVisitor

Source: [src/main/java/org/jsoup/select/NodeVisitor.java:L1-75](../src/main/java/org/jsoup/select/NodeVisitor.java#L1-L75).

| Declaration (source-linked) | Contract |
|---|---|
| [`NodeVisitor: @FunctionalInterface public interface NodeVisitor`](../src/main/java/org/jsoup/select/NodeVisitor.java#L26-L75) | Node visitor interface, used to walk the DOM and visit each node. |
| [`NodeVisitor: void head(Node node, int depth)`](../src/main/java/org/jsoup/select/NodeVisitor.java#L50-L50) | Callback for when a node is first visited.<br>**param:** node the node being visited.<br>**param:** depth the depth of the node, relative to the root node. E.g., the root node has depth 0, and a child node of that will have depth 1. |
| [`NodeVisitor: default void tail(Node node, int depth)`](../src/main/java/org/jsoup/select/NodeVisitor.java#L63-L65) | Callback for when a node is last visited, after all of its descendants have been visited.<br>**param:** node the node being visited.<br>**param:** depth the depth of the node, relative to the root node. E.g., the root node has depth 0, and a child node of that will have depth 1. |
| [`NodeVisitor: default void traverse(Node root)`](../src/main/java/org/jsoup/select/NodeVisitor.java#L72-L74) | Run a depth-first traverse of the root and all of its descendants.<br>**param:** root the initial node point to traverse. |

<a id="section-13-55"></a>
## select.QueryParser

Source: [src/main/java/org/jsoup/select/QueryParser.java:L1-776](../src/main/java/org/jsoup/select/QueryParser.java#L1-L776).

| Declaration (source-linked) | Contract |
|---|---|
| [`QueryParser: public class QueryParser implements AutoCloseable`](../src/main/java/org/jsoup/select/QueryParser.java#L34-L776) | Parses a CSS selector into an Evaluator tree. |
| [`QueryParser: public static Evaluator parse(String query)`](../src/main/java/org/jsoup/select/QueryParser.java#L70-L72) | Parse a CSS query into an Evaluator.<br>**param:** query CSS query<br>**return:** Evaluator<br>**throws:** Selector.SelectorParseException if the CSS query is invalid or exceeds the complexity limit |
| [`QueryParser: @Override public String toString()`](../src/main/java/org/jsoup/select/QueryParser.java#L767-L770) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`QueryParser: @Override public void close()`](../src/main/java/org/jsoup/select/QueryParser.java#L772-L775) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-56"></a>
## select.Selector

Source: [src/main/java/org/jsoup/select/Selector.java:L1-483](../src/main/java/org/jsoup/select/Selector.java#L1-L483).

| Declaration (source-linked) | Contract |
|---|---|
| [`Selector: public class Selector`](../src/main/java/org/jsoup/select/Selector.java#L272-L483) | Find elements and nodes using CSS selectors. |
| [`Selector: public static Elements select(String query, Element root)`](../src/main/java/org/jsoup/select/Selector.java#L284-L291) | Find Elements matching the CSS query.<br>**param:** query CSS selector<br>**param:** root root element to descend into<br>**return:** matching elements, empty if none<br>**throws:** Selector.SelectorParseException (unchecked) on an invalid CSS query. |
| [`Selector: public static Elements select(Evaluator evaluator, Element root)`](../src/main/java/org/jsoup/select/Selector.java#L300-L304) | Find Elements matching the Evaluator.<br>**param:** evaluator CSS Evaluator<br>**param:** root root (context) element to start from<br>**return:** matching elements, empty if none |
| [`Selector: public static Stream<Element> selectStream(String query, Element root)`](../src/main/java/org/jsoup/select/Selector.java#L315-L318) | Finds a Stream of elements matching the CSS query.<br>**param:** query CSS selector<br>**param:** root root element to descend into<br>**return:** a Stream of matching elements, empty if none<br>**throws:** Selector.SelectorParseException (unchecked) on an invalid CSS query. |
| [`Selector: public static Stream<Element> selectStream(Evaluator evaluator, Element root)`](../src/main/java/org/jsoup/select/Selector.java#L328-L332) | Finds a Stream of elements matching the evaluator.<br>**param:** evaluator CSS selector<br>**param:** root root element to descend into<br>**return:** matching elements, empty if none |
| [`Selector: public static Elements select(String query, Iterable<Element> roots)`](../src/main/java/org/jsoup/select/Selector.java#L342-L350) | Find elements matching the query, across multiple roots.<br>**param:** query CSS selector<br>**param:** roots root elements to descend into<br>**return:** matching elements, empty if none |
| [`Selector: public static @Nullable Element selectFirst(String cssQuery, Element root)`](../src/main/java/org/jsoup/select/Selector.java#L390-L397) | Find the first Element that matches the query.<br>**param:** cssQuery CSS selector<br>**param:** root root element to descend into<br>**return:** the matching element, or null if none. |
| [`Selector: public static @Nullable Element selectFirst(String cssQuery, Iterable<Element> roots)`](../src/main/java/org/jsoup/select/Selector.java#L407-L415) | Find the first element matching the query, across multiple roots.<br>**param:** cssQuery CSS selector<br>**param:** roots root elements to descend into<br>**return:** the first matching element, or null if none |
| [`Selector: public static String escapeCssIdentifier(String in)`](../src/main/java/org/jsoup/select/Selector.java#L434-L436) | Given a CSS identifier (such as a tag, ID, or class), escape any CSS special characters that would otherwise not be valid in a selector. |
| [`Selector: public static String unescapeCssIdentifier(String in)`](../src/main/java/org/jsoup/select/Selector.java#L449-L453) | Consume a CSS identifier (ID or class) off the queue.<br>**return:** The unescaped identifier.<br>**throws:** IllegalArgumentException if an invalid escape sequence was found. |
| [`Selector: public static Evaluator evaluatorOf(String css)`](../src/main/java/org/jsoup/select/Selector.java#L466-L468) | Parse a CSS query into an Evaluator.<br>**param:** css CSS query<br>**return:** Evaluator<br>**throws:** Selector.SelectorParseException if the CSS query is invalid |
| [`Selector.SelectorParseException: public static class SelectorParseException extends IllegalStateException`](../src/main/java/org/jsoup/select/Selector.java#L470-L482) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Selector.SelectorParseException: public SelectorParseException(String msg)`](../src/main/java/org/jsoup/select/Selector.java#L471-L473) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Selector.SelectorParseException: public SelectorParseException(String msg, Object... msgArgs)`](../src/main/java/org/jsoup/select/Selector.java#L475-L477) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`Selector.SelectorParseException: public SelectorParseException(Throwable cause, String msg, Object... msgArgs)`](../src/main/java/org/jsoup/select/Selector.java#L479-L481) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |

<a id="section-13-57"></a>
## SerializationException

Source: [src/main/java/org/jsoup/SerializationException.java:L1-48](../src/main/java/org/jsoup/SerializationException.java#L1-L48).

| Declaration (source-linked) | Contract |
|---|---|
| [`SerializationException: public final class SerializationException extends RuntimeException`](../src/main/java/org/jsoup/SerializationException.java#L7-L48) | A SerializationException is raised whenever serialization of a DOM element fails. |
| [`SerializationException: public SerializationException()`](../src/main/java/org/jsoup/SerializationException.java#L11-L13) | Creates and initializes a new serialization exception with no error message and cause. |
| [`SerializationException: public SerializationException(String message)`](../src/main/java/org/jsoup/SerializationException.java#L21-L23) | Creates and initializes a new serialization exception with the given error message and no cause.<br>**param:** message the error message of the new serialization exception (may be null ). |
| [`SerializationException: public SerializationException(Throwable cause)`](../src/main/java/org/jsoup/SerializationException.java#L33-L35) | Creates and initializes a new serialization exception with the specified cause and an error message of (cause==null ? null : cause.toString()) (which typically contains the class and error message of cause ).<br>**param:** cause the cause of the new serialization exception (may be null ). |
| [`SerializationException: public SerializationException(String message, Throwable cause)`](../src/main/java/org/jsoup/SerializationException.java#L45-L47) | Creates and initializes a new serialization exception with the given error message and cause.<br>**param:** message the error message of the new serialization exception.<br>**param:** cause the cause of the new serialization exception. |

<a id="section-13-58"></a>
## UnsupportedMimeTypeException

Source: [src/main/java/org/jsoup/UnsupportedMimeTypeException.java:L1-30](../src/main/java/org/jsoup/UnsupportedMimeTypeException.java#L1-L30).

| Declaration (source-linked) | Contract |
|---|---|
| [`UnsupportedMimeTypeException: public class UnsupportedMimeTypeException extends IOException`](../src/main/java/org/jsoup/UnsupportedMimeTypeException.java#L8-L30) | Signals that a HTTP response returned a mime type that is not supported. |
| [`UnsupportedMimeTypeException: public UnsupportedMimeTypeException(String message, String mimeType, String url)`](../src/main/java/org/jsoup/UnsupportedMimeTypeException.java#L12-L16) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`UnsupportedMimeTypeException: public String getMimeType()`](../src/main/java/org/jsoup/UnsupportedMimeTypeException.java#L18-L20) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`UnsupportedMimeTypeException: public String getUrl()`](../src/main/java/org/jsoup/UnsupportedMimeTypeException.java#L22-L24) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
| [`UnsupportedMimeTypeException: @Override public String toString()`](../src/main/java/org/jsoup/UnsupportedMimeTypeException.java#L26-L29) | No declaration-local Javadoc contract; inspect the linked implementation or inherited interface. |
