# jsoup Developer Guide

## Table of Contents

- [1. Project Overview](#1-project-overview)
- [2. Getting Started](#2-getting-started)
- [3. Core API and HTTP](#3-core-api-and-http): [Overview](#overview), [Architecture](#architecture), [API](#api), [Dependencies](#dependencies), [Setup](#setup), [Examples](#examples)
- [4. Parsing and Streaming](#4-parsing-and-streaming): [Overview](#overview-1), [Architecture](#architecture-1), [API](#api-1), [Dependencies](#dependencies-1), [Setup](#setup-1), [Examples](#examples-1)
- [5. DOM and Serialization](#5-dom-and-serialization): [Overview](#overview-2), [Architecture](#architecture-2), [API](#api-2), [Dependencies](#dependencies-2), [Setup](#setup-2), [Examples](#examples-2)
- [6. Selection and Traversal](#6-selection-and-traversal): [Overview](#overview-3), [Architecture](#architecture-3), [API](#api-3), [Dependencies](#dependencies-3), [Setup](#setup-3), [Examples](#examples-3)
- [7. HTML Safety](#7-html-safety): [Overview](#overview-4), [Architecture](#architecture-4), [API](#api-4), [Dependencies](#dependencies-4), [Setup](#setup-4), [Examples](#examples-4)
- [8. Helper Integrations](#8-helper-integrations): [Overview](#overview-5), [Architecture](#architecture-5), [API](#api-5), [Dependencies](#dependencies-5), [Setup](#setup-5), [Examples](#examples-5)
- [9. Internal Infrastructure](#9-internal-infrastructure): [Overview](#overview-6), [Architecture](#architecture-6), [API](#api-6), [Dependencies](#dependencies-6), [Setup](#setup-6), [Examples](#examples-6)
- [10. Executable Examples](#10-executable-examples): [Overview](#overview-7), [Architecture](#architecture-7), [API](#api-7), [Dependencies](#dependencies-7), [Setup](#setup-7), [Examples](#examples-7)
- [11. Build and Maintenance](#11-build-and-maintenance)
- [12. Troubleshooting and Reference](#12-troubleshooting-and-reference)

# 1. Project Overview

jsoup is a Java library for fetching, parsing, querying, changing, and cleaning real-world HTML and XML. This checkout declares `org.jsoup:jsoup:1.24.2-SNAPSHOT`, so treat the guide as documentation for this source tree rather than a released-version promise ([pom.xml:4–10](../pom.xml#L4-L10)).

The library exposes an in-process DOM API rather than a server or application framework. Start with the [Jsoup facade](../src/main/java/org/jsoup/Jsoup.java#L20-L37), then use the returned document to select or change content.

| Source area | Responsibility |
|---|---|
| `src/main/java/org/jsoup` | Public facade, HTTP contracts, progress, and exceptions |
| `src/main/java/org/jsoup/parser` | Tokenization, HTML/XML tree building, incremental parsing |
| `src/main/java/org/jsoup/nodes` | DOM data model, mutation, attributes, serialization |
| `src/main/java/org/jsoup/select` | CSS queries, evaluators, collections, traversal |
| `src/main/java/org/jsoup/safety` | Allow-list-based HTML cleaning |
| `src/main/java/org/jsoup/helper` | HTTP implementation, input decoding, XPath/W3C integration |
| `src/main/java/org/jsoup/internal` | Unsupported shared implementation utilities |
| `src/main/java/org/jsoup/examples` | Small command-line usage examples |
| `src/main/java11` | Java 11 HTTP transport and module metadata |
| `src/test/java`, `src/test/java11`, `src/test/resources` | Tests, overlay tests, and fixture data |
| `.github`, `pom.xml` | CI, contribution policy, and Maven configuration |

This package map follows the [extracted production declarations](tmp/source_api.json), with Java 11 exports defined in [module-info.java:1–12](../src/main/java11/module-info.java#L1-L12). The Maven build produces a Java 8 base and adds a Java 11 overlay when built on JDK 11 or later ([pom.xml:392–531](../pom.xml#L392-L531)).

```plantuml
@startuml
actor Application
Application --> Jsoup
Jsoup --> HttpConnection : HTTP input
Jsoup --> Parser : string input
HttpConnection --> DataUtil : decode response
DataUtil --> Parser
Parser --> Document : build tree
Document --> Selector : query
Cleaner --> Document : copy allowed content
Cleaner --> Safelist : policy
Application --> Cleaner : untrusted HTML
@enduml
```

Parsing creates a mutable tree; selection returns references to nodes in that tree. Cleaning instead creates a separate document, so use its output rather than the original untrusted input ([Element.java:525–539](../src/main/java/org/jsoup/nodes/Element.java#L525-L539), [Cleaner.java:55–69](../src/main/java/org/jsoup/safety/Cleaner.java#L55-L69)).

# 2. Getting Started

Use Maven with JDK 8 or JDK 11+, matching the activated compiler profiles. For a build that includes the Java 11 transport, use JDK 11+; the POM does not define a compiler profile for JDK 9 or 10 ([pom.xml:392–531](../pom.xml#L392-L531)).

Run these commands from the repository root to compile, test, verify, and install the local snapshot. Installation makes this checkout's snapshot available to another local Maven project ([pom.xml:47–88](../pom.xml#L47-L88), [pom.xml:281–365](../pom.xml#L281-L365)).

```shell
mvn compile
mvn test
mvn verify
mvn install
```

Add these coordinates to a consuming project's dependencies after installing locally. The version comes from this checkout; this guide does not assume the snapshot is published to a remote repository ([pom.xml:6–8](../pom.xml#L6-L8)).

```xml
<dependency>
  <groupId>org.jsoup</groupId>
  <artifactId>jsoup</artifactId>
  <version>1.24.2-SNAPSHOT</version>
</dependency>
```

The following complete program parses local text, finds links, and resolves a relative URL without a network request. It uses [Jsoup.parse(String, String)](../src/main/java/org/jsoup/Jsoup.java#L28-L38), [Element.select(String)](../src/main/java/org/jsoup/nodes/Element.java#L525-L530), and [Node.absUrl(String)](../src/main/java/org/jsoup/nodes/Node.java#L240-L264).

```java
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import org.jsoup.nodes.Element;

public class ReadLinks {
    public static void main(String[] args) {
        Document doc = Jsoup.parse(
            "<a href='/guide'>Read the guide</a>", "https://jsoup.org/");
        for (Element link : doc.select("a[href]")) {
            System.out.println(link.text() + ": " + link.absUrl("href"));
        }
    }
}
```

# 3. Core API and HTTP

## Overview

The `org.jsoup` package provides the stable entry point and HTTP interfaces. Use [Jsoup](../src/main/java/org/jsoup/Jsoup.java#L20-L25) for parsing and cleaning, and [Connection](../src/main/java/org/jsoup/Connection.java#L17-L48) when you need request settings or response metadata.

## Architecture

The facade delegates HTTP work to [HttpConnection](../src/main/java/org/jsoup/helper/HttpConnection.java#L60-L95), in `org.jsoup.helper`. A session retains defaults and cookies, while each new request has its own execution state ([Jsoup.java:98–123](../src/main/java/org/jsoup/Jsoup.java#L98-L123)).

```plantuml
@startuml
participant Application
participant Jsoup
participant HttpConnection
participant RequestDispatch
participant RequestExecutor
Application -> Jsoup : newSession()
Jsoup --> Application : Connection session
Application -> HttpConnection : newRequest(url).get()
HttpConnection -> RequestDispatch : choose transport
RequestDispatch --> HttpConnection : RequestExecutor
HttpConnection -> RequestExecutor : execute()
HttpConnection --> Application : Document
@enduml
```

[RequestDispatch](../src/main/java/org/jsoup/helper/RequestDispatch.java#L12-L51) selects the Java 11 HTTP client when available and enabled. A custom socket factory, a SOCKS proxy, or an unavailable client implementation causes the URL-connection path to be used.

## API

| Signature or API family | Parameters and result |
|---|---|
| [`Jsoup.parse(String html, String baseUri)`](../src/main/java/org/jsoup/Jsoup.java#L28-L38) | Parse HTML; return a balanced document; base URI resolves relative links |
| [`Jsoup.parse(String html, String baseUri, Parser parser)`](../src/main/java/org/jsoup/Jsoup.java#L40-L52) | Select an explicit parser; return its document |
| [`Jsoup.parse(File/Path, charsetName, baseUri[, parser])`](../src/main/java/org/jsoup/Jsoup.java#L125-L253) | Read a local file; nullable charset enables detection; throws `IOException` |
| [`Jsoup.parse(InputStream, charsetName, baseUri[, parser])`](../src/main/java/org/jsoup/Jsoup.java#L255-L285) | Decode and parse stream input; return a document |
| [`Jsoup.parseBodyFragment(String bodyHtml[, String baseUri])`](../src/main/java/org/jsoup/Jsoup.java#L287-L310) | Parse body content into a document shell |
| [`Jsoup.connect(String url)`](../src/main/java/org/jsoup/Jsoup.java#L81-L96) | Create an HTTP/HTTPS connection |
| [`Jsoup.newSession()`](../src/main/java/org/jsoup/Jsoup.java#L98-L123) | Create reusable session defaults and cookie state |
| [`Connection.newRequest()` and URL overloads](../src/main/java/org/jsoup/Connection.java#L79-L109) | Create independent requests from session configuration |
| [`Connection.get()`, `post()`, `execute()`](../src/main/java/org/jsoup/Connection.java#L456-L486) | GET/POST return documents; execute returns response metadata and body access |
| [`Connection.Response`](../src/main/java/org/jsoup/Connection.java#L911-L1041) | Status, charset, content type, parse, body, bytes, streaming, and truncation checks |

Configure headers, cookies, proxies, authentication, form data, uploads, string bodies, or stream bodies through the [Connection setters](../src/main/java/org/jsoup/Connection.java#L111-L453). [Progress](../src/main/java/org/jsoup/Progress.java#L1-L18) supplies the callback contract used by [onResponseProgress](../src/main/java/org/jsoup/Connection.java#L515-L525) to observe downloads.

## Dependencies

HTTP relies on the helper transport and decoding code; parsing returns the nodes package's document model. [HttpStatusException](../src/main/java/org/jsoup/HttpStatusException.java#L1-L25) and [UnsupportedMimeTypeException](../src/main/java/org/jsoup/UnsupportedMimeTypeException.java#L1-L30) identify status and content-type failures, while [SerializationException](../src/main/java/org/jsoup/SerializationException.java#L1-L43) represents serialization I/O failures.

## Setup

Requests default to a 30,000 ms timeout, a 2 MiB maximum body, and enabled redirects ([HttpConnection.java:633–645](../src/main/java/org/jsoup/helper/HttpConnection.java#L633-L645)). Use [timeout(int)](../src/main/java/org/jsoup/Connection.java#L148-L160) and [maxBodySize(int)](../src/main/java/org/jsoup/Connection.java#L162-L171) to set explicit limits; zero disables the respective limit.

Set `-Djsoup.useHttpClient=false` to force the URL-connection transport. No mandatory environment variable is defined for this path; the dispatch reads a JVM system property ([RequestDispatch.java:33–50](../src/main/java/org/jsoup/helper/RequestDispatch.java#L33-L50)).

## Examples

Reuse a session to keep common settings without sharing an executing request between threads. This method needs imports for the [Connection contract](../src/main/java/org/jsoup/Connection.java#L47-L48), [Jsoup](../src/main/java/org/jsoup/Jsoup.java#L98-L123), the [document model](../src/main/java/org/jsoup/nodes/Document.java#L26-L26), and `java.io.IOException`.

```java
public static String fetchTitle(String url) throws IOException {
    Connection session = Jsoup.newSession()
        .userAgent("ExampleReader")
        .timeout(15000)
        .maxBodySize(1024 * 1024);
    Document page = session.newRequest(url).get();
    return page.title();
}
```

# 4. Parsing and Streaming

## Overview

The `org.jsoup.parser` package turns character input into nodes and controls HTML versus XML behavior. [Parser.htmlParser()](../src/main/java/org/jsoup/parser/Parser.java#L382-L389) normalizes HTML structure, while [Parser.xmlParser()](../src/main/java/org/jsoup/parser/Parser.java#L391-L398) builds a simpler tree without HTML tag semantics.

## Architecture

[CharacterReader](../src/main/java/org/jsoup/parser/CharacterReader.java#L1-L50) buffers character input for tokenization, and [HtmlTreeBuilder](../src/main/java/org/jsoup/parser/HtmlTreeBuilder.java#L1-L65) or [XmlTreeBuilder](../src/main/java/org/jsoup/parser/XmlTreeBuilder.java#L1-L55) turns tokens into nodes. [StreamParser](../src/main/java/org/jsoup/parser/StreamParser.java#L30-L59) exposes completed elements incrementally so callers can process large inputs without retaining every node.

```plantuml
@startuml
class Parser
abstract class TreeBuilder
class HtmlTreeBuilder
class XmlTreeBuilder
class StreamParser
class Document
Parser *-- TreeBuilder
TreeBuilder <|-- HtmlTreeBuilder
TreeBuilder <|-- XmlTreeBuilder
StreamParser --> Parser : configuration
StreamParser --> TreeBuilder : independent builder
TreeBuilder --> Document : produces
@enduml
```

## API

| Signature | Parameters and result |
|---|---|
| [`Parser.parseInput(String/Reader input, String baseUri)`](../src/main/java/org/jsoup/parser/Parser.java#L70-L96) | Parse a full document; reader failures can surface as unchecked I/O errors |
| [`Parser.parseFragmentInput(String/Reader fragment, Element context, String baseUri)`](../src/main/java/org/jsoup/parser/Parser.java#L116-L144) | Return a node list using nullable context for fragment rules |
| [`Parser.parseAttributes(String input)`](../src/main/java/org/jsoup/parser/Parser.java#L98-L114) | Parse standalone attribute text into attributes |
| [`Parser.setTrackErrors(int maxErrors)` / `getErrors()`](../src/main/java/org/jsoup/parser/Parser.java#L155-L180) | Set bounded diagnostics; return the last parse's error list |
| [`Parser.setTrackPosition(boolean)`](../src/main/java/org/jsoup/parser/Parser.java#L182-L200) | Enable source ranges on parsed nodes |
| [`Parser.settings(ParseSettings)` / `tagSet(TagSet)`](../src/main/java/org/jsoup/parser/Parser.java#L202-L265) | Configure case handling and custom tag behavior |
| [`Parser.newInstance()`](../src/main/java/org/jsoup/parser/Parser.java#L47-L53) | Copy configuration for independent concurrent use |
| [`StreamParser.parse(Reader/String, String baseUri)`](../src/main/java/org/jsoup/parser/StreamParser.java#L77-L99) | Initialize a lazy parse; return the streaming parser |
| [`StreamParser.selectNext(String query)`](../src/main/java/org/jsoup/parser/StreamParser.java#L275-L285) | Advance to the next completed match, or return null |
| [`StreamParser.complete()` / `close()`](../src/main/java/org/jsoup/parser/StreamParser.java#L168-L198) | Finish and return the document, or release reader/parser resources |

[ParseError](../src/main/java/org/jsoup/parser/ParseError.java#L1-L40) records parse diagnostics, and [ParseErrorList](../src/main/java/org/jsoup/parser/ParseErrorList.java#L1-L50) bounds their storage. [ParseSettings](../src/main/java/org/jsoup/parser/ParseSettings.java#L1-L55), [Tag](../src/main/java/org/jsoup/parser/Tag.java#L1-L60), and [TagSet](../src/main/java/org/jsoup/parser/TagSet.java#L13-L54) control name handling and tag metadata; [TokenQueue](../src/main/java/org/jsoup/parser/TokenQueue.java#L1-L50) supports token-oriented string consumption.

## Dependencies

Parsing consumes readers, validation helpers, and internal utilities, then creates the nodes package's DOM. Streaming also uses selector evaluators to match emitted elements ([StreamParser.java:3–27](../src/main/java/org/jsoup/parser/StreamParser.java#L3-L27)).

## Setup

Error and position tracking are opt-in, and [setMaxDepth(int)](../src/main/java/org/jsoup/parser/Parser.java#L220-L239) limits the open-element stack with a documented default of 512. A parser instance serializes concurrent parse calls; use configuration copies for parallel work ([Parser.java:15–20](../src/main/java/org/jsoup/parser/Parser.java#L15-L20)).

Streaming emits children before their parents and does not automatically discard emitted nodes. Remove processed nodes to conserve memory, and finish the parse before using selectors that require knowledge of all later siblings ([StreamParser.java:30–57](../src/main/java/org/jsoup/parser/StreamParser.java#L30-L57)).

## Examples

Process article elements as they close, then remove each processed subtree so the document need not retain it. This method uses [StreamParser.selectNext](../src/main/java/org/jsoup/parser/StreamParser.java#L275-L285) and [Node.remove](../src/main/java/org/jsoup/nodes/Node.java#L373-L384), with imports for `Reader`, `IOException`, and the linked parser and element types.

```java
public static void readArticles(Reader input) throws IOException {
    try (StreamParser parser = new StreamParser(Parser.htmlParser())) {
        parser.parse(input, "https://jsoup.org/");
        Element article;
        while ((article = parser.selectNext("article")) != null) {
            System.out.println(article.text());
            article.remove();
        }
    }
}
```

# 5. DOM and Serialization

## Overview

The `org.jsoup.nodes` package holds the mutable document tree used across parsing, selection, and cleaning. Use [Node](../src/main/java/org/jsoup/nodes/Node.java#L20-L26) for generic tree operations, [Element](../src/main/java/org/jsoup/nodes/Element.java#L43-L56) for tags, and [Document](../src/main/java/org/jsoup/nodes/Document.java#L17-L26) for whole-document settings.

## Architecture

Elements contain nodes and attributes; documents specialize elements to expose head, body, title, and output settings. [FormElement](../src/main/java/org/jsoup/nodes/FormElement.java#L15-L42) adds form-control collection and submission support.

```plantuml
@startuml
abstract class Node
class Element
class Document
class FormElement
class TextNode
class Attributes
Node <|-- Element
Element <|-- Document
Element <|-- FormElement
Node <|-- TextNode
Element "1" o-- "0..*" Node : children
Element "1" o-- "1" Attributes
@enduml
```

The leaf types cover [TextNode](../src/main/java/org/jsoup/nodes/TextNode.java#L1-L45), [DataNode](../src/main/java/org/jsoup/nodes/DataNode.java#L1-L40), [CDataNode](../src/main/java/org/jsoup/nodes/CDataNode.java#L1-L35), and [Comment](../src/main/java/org/jsoup/nodes/Comment.java#L1-L40). XML and document metadata use [XmlDeclaration](../src/main/java/org/jsoup/nodes/XmlDeclaration.java#L1-L45), [ProcessingInstruction](../src/main/java/org/jsoup/nodes/ProcessingInstruction.java#L1-L40), and [DocumentType](../src/main/java/org/jsoup/nodes/DocumentType.java#L1-L45).

## API

| API family | Parameters and result |
|---|---|
| [`Node.childNodes()`, `parent()`, `ownerDocument()`](../src/main/java/org/jsoup/nodes/Node.java#L273-L370) | Navigate all node types; parent/document may be null |
| [`Node.attr(String)`, `attr(String, String)`, `absUrl(String)`](../src/main/java/org/jsoup/nodes/Node.java#L110-L264) | Read/write attributes or resolve an attribute URL using the base URI |
| [`Node.remove()`, `replaceWith(Node)`, `wrap(String)`, `unwrap()`](../src/main/java/org/jsoup/nodes/Node.java#L373-L539) | Change tree structure; unwrap can return null |
| [`Element.appendElement(String)` / `appendText(String)`](../src/main/java/org/jsoup/nodes/Element.java#L914-L976) | Create a child tag or insert text, returning an element |
| [`Element.text()` / `ownText()` / `wholeText()`](../src/main/java/org/jsoup/nodes/Element.java#L1540-L1684) | Extract normalized descendant text, direct text, or whitespace-preserving text |
| [`Element.html()` / `html(String)`](../src/main/java/org/jsoup/nodes/Element.java#L2012-L2077) | Read or replace inner HTML |
| [`Node.outerHtml()`](../src/main/java/org/jsoup/nodes/Node.java#L879-L891) | Serialize the node and its descendants |
| [`Document.title()`, `body()`, `head()`](../src/main/java/org/jsoup/nodes/Document.java#L106-L213) | Access common whole-document elements and title |
| [`FormElement.formData()` / `submit()`](../src/main/java/org/jsoup/nodes/FormElement.java#L85-L155) | Collect successful controls; prepare a connection without executing it |
| [`Node.clone()` / `shallowClone()`](../src/main/java/org/jsoup/nodes/Node.java#L1018-L1070) | Make a deep copy or a node-only copy |

[Attribute](../src/main/java/org/jsoup/nodes/Attribute.java#L1-L50) represents a key/value pair, while [Attributes](../src/main/java/org/jsoup/nodes/Attributes.java#L1-L60) provides collection operations. [Entities](../src/main/java/org/jsoup/nodes/Entities.java#L1-L60) handles escaping, and [Range](../src/main/java/org/jsoup/nodes/Range.java#L1-L60) describes source positions when tracking is enabled.

## Dependencies

DOM mutation parses inserted HTML through the parser package, and selection delegates to the select package. The model also uses [NodeIterator](../src/main/java/org/jsoup/nodes/NodeIterator.java#L1-L55), [LeafNode](../src/main/java/org/jsoup/nodes/LeafNode.java#L1-L45), and [NodeInternals](../src/main/java/org/jsoup/nodes/NodeInternals.java#L1-L55) to support traversal and cross-package implementation access.

## Setup

Use [Document.OutputSettings](../src/main/java/org/jsoup/nodes/Document.java#L335-L519) to choose charset, HTML/XML syntax, escape mode, indentation, and pretty-printing. These settings affect serialization; they are not a replacement for selecting the correct input parser.

## Examples

Use text insertion for literal user-visible text and HTML insertion only when markup parsing is intended. This example relies on [appendText](../src/main/java/org/jsoup/nodes/Element.java#L965-L976) and [outputSettings](../src/main/java/org/jsoup/nodes/Document.java#L527-L546) to serialize a changed document.

```java
public static String addNotice(String html) {
    Document doc = Jsoup.parse(html);
    doc.body().appendElement("p")
        .addClass("notice")
        .appendText("5 < 6");
    doc.outputSettings().prettyPrint(false);
    return doc.body().html();
}
```

# 6. Selection and Traversal

## Overview

The `org.jsoup.select` package finds content and visits trees without embedding selection logic in applications. [Selector](../src/main/java/org/jsoup/select/Selector.java#L20-L65) documents supported CSS syntax, while [Elements](../src/main/java/org/jsoup/select/Elements.java#L1-L55) and [Nodes](../src/main/java/org/jsoup/select/Nodes.java#L1-L60) hold element and general-node results.

## Architecture

[QueryParser](../src/main/java/org/jsoup/select/QueryParser.java#L26-L85) compiles selector text into an [Evaluator](../src/main/java/org/jsoup/select/Evaluator.java#L1-L65), and [Collector](../src/main/java/org/jsoup/select/Collector.java#L1-L60) gathers matches. [CombiningEvaluator](../src/main/java/org/jsoup/select/CombiningEvaluator.java#L1-L60) composes tests, while [EvaluatorInternals](../src/main/java/org/jsoup/select/EvaluatorInternals.java#L1-L60) supports evaluation across packages.

```plantuml
@startuml
participant Application
participant Selector
participant QueryParser
participant Collector
Application -> Selector : evaluatorOf(css)
Selector -> QueryParser : parse(css)
QueryParser --> Application : Evaluator
Application -> Selector : select(evaluator, root)
Selector -> Collector : collect matches
Collector --> Application : Elements
@enduml
```

## API

| Signature | Parameters and result |
|---|---|
| [`Element.select(String/Evaluator)`](../src/main/java/org/jsoup/nodes/Element.java#L500-L539) | Return matching elements under the supplied element |
| [`Element.selectFirst(String/Evaluator)`](../src/main/java/org/jsoup/nodes/Element.java#L575-L601) | Return the first match, or null |
| [`Element.expectFirst(String)`](../src/main/java/org/jsoup/nodes/Element.java#L603-L616) | Return the first match or throw if absent |
| [`Element.selectNodes(String[, Class<T>])`](../src/main/java/org/jsoup/nodes/Element.java#L619-L678) | Select nodes, optionally restricting the result type |
| [`Element.selectXpath(String[, Class<T>])`](../src/main/java/org/jsoup/nodes/Element.java#L772-L809) | Evaluate XPath using the W3C bridge |
| [`Selector.evaluatorOf(String css)`](../src/main/java/org/jsoup/select/Selector.java#L454-L468) | Compile a reusable evaluator |
| [`NodeVisitor.head(Node, int)` / `tail(Node, int)`](../src/main/java/org/jsoup/select/NodeVisitor.java#L26-L74) | Receive entry/exit callbacks with tree depth |
| [`NodeFilter.head(Node, int)` / `tail(Node, int)`](../src/main/java/org/jsoup/select/NodeFilter.java#L25-L69) | Return traversal decisions such as continue, skip, remove, or stop |

[NodeTraversor](../src/main/java/org/jsoup/select/NodeTraversor.java#L1-L70) implements traversal used by visitor and filter APIs. Prefer [selectStream](../src/main/java/org/jsoup/nodes/Element.java#L542-L573) for lazy queries over an existing DOM, and use the parser chapter's streaming API when the input itself must be consumed incrementally.

## Dependencies

Selectors inspect the nodes package and use parser token utilities plus helper regex support. XPath adds the helper package's W3C conversion rather than implementing a separate jsoup-native XPath engine ([Element.java:772–809](../src/main/java/org/jsoup/nodes/Element.java#L772-L809)).

## Setup

This checkout reads `jsoup.queryMode` with `legacy`, `web`, and `check` values; the default is `legacy`. Invalid values throw, and check mode returns legacy results while reporting differences to standard error ([QueryMode.java:17–27](../src/main/java/org/jsoup/internal/QueryMode.java#L17-L27), [QueryCompat.java:11–34](../src/main/java/org/jsoup/select/QueryCompat.java#L11-L34)).

## Examples

Compile repeated queries once to avoid reparsing the selector text for each document. This method uses [Selector.evaluatorOf](../src/main/java/org/jsoup/select/Selector.java#L454-L468) and the [evaluator overload of select](../src/main/java/org/jsoup/nodes/Element.java#L532-L539), with imports for the linked selector, evaluator, and DOM types.

```java
public static void printLinks(Document doc) {
    Evaluator query = Selector.evaluatorOf("a[href]");
    for (Element link : doc.select(query)) {
        String target = link.absUrl("href");
        if (!target.isEmpty()) {
            System.out.println(target);
        }
    }
}
```

# 7. HTML Safety

## Overview

The `org.jsoup.safety` package removes HTML that a configured policy does not allow. Use [Safelist](../src/main/java/org/jsoup/safety/Safelist.java#L20-L73) to define the policy and [Cleaner](../src/main/java/org/jsoup/safety/Cleaner.java#L23-L43) to produce a separate cleaned document.

## Architecture

Cleaning visits the dirty document's body and copies permitted nodes and attributes into a new document. It preserves a clone of the input output settings and does not modify the source document ([Cleaner.java:55–69](../src/main/java/org/jsoup/safety/Cleaner.java#L55-L69)).

```plantuml
@startuml
start
:Parse untrusted HTML;
:Create clean document shell;
:Traverse source body;
if (Tag allowed?) then (yes)
  :Copy tag and safe attributes;
else (no)
  :Discard unsafe tag wrapper;
endif
:Continue traversal with policy rules;
:Serialize clean body;
stop
@enduml
```

## API

| Signature or API family | Parameters and result |
|---|---|
| [`Safelist.none()`, `simpleText()`, `basic()`, `basicWithImages()`, `relaxed()`](../src/main/java/org/jsoup/safety/Safelist.java#L75-L215) | Create built-in policies of increasing allowed markup |
| [`Safelist.addTags`, `addAttributes`, `addProtocols`](../src/main/java/org/jsoup/safety/Safelist.java#L234-L472) | Extend allowed tags, per-tag attributes, and URL schemes |
| [`Safelist.addEnforcedAttribute`](../src/main/java/org/jsoup/safety/Safelist.java#L349-L389) | Force an attribute value on an allowed tag |
| [`Safelist.preserveRelativeLinks(boolean)`](../src/main/java/org/jsoup/safety/Safelist.java#L406-L437) | Control output URL rewriting; scheme checks still apply |
| [`Cleaner.clean(Document)`](../src/main/java/org/jsoup/safety/Cleaner.java#L55-L69) | Return a new body-cleaned document |
| [`Cleaner.isValid(Document)` / `isValidBodyHtml(String)`](../src/main/java/org/jsoup/safety/Cleaner.java#L72-L133) | Return whether input meets validation rules |
| [`Jsoup.clean(String, String, Safelist[, OutputSettings])`](../src/main/java/org/jsoup/Jsoup.java#L335-L411) | Return cleaned body HTML with base URI and optional output settings |
| [`Jsoup.isValid(String, Safelist)`](../src/main/java/org/jsoup/Jsoup.java#L413-L436) | Validate a body fragment, not a substitute for normalization |

## Dependencies

Safety combines parser normalization, DOM traversal, and policy checks rather than regular-expression replacement. The facade's cleaning overloads wire these pieces together ([Jsoup.java:335–355](../src/main/java/org/jsoup/Jsoup.java#L335-L355)).

## Setup

Configure the policy before sharing a cleaner between threads, and copy a policy before creating a variant. The cleaner retains the supplied safelist directly, so later changes alter future cleaning calls ([Cleaner.java:38–40](../src/main/java/org/jsoup/safety/Cleaner.java#L38-L40)).

Always store or render the cleaned output, even if validation reports success. Cleaning is body-oriented, and even the no-tags policy returns escaped HTML rather than plain text ([Jsoup.java:357–379](../src/main/java/org/jsoup/Jsoup.java#L357-L379), [Jsoup.java:413–420](../src/main/java/org/jsoup/Jsoup.java#L413-L420)).

## Examples

Start from a built-in policy and allow only the additional attribute needed by the application. This method uses the [policy builder](../src/main/java/org/jsoup/safety/Safelist.java#L285-L315) and [facade cleaning overload](../src/main/java/org/jsoup/Jsoup.java#L335-L355), with imports for the linked facade and safelist types.

```java
public static String cleanComment(String untrusted) {
    Safelist policy = Safelist.basic()
        .addAttributes("a", "title");
    String normalized = Jsoup.clean(
        untrusted, "https://jsoup.org/", policy);
    return normalized;
}
```

# 8. Helper Integrations

## Overview

The `org.jsoup.helper` package connects the DOM with byte input, HTTP, regular expressions, and W3C XML APIs. Prefer the facade for ordinary loading; use [W3CDom](../src/main/java/org/jsoup/helper/W3CDom.java#L40-L55) when another library requires W3C nodes or XPath.

## Architecture

[DataUtil](../src/main/java/org/jsoup/helper/DataUtil.java#L1-L85) handles input loading and character decoding, while [HttpConnection](../src/main/java/org/jsoup/helper/HttpConnection.java#L60-L95) implements the HTTP contract. [Regex](../src/main/java/org/jsoup/helper/Regex.java#L10-L19) selects optional re2j or the JDK regex engine so selectors can use a common interface.

```plantuml
@startuml
class DataUtil
class Parser
class W3CDom
class Regex
class Re2jRegex
DataUtil --> Parser : decoded input
W3CDom --> "org.jsoup.nodes.Document" : source
W3CDom --> "org.w3c.dom.Document" : converted output
Regex <|-- Re2jRegex
Regex --> "java.util.regex.Pattern" : fallback
@enduml
```

## API

| Signature | Parameters and result |
|---|---|
| [`W3CDom.convert(org.jsoup.nodes.Document)`](../src/main/java/org/jsoup/helper/W3CDom.java#L96-L105) | Return a W3C document |
| [`W3CDom.fromJsoup(Document/Element)`](../src/main/java/org/jsoup/helper/W3CDom.java#L174-L220) | Convert using the bridge instance's configuration |
| [`W3CDom.selectXpath(String, Document/Node)`](../src/main/java/org/jsoup/helper/W3CDom.java#L250-L291) | Evaluate XPath and return a W3C node list |
| [`W3CDom.sourceNodes(NodeList, Class<T>)`](../src/main/java/org/jsoup/helper/W3CDom.java#L294-L314) | Map selected W3C nodes back to source jsoup nodes |
| [`Regex.compile(String)` / `usingRe2j()`](../src/main/java/org/jsoup/helper/Regex.java#L28-L62) | Compile a pattern or inspect active engine availability |
| [`Connection.auth(RequestAuthenticator)`](../src/main/java/org/jsoup/Connection.java#L398-L453) | Configure challenge authentication through a callback |

[RequestAuthenticator](../src/main/java/org/jsoup/helper/RequestAuthenticator.java#L1-L70) describes authentication requests, while [Validate](../src/main/java/org/jsoup/helper/Validate.java#L1-L65) and [ValidationException](../src/main/java/org/jsoup/helper/ValidationException.java#L1-L34) provide argument checks and validation failures. These helpers serve different boundaries; they are not independently deployed services.

## Dependencies

The W3C bridge uses the JDK XML APIs, and the module declares a transitive `java.xml` requirement. re2j `1.8` is an optional dependency; jspecify `1.0.1` is provided rather than a mandatory runtime dependency ([module-info.java:1–12](../src/main/java11/module-info.java#L1-L12), [pom.xml:618–633](../pom.xml#L618-L633)).

## Setup

If re2j is present, the regex abstraction uses it by default; `-Djsoup.useRe2j=false` selects JDK regex instead. Wrapping an existing JDK pattern keeps that engine, and bridge namespace handling can be changed through [W3CDom.namespaceAware(boolean)](../src/main/java/org/jsoup/helper/W3CDom.java#L73-L94) ([Regex.java:28–62](../src/main/java/org/jsoup/helper/Regex.java#L28-L62)).

## Examples

Convert to a W3C document when passing parsed content to XML-based tools. This method demonstrates the [conversion and XPath APIs](../src/main/java/org/jsoup/helper/W3CDom.java#L174-L291), with imports for the linked helper and jsoup document types.

```java
public static int countParagraphs(Document source) {
    W3CDom bridge = new W3CDom().namespaceAware(false);
    org.w3c.dom.Document converted = bridge.fromJsoup(source);
    org.w3c.dom.NodeList paragraphs =
        bridge.selectXpath("//p", converted);
    return paragraphs.getLength();
}
```

# 9. Internal Infrastructure

## Overview

The `org.jsoup.internal` package supports shared implementation work rather than a supported application extension API. Its [package declaration](../src/main/java/org/jsoup/internal/package-info.java#L1-L8) and [SharedConstants warning](../src/main/java/org/jsoup/internal/SharedConstants.java#L3-L7) explicitly warn that internals may change.

## Architecture

[StringUtil](../src/main/java/org/jsoup/internal/StringUtil.java#L1-L65) and [Normalizer](../src/main/java/org/jsoup/internal/Normalizer.java#L1-L49) support string handling, while [SoftPool](../src/main/java/org/jsoup/internal/SoftPool.java#L1-L65) reuses objects. [ControllableInputStream](../src/main/java/org/jsoup/internal/ControllableInputStream.java#L1-L70), [SimpleStreamReader](../src/main/java/org/jsoup/internal/SimpleStreamReader.java#L1-L55), and [SimpleBufferedInput](../src/main/java/org/jsoup/internal/SimpleBufferedInput.java#L1-L55) support controlled and buffered input.

```plantuml
@startuml
package "org.jsoup.parser" as parser
package "org.jsoup.select" as select
package "org.jsoup.helper" as helper
package "org.jsoup.internal" as internal
parser --> internal
select --> internal
helper --> internal
note bottom of internal
Unsupported implementation boundary
Not exported by module org.jsoup
end note
@enduml
```

## API

There is no supported application API in this package, despite several types being public for cross-package access. [LineMap](../src/main/java/org/jsoup/internal/LineMap.java#L1-L60) supports source coordinates, [NamespaceBindings](../src/main/java/org/jsoup/internal/NamespaceBindings.java#L1-L60) tracks namespaces, and [QuietAppendable](../src/main/java/org/jsoup/internal/QuietAppendable.java#L1-L55) adapts output handling.

## Dependencies

[CssMatching](../src/main/java/org/jsoup/internal/CssMatching.java#L1-L60) and [LegacyMatching](../src/main/java/org/jsoup/internal/LegacyMatching.java#L1-L60) centralize matching behavior selected by [QueryMode](../src/main/java/org/jsoup/internal/QueryMode.java#L3-L27). The module does not export the internal package, and binary compatibility checks exclude it ([pom.xml:336–340](../pom.xml#L336-L340)).

## Setup

[SharedConstants](../src/main/java/org/jsoup/internal/SharedConstants.java#L18-L24) names the query-mode, HTTP-client, and re2j properties consumed elsewhere in the library. Configure those documented properties rather than importing internal types.

## Examples

Use supported parser configuration instead of touching its internal buffers or shared constants. This method enables bounded diagnostics through [Parser.setTrackErrors](../src/main/java/org/jsoup/parser/Parser.java#L163-L180), with imports for the linked parser and document types.

```java
public static Document parseWithErrors(String html) {
    Parser parser = Parser.htmlParser().setTrackErrors(20);
    Document document = parser.parseInput(html, "");
    if (!parser.getErrors().isEmpty()) {
        System.err.println(parser.getErrors());
    }
    return document;
}
```

# 10. Executable Examples

## Overview

The `org.jsoup.examples` package demonstrates application workflows rather than core library infrastructure. [ListLinks](../src/main/java/org/jsoup/examples/ListLinks.java#L10-L45) extracts page links and related resources, [HtmlToPlainText](../src/main/java/org/jsoup/examples/HtmlToPlainText.java#L18-L65) formats text, and [Wikipedia](../src/main/java/org/jsoup/examples/Wikipedia.java#L10-L30) demonstrates page extraction.

## Architecture

Each example calls the public facade and DOM APIs from a command-line entry point. The build excludes examples from the main jar and packages them in an examples-classifier jar ([pom.xml:215–245](../pom.xml#L215-L245)).

```plantuml
@startuml
actor User
User --> ListLinks : URL argument
User --> HtmlToPlainText : URL and optional selector
ListLinks --> Jsoup
HtmlToPlainText --> Jsoup
Wikipedia --> Jsoup
Jsoup --> Document
@enduml
```

## API

The examples expose [ListLinks.main(String[])](../src/main/java/org/jsoup/examples/ListLinks.java#L18-L23), [HtmlToPlainText.main(String...)](../src/main/java/org/jsoup/examples/HtmlToPlainText.java#L29-L55), and [Wikipedia.main(String[])](../src/main/java/org/jsoup/examples/Wikipedia.java#L16-L30). These return no value and can throw I/O errors during fetching.

## Dependencies

Examples depend on the library's facade, nodes, and selection or traversal types. They use network input rather than a local server that must be deployed with jsoup ([ListLinks.java:1–23](../src/main/java/org/jsoup/examples/ListLinks.java#L1-L23), [HtmlToPlainText.java:1–55](../src/main/java/org/jsoup/examples/HtmlToPlainText.java#L1-L55)).

## Setup

Package the project before running the examples jar, and provide access to the target URL. The manifest selects the plain-text example as its main class ([pom.xml:227–245](../pom.xml#L227-L245)).

## Examples

Run the following commands from the project root to build and invoke the examples artifact. The filename follows the coordinates in [pom.xml:6–8](../pom.xml#L6-L8), and the entry point comes from [pom.xml:239–243](../pom.xml#L239-L243).

```shell
mvn package
java -jar target/jsoup-1.24.2-SNAPSHOT-examples.jar https://jsoup.org/
java -cp target/jsoup-1.24.2-SNAPSHOT-examples.jar org.jsoup.examples.ListLinks https://jsoup.org/
```

# 11. Build and Maintenance

The Maven lifecycle compiles package metadata and Java 8 classes, adds the optional Java 11 overlay, writes OSGi metadata, and packages a multi-release jar. It also creates sources and Javadoc artifacts, while japicmp checks compatibility against `1.23.2` during packaging ([pom.xml:39–46](../pom.xml#L39-L46), [pom.xml:159–271](../pom.xml#L159-L271), [pom.xml:317–365](../pom.xml#L317-L365)).

| Dependency | Scope and role |
|---|---|
| jspecify `1.0.1` | Provided nullability annotations |
| re2j `1.8` | Optional compile dependency for regex matching |
| JUnit Jupiter `5.14.4` | Test framework |
| Gson `2.14.0` | Test-side entity-data tooling |
| Netty codec HTTP and handler | Test web servers and SSL; versions managed by BOM `4.2.19.Final` |

These are the dependency versions declared by this checkout, not requirements inferred from a current release. See [pom.xml:586–646](../pom.xml#L586-L646) for scopes and dependency management.

Surefire runs unit tests and Failsafe runs integration-test and verify goals, excluding the `long-running` group by default. Enable the long-running profile when you want those tests included; JDK 11+ also adds overlay test sources ([pom.xml:281–315](../pom.xml#L281-L315), [pom.xml:448–465](../pom.xml#L448-L465), [pom.xml:559–564](../pom.xml#L559-L564)).

```shell
mvn test
mvn verify
mvn verify -Plong-running
mvn javadoc:javadoc
```

Animal Sniffer checks the base API against Java 8 and Android API 21 signatures, with explicit exclusions for supported/desugared or guarded APIs. CI runs Maven compilation and verification on Ubuntu, Windows, and macOS with JDK 8, 17, and 25 ([pom.xml:90–157](../pom.xml#L90-L157), [build.yml:6–31](../.github/workflows/build.yml#L6-L31)).

Keep contributions focused and include a runnable reproduction when reporting bugs. The project explicitly rejects AI-generated code and AI-written issue, pull-request, or discussion text, so this generated local guide should not be submitted upstream as authored contribution copy ([CONTRIBUTING.md:5–18](../.github/CONTRIBUTING.md#L5-L18)).

The project uses the MIT license declared in [pom.xml:16–22](../pom.xml#L16-L22) and included in [LICENSE](../LICENSE#L1-L21). Security fixes are not backported; report suspected vulnerabilities privately through GitHub advisories or `security@jsoup.org`, following the scope rules in [SECURITY.md:3–25](../SECURITY.md#L3-L25).

# 12. Troubleshooting and Reference

| Symptom | Action and evidence |
|---|---|
| Maven does not select a compiler execution | Use JDK 8 or 11+; inspect the [profile activation ranges](../pom.xml#L392-L445) |
| HTTP status or MIME exception | Inspect response metadata and the [documented error-control flags](../src/main/java/org/jsoup/Connection.java#L194-L211) before deliberately opting out |
| Response content ends early | Check [Response.isTruncated()](../src/main/java/org/jsoup/Connection.java#L1008-L1017) and the configured maximum body size |
| Relative links cannot be resolved | Supply a base URI and read [Node.absUrl](../src/main/java/org/jsoup/nodes/Node.java#L240-L264) |
| Missing selector match causes a null dereference | Handle [selectFirst's nullable result](../src/main/java/org/jsoup/nodes/Element.java#L575-L601), or use expectFirst when absence should fail |
| A last-child query fails during streaming | Complete the input first; later siblings are unknown during [incremental parsing](../src/main/java/org/jsoup/parser/StreamParser.java#L52-L56) |
| Stream memory usage grows | Remove processed nodes; streaming does not automatically detach [emitted elements](../src/main/java/org/jsoup/parser/StreamParser.java#L30-L36) |
| Selector behavior differs across modes | Use `-Djsoup.queryMode=check` and inspect the [compatibility warnings](../src/main/java/org/jsoup/select/QueryCompat.java#L79-L92) |
| Transport behavior differs between JDKs | Inspect [transport selection](../src/main/java/org/jsoup/helper/RequestDispatch.java#L33-L50); force URL connections for comparison |
| Regex syntax differs when re2j is present | Inspect the [engine selection contract](../src/main/java/org/jsoup/helper/Regex.java#L10-L17) and explicitly choose the engine if required |
| Cleaned output is not plain text | Cleaning returns HTML; extract text from the cleaned document as described in [Jsoup.java:366–379](../src/main/java/org/jsoup/Jsoup.java#L366-L379) |

For repeated queries, reuse a compiled evaluator; for concurrent parsing, copy parser configuration rather than serializing all work on one parser. For large inputs, combine incremental selection with subtree removal instead of simply increasing the allowed response size ([StreamParser.java:30–47](../src/main/java/org/jsoup/parser/StreamParser.java#L30-L47), [StreamParser.java:240–248](../src/main/java/org/jsoup/parser/StreamParser.java#L240-L248), [Parser.java:15–20](../src/main/java/org/jsoup/parser/Parser.java#L15-L20)).

Use the [documentation plan](tmp/documentation_structure.json) to trace chapters to their source files and the [declaration inventory](tmp/source_api.json) for exact signatures and start/end lines, including nested declarations. The [package inventory](tmp/code_blocks.json) is a narrower architectural index; its extraction focuses on public top-level types and does not replace full API Javadoc.

This guide covers the main public workflows and API families rather than reproducing every overload. Generate Javadoc with the build command above for exhaustive API descriptions, and use source links to resolve behavior against this exact checkout ([pom.xml:159–179](../pom.xml#L159-L179)).
