# jsoup Developer Guide

## Table of contents

- [1. Project and architecture](#1-project-and-architecture)
- [2. Install and first parse](#2-install-and-first-parse)
- [3. Core API and connections](#3-core-api-and-connections): [Overview](#overview), [Architecture](#architecture), [API](#api), [Dependencies](#dependencies), [Setup](#setup), [Examples](#examples)
- [4. Parsing and streaming](#4-parsing-and-streaming): [Overview](#overview-1), [Architecture](#architecture-1), [API](#api-1), [Dependencies](#dependencies-1), [Setup](#setup-1), [Examples](#examples-1)
- [5. DOM nodes and output](#5-dom-nodes-and-output): [Overview](#overview-2), [Architecture](#architecture-2), [API](#api-2), [Dependencies](#dependencies-2), [Setup](#setup-2), [Examples](#examples-2)
- [6. Selection and traversal](#6-selection-and-traversal): [Overview](#overview-3), [Architecture](#architecture-3), [API](#api-3), [Dependencies](#dependencies-3), [Setup](#setup-3), [Examples](#examples-3)
- [7. HTML safety policies](#7-html-safety-policies): [Overview](#overview-4), [Architecture](#architecture-4), [API](#api-4), [Dependencies](#dependencies-4), [Setup](#setup-4), [Examples](#examples-4)
- [8. Helpers and integrations](#8-helpers-and-integrations): [Overview](#overview-5), [Architecture](#architecture-5), [API](#api-5), [Dependencies](#dependencies-5), [Setup](#setup-5), [Examples](#examples-5)
- [9. Internal implementation boundaries](#9-internal-implementation-boundaries): [Overview](#overview-6), [Architecture](#architecture-6), [API](#api-6), [Dependencies](#dependencies-6), [Setup](#setup-6), [Examples](#examples-6)
- [10. Runnable example programs](#10-runnable-example-programs): [Overview](#overview-7), [Architecture](#architecture-7), [API](#api-7), [Dependencies](#dependencies-7), [Setup](#setup-7), [Examples](#examples-7)
- [11. Testing and troubleshooting](#11-testing-and-troubleshooting)

# 1. Project and architecture

jsoup is a Java library for fetching, parsing, querying, changing, and cleaning HTML and XML. This checkout identifies itself as `org.jsoup:jsoup:1.24.2-SNAPSHOT`, not a released binary ([pom.xml:L4-L10](../pom.xml#L4-L10)).

The library turns input into a DOM tree so callers can work with nodes instead of malformed source text. The main entry point delegates parsing, network access, and cleaning to separate components ([Jsoup.java:L20-L95](../src/main/java/org/jsoup/Jsoup.java#L20-L95), [Jsoup.java:L346-L354](../src/main/java/org/jsoup/Jsoup.java#L346-L354)).

| Location | Responsibility |
|---|---|
| `src/main/java/org/jsoup` | Public facade, connection contract, progress callback, and exceptions |
| `src/main/java/org/jsoup/parser` | HTML/XML parsing, tags, settings, and progressive input |
| `src/main/java/org/jsoup/nodes` | DOM tree, attributes, text, forms, and output |
| `src/main/java/org/jsoup/select` | CSS queries, evaluators, collections, and traversal |
| `src/main/java/org/jsoup/safety` | Safelist-based HTML cleaning |
| `src/main/java/org/jsoup/helper` | Loading, HTTP implementation, W3C DOM bridge, and regex |
| `src/main/java/org/jsoup/internal` | Unsupported shared implementation utilities |
| `src/main/java/org/jsoup/examples` | Runnable usage examples |
| `src/main/java11` | Java 11 HTTP transport and module metadata |
| `src/test/java`, `src/test/java11`, `src/test/resources` | Tests and fixtures |
| `.github/workflows` | Build, CodeQL, and fuzzing workflows |

This flow separates input handling from tree operations and output policy. Local parsing skips the network step, while cleaning creates a separate output document ([Jsoup.java:L36-L51](../src/main/java/org/jsoup/Jsoup.java#L36-L51), [Cleaner.java:L55-L69](../src/main/java/org/jsoup/safety/Cleaner.java#L55-L69)).

```plantuml
@startuml
actor Caller
Caller -> Jsoup : connect(url).get()
Jsoup -> HttpConnection : connect(url)
HttpConnection -> RequestDispatch : choose transport
RequestDispatch -> RequestExecutor : execute
HttpConnection -> Parser : parse response
Parser -> Document : build DOM
Caller -> Document : select / change / serialize
Caller -> Cleaner : clean(document)
Cleaner -> Document : create safe copy
@enduml
```

# 2. Install and first parse

Use Maven and a JDK supported by the active build profile. The POM defines a Java 8 build and a Java 11-or-newer multi-release build; use JDK 17 for a straightforward development setup ([pom.xml:L392-L531](../pom.xml#L392-L531)).

Run these commands from the repository root to test and install this snapshot. Installation makes the exact checkout version available to other local Maven projects ([pom.xml:L6-L8](../pom.xml#L6-L8), [build.yml:L27-L31](../.github/workflows/build.yml#L27-L31)).

```powershell
mvn verify
mvn install
```

Add the dependency below to a consumer after installing the snapshot locally. Do not assume this snapshot is available from a public release repository ([pom.xml:L6-L8](../pom.xml#L6-L8)).

```xml
<dependency>
  <groupId>org.jsoup</groupId>
  <artifactId>jsoup</artifactId>
  <version>1.24.2-SNAPSHOT</version>
</dependency>
```

This complete example parses local HTML and resolves a relative link against the supplied base URI. That URI supplies context for URL extraction; it does not fetch another page ([Jsoup.java:L28-L37](../src/main/java/org/jsoup/Jsoup.java#L28-L37), [Node.java:L260](../src/main/java/org/jsoup/nodes/Node.java#L260)).

```java
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import org.jsoup.nodes.Element;

public class FirstParse {
    public static void main(String[] args) {
        Document doc = Jsoup.parse(
            "<p>Hello <a href='/guide'>guide</a></p>", "https://jsoup.org/");
        Element link = doc.selectFirst("a[href]");
        if (link != null) {
            System.out.println(link.text());
            System.out.println(link.absUrl("href"));
        }
    }
}
```

# 3. Core API and connections

## Overview

The `org.jsoup` package provides the public starting points rather than a server or application framework. Use [Jsoup](../src/main/java/org/jsoup/Jsoup.java#L25) for short operations and [Connection](../src/main/java/org/jsoup/Connection.java#L47-L48) when you need request configuration and response access.

The exception types separate HTTP status failures, unsupported response content, and output failures. [HttpStatusException](../src/main/java/org/jsoup/HttpStatusException.java#L1), [UnsupportedMimeTypeException](../src/main/java/org/jsoup/UnsupportedMimeTypeException.java#L1), and [SerializationException](../src/main/java/org/jsoup/SerializationException.java#L1) let applications handle those cases separately.

## Architecture

A session retains settings and cookies for related requests. Create a separate request per operation, especially when using a session across threads ([Jsoup.java:L98-L122](../src/main/java/org/jsoup/Jsoup.java#L98-L122)).

```plantuml
@startuml
class Jsoup
interface Connection
class HttpConnection
interface "Connection.Request" as Request
interface "Connection.Response" as Response
Jsoup ..> HttpConnection
HttpConnection ..|> Connection
Connection --> Request
Connection --> Response
@enduml
```

## API

| Public signature or family | Parameters and result |
|---|---|
| [`Document Jsoup.parse(String html, String baseUri)`](../src/main/java/org/jsoup/Jsoup.java#L36-L38) | Parse text and retain base URI context |
| [`Document Jsoup.parse(String html, String baseUri, Parser parser)`](../src/main/java/org/jsoup/Jsoup.java#L50-L52) | Select the parser explicitly |
| [`Document Jsoup.parse(File file, @Nullable String charsetName, String baseUri)`](../src/main/java/org/jsoup/Jsoup.java#L125-L138) | Load a file; null charset enables detection; throws `IOException` |
| [`Document Jsoup.parse(Path path)`](../src/main/java/org/jsoup/Jsoup.java#L222-L236) | Load a path with detected encoding |
| [`Document Jsoup.parse(InputStream in, @Nullable String charsetName, String baseUri, Parser parser)`](../src/main/java/org/jsoup/Jsoup.java#L270-L285) | Load a stream with explicit parser; caller must close it |
| [`Document Jsoup.parseBodyFragment(String bodyHtml, String baseUri)`](../src/main/java/org/jsoup/Jsoup.java#L287-L298) | Parse body content into a document |
| [`Connection Jsoup.connect(String url)`](../src/main/java/org/jsoup/Jsoup.java#L81-L96) | Configure an HTTP(S) request |
| [`Connection Jsoup.newSession()`](../src/main/java/org/jsoup/Jsoup.java#L98-L123) | Create reusable session state |
| [`Connection`](../src/main/java/org/jsoup/Connection.java#L47-L1107) | Fluent URL, method, headers, cookies, data, body, proxy, authentication, parser, timeout, and response APIs |
| [`Progress<ProgressContext>`](../src/main/java/org/jsoup/Progress.java#L3-L18) | Typed progress callback contract |

## Dependencies

The facade depends on parser, nodes, helper, and safety packages to perform its work. Network execution stays behind the connection contract so callers do not need to choose a transport directly ([Jsoup.java:L3-L9](../src/main/java/org/jsoup/Jsoup.java#L3-L9), [RequestDispatch.java:L33-L50](../src/main/java/org/jsoup/helper/RequestDispatch.java#L33-L50)).

## Setup

Set request options on the session or request before execution. Use `timeout(int millis)` to bound network work, and supply only HTTP or HTTPS URLs to the facade’s connection entry point ([HttpConnection.java:L179](../src/main/java/org/jsoup/helper/HttpConnection.java#L179), [Jsoup.java:L81-L96](../src/main/java/org/jsoup/Jsoup.java#L81-L96)).

## Examples

This method reuses session settings without reusing an executing request. It propagates I/O failures so the caller can decide whether to retry or report them ([Jsoup.java:L98-L123](../src/main/java/org/jsoup/Jsoup.java#L98-L123)).

```java
import java.io.IOException;
import org.jsoup.Connection;
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;

public class FetchPage {
    public static Document fetch() throws IOException {
        Connection session = Jsoup.newSession().timeout(20000);
        return session.newRequest().url("https://jsoup.org/").get();
    }
}
```

# 4. Parsing and streaming

## Overview

The `org.jsoup.parser` package converts input into nodes and records optional parse diagnostics. [Parser](../src/main/java/org/jsoup/parser/Parser.java#L16-L22) selects HTML or XML behavior, while [StreamParser](../src/main/java/org/jsoup/parser/StreamParser.java#L30-L59) exposes completed elements as input arrives.

Use HTML mode for browser-style tree correction and XML mode for non-HTML input. The separate [HtmlTreeBuilder](../src/main/java/org/jsoup/parser/HtmlTreeBuilder.java#L1) and [XmlTreeBuilder](../src/main/java/org/jsoup/parser/XmlTreeBuilder.java#L1) implement those tree-building paths.

## Architecture

The parsing pipeline combines buffered character input, tokenization, and a tree builder. [CharacterReader](../src/main/java/org/jsoup/parser/CharacterReader.java#L1), [Tokeniser](../src/main/java/org/jsoup/parser/Tokeniser.java#L1), and [TreeBuilder](../src/main/java/org/jsoup/parser/TreeBuilder.java#L1) separate these concerns.

```plantuml
@startuml
class Parser
class CharacterReader
class Tokeniser
abstract class TreeBuilder
class HtmlTreeBuilder
class XmlTreeBuilder
class Document
Parser --> TreeBuilder
TreeBuilder --> CharacterReader
TreeBuilder --> Tokeniser
HtmlTreeBuilder --|> TreeBuilder
XmlTreeBuilder --|> TreeBuilder
TreeBuilder --> Document
@enduml
```

## API

| Signature or type | Parameters, result, and purpose |
|---|---|
| [`static Parser htmlParser()` / `xmlParser()`](../src/main/java/org/jsoup/parser/Parser.java#L387-L398) | Construct the required parsing mode |
| [`Document parseInput(String html, String baseUri)`](../src/main/java/org/jsoup/parser/Parser.java#L77-L79) | Parse text into a document |
| [`List<Node> parseFragmentInput(String fragment, @Nullable Element context, String baseUri)`](../src/main/java/org/jsoup/parser/Parser.java#L124-L126) | Parse in an element context |
| [`Parser setTrackErrors(int maxErrors)` / `ParseErrorList getErrors()`](../src/main/java/org/jsoup/parser/Parser.java#L159-L180) | Bound and retrieve diagnostics |
| [`Parser setTrackPosition(boolean trackPosition)`](../src/main/java/org/jsoup/parser/Parser.java#L187-L200) | Enable source ranges |
| [`Parser settings(ParseSettings settings)`](../src/main/java/org/jsoup/parser/Parser.java#L207-L218) | Configure tag and attribute case handling |
| [`Parser setMaxDepth(int maxDepth)`](../src/main/java/org/jsoup/parser/Parser.java#L220-L239) | Configure tree-depth handling |
| [`Parser tagSet(TagSet tagSet)`](../src/main/java/org/jsoup/parser/Parser.java#L241-L265) | Supply tag definitions |
| [`TagSet.Html()`, `add(Tag)`, `onNewTag(Consumer<Tag>)`](../src/main/java/org/jsoup/parser/TagSet.java#L26-L219) | Start with HTML tags and customize tag behavior |
| [`StreamParser parse(Reader input, String baseUri)`](../src/main/java/org/jsoup/parser/StreamParser.java#L77-L89) | Set lazy input; returns this parser |
| [`Stream<Element> stream()` / `Iterator<Element> iterator()`](../src/main/java/org/jsoup/parser/StreamParser.java#L127-L157) | Consume completed elements |
| [`Element selectFirst(String query)` / `selectNext(String query)`](../src/main/java/org/jsoup/parser/StreamParser.java#L215-L285) | Pause input at a match; may return null; throws `IOException` |
| [`Document complete()`](../src/main/java/org/jsoup/parser/StreamParser.java#L194) | Finish input and return the document |

[Tag](../src/main/java/org/jsoup/parser/Tag.java#L1) stores tag metadata, while [ParseSettings](../src/main/java/org/jsoup/parser/ParseSettings.java#L1) controls name normalization. [ParseError](../src/main/java/org/jsoup/parser/ParseError.java#L1) and [ParseErrorList](../src/main/java/org/jsoup/parser/ParseErrorList.java#L1) expose diagnostics; [TokenQueue](../src/main/java/org/jsoup/parser/TokenQueue.java#L1) supports query token processing.

## Dependencies

Parsing produces the nodes package’s tree and uses shared validation and string helpers. Streaming also uses selectors and a tree-builder listener to detect completed elements ([Parser.java:L3-L7](../src/main/java/org/jsoup/parser/Parser.java#L3-L7), [StreamParser.java:L3-L11](../src/main/java/org/jsoup/parser/StreamParser.java#L3-L11)).

## Setup

Enable diagnostics or position tracking before parsing so the parser can collect the required data. A streaming parser is not safe for concurrent inputs, and its document remains partial until consumption finishes ([Parser.java:L159-L200](../src/main/java/org/jsoup/parser/Parser.java#L159-L200), [StreamParser.java:L42-L56](../src/main/java/org/jsoup/parser/StreamParser.java#L42-L56)).

Streaming does not automatically discard emitted elements, so remove processed nodes if memory use must stay bounded. Finish the parse before using sibling-dependent selectors such as `:last-child`, because later siblings are not yet known ([StreamParser.java:L30-L56](../src/main/java/org/jsoup/parser/StreamParser.java#L30-L56)).

## Examples

This example reads XML records progressively and removes each matched record after processing. Try-with-resources closes the parser even when the caller stops early ([StreamParser.java:L30-L47](../src/main/java/org/jsoup/parser/StreamParser.java#L30-L47), [StreamParser.java:L168-L177](../src/main/java/org/jsoup/parser/StreamParser.java#L168-L177)).

```java
import java.io.IOException;
import org.jsoup.nodes.Element;
import org.jsoup.parser.Parser;
import org.jsoup.parser.StreamParser;

public class ReadRecords {
    public static void read() throws IOException {
        try (StreamParser parser = new StreamParser(Parser.xmlParser())) {
            parser.parse("<records><record>A</record><record>B</record></records>", "");
            Element record;
            while ((record = parser.selectNext("record")) != null) {
                System.out.println(record.text());
                record.remove();
            }
        }
    }
}
```

# 5. DOM nodes and output

## Overview

The `org.jsoup.nodes` package owns the mutable document tree and its output settings. [Node](../src/main/java/org/jsoup/nodes/Node.java#L1), [Element](../src/main/java/org/jsoup/nodes/Element.java#L1), and [Document](../src/main/java/org/jsoup/nodes/Document.java#L1) provide the base node, tagged content, and document-level operations.

Text and markup are different data models, so choose the matching node API. [TextNode](../src/main/java/org/jsoup/nodes/TextNode.java#L1), [DataNode](../src/main/java/org/jsoup/nodes/DataNode.java#L1), [Comment](../src/main/java/org/jsoup/nodes/Comment.java#L1), and [CDataNode](../src/main/java/org/jsoup/nodes/CDataNode.java#L1) represent distinct content kinds.

## Architecture

Elements own attributes and child nodes, while documents add output configuration. This model lets a query return nodes that callers can change before serialization ([Element.java:L285-L300](../src/main/java/org/jsoup/nodes/Element.java#L285-L300), [Document.java:L534-L545](../src/main/java/org/jsoup/nodes/Document.java#L534-L545)).

```plantuml
@startuml
class Node
class Element
class Document
class TextNode
class FormElement
class Attributes
Document --|> Element
Element --|> Node
TextNode --|> LeafNode
LeafNode --|> Node
FormElement --|> Element
Element "1" o-- "0..*" Node : children
Element --> Attributes
@enduml
```

## API

| Signature or family | Parameters and return |
|---|---|
| [`String Node.attr(String attributeKey)`](../src/main/java/org/jsoup/nodes/Node.java#L124) | Read an attribute by name |
| [`String Node.absUrl(String attributeKey)`](../src/main/java/org/jsoup/nodes/Node.java#L260) | Resolve a URL attribute using base context |
| [`Element Element.attr(String attributeKey, String attributeValue)`](../src/main/java/org/jsoup/nodes/Element.java#L285) | Set an attribute and return this element |
| [`String Element.text()` / `Element text(String text)`](../src/main/java/org/jsoup/nodes/Element.java#L1557-L1720) | Extract text or replace content with text |
| [`String Element.html()` / `Element html(String html)`](../src/main/java/org/jsoup/nodes/Element.java#L2032-L2074) | Read or replace inner HTML |
| [`String Node.outerHtml()`](../src/main/java/org/jsoup/nodes/Node.java#L886) | Serialize the node and its contents |
| [`<T extends Appendable> T Node.outerHtml(T appendable)`](../src/main/java/org/jsoup/nodes/Node.java#L904) | Write output to a caller-supplied target |
| [`Range Node.sourceRange()`](../src/main/java/org/jsoup/nodes/Node.java#L955) | Read tracked source coordinates |
| [`Document.OutputSettings Document.outputSettings()`](../src/main/java/org/jsoup/nodes/Document.java#L534-L545) | Read or replace output policy |
| [`Connection FormElement.submit()` / `List<Connection.KeyVal> formData()`](../src/main/java/org/jsoup/nodes/FormElement.java#L100-L118) | Prepare form submission or inspect its data |

[Attribute](../src/main/java/org/jsoup/nodes/Attribute.java#L1) and [Attributes](../src/main/java/org/jsoup/nodes/Attributes.java#L1) model named values; [Entities](../src/main/java/org/jsoup/nodes/Entities.java#L1) handles character references. [DocumentType](../src/main/java/org/jsoup/nodes/DocumentType.java#L1), [XmlDeclaration](../src/main/java/org/jsoup/nodes/XmlDeclaration.java#L1), and [ProcessingInstruction](../src/main/java/org/jsoup/nodes/ProcessingInstruction.java#L1) preserve other markup constructs.

[Range](../src/main/java/org/jsoup/nodes/Range.java#L1) represents source positions, and [NodeIterator](../src/main/java/org/jsoup/nodes/NodeIterator.java#L1) provides node iteration. [LeafNode](../src/main/java/org/jsoup/nodes/LeafNode.java#L1) and [NodeInternals](../src/main/java/org/jsoup/nodes/NodeInternals.java#L1) support the implementation rather than the usual application workflow.

## Dependencies

Nodes integrate parser tags, selector evaluation, and helper utilities. Form nodes connect tree data back to HTTP requests through the public connection API ([FormElement.java:L1-L20](../src/main/java/org/jsoup/nodes/FormElement.java#L1-L20), [Element.java:L1-L30](../src/main/java/org/jsoup/nodes/Element.java#L1-L30)).

## Setup

Set output options on the document before serializing when formatting matters. Enable parser position tracking before input is read if later code needs source ranges ([Document.java:L534-L545](../src/main/java/org/jsoup/nodes/Document.java#L534-L545), [Parser.java:L187-L200](../src/main/java/org/jsoup/parser/Parser.java#L187-L200)).

## Examples

Use the text setter when replacing user-visible text rather than inserting markup. This example changes a paragraph and disables pretty printing for compact output ([Element.java:L1720](../src/main/java/org/jsoup/nodes/Element.java#L1720), [Document.java:L534](../src/main/java/org/jsoup/nodes/Document.java#L534)).

```java
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import org.jsoup.nodes.Element;

public class ChangePage {
    public static String change() {
        Document doc = Jsoup.parse("<p id='message'>old</p>");
        Element message = doc.selectFirst("#message");
        if (message != null) {
            message.text("5 < 6");
        }
        doc.outputSettings().prettyPrint(false);
        return doc.body().html();
    }
}
```

# 6. Selection and traversal

## Overview

The `org.jsoup.select` package finds content and visits trees without requiring callers to walk every child manually. [Selector](../src/main/java/org/jsoup/select/Selector.java#L1) exposes CSS queries, [Evaluator](../src/main/java/org/jsoup/select/Evaluator.java#L1) represents matching rules, and [Elements](../src/main/java/org/jsoup/select/Elements.java#L1) groups matching elements.

Use [Nodes](../src/main/java/org/jsoup/select/Nodes.java#L1) for node collections and [NodeTraversor](../src/main/java/org/jsoup/select/NodeTraversor.java#L1) for full-tree visits. [NodeVisitor](../src/main/java/org/jsoup/select/NodeVisitor.java#L26-L75) and [NodeFilter](../src/main/java/org/jsoup/select/NodeFilter.java#L25-L69) supply traversal callbacks and filtering decisions.

## Architecture

Queries become evaluator trees that the collector applies to DOM nodes. [QueryParser](../src/main/java/org/jsoup/select/QueryParser.java#L1), [CombiningEvaluator](../src/main/java/org/jsoup/select/CombiningEvaluator.java#L1), and [Collector](../src/main/java/org/jsoup/select/Collector.java#L1) implement these stages; [EvaluatorInternals](../src/main/java/org/jsoup/select/EvaluatorInternals.java#L1) supports evaluation internals.

```plantuml
@startuml
start
:Element.select(query);
:Parse query into Evaluator;
:Visit candidate elements;
if (Evaluator matches?) then (yes)
  :Collect element;
endif
:Return Elements;
stop
@enduml
```

## API

| Signature | Parameters and result |
|---|---|
| [`Elements Element.select(String cssQuery)`](../src/main/java/org/jsoup/nodes/Element.java#L525) | Return all matching elements |
| [`@Nullable Element Element.selectFirst(String cssQuery)`](../src/main/java/org/jsoup/nodes/Element.java#L587) | Return first match or null |
| [`Elements Selector.select(Evaluator evaluator, Element root)`](../src/main/java/org/jsoup/select/Selector.java#L300) | Reuse a prepared evaluator |
| [`Elements Element.selectXpath(String xpath)`](../src/main/java/org/jsoup/nodes/Element.java#L789) | Select elements through the W3C XPath bridge |
| [`<T extends Node> List<T> Element.selectXpath(String xpath, Class<T> nodeType)`](../src/main/java/org/jsoup/nodes/Element.java#L806) | Return nodes of a chosen type |
| [`void NodeTraversor.traverse(NodeVisitor visitor, Node root)`](../src/main/java/org/jsoup/select/NodeTraversor.java#L30) | Visit a tree using head/tail callbacks |
| [`FilterResult NodeTraversor.filter(NodeFilter filter, Node root)`](../src/main/java/org/jsoup/select/NodeTraversor.java#L115) | Traverse with skip, stop, and removal controls |

## Dependencies

Selection depends on the nodes model and parser token utilities. XPath selection additionally delegates to the W3C DOM helper rather than the CSS evaluator path ([Element.java:L789-L815](../src/main/java/org/jsoup/nodes/Element.java#L789-L815), [W3CDom.java:L264-L294](../src/main/java/org/jsoup/helper/W3CDom.java#L264-L294)).

## Setup

This checkout reads `-Djsoup.queryMode=legacy|web|check`, with `legacy` as the implementation default. Use `check` to compare migration behavior; invalid values throw an argument error ([QueryMode.java:L3-L26](../src/main/java/org/jsoup/internal/QueryMode.java#L3-L26)).

Treat this switch as version-specific migration configuration, not a permanent application contract. The source comments describe planned default and removal changes in later versions ([QueryMode.java:L3-L7](../src/main/java/org/jsoup/internal/QueryMode.java#L3-L7)).

## Examples

Use a selector to limit extraction to links that carry an `href` attribute. This method returns text values and works on an already parsed document, so it performs no network request ([Element.java:L525](../src/main/java/org/jsoup/nodes/Element.java#L525), [Elements.java:L228](../src/main/java/org/jsoup/select/Elements.java#L228)).

```java
import java.util.ArrayList;
import java.util.List;
import org.jsoup.nodes.Document;
import org.jsoup.nodes.Element;

public class LinkText {
    public static List<String> extract(Document doc) {
        List<String> values = new ArrayList<>();
        for (Element link : doc.select("a[href]")) {
            values.add(link.text());
        }
        return values;
    }
}
```

# 7. HTML safety policies

## Overview

The `org.jsoup.safety` package filters parsed HTML through an explicit allowlist. [Cleaner](../src/main/java/org/jsoup/safety/Cleaner.java#L23-L43) performs copying and filtering, while [Safelist](../src/main/java/org/jsoup/safety/Safelist.java#L73) defines allowed tags, attributes, protocols, and enforced values.

Cleaning is not the same as a validation check, so store or render the cleaned result rather than the original input. The facade explicitly requires normalization even when validation returns true ([Jsoup.java:L413-L420](../src/main/java/org/jsoup/Jsoup.java#L413-L420)).

## Architecture

The cleaner copies accepted body content into a new document and leaves the input unchanged. Its traversal decides which elements and attributes are allowed before adding them to the destination ([Cleaner.java:L55-L69](../src/main/java/org/jsoup/safety/Cleaner.java#L55-L69), [Cleaner.java:L138-L171](../src/main/java/org/jsoup/safety/Cleaner.java#L138-L171)).

```plantuml
@startuml
class Cleaner
class Safelist
class "Input Document" as Input
class "Clean Document" as Output
Cleaner --> Safelist : consult policy
Cleaner --> Input : read body
Cleaner --> Output : copy permitted content
@enduml
```

## API

| Signature or family | Parameters and result |
|---|---|
| [`String Jsoup.clean(String bodyHtml, String baseUri, Safelist safelist)`](../src/main/java/org/jsoup/Jsoup.java#L335-L355) | Return filtered body HTML |
| [`String Jsoup.clean(String bodyHtml, String baseUri, Safelist safelist, Document.OutputSettings outputSettings)`](../src/main/java/org/jsoup/Jsoup.java#L391-L410) | Also control serialization |
| [`boolean Jsoup.isValid(String bodyHtml, Safelist safelist)`](../src/main/java/org/jsoup/Jsoup.java#L413-L435) | Check body-fragment validity |
| [`Document Cleaner.clean(Document dirtyDocument)`](../src/main/java/org/jsoup/safety/Cleaner.java#L55-L69) | Create a clean document |
| [`Safelist.none()`, `simpleText()`, `basic()`, `basicWithImages()`, `relaxed()`](../src/main/java/org/jsoup/safety/Safelist.java#L103-L207) | Choose a starting policy |
| [`addTags`, `addAttributes`, `addProtocols`, `addEnforcedAttribute`](../src/main/java/org/jsoup/safety/Safelist.java#L248-L392) | Extend a policy with explicit rules |
| [`Safelist preserveRelativeLinks(boolean preserve)`](../src/main/java/org/jsoup/safety/Safelist.java#L418-L437) | Control link output while retaining protocol checks |

## Dependencies

Cleaning uses parser, nodes, and traversal APIs to interpret content before filtering it. It is not a regular-expression replacement pass ([Cleaner.java:L3-L15](../src/main/java/org/jsoup/safety/Cleaner.java#L3-L15), [Cleaner.java:L125-L132](../src/main/java/org/jsoup/safety/Cleaner.java#L125-L132)).

## Setup

Configure the safelist before sharing a cleaner between threads. The cleaner retains the supplied policy, so later mutations change future results; copy a safelist when a separate variant is needed ([Cleaner.java:L38-L40](../src/main/java/org/jsoup/safety/Cleaner.java#L38-L40)).

Supply a base URI when cleaning relative links that need resolution. The result remains HTML even with a text-only safelist; use text extraction after cleaning when the destination requires plain text ([Jsoup.java:L357-L379](../src/main/java/org/jsoup/Jsoup.java#L357-L379)).

## Examples

This method accepts untrusted body HTML and returns only the cleaned output. A basic policy provides a starting point without accepting arbitrary input tags or attributes ([Jsoup.java:L335-L355](../src/main/java/org/jsoup/Jsoup.java#L335-L355), [Safelist.java:L134-L152](../src/main/java/org/jsoup/safety/Safelist.java#L134-L152)).

```java
import org.jsoup.Jsoup;
import org.jsoup.safety.Safelist;

public class CleanComment {
    public static String clean(String input) {
        Safelist policy = Safelist.basic();
        return Jsoup.clean(input, "https://jsoup.org/", policy);
    }
}
```

# 8. Helpers and integrations

## Overview

The `org.jsoup.helper` package connects the public API to loading, HTTP, validation, regex, and W3C DOM facilities. [DataUtil](../src/main/java/org/jsoup/helper/DataUtil.java#L1) loads input, [HttpConnection](../src/main/java/org/jsoup/helper/HttpConnection.java#L1) implements connections, and [W3CDom](../src/main/java/org/jsoup/helper/W3CDom.java#L55) bridges document models.

[Regex](../src/main/java/org/jsoup/helper/Regex.java#L1) wraps regex engine selection, and [RequestAuthenticator](../src/main/java/org/jsoup/helper/RequestAuthenticator.java#L1) supports request authentication. [Validate](../src/main/java/org/jsoup/helper/Validate.java#L1) and [ValidationException](../src/main/java/org/jsoup/helper/ValidationException.java#L1) handle argument checks and failures.

## Architecture

HTTP transport selection uses the Java 11 executor when available and enabled. A custom SSL socket factory or SOCKS proxy forces the URLConnection path, and construction failure also falls back to it ([RequestDispatch.java:L12-L50](../src/main/java/org/jsoup/helper/RequestDispatch.java#L12-L50)).

```plantuml
@startuml
start
:Inspect runtime and request;
if (HttpClient available and enabled\nand request compatible?) then (yes)
  :Try HttpClientExecutor;
  if (Construction failed?) then (yes)
    :Use UrlConnectionExecutor;
  endif
else (no)
  :Use UrlConnectionExecutor;
endif
:Execute request;
stop
@enduml
```

## API

| Signature | Parameters and return |
|---|---|
| [`static org.w3c.dom.Document W3CDom.convert(org.jsoup.nodes.Document in)`](../src/main/java/org/jsoup/helper/W3CDom.java#L103-L105) | Convert a jsoup tree |
| [`W3CDom namespaceAware(boolean namespaceAware)`](../src/main/java/org/jsoup/helper/W3CDom.java#L80-L95) | Configure namespace handling |
| [`org.w3c.dom.Document fromJsoup(org.jsoup.nodes.Element in)`](../src/main/java/org/jsoup/helper/W3CDom.java#L203-L219) | Convert an element context |
| [`NodeList selectXpath(String xpath, org.w3c.dom.Node contextNode)`](../src/main/java/org/jsoup/helper/W3CDom.java#L274-L294) | Evaluate an XPath expression |
| [`<T extends org.jsoup.nodes.Node> List<T> sourceNodes(NodeList nodeList, Class<T> nodeType)`](../src/main/java/org/jsoup/helper/W3CDom.java#L303-L316) | Map selected W3C nodes to original jsoup nodes |
| [`static Regex compile(String regex)`](../src/main/java/org/jsoup/helper/Regex.java#L35) | Compile using the selected regex engine |
| [`static StreamParser DataUtil.streamParser(Path path, @Nullable Charset charset, String baseUri, Parser parser)`](../src/main/java/org/jsoup/helper/DataUtil.java#L139) | Open progressive file parsing |

## Dependencies

The W3C bridge uses JDK DOM and XPath facilities, while HTTP support uses JDK networking. Optional RE2J adds a linear-time regex engine when it is on the application classpath ([W3CDom.java:L1-L40](../src/main/java/org/jsoup/helper/W3CDom.java#L1-L40), [Regex.java:L1-L61](../src/main/java/org/jsoup/helper/Regex.java#L1-L61), [pom.xml:L626-L633](../pom.xml#L626-L633)).

## Setup

Use `-Djsoup.useHttpClient=false` to disable the Java 11 transport when diagnosing runtime differences. Use `-Djsoup.useRe2j=false` to select JDK regex even when RE2J is present ([RequestDispatch.java:L33-L50](../src/main/java/org/jsoup/helper/RequestDispatch.java#L33-L50), [Regex.java:L9-L61](../src/main/java/org/jsoup/helper/Regex.java#L9-L61)).

## Examples

Convert a tree when another Java component requires the standard W3C DOM type. Keep the two document types distinct so integration code does not confuse jsoup methods with JDK DOM methods ([W3CDom.java:L103-L105](../src/main/java/org/jsoup/helper/W3CDom.java#L103-L105)).

```java
import org.jsoup.Jsoup;
import org.jsoup.helper.W3CDom;

public class StandardDom {
    public static org.w3c.dom.Document convert(String html) {
        org.jsoup.nodes.Document source = Jsoup.parse(html);
        return W3CDom.convert(source);
    }
}
```

# 9. Internal implementation boundaries

## Overview

The `org.jsoup.internal` package contains shared implementation code rather than supported application extension points. Its package contract warns that these APIs may change without notice, even when individual classes are public ([package-info.java:L1-L8](../src/main/java/org/jsoup/internal/package-info.java#L1-L8)).

[StringUtil](../src/main/java/org/jsoup/internal/StringUtil.java#L1), [Normalizer](../src/main/java/org/jsoup/internal/Normalizer.java#L1), and [NamespaceBindings](../src/main/java/org/jsoup/internal/NamespaceBindings.java#L1) support text and namespace work. [CssMatching](../src/main/java/org/jsoup/internal/CssMatching.java#L1), [LegacyMatching](../src/main/java/org/jsoup/internal/LegacyMatching.java#L1), and [QueryMode](../src/main/java/org/jsoup/internal/QueryMode.java#L1) support selector behavior.

[ControllableInputStream](../src/main/java/org/jsoup/internal/ControllableInputStream.java#L1) and [SimpleStreamReader](../src/main/java/org/jsoup/internal/SimpleStreamReader.java#L1) support input handling. [SoftPool](../src/main/java/org/jsoup/internal/SoftPool.java#L1), [QuietAppendable](../src/main/java/org/jsoup/internal/QuietAppendable.java#L1), [LineMap](../src/main/java/org/jsoup/internal/LineMap.java#L1), and [SharedConstants](../src/main/java/org/jsoup/internal/SharedConstants.java#L1) provide pooling, output adaptation, source-coordinate mapping, and shared constants.

## Architecture

The parser, helpers, and selector implementation consume these utilities across package boundaries. Public visibility here permits internal reuse and does not establish a stable user API ([SharedConstants.java:L3-L7](../src/main/java/org/jsoup/internal/SharedConstants.java#L3-L7), [Parser.java:L3-L7](../src/main/java/org/jsoup/parser/Parser.java#L3-L7)).

```plantuml
@startuml
package parser
package helper
package select
package internal
parser ..> internal
helper ..> internal
select ..> internal
@enduml
```

## API

Do not build integrations against this package’s signatures. Prefer the public facade, parser settings, node methods, and selector contracts described above because the internal contract explicitly permits change ([package-info.java:L1-L8](../src/main/java/org/jsoup/internal/package-info.java#L1-L8)).

## Dependencies

Internal classes support the other implementation packages rather than define independent services. The build excludes this namespace from supported API compatibility comparisons ([pom.xml:L332-L340](../pom.xml#L332-L340)).

## Setup

Shared constants define the `jsoup.queryMode`, `jsoup.useHttpClient`, and `jsoup.useRe2j` property names. Configure their documented behavior through runtime properties rather than importing constants into application code ([SharedConstants.java:L20-L24](../src/main/java/org/jsoup/internal/SharedConstants.java#L20-L24)).

## Examples

Use JVM properties to inspect compatibility behavior without binding application source to internal types. This command runs the link-listing example with legacy HTTP transport and selector comparison enabled ([SharedConstants.java:L20-L24](../src/main/java/org/jsoup/internal/SharedConstants.java#L20-L24), [ListLinks.java:L19-L48](../src/main/java/org/jsoup/examples/ListLinks.java#L19-L48)).

```powershell
java -Djsoup.useHttpClient=false -Djsoup.queryMode=check -cp target/jsoup-1.24.2-SNAPSHOT-examples.jar org.jsoup.examples.ListLinks https://jsoup.org/
```

# 10. Runnable example programs

## Overview

The `org.jsoup.examples` package demonstrates complete command-line workflows built on public APIs. [ListLinks](../src/main/java/org/jsoup/examples/ListLinks.java#L18-L60) extracts links, [HtmlToPlainText](../src/main/java/org/jsoup/examples/HtmlToPlainText.java#L29-L55) formats page text, and [Wikipedia](../src/main/java/org/jsoup/examples/Wikipedia.java#L16-L30) demonstrates fetching and selecting content.

## Architecture

Examples compose connection, selection, and traversal operations rather than add another parsing engine. The examples artifact includes the library classes and selects the plain-text example as its manifest entry point ([pom.xml:L227-L245](../pom.xml#L227-L245)).

```plantuml
@startuml
actor Developer
Developer --> ListLinks : URL argument
Developer --> HtmlToPlainText : URL argument
Developer --> Wikipedia : run
ListLinks ..> Jsoup
HtmlToPlainText ..> NodeVisitor
Wikipedia ..> Jsoup
@enduml
```

## API

Each example exposes a `public static void main` entry point for command-line use. Consult its implementation for accepted arguments rather than treating example classes as a reusable application API ([ListLinks.java:L19-L48](../src/main/java/org/jsoup/examples/ListLinks.java#L19-L48), [HtmlToPlainText.java:L33-L55](../src/main/java/org/jsoup/examples/HtmlToPlainText.java#L33-L55), [Wikipedia.java:L17-L25](../src/main/java/org/jsoup/examples/Wikipedia.java#L17-L25)).

## Dependencies

Examples depend on the same core parsing, HTTP, and DOM packages available to applications. The normal jar and source artifact exclude the examples, while a separate `examples` classifier packages runnable demonstrations ([pom.xml:L181-L245](../pom.xml#L181-L245)).

## Setup

Run Maven packaging from the root to create the examples jar. Network examples require access to their target URLs and can fail with ordinary I/O or HTTP errors ([pom.xml:L227-L245](../pom.xml#L227-L245), [ListLinks.java:L19-L48](../src/main/java/org/jsoup/examples/ListLinks.java#L19-L48)).

## Examples

Use these commands to build and run the existing examples without creating another Java project. The explicit class invocation selects link listing, while the jar manifest selects plain-text output ([pom.xml:L227-L245](../pom.xml#L227-L245)).

```powershell
mvn package
java -cp target/jsoup-1.24.2-SNAPSHOT-examples.jar org.jsoup.examples.ListLinks https://jsoup.org/
java -jar target/jsoup-1.24.2-SNAPSHOT-examples.jar https://jsoup.org/
```

# 11. Testing and troubleshooting

The Maven lifecycle runs unit tests through Surefire and integration tests through Failsafe. CI uses JDKs 8, 17, and 25 on Linux, Windows, and macOS; these are repository configuration facts, not a claim that tests ran during documentation generation ([pom.xml:L281-L315](../pom.xml#L281-L315), [build.yml:L7-L31](../.github/workflows/build.yml#L7-L31)).

| Task | Root-directory command |
|---|---|
| Run unit tests | `mvn test` |
| Run lifecycle through integration verification | `mvn verify` |
| Include long-running integration tests | `mvn verify -Plong-running` |
| Build API documentation | `mvn javadoc:javadoc` |
| Package and check binary/source compatibility | `mvn package` |

The build compiles a Java 8 base and, on JDK 11 or later, a Java 11 overlay into a multi-release jar. It also checks Java and Android API usage, builds OSGi metadata, attaches source/Javadoc artifacts, and compares supported APIs against `1.23.2` ([pom.xml:L39-L46](../pom.xml#L39-L46), [pom.xml:L90-L179](../pom.xml#L90-L179), [pom.xml:L249-L365](../pom.xml#L249-L365)).

| Dependency | Role in this checkout |
|---|---|
| JSpecify `1.0.1` | Provided nullness annotations |
| RE2J `1.8` | Optional regex engine; applications must provide it to opt in |
| JUnit Jupiter `5.14.4` | Tests |
| Gson `2.14.0` | Test-side entity data handling |
| Netty, BOM `4.2.19.Final` | Test HTTP server and handlers |

These scopes keep test infrastructure out of the application’s normal library dependency set. Optional regex and provided annotations have different roles from the test-only libraries ([pom.xml:L586-L645](../pom.xml#L586-L645)).

| Symptom | Action and evidence |
|---|---|
| Relative URLs do not resolve | Supply the input’s base URI and check the URL attribute ([Node.java:L260](../src/main/java/org/jsoup/nodes/Node.java#L260)) |
| First match is absent | Handle the nullable result instead of immediately dereferencing it ([Element.java:L587](../src/main/java/org/jsoup/nodes/Element.java#L587)) |
| Network request fails | Distinguish timeout, HTTP status, unsupported MIME type, and other I/O failures ([Jsoup.java:L313-L332](../src/main/java/org/jsoup/Jsoup.java#L313-L332)) |
| Streaming memory keeps growing | Remove processed nodes; streaming alone retains the DOM ([StreamParser.java:L30-L36](../src/main/java/org/jsoup/parser/StreamParser.java#L30-L36)) |
| Streaming sibling selector is wrong | Complete the parse before sibling-dependent evaluation ([StreamParser.java:L53-L56](../src/main/java/org/jsoup/parser/StreamParser.java#L53-L56)) |
| Cleaned output contains escaped entities | Cleaning returns HTML, not plain text ([Jsoup.java:L366-L379](../src/main/java/org/jsoup/Jsoup.java#L366-L379)) |
| Selector behavior differs after upgrade | Check the version-specific query mode and compare behavior ([QueryMode.java:L3-L26](../src/main/java/org/jsoup/internal/QueryMode.java#L3-L26)) |
| HTTP transport behaves differently on newer Java | Try the URLConnection fallback and inspect proxy/SSL settings ([RequestDispatch.java:L33-L50](../src/main/java/org/jsoup/helper/RequestDispatch.java#L33-L50)) |

For detailed API overloads, use the linked source Javadocs alongside this workflow-oriented guide. The accompanying `.opencode/tmp/source_inventory.json` records Tree-sitter-extracted public declarations and source ranges, while `.opencode/tmp/code_blocks.json` records package-level architectural types.

Follow the repository’s [security policy](../SECURITY.md#L1-L29) for vulnerability reports and version support. The policy asks users to run current releases and directs private reports to the project’s GitHub security advisories or `security@jsoup.org`.
