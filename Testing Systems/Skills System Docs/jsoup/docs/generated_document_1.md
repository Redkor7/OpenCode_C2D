# jsoup Developer Guide

## Table of Contents

- [1. Project Overview](#1-project-overview)
- [2. Getting Started](#2-getting-started)
- [3. Facade and Connections](#3-facade-and-connections): [Overview](#overview), [Architecture](#architecture), [API](#api), [Dependencies](#dependencies), [Setup](#setup), [Examples](#examples)
- [4. DOM Nodes](#4-dom-nodes): [Overview](#overview-1), [Architecture](#architecture-1), [API](#api-1), [Dependencies](#dependencies-1), [Setup](#setup-1), [Examples](#examples-1)
- [5. Parsing and Streaming](#5-parsing-and-streaming): [Overview](#overview-2), [Architecture](#architecture-2), [API](#api-2), [Dependencies](#dependencies-2), [Setup](#setup-2), [Examples](#examples-2)
- [6. Selection and Traversal](#6-selection-and-traversal): [Overview](#overview-3), [Architecture](#architecture-3), [API](#api-3), [Dependencies](#dependencies-3), [Setup](#setup-3), [Examples](#examples-3)
- [7. HTML Safety](#7-html-safety): [Overview](#overview-4), [Architecture](#architecture-4), [API](#api-4), [Dependencies](#dependencies-4), [Setup](#setup-4), [Examples](#examples-4)
- [8. Integration Helpers](#8-integration-helpers): [Overview](#overview-5), [Architecture](#architecture-5), [API](#api-5), [Dependencies](#dependencies-5), [Setup](#setup-5), [Examples](#examples-5)
- [9. Internal Utilities](#9-internal-utilities): [Overview](#overview-6), [Architecture](#architecture-6), [API](#api-6), [Dependencies](#dependencies-6), [Setup](#setup-6), [Examples](#examples-6)
- [10. Example Applications](#10-example-applications): [Overview](#overview-7), [Architecture](#architecture-7), [API](#api-7), [Dependencies](#dependencies-7), [Setup](#setup-7), [Examples](#examples-7)
- [11. Development and Troubleshooting](#11-development-and-troubleshooting)

# 1. Project Overview

jsoup is a Java library for fetching, parsing, querying, changing, and cleaning HTML and XML. This guide describes the local `org.jsoup:jsoup:1.24.2-SNAPSHOT` source tree, not a promise about an already published release ([pom.xml:L4-L10](https://github.com/jhy/jsoup/blob/HEAD/pom.xml#L4-L10)).

The main entry point is [Jsoup](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Jsoup.java#L20-L38), while the returned DOM exposes query and mutation methods. Parsing and cleaning are separate operations: the facade routes parsing to a parser and cleaning to an explicit safelist-based cleaner ([Jsoup.java:L335-L355](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Jsoup.java#L335-L355)).

| Package | Responsibility | Main entry points |
|---|---|---|
| `org.jsoup` | Facade, HTTP contracts, progress callbacks, exceptions | Parsing, sessions, connections |
| `org.jsoup.nodes` | Mutable document model and serialization | Documents, elements, leaf nodes, attributes, forms |
| `org.jsoup.parser` | HTML/XML parsing and progressive input consumption | Parsers, tag settings, parse errors |
| `org.jsoup.select` | CSS queries, evaluator composition, traversal, node collections | Selectors, evaluators, visitors, filters |
| `org.jsoup.safety` | Allow-list filtering of untrusted body HTML | Cleaners and safelists |
| `org.jsoup.helper` | HTTP implementation, input loading, XPath/W3C conversion | Data loading and integration helpers |
| `org.jsoup.internal` | Shared implementation utilities, not supported application APIs | Buffers, pools, matching, source positions |
| `org.jsoup.examples` | Runnable demonstrations, packaged separately | Link listing, plain-text conversion, Wikipedia extraction |

The following sequence follows the facade's HTTP entry point and the selectable DOM it returns. Transport selection is an implementation detail discussed in [Integration Helpers](#8-integration-helpers); source anchors are [Jsoup.java:L81-L123](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Jsoup.java#L81-L123) and [Element.java:L502-L539](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Element.java#L502-L539).

```plantuml
@startuml
actor Application
Application -> Jsoup : connect(url)
Jsoup -> HttpConnection : connect(url)
HttpConnection --> Application : Connection
Application -> HttpConnection : get()
HttpConnection -> RequestDispatch : choose executor
RequestDispatch -> RequestExecutor : execute HTTP request
RequestExecutor --> HttpConnection : response body
HttpConnection -> Parser : parse response input
Parser -> Document : construct DOM
Document --> Application : Document
Application -> Document : select("a[href]")
Document --> Application : Elements
@enduml
```

The Java 11 module exports the facade, helper, nodes, parser, safety, and select packages. It does not export internal utilities or examples ([module-info.java:L1-L12](https://github.com/jhy/jsoup/blob/HEAD/src/main/java11/module-info.java#L1-L12)).

# 2. Getting Started

Use Maven and either JDK 8 or JDK 11+ to build this checkout. The POM activates a Java 8 profile on JDK 8 and a multi-release profile on JDK 11+, so JDK 9 and 10 do not match either production compilation profile ([pom.xml:L392-L531](https://github.com/jhy/jsoup/blob/HEAD/pom.xml#L392-L531)).

Run the following commands from the repository root to compile and install the snapshot before using its exact version in another project. These are suggested developer commands; this guide does not claim that a build or test suite has been run.

```shell
mvn compile
mvn verify
mvn install
```

Use the coordinates below after installation, or substitute an intentionally chosen published version for external consumption. The version shown here comes directly from this checkout's [pom.xml:L6-L8](https://github.com/jhy/jsoup/blob/HEAD/pom.xml#L6-L8).

```xml
<dependency>
  <groupId>org.jsoup</groupId>
  <artifactId>jsoup</artifactId>
  <version>1.24.2-SNAPSHOT</version>
</dependency>
```

Start with an offline document so that network errors cannot obscure DOM usage. This complete example uses [Jsoup.parse](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Jsoup.java#L28-L38), [Element.expectFirst](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Element.java#L603-L619), and [Node.absUrl](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Node.java#L237-L266).

```java
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import org.jsoup.nodes.Element;

public class QuickStart {
    public static void main(String[] args) {
        Document doc = Jsoup.parse(
            "<p><a href='/guide'>Guide</a></p>", "https://jsoup.org/");
        Element link = doc.expectFirst("a[href]");
        System.out.println(link.text());
        System.out.println(link.absUrl("href"));
    }
}
```

The base URI supplies a location for resolving relative links; parsing a string does not fetch that URI. If a match is optional, use the nullable first-match operation instead of the exception-raising variant ([Jsoup.java:L28-L38](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Jsoup.java#L28-L38), [Element.java:L575-L619](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Element.java#L575-L619)).

| Dependency | Scope and purpose in this tree |
|---|---|
| `org.jspecify:jspecify:1.0.1` | Provided nullability annotations |
| `com.google.re2j:re2j:1.8` | Optional compile dependency for an alternate regex engine |
| `org.junit.jupiter:junit-jupiter:5.14.4` | Test framework |
| `com.google.code.gson:gson:2.14.0` | Test-scoped entity-data tooling |
| Netty HTTP codec and handler | Test servers; managed by `netty-bom:4.2.19.Final` |

These scopes matter when embedding the library: test servers are not production services, and re2j is optional. The authoritative dependency list is [pom.xml:L586-L646](https://github.com/jhy/jsoup/blob/HEAD/pom.xml#L586-L646).

# 3. Facade and Connections

## Overview

`org.jsoup` provides the public facade and HTTP interfaces so that callers can work without selecting implementation classes. [Connection](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Connection.java#L23-L48) represents both a session and a request, but each executing request needs its own instance.

## Architecture

The facade delegates string parsing to the parser and file loading to a helper. The HTTP interface separates request settings, response inspection, and submitted key/value data; see [Jsoup.java:L125-L187](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Jsoup.java#L125-L187) and `src/main/java/org/jsoup/Connection.java`.

```plantuml
@startuml
class Jsoup
interface Connection
interface "Connection.Request" as Request
interface "Connection.Response" as Response
interface "Connection.KeyVal" as KeyVal
class HttpConnection
Jsoup ..> HttpConnection : creates
HttpConnection ..|> Connection
Connection --> Request
Connection --> Response
Request o-- KeyVal
@enduml
```

## API

| Signature or family | Parameters and return contract |
|---|---|
| `Jsoup.parse(String html, String baseUri)` | Input markup and link-resolution base; returns a document |
| `Jsoup.parse(String html)` | Parses without an explicit base URI |
| `Jsoup.parse(String html, Parser parser)` | Selects an alternate parser; a base-URI overload also exists |
| `Jsoup.parse(File/Path, ...)` | File/path, nullable charset, optional base URI and parser; returns a document or throws `IOException` |
| `Jsoup.parse(InputStream, String, String[, Parser])` | Stream, nullable charset, base URI, optional parser; returns a document or throws `IOException` |
| `Jsoup.parseBodyFragment(String[, String])` | Body markup and optional base URI; returns a document shell containing the fragment |
| `Jsoup.parse(URL, int)` | Compatibility URL fetch with timeout in milliseconds |
| `Jsoup.connect(String url)` | HTTP/HTTPS URL; returns a configurable connection |
| `Jsoup.newSession()` | Returns a session whose settings and cookies can be reused |

The overload signatures and stream ownership comments are in [Jsoup.java:L125-L333](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Jsoup.java#L125-L333). Prefer try-with-resources for caller-owned streams, especially because the stream overload comments describe ownership differently.

The request contract includes URL and proxy selection, user agent, timeout, maximum body size, redirect handling, method, headers, cookies, data, raw request body, body streams, authentication, parser selection, TLS configuration, and progress handlers. Execution methods return a document for GET/POST or a response for detailed inspection ([Connection.java:L80-L530](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Connection.java#L80-L530)).

The nested response contract exposes status, content type, charset, body text/bytes/stream, parsing, buffering, truncation inspection, and progressive parsing. Read its lifecycle before mixing operations: a consumed live response stream is not a second independent copy of the network body ([Connection.java:L911-L1042](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Connection.java#L911-L1042)).

The package also defines [Progress](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Progress.java#L3-L18) for response progress callbacks, [HttpStatusException](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/HttpStatusException.java#L1-L35) for rejected HTTP statuses, [UnsupportedMimeTypeException](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/UnsupportedMimeTypeException.java#L1-L30) for unsupported content, and [SerializationException](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/SerializationException.java#L1-L48) for serialization failures. Handle fetch failures at the application's I/O boundary rather than treating them as empty documents.

## Dependencies

The facade uses the parser, nodes, safety, and helper packages. Its connection factory constructs the HTTP helper implementation rather than an application service or server ([Jsoup.java:L3-L9](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Jsoup.java#L3-L9), [Jsoup.java:L94-L123](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Jsoup.java#L94-L123)).

## Setup

The default request timeout is 30,000 milliseconds, and zero means unlimited waiting. The default maximum body size is 2 MB; a larger response can be truncated, so configure an appropriate limit before extraction ([Connection.java:L148-L176](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Connection.java#L148-L176)).

Share a configured session across threads only by creating a new request for each execution. Do not share the executing request or its parse operation between threads ([Jsoup.java:L98-L123](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Jsoup.java#L98-L123)).

## Examples

This fetch example gives each execution an independent request while reusing session defaults. It uses the [session API](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Jsoup.java#L98-L123) and must run in a method that handles or declares `IOException`.

```java
org.jsoup.Connection session = org.jsoup.Jsoup.newSession()
    .timeout(20_000)
    .userAgent("DocumentationExample/1.0");
org.jsoup.nodes.Document page = session.newRequest()
    .url("https://jsoup.org/")
    .get();
System.out.println(page.title());
```

# 4. DOM Nodes

## Overview

`org.jsoup.nodes` holds the mutable tree used by parsers, selectors, and cleaners. [Node](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Node.java#L26-L107) supplies common navigation and mutation, while [Element](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Element.java#L56-L108) adds tags, attributes, content, and queries.

## Architecture

The document is a specialized element with output settings and parser context. Leaf nodes represent content that does not own children, allowing the DOM to preserve more than visible text ([Document.java:L26-L74](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Document.java#L26-L74), [LeafNode.java:L12-L32](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/LeafNode.java#L12-L32)).

```plantuml
@startuml
abstract class Node
class Element
class Document
class FormElement
abstract class LeafNode
class TextNode
class DataNode
class Comment
class CDataNode
Node <|-- Element
Node <|-- LeafNode
Element <|-- Document
Element <|-- FormElement
LeafNode <|-- TextNode
LeafNode <|-- DataNode
LeafNode <|-- Comment
TextNode <|-- CDataNode
Node "0..1" <-- "0..*" Node : parent / children
Element o-- Attributes
@enduml
```

The following ownership view describes in-memory relationships, not database tables. It connects element attributes and document serialization settings to their owners ([Element.java:L129-L134](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Element.java#L129-L134), [Document.java:L534-L547](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Document.java#L534-L547)).

```plantuml
@startuml
entity Document
entity Element
entity Attributes
entity Attribute
entity OutputSettings
Document ||--|| OutputSettings : outputSettings
Element ||--|| Attributes : attributes
Attributes ||--o{ Attribute : entries
Element ||--o{ Element : element children
@enduml
```

## API

| Component | Public operations and behavior |
|---|---|
| Document | Construct a shell; access head/body/title, forms, location, parser, connection, charset, quirks mode, output settings |
| Element | Read/change tag, namespace, ID, attributes, data set, classes, values, text, inner HTML; query or modify child elements |
| Node | Navigate parent/children/siblings; resolve URLs; remove, replace, wrap, unwrap, clone, traverse, filter, serialize |
| Attribute / Attributes | Individual attributes and their collection, including source-range metadata |
| TextNode / CDataNode | Text content, whole text, splitting, encoded-text construction, and CDATA representation |
| DataNode / Comment | Data such as script contents and HTML comments |
| DocumentType / XmlDeclaration / ProcessingInstruction | Document declarations, doctypes, and processing-instruction target/data |
| Entities | Named entity lookup, escaping, unescaping, escape modes |
| Range | Start/end positions, line/column coordinates, tracking status, and attribute ranges |
| FormElement | Associated controls, submitted key/value data, and a prepared submit connection |
| NodeIterator | Restartable typed node iteration with removal support |
| NodeInternals | Cross-package source-range bookkeeping; not the normal DOM entry point |

The DOM method families are anchored in [Node.java:L124-L538](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Node.java#L124-L538), [Element.java:L818-L1089](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Element.java#L818-L1089), and [Range.java:L16-L100](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Range.java#L16-L100). Additional node types live alongside these files in `src/main/java/org/jsoup/nodes`.

| Signature | Inputs and return value |
|---|---|
| `Element.text()` | Returns normalized combined visible text |
| `Element.ownText()` | Returns normalized text owned directly by that element |
| `Element.wholeText()` | Returns non-normalized whole text |
| `Element.text(String text)` | Replaces content with text and returns the element |
| `Element.html()` / `html(String html)` | Gets serialized child markup or replaces children with parsed markup |
| `Node.outerHtml()` | Returns serialized markup including the node itself |
| `Node.absUrl(String attributeKey)` | Resolves an attribute against the base URI; returns a string |
| `FormElement.formData()` | Returns a list of connection key/value pairs |
| `FormElement.submit()` | Returns a configured connection; callers execute it separately |

Use text methods when the goal is plain text, and HTML methods when preserving markup. The distinction is implemented in [Element.java:L1541-L1676](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Element.java#L1541-L1676), [Element.java:L1987-L2078](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Element.java#L1987-L2078), and [FormElement.java:L83-L155](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/FormElement.java#L83-L155).

## Dependencies

Nodes use parser tags and settings for markup insertion, selectors for queries, and internal utilities for text and position handling. Forms also depend on the connection contract, so preparing a submission crosses from tree inspection into HTTP configuration ([Element.java:L1-L42](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Element.java#L1-L42), [FormElement.java:L1-L22](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/FormElement.java#L1-L22)).

## Setup

Configure a document's output settings to choose HTML/XML syntax, charset, escaping, indentation, outline mode, or pretty printing. These settings affect serialization rather than the original input bytes ([Document.java:L335-L547](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Document.java#L335-L547)).

Enable parser position tracking before parsing when source coordinates are needed. The DOM exposes start/end ranges, but a range must be checked for tracking rather than assuming every created node came from input ([Parser.java:L182-L200](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/parser/Parser.java#L182-L200), [Range.java:L81-L100](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Range.java#L81-L100)).

## Examples

Use the text setter for untrusted text that should not become markup. This example applies [element mutation](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Element.java#L923-L1003) and disables [pretty printing](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Document.java#L438-L454) to make compact output easier to inspect.

```java
org.jsoup.nodes.Document doc = org.jsoup.Jsoup.parse("<ul id='items'></ul>");
org.jsoup.nodes.Element list = doc.expectFirst("#items");
list.appendElement("li").text("Use <text>, not markup");
list.addClass("ready");
doc.outputSettings().prettyPrint(false);
System.out.println(list.outerHtml());
```

# 5. Parsing and Streaming

## Overview

`org.jsoup.parser` turns input characters into the node tree and controls HTML versus XML behavior. [Parser](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/parser/Parser.java#L22-L96) offers complete-input parsing, while [StreamParser](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/parser/StreamParser.java#L30-L75) exposes completed elements as input is consumed.

## Architecture

The parser's tree builder reads tokens and constructs nodes using HTML or XML rules. HTML tokenization and insertion modes are implementation state machines, not extension interfaces that applications need to implement (`src/main/java/org/jsoup/parser/TreeBuilder.java`, `src/main/java/org/jsoup/parser/Tokeniser.java`, and `src/main/java/org/jsoup/parser/HtmlTreeBuilderState.java`).

```plantuml
@startuml
class Parser
abstract class TreeBuilder
class HtmlTreeBuilder
class XmlTreeBuilder
class CharacterReader
class Tokeniser
class StreamParser
Parser --> TreeBuilder
TreeBuilder <|-- HtmlTreeBuilder
TreeBuilder <|-- XmlTreeBuilder
TreeBuilder --> CharacterReader
TreeBuilder --> Tokeniser
TreeBuilder --> Document
StreamParser --> Parser : configuration
StreamParser --> TreeBuilder : independent instance
@enduml
```

## API

| Signature or component | Parameters and return contract |
|---|---|
| `Parser.htmlParser()` / `xmlParser()` | Returns a parser for HTML or XML |
| `parseInput(String/Reader, String baseUri)` | Returns a complete document |
| `parseFragmentInput(String/Reader, Element context, String baseUri)` | Nullable context controls fragment parsing; returns nodes |
| `parseAttributes(String input)` | Parses attribute markup into attributes |
| `setTrackErrors(int maxErrors)` / `getErrors()` | Enables bounded error collection and returns the recorded list |
| `setTrackPosition(boolean)` | Enables node/attribute source tracking; returns this parser |
| `settings(ParseSettings)` | Sets tag/attribute case-preservation rules |
| `setMaxDepth(int)` | Sets the maximum element nesting depth |
| `tagSet(TagSet)` | Configures recognized tags and tag behavior |
| `newInstance()` / `clone()` | Creates a parser copy |
| ParseError / ParseErrorList | Error message, position, cursor location, and bounded collection |
| Tag / TagSet | Tag identity, namespace, options, template copies, and new-tag customizers |
| CharacterReader / TokenQueue | Lower-level character reading and selector-token utilities |
| HtmlTreeBuilder / XmlTreeBuilder | Concrete tree construction implementations |

These signatures come from [Parser.java:L98-L265](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/parser/Parser.java#L98-L265), [Parser.java:L272-L398](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/parser/Parser.java#L272-L398), and [TagSet.java:L26-L219](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/parser/TagSet.java#L26-L219). Keep lower-level reader and queue APIs separate from normal application parsing.

The progressive parser accepts string or reader input, document or fragment mode, and a base URI. Its `stream()` and `iterator()` emit children before their parents as elements close; `document()` remains partial until consumption finishes, while `complete()` and `completeFragment()` finish the input ([StreamParser.java:L77-L210](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/parser/StreamParser.java#L77-L210)).

Use `selectNext(String/Evaluator)` to advance to the next completed match, or `selectFirst(String/Evaluator)` to find the first matching element in the growing document. Both return null on no match; the corresponding `expect` variants throw an argument exception, and I/O-backed reads can fail ([StreamParser.java:L212-L323](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/parser/StreamParser.java#L212-L323)).

## Dependencies

Parsing constructs nodes and uses internal readers, source-position maps, and normalization helpers. Progressive selection additionally uses the selector package, so query semantics also apply during streaming ([StreamParser.java:L3-L11](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/parser/StreamParser.java#L3-L11)).

## Setup

Configure parser options before supplying input so that error and position metadata reflect the parse you need. For XML, explicitly choose the XML parser instead of relying on HTML's balancing rules ([Jsoup.java:L40-L66](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Jsoup.java#L40-L66)).

Use one progressive parser per concurrent input, and close it when stopping early. Removing processed elements can reduce retained DOM memory; streaming alone does not discard the tree for you ([StreamParser.java:L30-L57](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/parser/StreamParser.java#L30-L57)).

Do not evaluate sibling-final selectors such as `:last-child` or `:only-child` against an incomplete stream. Finish parsing first when correctness depends on knowing whether more siblings will arrive ([StreamParser.java:L53-L56](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/parser/StreamParser.java#L53-L56)).

## Examples

This loop extracts completed list items and removes them after use to limit retained content. It follows [StreamParser.selectNext](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/parser/StreamParser.java#L275-L323) and [Node.remove](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Node.java#L377-L384); place it in a method that handles or declares `IOException`.

```java
try (org.jsoup.parser.StreamParser stream = new org.jsoup.parser.StreamParser(
        org.jsoup.parser.Parser.htmlParser())) {
    stream.parse("<ul><li>One</li><li>Two</li></ul>", "");
    org.jsoup.nodes.Element item;
    while ((item = stream.selectNext("li")) != null) {
        System.out.println(item.text());
        item.remove();
    }
}
```

# 6. Selection and Traversal

## Overview

`org.jsoup.select` finds nodes and walks trees without requiring manual recursion. [Selector](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/select/Selector.java#L14-L38) handles CSS query entry points, and [Evaluator](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/select/Evaluator.java#L45-L98) represents a compiled matching rule.

## Architecture

Query parsing builds evaluators that collection and traversal helpers apply to a root element. The evaluator tree includes structural and logical combinations, so callers can compile once and query multiple documents ([Selector.java:L458-L468](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/select/Selector.java#L458-L468), `src/main/java/org/jsoup/select/CombiningEvaluator.java`).

```plantuml
@startuml
class Selector
class QueryParser
abstract class Evaluator
abstract class CombiningEvaluator
class Collector
class Elements
class Nodes
class NodeTraversor
interface NodeVisitor
interface NodeFilter
Selector --> QueryParser
QueryParser --> Evaluator
CombiningEvaluator --|> Evaluator
Selector --> Collector
Collector --> Evaluator
Collector --> Elements
Elements --|> Nodes
NodeTraversor --> NodeVisitor
NodeTraversor --> NodeFilter
@enduml
```

## API

| Signature or component | Inputs and result |
|---|---|
| `Element.select(String/Evaluator)` | Query or evaluator; returns matching elements |
| `Element.selectFirst(String/Evaluator)` | Returns the first match or null |
| `Element.expectFirst(String)` | Returns the first match or throws if absent |
| `Element.selectStream(String/Evaluator)` | Returns a lazy stream over the existing DOM |
| `Element.selectNodes(String/Evaluator[, Class<T>])` | Returns matching nodes, optionally filtered by node type |
| `Element.selectFirstNode(...)` / `expectFirstNode(...)` | Typed first-node lookup, nullable or exception-raising |
| `Selector.evaluatorOf(String css)` | Returns a compiled evaluator; invalid syntax raises a selector parse exception |
| `Selector.escapeCssIdentifier(String)` / `unescapeCssIdentifier(String)` | Escapes or decodes identifier syntax |
| `Evaluator.matches(Element root, Element element)` | Returns whether an element matches within the supplied root |
| `Collector` | Collects, streams, or finds first nodes/elements for an evaluator |
| `CombiningEvaluator` | AND/OR evaluator composition |
| `Elements` / `Nodes<T>` | Mutable result collections with DOM-aware operations |
| `NodeTraversor` / `NodeVisitor` | Walks a tree with entry/exit callbacks |
| `NodeFilter` | Controls continuation, child skipping, stopping, and removal |
| `QueryParser` | Parses selector expressions into evaluators |
| `EvaluatorInternals` | Cross-package implementation bridge, not the usual application entry point |

The element-side signatures are in [Element.java:L502-L726](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Element.java#L502-L726). Traversal/filter contracts live in [NodeVisitor.java:L26-L75](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/select/NodeVisitor.java#L26-L75), [NodeFilter.java:L25-L69](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/select/NodeFilter.java#L25-L69), and [NodeTraversor.java:L18-L174](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/select/NodeTraversor.java#L18-L174).

| Query family | Examples and purpose |
|---|---|
| Identity and attributes | `a[href]`, `#main`, `.entry`, `[lang|=en]`, `[data-sku=AbC i]` |
| Relationships | `article a`, `ul > li`, `h1 + p`, `h2 ~ p` |
| Logical structure | `:has(...)`, `:is(...)`, `:not(...)` |
| Child positions | `:first-child`, `:nth-child(2n+1)`, `:last-of-type` |
| Text and regex | `:contains(...)`, `:containsOwn(...)`, `:matches(...)`, `:matchesAttr(...)` |
| Non-element nodes | `::text` with node selection methods |

The selector syntax reference distinguishes one-based CSS child positions from zero-based jsoup index extensions. See [Selector.java:L40-L130](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/select/Selector.java#L40-L130) before mixing them in extraction rules.

Result collection mutation can affect the DOM: removing entries through DOM-aware operations is not equivalent to just forgetting a match. Use the explicit deselection methods when only changing the selection is intended ([Nodes.java:L187-L275](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/select/Nodes.java#L187-L275)).

## Dependencies

Selectors operate on nodes and use parser token utilities and regex helpers for query syntax. XPath selection follows a different integration path through the W3C DOM helper, described in [Integration Helpers](#8-integration-helpers) ([Element.java:L771-L808](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Element.java#L771-L808)).

## Setup

The current implementation reads `jsoup.queryMode` as `legacy`, `web`, or `check`, ignoring case. Its default is `legacy`; invalid values throw, and `check` returns legacy results while reporting differences from Web mode ([QueryMode.java:L3-L27](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/internal/QueryMode.java#L3-L27)).

Treat this property as a migration control for this source version rather than a permanent API guarantee. Review scope, case, and attribute-matching differences before changing it for an application ([Selector.java:L27-L29](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/select/Selector.java#L27-L29)).

## Examples

Compile a query when applying the same extraction rule repeatedly. This example uses the [compiled selector factory](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/select/Selector.java#L458-L468) and obtains node values without modifying the source tree.

```java
org.jsoup.select.Evaluator rule = org.jsoup.select.Selector.evaluatorOf("a[href]");
org.jsoup.nodes.Document doc = org.jsoup.Jsoup.parse(
    "<a href='/download'>Download</a>", "https://jsoup.org/");
for (org.jsoup.nodes.Element link : doc.select(rule)) {
    System.out.println(link.text() + " -> " + link.absUrl("href"));
}
```

# 7. HTML Safety

## Overview

`org.jsoup.safety` filters untrusted body HTML through an explicit allow-list. [Cleaner](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/safety/Cleaner.java#L23-L70) creates a new document without modifying its input, and [Safelist](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/safety/Safelist.java#L73-L246) defines permitted content.

## Architecture

Cleaning copies allowed nodes into a new shell and applies the configured policy. Validation reports whether content meets that policy, but does not replace normalization before storage or display ([Cleaner.java:L55-L132](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/safety/Cleaner.java#L55-L132)).

```plantuml
@startuml
start
:Parse body HTML into dirty document;
:Create clean document shell;
:Visit source body nodes;
if (Allowed by Safelist?) then (yes)
  :Copy permitted node and attributes;
  :Apply enforced attributes;
else (no)
  :Discard disallowed markup;
endif
:Serialize clean body HTML;
stop
@enduml
```

## API

| Signature or policy | Inputs and return contract |
|---|---|
| `new Cleaner(Safelist)` | Holds the supplied policy directly |
| `Cleaner.clean(Document)` | Returns a new clean document from source body content |
| `Cleaner.isValid(Document)` | Tests allowed body content and absence of head content |
| `Cleaner.isValidBodyHtml(String)` | Tests a body fragment and recorded parse errors |
| `Safelist.none()` | Allows text without element markup |
| `Safelist.simpleText()` | Allows limited simple text formatting |
| `Safelist.basic()` / `basicWithImages()` / `relaxed()` | Progressively broader built-in body-content policies |
| `addTags` / `removeTags` | Changes permitted element names |
| `addAttributes` / `removeAttributes` | Changes permitted attributes for a tag |
| `addProtocols` / `removeProtocols` | Changes allowed URL protocols for a tag/attribute |
| `addEnforcedAttribute` / `removeEnforcedAttribute` | Controls attributes inserted by the policy |
| `preserveRelativeLinks(boolean)` | Controls whether output retains relative link forms |
| `Jsoup.clean(String[, String], Safelist[, OutputSettings])` | Returns normalized, filtered body HTML |
| `Jsoup.isValid(String, Safelist)` | Returns validation status without returning cleaned markup |

Policy customization is implemented in [Safelist.java:L254-L552](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/safety/Safelist.java#L254-L552). The facade's cleaning and validation contracts are in [Jsoup.java:L335-L436](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Jsoup.java#L335-L436).

## Dependencies

Cleaning uses nodes, parser fragment handling, and traversal callbacks. Protocol checks and base-URI resolution are part of the policy evaluation, so a base URI matters when accepting relative links ([Cleaner.java:L3-L21](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/safety/Cleaner.java#L3-L21), [Jsoup.java:L335-L369](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Jsoup.java#L335-L369)).

## Setup

Configure a safelist before sharing a cleaner across threads, and do not mutate the policy during concurrent use. Copy the safelist to make a variant because the cleaner retains the supplied policy directly ([Cleaner.java:L38-L40](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/safety/Cleaner.java#L38-L40)).

Always use cleaned output even if validation succeeds, because enforced attributes and normalized parsing still matter. Output remains HTML even with a text-only policy; use the cleaned document's text methods when plain text is required ([Jsoup.java:L357-L379](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Jsoup.java#L357-L379), [Jsoup.java:L413-L420](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Jsoup.java#L413-L420)).

## Examples

Clean a body fragment before reusing it as HTML. This example follows the [cleaning facade](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Jsoup.java#L335-L355) and avoids relying on a validation boolean as the saved result.

```java
String input = "<p>Hello <b>reader</b><script>alert(1)</script></p>";
org.jsoup.safety.Safelist policy = org.jsoup.safety.Safelist.basic();
String normalized = org.jsoup.Jsoup.clean(input, "https://jsoup.org/", policy);
org.jsoup.nodes.Document safe = org.jsoup.Jsoup.parseBodyFragment(normalized);
System.out.println(normalized);
System.out.println(safe.text());
```

# 8. Integration Helpers

## Overview

`org.jsoup.helper` connects the DOM API to HTTP, streams/files, W3C DOM, XPath, validation, and regex engines. [W3CDom](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/helper/W3CDom.java#L55-L105) is the conversion entry point; ordinary HTTP users should prefer the facade rather than constructing transport internals.

## Architecture

The Java 8 base contains the connection implementation and URLConnection executor, while the Java 11 overlay supplies an HttpClient executor. Dispatch attempts to load the latter and falls back when it is unavailable, disabled, incompatible with a custom socket factory, or used with a SOCKS proxy ([RequestDispatch.java:L12-L51](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/helper/RequestDispatch.java#L12-L51)).

```plantuml
@startuml
class HttpConnection
class RequestDispatch
abstract class RequestExecutor
class UrlConnectionExecutor
class HttpClientExecutor
class DataUtil
class W3CDom
HttpConnection --> RequestDispatch
RequestDispatch --> RequestExecutor
RequestExecutor <|-- UrlConnectionExecutor
RequestExecutor <|-- HttpClientExecutor
HttpConnection --> DataUtil
DataUtil --> Parser
W3CDom --> "jsoup DOM"
W3CDom --> "W3C DOM / XPath"
@enduml
```

## API

| Public helper | Purpose and representative contract |
|---|---|
| `DataUtil.load(File/Path/InputStream, ...)` | Reads a source with charset/base/parser options and returns a document |
| `DataUtil.streamParser(Path, Charset, String, Parser)` | Returns a progressive parser for a file, with nullable charset detection |
| `DataUtil.readToByteBuffer(InputStream, int)` | Returns bytes subject to a maximum size |
| `W3CDom.convert(jsoup Document)` | Returns a W3C document |
| `W3CDom.fromJsoup(Document/Element)` | Converts with an instance's namespace settings |
| `W3CDom.selectXpath(String, Document/Node)` | Returns W3C node-list matches |
| `W3CDom.sourceNodes(NodeList, Class<T>)` | Maps selected W3C nodes back to jsoup node types |
| `W3CDom.asString(...)` | Serializes W3C DOM with optional output properties |
| `Validate` / `ValidationException` | Argument and invariant checks with validation failures |
| `RequestAuthenticator` | Supplies request authentication through the connection contract |
| `HttpConnection` | Implements connection/request/response and key/value handling |
| `Regex.compile(String)` | Returns a regex abstraction, raising validation failure on invalid syntax |
| `Regex.fromPattern(Pattern)` | Wraps a JDK pattern without switching its engine |
| `Regex.usingRe2j()` | Reports whether optional re2j is available and enabled |

The conversion API is in [W3CDom.java:L187-L337](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/helper/W3CDom.java#L187-L337), file/stream methods in [DataUtil.java:L57-L194](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/helper/DataUtil.java#L57-L194), and regex behavior in [Regex.java:L10-L58](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/helper/Regex.java#L10-L58). URL builders, cookie helpers, authentication shims, and executor classes support these APIs rather than forming application extension plugins.

## Dependencies

W3C integration depends on Java XML APIs, and the module declares `java.xml` transitively. Java 11 HTTP and JSpecify are static module requirements; the base and overlay packaging preserve the separate runtime paths ([module-info.java:L1-L12](https://github.com/jhy/jsoup/blob/HEAD/src/main/java11/module-info.java#L1-L12), [pom.xml:L500-L513](https://github.com/jhy/jsoup/blob/HEAD/pom.xml#L500-L513)).

## Setup

Set `-Djsoup.useHttpClient=false` to force the URLConnection transport. Set `-Djsoup.useRe2j=false` to disable optional re2j; when available and enabled, the regex abstraction selects it for compiled string expressions ([RequestDispatch.java:L33-L50](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/helper/RequestDispatch.java#L33-L50), [Regex.java:L28-L62](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/helper/Regex.java#L28-L62)).

Explicit JDK pattern instances keep JDK matching semantics, so engine changes do not rewrite an existing pattern. Review regex compatibility before adding re2j to an application that relies on JDK-specific expressions ([Regex.java:L47-L58](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/helper/Regex.java#L47-L58)).

## Examples

Use the element XPath API when the desired result should remain in jsoup's node model. It delegates through the [W3C bridge](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Element.java#L771-L808), avoiding manual conversion for this common case.

```java
org.jsoup.nodes.Document doc = org.jsoup.Jsoup.parse(
    "<article><h1>Title</h1><p>Body</p></article>");
org.jsoup.select.Elements headings = doc.selectXpath("//article/h1");
for (org.jsoup.nodes.Element heading : headings) {
    System.out.println(heading.text());
}
```

# 9. Internal Utilities

## Overview

`org.jsoup.internal` shares implementation machinery across production packages. A public declaration here permits cross-package use inside jsoup; it does not make the class a supported application API, and the module descriptor does not export the package ([SharedConstants.java:L3-L7](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/internal/SharedConstants.java#L3-L7), [module-info.java:L1-L12](https://github.com/jhy/jsoup/blob/HEAD/src/main/java11/module-info.java#L1-L12)).

## Architecture

Internal utilities support I/O limits, character handling, source coordinates, and matching consistency. Keeping these helpers separate lets nodes, parser, and selectors share behavior without exposing their storage choices as stable user contracts (`src/main/java/org/jsoup/internal/package-info.java`).

```plantuml
@startuml
package "org.jsoup.internal" {
  class StringUtil
  class ControllableInputStream
  class LineMap
  class NamespaceBindings
  class CssMatching
  class LegacyMatching
  enum QueryMode
  class SharedConstants
}
"org.jsoup.parser" ..> LineMap
"org.jsoup.nodes" ..> StringUtil
"org.jsoup.select" ..> CssMatching
"org.jsoup.select" ..> LegacyMatching
"org.jsoup.select" ..> QueryMode
"org.jsoup.helper" ..> ControllableInputStream
QueryMode ..> SharedConstants
@enduml
```

## API

| Internal component family | Responsibility, not an application integration contract |
|---|---|
| `StringUtil` / `Normalizer` | String joining, whitespace, URL resolution, and normalization |
| `ControllableInputStream` / `SimpleBufferedInput` / `SimpleStreamReader` | Controlled and buffered input consumption |
| `SoftPool` | Reusable object pooling |
| `LineMap` | Source offset to line/column mapping |
| `NamespaceBindings` | Namespace binding support |
| `CssMatching` / `LegacyMatching` | Web and legacy matching behavior |
| `QueryMode` | Migration-mode selection and validation |
| `QuietAppendable` | Internal append operations for serialization |
| `SharedConstants` | Property keys, metadata keys, and shared values |

The source inventory for this package is under `src/main/java/org/jsoup/internal`. Representative implementation signatures are [StringUtil.java:L19-L65](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/internal/StringUtil.java#L19-L65), [LineMap.java:L8-L58](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/internal/LineMap.java#L8-L58), and [QueryMode.java:L9-L27](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/internal/QueryMode.java#L9-L27).

## Dependencies

The internal package is consumed by parsing, selection, nodes, and HTTP helpers rather than deployed independently. It does not define a server, database, or separate runtime service; its state is library implementation state.

## Setup

No separate installation step is required for these implementation classes. The supported configuration surface discussed in this guide is the documented property behavior for query mode, HTTP transport, and optional regex selection; the keys are centralized in [SharedConstants.java:L18-L24](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/internal/SharedConstants.java#L18-L24).

## Examples

Prefer public parser/DOM operations instead of calling internal position helpers. This example enables [source tracking](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/parser/Parser.java#L182-L200) and checks the returned [range](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Range.java#L51-L87) before reading its offset.

```java
org.jsoup.parser.Parser parser = org.jsoup.parser.Parser.htmlParser()
    .setTrackPosition(true);
org.jsoup.nodes.Document doc = parser.parseInput("<p>Tracked</p>", "");
org.jsoup.nodes.Range range = doc.expectFirst("p").sourceRange();
if (range.isTracked()) {
    System.out.println(range.startPos());
}
```

# 10. Example Applications

## Overview

`org.jsoup.examples` demonstrates complete command-line workflows rather than production framework integrations. The package includes [HtmlToPlainText](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/examples/HtmlToPlainText.java#L1-L65), [ListLinks](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/examples/ListLinks.java#L1-L65), and [Wikipedia](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/examples/Wikipedia.java#L1-L60).

## Architecture

The example programs combine the same facade, DOM, selector, and traversal APIs exposed to applications. Maven excludes them from the ordinary JAR and source JAR, then builds an examples-classifier JAR with a plain-text converter main class ([pom.xml:L181-L246](https://github.com/jhy/jsoup/blob/HEAD/pom.xml#L181-L246)).

```plantuml
@startuml
class HtmlToPlainText
class ListLinks
class Wikipedia
HtmlToPlainText ..> Jsoup
HtmlToPlainText ..> NodeTraversor
ListLinks ..> Jsoup
ListLinks ..> Elements
Wikipedia ..> Jsoup
Wikipedia ..> Element
@enduml
```

## API

| Entry point | Demonstrated workflow |
|---|---|
| `HtmlToPlainText.main(String[] args)` | Fetches a URL and formats DOM content as plain text, with optional selector |
| `HtmlToPlainText.getPlainText(Element)` | Produces formatted text using a traversal visitor |
| `ListLinks.main(String[] args)` | Lists links, media, and imports from a supplied URL |
| `Wikipedia.main(String[] args)` | Fetches and extracts content from Wikipedia |

Use these files as small integration examples rather than a supported CLI subsystem. The code supplies its own argument checks and output behavior; it does not define a plugin system or configuration service.

## Dependencies

Examples depend on jsoup production packages and Java standard APIs. The examples artifact's manifest points at the plain-text converter, while the main library artifact intentionally excludes the examples package ([pom.xml:L215-L246](https://github.com/jhy/jsoup/blob/HEAD/pom.xml#L215-L246)).

## Setup

Build the package phase to produce the examples classifier artifact. The version-dependent artifact name follows the POM's current version, and network examples need access to their target URLs ([pom.xml:L6-L8](https://github.com/jhy/jsoup/blob/HEAD/pom.xml#L6-L8), [pom.xml:L228-L245](https://github.com/jhy/jsoup/blob/HEAD/pom.xml#L228-L245)).

## Examples

Run the examples JAR's default main class to convert a page to plain text. The first command builds the artifact, and the second exercises the [main class configured by Maven](https://github.com/jhy/jsoup/blob/HEAD/pom.xml#L228-L245).

```shell
mvn package
java -jar target/jsoup-1.24.2-SNAPSHOT-examples.jar https://jsoup.org/
```

# 11. Development and Troubleshooting

The source tree separates baseline production code, Java 11 additions, tests, and fixtures. The following map highlights paths relevant to extending or diagnosing the library rather than reproducing every generated artifact.

| Path | Developer purpose |
|---|---|
| `src/main/java` | Baseline production packages and examples |
| `src/main/java11` | Module descriptor, HTTP client executor, authentication overlay |
| `src/test/java` | Unit and integration tests |
| `src/test/java11` | Java 11-specific tests added by the multi-release profile |
| `src/test/resources` | Input documents and test resources |
| `.github/workflows/build.yml` | Build/verify matrix |
| `.github/workflows/codeql.yml` | Code scanning workflow |
| `.github/workflows/cifuzz.yml` | Fuzzing workflow |
| `pom.xml` | Dependencies, compilation, testing, packaging, compatibility and publishing |
| `SECURITY.md` | Security support and private reporting policy |
| `LICENSE` | MIT license |

The multi-release build compiles Java 8 package metadata and baseline classes, then adds Java 11 overlay classes when that profile is active. It marks the JAR as multi-release and writes OSGi metadata; the overlay is not a second independent Maven module ([pom.xml:L39-L46](https://github.com/jhy/jsoup/blob/HEAD/pom.xml#L39-L46), [pom.xml:L199-L270](https://github.com/jhy/jsoup/blob/HEAD/pom.xml#L199-L270)).

Use the test phase for unit tests and verify for the lifecycle that includes integration checks. The POM configures Surefire, Failsafe, Java 8/Android API checks, and japicmp compatibility checking against version 1.23.2 ([pom.xml:L90-L158](https://github.com/jhy/jsoup/blob/HEAD/pom.xml#L90-L158), [pom.xml:L281-L365](https://github.com/jhy/jsoup/blob/HEAD/pom.xml#L281-L365)).

The CI workflow tests JDK 8, 17, and 25 on Linux, Windows, and macOS. It explicitly runs compile and verify, providing a useful model for local validation without implying those checks were executed during documentation generation ([build.yml:L6-L31](https://github.com/jhy/jsoup/blob/HEAD/.github/workflows/build.yml#L6-L31)).

To focus on progressive parser regressions, run the named test below; to include long-running integration cases, use the configured profile. These commands are based on `src/test/java/org/jsoup/parser/StreamParserTest.java` and [pom.xml:L559-L564](https://github.com/jhy/jsoup/blob/HEAD/pom.xml#L559-L564).

```shell
mvn -Dtest=StreamParserTest test
mvn -Plong-running verify
```

| Symptom | Diagnosis and action | Source |
|---|---|---|
| No query result | Handle null or use an expected-match operation when absence is an error | [Element.java:L575-L619](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Element.java#L575-L619) |
| Relative URL is empty or unresolved | Supply the input's base URI and inspect the attribute | [Node.java:L237-L266](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/nodes/Node.java#L237-L266) |
| Fetch is incomplete | Review maximum body size and response truncation before extraction | [Connection.java:L161-L176](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Connection.java#L161-L176) |
| Timeout or I/O failure | Handle the exception and set an application-appropriate timeout | [Jsoup.java:L313-L332](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/Jsoup.java#L313-L332) |
| Streaming memory remains high | Remove processed nodes; progressive parsing retains a DOM unless the caller releases content | [StreamParser.java:L30-L36](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/parser/StreamParser.java#L30-L36) |
| Streaming last-child match is wrong | Complete the parse before sibling-final evaluation | [StreamParser.java:L53-L56](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/parser/StreamParser.java#L53-L56) |
| Selector behavior changes | Check query migration mode, scope, case, and attribute semantics | [QueryMode.java:L3-L27](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/internal/QueryMode.java#L3-L27) |
| Regex behavior changes | Check optional re2j presence and property selection | [Regex.java:L10-L58](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/helper/Regex.java#L10-L58) |
| Cleaning removes useful content | Review the chosen safelist, protocols, and base URI; customize deliberately | [Safelist.java:L254-L552](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/safety/Safelist.java#L254-L552) |
| Build profile does not compile expected sources | Use JDK 8 or JDK 11+ and inspect the active profile | [pom.xml:L392-L531](https://github.com/jhy/jsoup/blob/HEAD/pom.xml#L392-L531) |

For repeated selection, reuse a compiled evaluator; for very large input, consider progressive parsing with node removal. Avoid enabling diagnostics such as source tracking or error collection unless their metadata is needed ([StreamParser.java:L240-L248](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/parser/StreamParser.java#L240-L248), [Parser.java:L155-L200](https://github.com/jhy/jsoup/blob/HEAD/src/main/java/org/jsoup/parser/Parser.java#L155-L200)).

Security fixes are not back-ported, and the security policy asks users to keep up with releases. Report suspected vulnerabilities privately through the project's security advisories or `security@jsoup.org`, including reproduction steps; custom safelist risks and application trust-boundary mistakes are outside the library's stated security guarantee ([SECURITY.md:L3-L25](https://github.com/jhy/jsoup/blob/HEAD/SECURITY.md#L3-L25)).

The project uses the MIT license, which is also included in packaged metadata. Consult `LICENSE` and [pom.xml:L376-L388](https://github.com/jhy/jsoup/blob/HEAD/pom.xml#L376-L388) when redistributing artifacts.
