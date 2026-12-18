# jsoup Developer Guide

## Table of Contents

- [1. Project and Quick Start](#1-project-and-quick-start)
- [2. Repository and Data Flow](#2-repository-and-data-flow)
- [3. Core Facade and Connections](#3-core-facade-and-connections): [Overview](#core-overview), [Architecture](#core-architecture), [API](#core-api), [Dependencies](#core-dependencies), [Setup](#core-setup), [Examples](#core-examples)
- [4. HTML and XML Parsing](#4-html-and-xml-parsing): [Overview](#parser-overview), [Architecture](#parser-architecture), [API](#parser-api), [Dependencies](#parser-dependencies), [Setup](#parser-setup), [Examples](#parser-examples)
- [5. DOM Nodes and Output](#5-dom-nodes-and-output): [Overview](#nodes-overview), [Architecture](#nodes-architecture), [API](#nodes-api), [Dependencies](#nodes-dependencies), [Setup](#nodes-setup), [Examples](#nodes-examples)
- [6. Selectors and Tree Traversal](#6-selectors-and-tree-traversal): [Overview](#select-overview), [Architecture](#select-architecture), [API](#select-api), [Dependencies](#select-dependencies), [Setup](#select-setup), [Examples](#select-examples)
- [7. Safe HTML Cleaning](#7-safe-html-cleaning): [Overview](#safety-overview), [Architecture](#safety-architecture), [API](#safety-api), [Dependencies](#safety-dependencies), [Setup](#safety-setup), [Examples](#safety-examples)
- [8. Helpers and Integration](#8-helpers-and-integration): [Overview](#helper-overview), [Architecture](#helper-architecture), [API](#helper-api), [Dependencies](#helper-dependencies), [Setup](#helper-setup), [Examples](#helper-examples)
- [9. Internal Runtime Utilities](#9-internal-runtime-utilities): [Overview](#internal-overview), [Architecture](#internal-architecture), [API](#internal-api), [Dependencies](#internal-dependencies), [Setup](#internal-setup), [Examples](#internal-examples)
- [10. Runnable Usage Examples](#10-runnable-usage-examples): [Overview](#examples-overview), [Architecture](#examples-architecture), [API](#examples-api), [Dependencies](#examples-dependencies), [Setup](#examples-setup), [Examples](#examples-examples)
- [11. Build Tests and Maintenance](#11-build-tests-and-maintenance)

## 1. Project and Quick Start

jsoup is a Java library for fetching, parsing, querying, changing, and cleaning HTML and XML. Its HTML parser builds a normalized DOM from real-world markup so callers can work with nodes rather than raw strings.

This checkout identifies itself as **1.24.2-SNAPSHOT**, not a published stable release. The Maven build targets a Java 8 base and adds a Java 11 overlay when built on JDK 11 or later; use either JDK 8 or JDK 11+ for the configured compilation profiles.

Sources: [project coordinates and purpose](../pom.xml#L4-L10), [Java 8 profile](../pom.xml#L392-L438), [multi-release profile](../pom.xml#L440-L531).

Add these coordinates to a Maven consumer after installing this checkout locally. The snapshot version below matches the source; it does not assert availability from a remote repository.

```xml
<dependency>
  <groupId>org.jsoup</groupId>
  <artifactId>jsoup</artifactId>
  <version>1.24.2-SNAPSHOT</version>
</dependency>
```

The following complete program parses local markup and resolves a relative link. It needs no network access and uses the [facade parsing API](../src/main/java/org/jsoup/Jsoup.java#L28-L79) and [absolute URL resolution](../src/main/java/org/jsoup/nodes/Node.java#L238-L266).

```java
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;

public class QuickStart {
    public static void main(String[] args) {
        Document doc = Jsoup.parse(
            "<a href='/guide'>Guide</a>", "https://example.com/");
        String link = doc.expectFirst("a[href]").absUrl("href");
        System.out.println(link);
    }
}
```

Output is `https://example.com/guide`. Later Java examples are method-body fragments unless they declare a class; add the imports shown by the quick start and those named in the surrounding source references.

## 2. Repository and Data Flow

The project is a single Maven library, with package boundaries rather than separate service deployments. The Java 11 module exports the core, helper, nodes, parser, safety, and select packages while keeping internal utilities outside its exported API.

| Location | Responsibility |
|---|---|
| `pom.xml` | Dependencies, compilation profiles, JARs, compatibility checks, test lifecycle |
| `src/main/java/org/jsoup` | Java 8 base source and all main library packages |
| `src/main/java11` | Java 11 HTTP transport, authentication overlay, module descriptor |
| `src/main/resources` | Packaged resources, including ProGuard rules |
| `src/test/java` | Tests and supporting test infrastructure |
| `src/test/java11` | Java 11-specific test sources |
| `src/test/resources` | HTML, XML, encoding, fuzz, certificate, and printer fixtures |
| `.github/workflows` | Build, CodeQL, and fuzz automation |

Sources: [build resources](../pom.xml#L376-L389), [Java 11 source and test configuration](../pom.xml#L448-L525), [module exports](../src/main/java11/module-info.java#L1-L12).

The facade hands input to I/O helpers or directly to the parser. Parsing creates nodes; selectors find nodes, mutation changes them, and cleaning creates a separate filtered document before output.

```plantuml
@startuml
actor Caller
Caller -> Jsoup : parse(input, baseUri)
Jsoup -> Parser : parse / parseInput
Parser -> TreeBuilder : parse(reader, baseUri, parser)
TreeBuilder -> Document : build node tree
Document -> Selector : select(query)
Selector --> Caller : matching elements
Caller -> Cleaner : clean(document)
Cleaner --> Caller : new filtered document
Caller -> Document : outerHtml()
@enduml
```

Sources: [parse delegation](../src/main/java/org/jsoup/Jsoup.java#L36-L78), [tree builder invocation](../src/main/java/org/jsoup/parser/Parser.java#L70-L96), [clean-copy workflow](../src/main/java/org/jsoup/safety/Cleaner.java#L55-L70), [serialization](../src/main/java/org/jsoup/nodes/Node.java#L879-L907).

## 3. Core Facade and Connections

<a id="core-overview"></a>
## Overview

`org.jsoup` is the consumer entry point for parsing and HTTP sessions. Its main types are [Jsoup](../src/main/java/org/jsoup/Jsoup.java#L20-L25), [Connection](../src/main/java/org/jsoup/Connection.java#L1-L100), and [Progress](../src/main/java/org/jsoup/Progress.java#L1-L18); dedicated exceptions distinguish HTTP status, MIME type, and serialization failures.

<a id="core-architecture"></a>
## Architecture

The facade uses static entry methods, while the connection interface supports fluent request setup. Each session can create a fresh request so callers reuse settings and cookies without sharing an executing request.

```plantuml
@startuml
class Jsoup
interface Connection
class HttpConnection
class Parser
Jsoup --> Parser
Jsoup --> HttpConnection
HttpConnection ..|> Connection
Connection --> Document
@enduml
```

Sources: [facade imports and delegation](../src/main/java/org/jsoup/Jsoup.java#L1-L123), [request cloning](../src/main/java/org/jsoup/helper/HttpConnection.java#L104-L140).

<a id="core-api"></a>
## API

| Public entry | Parameters and result |
|---|---|
| `Jsoup.parse(String html, String baseUri)` | Markup and origin URL → `Document`; the origin supports relative URLs |
| `Jsoup.parse(String html, String baseUri, Parser parser)` | Select HTML/XML configuration → `Document` |
| `Jsoup.parse(File/Path, String charsetName, String baseUri)` | Local input, optional charset, origin → `Document`; throws `IOException` |
| `Jsoup.parse(InputStream, String charsetName, String baseUri)` | Byte input with charset detection → `Document`; throws `IOException` |
| `Jsoup.parseBodyFragment(String bodyHtml, String baseUri)` | Body markup → shell document containing parsed nodes |
| `Jsoup.connect(String url)` | HTTP/HTTPS URL → configurable `Connection` |
| `Jsoup.newSession()` | No URL required → session connection |
| `Connection.get()` / `post()` | Execute request and parse → `Document`; throws `IOException` |
| `Connection.execute()` | Execute → `Connection.Response`, for status, headers, body or later parsing |
| `Connection.newRequest()` | Copy session settings into an independent request |

The parsing overloads also accept a custom parser for files, paths, and streams. Connection configuration covers method, headers, cookies, data, uploads, request body, proxy, authentication, TLS context, timeout, response size, redirect policy, parser, and progress callbacks.

Sources: [all facade overloads](../src/main/java/org/jsoup/Jsoup.java#L28-L333), [connection implementation API](../src/main/java/org/jsoup/helper/HttpConnection.java#L143-L407), [response API source](../src/main/java/org/jsoup/Connection.java#L911-L1050).

Use [HttpStatusException](../src/main/java/org/jsoup/HttpStatusException.java#L1-L25) and [UnsupportedMimeTypeException](../src/main/java/org/jsoup/UnsupportedMimeTypeException.java#L1-L30) to distinguish response failures. [SerializationException](../src/main/java/org/jsoup/SerializationException.java#L1-L48) wraps output failures, while `Progress<ProgressContext>` supplies progress events.

<a id="core-dependencies"></a>
## Dependencies

The facade depends on parser, DOM, safety, and helper packages. Network execution stays behind the connection abstraction, so string parsing does not require a remote service.

Source: [facade imports](../src/main/java/org/jsoup/Jsoup.java#L1-L18).

<a id="core-setup"></a>
## Setup

Set request options before calling an execution method. A session is safe to share across threads, but create a new request per operation and do not share that executing request between threads.

Source: [session lifecycle contract](../src/main/java/org/jsoup/Jsoup.java#L98-L123).

<a id="core-examples"></a>
## Examples

Reuse a session to keep common request settings and cookies. This fragment performs network I/O and belongs in a method that handles or declares `IOException`.

```java
org.jsoup.Connection session = Jsoup.newSession()
    .userAgent("ExampleCollector")
    .timeout(20000);
Document page = session.newRequest()
    .url("https://example.com/")
    .get();
System.out.println(page.title());
```

Source: [documented session usage](../src/main/java/org/jsoup/Jsoup.java#L98-L116).

## 4. HTML and XML Parsing

<a id="parser-overview"></a>
## Overview

`org.jsoup.parser` turns characters into a document or fragment. [Parser](../src/main/java/org/jsoup/parser/Parser.java#L15-L45) owns configuration, [HtmlTreeBuilder and XmlTreeBuilder](../src/main/java/org/jsoup/parser/Parser.java#L380-L399) choose tree-building rules, and [StreamParser](../src/main/java/org/jsoup/parser/StreamParser.java#L30-L59) exposes progressive consumption.

<a id="parser-architecture"></a>
## Architecture

The tree builder coordinates reading, tokens, and node construction. The package also contains `CharacterReader`, `TokenQueue`, `ParseSettings`, `ParseError`, `ParseErrorList`, `Tag`, and `TagSet` to support input handling, diagnostics, and tag behavior.

```plantuml
@startuml
class Parser
abstract class TreeBuilder
class HtmlTreeBuilder
class XmlTreeBuilder
class Tokeniser
class CharacterReader
Parser *-- TreeBuilder
HtmlTreeBuilder --|> TreeBuilder
XmlTreeBuilder --|> TreeBuilder
TreeBuilder --> Tokeniser
TreeBuilder --> CharacterReader
TreeBuilder --> Document
@enduml
```

Sources: [tree builder implementation](../src/main/java/org/jsoup/parser/TreeBuilder.java#L1-L140), [parser configuration](../src/main/java/org/jsoup/parser/Parser.java#L22-L68), [tag-set customization](../src/main/java/org/jsoup/parser/Parser.java#L241-L265).

<a id="parser-api"></a>
## API

| Public entry | Parameters and result |
|---|---|
| `Parser.htmlParser()` / `xmlParser()` | Factory → configured parser |
| `parseInput(String/Reader input, String baseUri)` | Complete input → `Document` |
| `parseFragmentInput(String/Reader, Element context, String baseUri)` | Context-sensitive fragment → `List<Node>` |
| `parseAttributes(String input)` | Standalone attribute text → `Attributes` |
| `setTrackErrors(int maxErrors)` / `getErrors()` | Configure bounded tracking; retrieve last parse errors |
| `setTrackPosition(boolean)` | Enable ranges on nodes; returns parser |
| `settings(ParseSettings)` / `tagSet(TagSet)` | Control case and tag behavior; returns parser |
| `setMaxDepth(int maxDepth)` | Limit open-element stack; value must be at least one |
| `newInstance()` | Independent copy of configuration and tree builder |
| `Parser.unescapeEntities(String, boolean inAttribute)` | Decode entities → string |
| `StreamParser.parse(Reader/String, String baseUri)` | Set lazy input; returns stream parser |
| `selectNext(String/Evaluator)` | Consume until next match → nullable element |
| `stream()` / `iterator()` | Completed elements, child before parent |
| `complete()` / `completeFragment()` | Finish input → document or fragment nodes |
| `stop()` / `close()` | Stop iteration / release input resources |

Sources: [parser API](../src/main/java/org/jsoup/parser/Parser.java#L47-L399), [streaming API](../src/main/java/org/jsoup/parser/StreamParser.java#L66-L323).

<a id="parser-dependencies"></a>
## Dependencies

Parsing depends on DOM nodes, validation, and internal input utilities. Streaming uses selector evaluators and visitor callbacks to emit completed elements without first consuming the entire input.

Sources: [parser imports](../src/main/java/org/jsoup/parser/Parser.java#L1-L13), [stream parser imports](../src/main/java/org/jsoup/parser/StreamParser.java#L1-L28).

<a id="parser-setup"></a>
## Setup

Error and position tracking are disabled by default; enable them before parsing when diagnostics matter. A parser serializes concurrent parse calls with a lock, so use `newInstance()` copies for independent work.

Streaming does not automatically discard emitted nodes; remove processed elements to reduce retained DOM memory. Close early-abandoned input, use one stream parser per thread, and finish parsing before using selectors that need all later siblings.

Sources: [tracking and concurrency](../src/main/java/org/jsoup/parser/Parser.java#L15-L34), [streaming memory and selector limits](../src/main/java/org/jsoup/parser/StreamParser.java#L30-L57).

<a id="parser-examples"></a>
## Examples

Track parse errors and source positions when investigating malformed input. The returned document still follows HTML parsing rules rather than treating each error as a fatal exception.

```java
org.jsoup.parser.Parser parser = org.jsoup.parser.Parser.htmlParser()
    .setTrackErrors(20)
    .setTrackPosition(true);
Document parsed = parser.parseInput("<p>Example", "");
System.out.println(parsed.body().text());
System.out.println(parser.getErrors().size());
System.out.println(parsed.expectFirst("p").sourceRange());
```

Consume selected items and remove them to avoid retaining processed subtrees. Import `org.jsoup.nodes.Element` and `org.jsoup.parser.StreamParser`; handle `IOException` in the enclosing method.

```java
try (org.jsoup.parser.StreamParser stream =
         new org.jsoup.parser.StreamParser(org.jsoup.parser.Parser.htmlParser())) {
    stream.parse("<ul><li>One</li><li>Two</li></ul>", "");
    org.jsoup.nodes.Element item;
    while ((item = stream.selectNext("li")) != null) {
        System.out.println(item.text());
        item.remove();
    }
}
```

Sources: [diagnostic configuration](../src/main/java/org/jsoup/parser/Parser.java#L155-L200), [progressive selection](../src/main/java/org/jsoup/parser/StreamParser.java#L275-L323).

## 5. DOM Nodes and Output

<a id="nodes-overview"></a>
## Overview

`org.jsoup.nodes` stores the mutable document tree and its output settings. [Node](../src/main/java/org/jsoup/nodes/Node.java#L26-L61) is the common base, [Element](../src/main/java/org/jsoup/nodes/Element.java#L56-L108) adds tags and child elements, and [Document](../src/main/java/org/jsoup/nodes/Document.java#L26-L74) adds document-level access.

<a id="nodes-architecture"></a>
## Architecture

Nodes track parents, siblings, attributes, and children so traversal and mutation operate on one tree. Text, CDATA, comments, raw data, document types, XML declarations, and processing instructions retain distinct node types rather than becoming element text.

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
Node <|-- LeafNode
LeafNode <|-- TextNode
Element o-- Attributes
Element o-- Node : children
@enduml
```

Sources: [node navigation](../src/main/java/org/jsoup/nodes/Node.java#L269-L375), [text-node source](../src/main/java/org/jsoup/nodes/TextNode.java#L1-L60), [form model](../src/main/java/org/jsoup/nodes/FormElement.java#L22-L62).

<a id="nodes-api"></a>
## API

| API family | Contract |
|---|---|
| `Document.head()`, `body()`, `title()` | Access structural elements and title text |
| `Document.outputSettings()` | Configure charset, escaping, HTML/XML syntax, indentation, pretty printing |
| `Element.text()`, `ownText()`, `wholeText()`, `data()` | Choose normalized descendant text, own text, unnormalized text, or raw data |
| `Element.text(String)` / `html(String)` | Replace content with text / parsed markup; returns element |
| `appendChild(Node)`, `appendElement(String)`, `appendText(String)` | Add nodes, tags, or literal text; returns element |
| `Node.attr(String)`, `attr(String,String)`, `absUrl(String)` | Read/write attributes or resolve URL attributes |
| `Node.remove()`, `replaceWith(Node)`, `wrap(String)`, `unwrap()` | Change tree structure |
| `clone()` / `shallowClone()` | Copy a subtree / copy without descendants |
| `outerHtml()` / `html()` | Serialize node and descendants / element inner content |
| `sourceRange()` / `Element.endSourceRange()` | Inspect tracked source ranges |
| `FormElement.formData()` / `submit()` | Collect form values / prepare a connection, not execute it |

`Attribute` and `Attributes` model individual attributes and their collection; `Entities` handles escaping and entity names. `Range` records source positions, while `NodeIterator` supports node iteration and `NodeInternals` provides cross-package implementation access.

The remaining leaf representations are `CDataNode`, `Comment`, `DataNode`, `DocumentType`, `ProcessingInstruction`, and `XmlDeclaration`. Use the type that preserves the source meaning rather than assuming every child is an element.

Sources: [document API and output settings](../src/main/java/org/jsoup/nodes/Document.java#L135-L547), [element text and mutation](../src/main/java/org/jsoup/nodes/Element.java#L818-L1089), [text access](../src/main/java/org/jsoup/nodes/Element.java#L1540-L1776), [node mutation and serialization](../src/main/java/org/jsoup/nodes/Node.java#L381-L538), [form submission](../src/main/java/org/jsoup/nodes/FormElement.java#L84-L155).

<a id="nodes-dependencies"></a>
## Dependencies

Elements use parser tags and selectors, while documents retain parser and connection context. Forms depend on the connection API to prepare submissions, linking the DOM back to HTTP workflows.

Sources: [element imports](../src/main/java/org/jsoup/nodes/Element.java#L1-L54), [document imports](../src/main/java/org/jsoup/nodes/Document.java#L1-L24), [form imports](../src/main/java/org/jsoup/nodes/FormElement.java#L1-L20).

<a id="nodes-setup"></a>
## Setup

Set a base URI when relative links must resolve outside the original markup. Configure document output settings when exact whitespace, encoding, or HTML/XML serialization matters.

Sources: [base URI resolution](../src/main/java/org/jsoup/nodes/Node.java#L214-L266), [output settings](../src/main/java/org/jsoup/nodes/Document.java#L335-L547).

<a id="nodes-examples"></a>
## Examples

Use text setters for literal text and markup setters only when you intend to parse HTML. Disabling pretty printing keeps the output compact.

```java
Document doc = Jsoup.parse("<main><h1>Old</h1></main>");
doc.expectFirst("h1").text("New <title>");
doc.expectFirst("main").appendElement("p").text("Added");
doc.outputSettings().prettyPrint(false);
String html = doc.body().html();
System.out.println(html);
```

Sources: [text setter](../src/main/java/org/jsoup/nodes/Element.java#L1700-L1730), [append element](../src/main/java/org/jsoup/nodes/Element.java#L917-L939), [pretty printing](../src/main/java/org/jsoup/nodes/Document.java#L437-L454).

## 6. Selectors and Tree Traversal

<a id="select-overview"></a>
## Overview

`org.jsoup.select` finds elements and other nodes, then traverses or filters their trees. [Selector](../src/main/java/org/jsoup/select/Selector.java#L14-L38) is the query entry, `QueryParser` builds `Evaluator` objects, and `Elements` and `Nodes` carry results.

<a id="select-architecture"></a>
## Architecture

Query parsing builds evaluators, which collection and traversal code apply to nodes. `CombiningEvaluator` composes tests, `Collector` gathers matches, and `EvaluatorInternals` connects internal evaluation operations.

```plantuml
@startuml
class Selector
class QueryParser
abstract class Evaluator
class Collector
class NodeTraversor
interface NodeVisitor
interface NodeFilter
Selector --> QueryParser
QueryParser --> Evaluator
Selector --> Collector
NodeTraversor --> NodeVisitor
NodeTraversor --> NodeFilter
@enduml
```

Sources: [selector implementation](../src/main/java/org/jsoup/select/Selector.java#L272-L340), [traversor entry points](../src/main/java/org/jsoup/select/NodeTraversor.java#L18-L115).

<a id="select-api"></a>
## API

| Entry | Parameters and result |
|---|---|
| `Element.select(String/Evaluator)` | Query → `Elements`, empty on no match |
| `selectFirst(String/Evaluator)` | Query → nullable first element |
| `expectFirst(String)` | Query → element; throws `IllegalArgumentException` on no match |
| `selectStream(String/Evaluator)` | Query → stream of elements |
| `selectNodes(String, Class<T>)` | Node query and required type → `Nodes<T>` |
| `selectXpath(String)` | XPath expression → elements |
| `selectXpath(String, Class<T>)` | XPath and node type → typed list |
| `Selector.evaluatorOf(String)` | Compile a reusable selector |
| `NodeVisitor.head(Node,int)` / `tail(Node,int)` | Entry/exit callbacks with depth |
| `NodeTraversor.traverse(NodeVisitor, Node)` | Visit a subtree |
| `NodeTraversor.filter(NodeFilter, Node)` | Traverse with filter decisions |

CSS syntax includes tags, IDs, classes, attributes, combinators, structural tests, text/regex tests, and logical groups such as `:has`, `:is`, and `:not`. Node selectors include `::text`, `::comment`, `::data`, `::cdata`, `::pi`, `::leafnode`, and `::node`; use node-result methods when retrieving leaf nodes.

Sources: [element selection signatures](../src/main/java/org/jsoup/nodes/Element.java#L502-L808), [selector syntax](../src/main/java/org/jsoup/select/Selector.java#L40-L159), [visitor contract](../src/main/java/org/jsoup/select/NodeVisitor.java#L26-L75), [filter results](../src/main/java/org/jsoup/select/NodeFilter.java#L25-L69).

<a id="select-dependencies"></a>
## Dependencies

Selectors depend on DOM nodes, parser token utilities, and internal matching rules. XPath selection uses the W3C DOM bridge described in [Helpers and Integration](#8-helpers-and-integration).

Sources: [selector imports](../src/main/java/org/jsoup/select/Selector.java#L1-L12), [XPath delegation](../src/main/java/org/jsoup/nodes/Element.java#L771-L808).

<a id="select-setup"></a>
## Setup

Set `jsoup.queryMode` to `legacy`, `web`, or `check` before running queries. Legacy mode can include the starting element; Web mode returns descendants and changes case, namespace, scope, and `~=` token matching rules.

Check mode returns legacy results while reporting supported query differences to standard error. It adds work by comparing both modes; streams, node queries, supplied evaluators, and convenience finders do not receive those checks.

Source: [query-mode contract and limitations](../src/main/java/org/jsoup/select/Selector.java#L193-L243).

<a id="select-examples"></a>
## Examples

Select links by attributes and retrieve comments through the node API. This avoids treating comments as ordinary elements.

```java
Document doc = Jsoup.parse("<article><!-- TODO --><a href='/x'>X</a></article>");
org.jsoup.select.Elements links = doc.select("article a[href]");
org.jsoup.select.Nodes<org.jsoup.nodes.Comment> comments =
    doc.selectNodes("article ::comment", org.jsoup.nodes.Comment.class);
System.out.println(links.size());
System.out.println(comments.size());
```

Source: [node-selector examples](../src/main/java/org/jsoup/select/Selector.java#L128-L159).

## 7. Safe HTML Cleaning

<a id="safety-overview"></a>
## Overview

`org.jsoup.safety` filters untrusted body HTML through an explicit allow-list. [Safelist](../src/main/java/org/jsoup/safety/Safelist.java#L73-L105) defines policy, and [Cleaner](../src/main/java/org/jsoup/safety/Cleaner.java#L23-L69) copies accepted content into a new document rather than changing the original.

<a id="safety-architecture"></a>
## Architecture

Cleaning visits source nodes, checks tags and attributes, and applies enforced attributes to accepted output. URL attributes pass protocol rules, so preserving a tag alone does not imply preserving every URL.

```plantuml
@startuml
start
:Parse untrusted body HTML;
:Create clean document shell;
:Visit source nodes;
if (Allowed tag or text?) then (yes)
  :Copy safe content and attributes;
  :Apply enforced attributes;
else (no)
  :Discard unsafe node representation;
endif
:Return cleaned body HTML;
stop
@enduml
```

Sources: [cleaning traversal](../src/main/java/org/jsoup/safety/Cleaner.java#L135-L234), [facade cleaning workflow](../src/main/java/org/jsoup/Jsoup.java#L335-L355).

<a id="safety-api"></a>
## API

| Entry | Contract |
|---|---|
| `Safelist.none()`, `simpleText()`, `basic()`, `basicWithImages()`, `relaxed()` | New policy presets of increasing permitted markup |
| `addTags(String...)` / `removeTags(String...)` | Change allowed tag names |
| `addAttributes(String tag, String...)` | Allow attributes for a tag |
| `addProtocols(String tag, String attr, String...)` | Restrict URL schemes |
| `addEnforcedAttribute(String tag, String attr, String value)` | Require a value on accepted tags |
| `preserveRelativeLinks(boolean)` | Control relative-link preservation |
| `new Safelist(Safelist copy)` | Independent policy variant |
| `Cleaner.clean(Document)` | Dirty document → new clean document |
| `Cleaner.isValid(Document)` / `isValidBodyHtml(String)` | Check input → boolean |
| `Jsoup.clean(String, String baseUri, Safelist)` | Body fragment → cleaned HTML string |
| `Jsoup.isValid(String, Safelist)` | Body validity → boolean, not sanitized output |

Sources: [policy API](../src/main/java/org/jsoup/safety/Safelist.java#L96-L552), [cleaner API](../src/main/java/org/jsoup/safety/Cleaner.java#L46-L132), [facade validation warning](../src/main/java/org/jsoup/Jsoup.java#L413-L435).

<a id="safety-dependencies"></a>
## Dependencies

The cleaner uses parser, DOM, and visitor APIs to normalize input and copy accepted nodes. Policy controls tags, attributes, protocols, and enforced values rather than delegating sanitization to an external service.

Source: [cleaner imports and traversal](../src/main/java/org/jsoup/safety/Cleaner.java#L1-L19).

<a id="safety-setup"></a>
## Setup

Configure a policy before sharing a cleaner across threads; the cleaner retains that policy directly. Always store or display the cleaned result, even if a separate validity check succeeds.

Sources: [concurrency and policy ownership](../src/main/java/org/jsoup/safety/Cleaner.java#L38-L40), [validation is not normalization](../src/main/java/org/jsoup/Jsoup.java#L413-L420).

<a id="safety-examples"></a>
## Examples

Clean a fragment before storing user content, and keep the returned HTML rather than the original. The base URI allows safe relative URLs to resolve.

```java
org.jsoup.safety.Safelist policy = org.jsoup.safety.Safelist.basic();
String dirty = "<p>Hello <script>alert(1)</script><a href='/help'>Help</a></p>";
String cleaned = Jsoup.clean(dirty, "https://example.com/", policy);
Document safe = Jsoup.parseBodyFragment(cleaned);
System.out.println(safe.body().html());
System.out.println(safe.body().text());
```

Source: [clean API and HTML-versus-text warning](../src/main/java/org/jsoup/Jsoup.java#L335-L389).

## 8. Helpers and Integration

<a id="helper-overview"></a>
## Overview

`org.jsoup.helper` implements I/O, HTTP, validation, regex adaptation, and W3C DOM integration. Its public types include `DataUtil`, `HttpConnection`, `RequestAuthenticator`, `Regex`, `Validate`, `ValidationException`, and `W3CDom`.

Use the facade for routine parsing and fetching, then use helpers when integrating with JAXP or configuring specialized behavior. This keeps ordinary callers independent of transport implementation details.

Sources: [facade helper delegation](../src/main/java/org/jsoup/Jsoup.java#L1-L18), [W3C bridge](../src/main/java/org/jsoup/helper/W3CDom.java#L51-L103), [regex engine adapter](../src/main/java/org/jsoup/helper/Regex.java#L1-L61).

<a id="helper-architecture"></a>
## Architecture

Request dispatch selects the Java 11 HTTP client when available and enabled, otherwise it uses the URL-connection executor. A custom socket factory or SOCKS proxy also selects the URL-connection route.

```plantuml
@startuml
class HttpConnection
class RequestDispatch
class HttpClientExecutor
class UrlConnectionExecutor
HttpConnection --> RequestDispatch
RequestDispatch --> HttpClientExecutor : available and eligible
RequestDispatch --> UrlConnectionExecutor : fallback
class W3CDom
W3CDom --> "org.w3c.dom.Document" : convert
@enduml
```

Source: [transport selection](../src/main/java/org/jsoup/helper/RequestDispatch.java#L12-L50).

<a id="helper-api"></a>
## API

| Public entry | Parameters and result |
|---|---|
| `W3CDom.convert(org.jsoup.nodes.Document)` | jsoup document → W3C document |
| `W3CDom.fromJsoup(Document/Element)` | Convert while retaining source-node mappings |
| `W3CDom.selectXpath(String, Document/Node)` | XPath expression and context → W3C `NodeList` |
| `W3CDom.sourceNodes(NodeList, Class<T>)` | Convert selected W3C nodes back to source node list |
| `W3CDom.asString(Document, Map<String,String>)` | W3C document and transform properties → serialized string |
| `Regex.compile(String)` | Pattern text → regex adapter |
| `Regex.fromPattern(Pattern)` | Existing JDK pattern → regex adapter |
| `Regex.matcher(CharSequence).find()` | Test whether a match exists |
| `Regex.usingRe2j()` | Report selected engine availability |
| `Connection.auth(RequestAuthenticator)` | Supply per-request authentication callback |

`DataUtil` supplies input loading and character-set handling for the facade. `Validate` reports invalid arguments through validation exceptions; callers normally encounter these checks through public entry points.

Sources: [W3C APIs](../src/main/java/org/jsoup/helper/W3CDom.java#L70-L335), [regex APIs](../src/main/java/org/jsoup/helper/Regex.java#L19-L117), [authentication interface](../src/main/java/org/jsoup/helper/RequestAuthenticator.java#L14-L92), [facade loading](../src/main/java/org/jsoup/Jsoup.java#L125-L284).

<a id="helper-dependencies"></a>
## Dependencies

The Java 11 module requires `java.xml` transitively and declares static requirements for `java.net.http` and JSpecify. RE2/J is an optional compile dependency; Gson, JUnit, and Netty support tests rather than ordinary runtime parsing.

Sources: [module requirements](../src/main/java11/module-info.java#L9-L11), [dependency scopes](../pom.xml#L586-L646).

<a id="helper-setup"></a>
## Setup

Use `-Djsoup.useHttpClient=false` to select the URL-connection transport. Add RE2/J to the consumer classpath to enable its regex adapter, or set `-Djsoup.useRe2j=false` to retain the JDK regex engine.

Sources: [HTTP property](../src/main/java/org/jsoup/helper/RequestDispatch.java#L33-L49), [RE2/J selection](../src/main/java/org/jsoup/helper/Regex.java#L10-L61).

<a id="helper-examples"></a>
## Examples

Convert a parsed page when an integration expects the standard W3C DOM. Keep jsoup nodes for ordinary HTML work and cross the bridge only at that boundary.

```java
Document source = Jsoup.parse("<html><body><p>Bridge</p></body></html>");
org.w3c.dom.Document converted =
    org.jsoup.helper.W3CDom.convert(source);
String rootName = converted.getDocumentElement().getTagName();
System.out.println(rootName);
```

Source: [conversion factory](../src/main/java/org/jsoup/helper/W3CDom.java#L96-L105).

## 9. Internal Runtime Utilities

<a id="internal-overview"></a>
## Overview

`org.jsoup.internal` supports the other packages but is not a stable consumer API. Its package warning explicitly permits changes without notice, and the Java module does not export it.

Sources: [internal package contract](../src/main/java/org/jsoup/internal/package-info.java#L1-L8), [export boundary](../src/main/java11/module-info.java#L1-L12).

<a id="internal-architecture"></a>
## Architecture

Input helpers handle bounded reads and buffering, while pools and string helpers reduce repeated temporary work. Matching utilities and namespace bindings support selector behavior across HTML and XML trees.

```plantuml
@startuml
package "org.jsoup.internal" {
  class ControllableInputStream
  class StringUtil
  class SoftPool
  class QueryMode
  class NamespaceBindings
}
HttpConnection --> ControllableInputStream
Selector --> QueryMode
W3CDom --> NamespaceBindings
@enduml
```

Sources: [HTTP internal dependencies](../src/main/java/org/jsoup/helper/HttpConnection.java#L1-L53), [selector query-mode dependency](../src/main/java/org/jsoup/select/Selector.java#L1-L12), [namespace bridge dependency](../src/main/java/org/jsoup/helper/W3CDom.java#L1-L15).

<a id="internal-api"></a>
## API

Treat public declarations here as implementation access, not an extension contract. The extracted types are `ControllableInputStream`, `CssMatching`, `LegacyMatching`, `LineMap`, `NamespaceBindings`, `Normalizer`, `QueryMode`, `QuietAppendable`, `SharedConstants`, `SimpleStreamReader`, `SoftPool`, and `StringUtil`.

`SharedConstants` centralizes buffer size, internal metadata keys, and the property names used for query mode, HTTP transport, and RE2/J. Consumers should configure the documented properties rather than import the constants class.

Sources: [shared constants and warning](../src/main/java/org/jsoup/internal/SharedConstants.java#L3-L26), [unsupported package](../src/main/java/org/jsoup/internal/package-info.java#L1-L8).

<a id="internal-dependencies"></a>
## Dependencies

These utilities serve helper, parser, DOM, and selector implementation needs. Their cross-package visibility does not override the module boundary or package-level compatibility warning.

Sources: [parser internal use](../src/main/java/org/jsoup/parser/TreeBuilder.java#L1-L30), [element internal use](../src/main/java/org/jsoup/nodes/Element.java#L1-L30).

<a id="internal-setup"></a>
## Setup

No separate internal service needs deployment or credentials. Query, HTTP, and regex choices use JVM properties named in the shared constants; configure them through the supported behavior described in earlier chapters.

Source: [property names](../src/main/java/org/jsoup/internal/SharedConstants.java#L20-L24).

<a id="internal-examples"></a>
## Examples

Enable compatibility diagnostics without importing internal classes. Run the same queries as your application to expose differences before changing the query mode.

```java
System.setProperty("jsoup.queryMode", "check");
Document doc = Jsoup.parse("<div id='outer'><div id='inner'></div></div>");
org.jsoup.nodes.Element outer = doc.expectFirst("#outer");
org.jsoup.select.Elements matches = outer.select("div");
System.out.println(matches.size());
```

Source: [check-mode behavior and example](../src/main/java/org/jsoup/select/Selector.java#L224-L243).

## 10. Runnable Usage Examples

<a id="examples-overview"></a>
## Overview

`org.jsoup.examples` demonstrates command-line use of fetching, selectors, and tree traversal. `ListLinks` prints discovered resources, `HtmlToPlainText` formats a document as text, and `Wikipedia` demonstrates table selection.

Sources: [ListLinks](../src/main/java/org/jsoup/examples/ListLinks.java#L18-L60), [HtmlToPlainText](../src/main/java/org/jsoup/examples/HtmlToPlainText.java#L29-L55), [Wikipedia](../src/main/java/org/jsoup/examples/Wikipedia.java#L16-L30).

<a id="examples-architecture"></a>
## Architecture

Each example is a standalone entry point built from the same public APIs as a consumer. The text formatter uses visitor callbacks, illustrating how traversal can produce output other than HTML.

```plantuml
@startuml
class ListLinks
class HtmlToPlainText
class Wikipedia
ListLinks --> Jsoup
ListLinks --> Elements
HtmlToPlainText --> NodeVisitor
Wikipedia --> Jsoup
@enduml
```

Sources: [link extraction](../src/main/java/org/jsoup/examples/ListLinks.java#L19-L48), [formatting callbacks](../src/main/java/org/jsoup/examples/HtmlToPlainText.java#L57-L97).

<a id="examples-api"></a>
## API

The executable interface is each class's `public static void main(String[] args)` or varargs equivalent. These are sample applications, not a new library service or plugin API.

Sources: [example entry signatures](../src/main/java/org/jsoup/examples/ListLinks.java#L19-L25), [text CLI](../src/main/java/org/jsoup/examples/HtmlToPlainText.java#L33-L55).

<a id="examples-dependencies"></a>
## Dependencies

The examples use the jsoup facade, DOM, selector, and visitor APIs. Their URL-based workflows require network access, unlike the local quick-start program.

Sources: [ListLinks imports and fetch](../src/main/java/org/jsoup/examples/ListLinks.java#L1-L30), [Wikipedia fetch](../src/main/java/org/jsoup/examples/Wikipedia.java#L1-L25).

<a id="examples-setup"></a>
## Setup

The main JAR excludes example classes, while a separate `examples` classifier JAR includes them. The examples JAR declares the text formatter as its main class.

Source: [JAR packaging rules](../pom.xml#L215-L245).

<a id="examples-examples"></a>
## Examples

After packaging, launch the link-listing example with the examples artifact on the classpath. Replace the URL with a page you are authorized to fetch.

```shell
java -cp target/jsoup-1.24.2-SNAPSHOT-examples.jar org.jsoup.examples.ListLinks https://example.com/
```

Sources: [artifact version](../pom.xml#L6-L8), [examples classifier](../pom.xml#L228-L245), [URL argument](../src/main/java/org/jsoup/examples/ListLinks.java#L19-L25).

## 11. Build Tests and Maintenance

Run Maven from the repository root with a configured JDK. The commands below compile, test, verify, generate API documentation, or install the snapshot locally; they are usage instructions, not a claim that this guide executed the builds.

```shell
mvn compile
mvn test
mvn verify
mvn javadoc:javadoc
mvn install
```

The build separates unit testing through Surefire from integration testing through Failsafe. Long-running integration tests are excluded by default; `mvn verify -Plong-running` clears that exclusion.

Sources: [Surefire and Failsafe](../pom.xml#L281-L316), [long-running profile](../pom.xml#L559-L564), [CI compile and verify](../.github/workflows/build.yml#L27-L31).

| Build concern | Configuration and effect |
|---|---|
| Java compatibility | Java 8 base; Java 11 overlay with multi-release output |
| API compatibility | Animal Sniffer checks Java 8 and Android API signatures; Android checking includes explicit desugaring-related ignores |
| Release compatibility | japicmp compares against `1.23.2` and checks source/binary incompatibility |
| Artifacts | Main, sources, Javadoc, and examples JARs; multi-release manifest |
| OSGi | Bundle plugin writes exported-package and optional annotation metadata |
| Release signing | `release-sign-artifacts` activates when `performRelease=true` |
| CI | Linux, Windows, macOS; JDK 8, 17, 25 matrix |

Sources: [compatibility checks](../pom.xml#L90-L157), [artifact plugins](../pom.xml#L159-L271), [japicmp rules](../pom.xml#L317-L365), [signing profile](../pom.xml#L533-L558), [CI matrix](../.github/workflows/build.yml#L6-L25).

| Dependency | Version in this checkout | Scope and role |
|---|---|---|
| JSpecify | `1.0.1` | Provided nullness annotations |
| RE2/J | `1.8` | Optional regex engine |
| JUnit Jupiter | `5.14.4` | Test framework |
| Gson | `2.14.0` | Test-side entity data fetching |
| Netty HTTP and handler | BOM `4.2.19.Final` | Test webserver and SSL support |

Source: [dependency declarations and BOM](../pom.xml#L586-L646).

When diagnosing behavior, first match the input type and API to the intended workflow. Keep malformed HTML recovery, sanitizer rejection, missing selector matches, and transport failures separate so fixes address the right layer.

| Symptom | Action and evidence |
|---|---|
| Relative URLs do not resolve | Supply a base URI; inspect [absolute URL resolution](../src/main/java/org/jsoup/nodes/Node.java#L238-L266) |
| No selector result | Handle nullable `selectFirst` or use `expectFirst` to fail explicitly; inspect [selection contracts](../src/main/java/org/jsoup/nodes/Element.java#L575-L619) |
| Different matches after query changes | Run check mode and review [mode differences](../src/main/java/org/jsoup/select/Selector.java#L193-L243) |
| Late-sibling selector fails while streaming | Call `complete()` before sibling-dependent tests; see [streaming limits](../src/main/java/org/jsoup/parser/StreamParser.java#L53-L56) |
| Memory grows during progressive parsing | Remove processed subtrees; see [streaming retention](../src/main/java/org/jsoup/parser/StreamParser.java#L30-L36) |
| Clean output loses tags or links | Review tag, attribute, and protocol rules; see [Safelist](../src/main/java/org/jsoup/safety/Safelist.java#L254-L552) |
| Cleaning returns escaped text | Cleaning returns HTML, not plain text; use [text access after cleaning](../src/main/java/org/jsoup/Jsoup.java#L366-L379) |
| HTTP or MIME failure | Handle the specific response exceptions and configure request policy deliberately; see [fetch errors](../src/main/java/org/jsoup/Jsoup.java#L312-L333) |
| XML needs distinct parsing rules | Supply [Parser.xmlParser()](../src/main/java/org/jsoup/parser/Parser.java#L391-L398) instead of the default HTML parser |

For repeated queries, compile an evaluator once rather than repeatedly parsing its string. For parallel parsing, copy parser configuration; for large inputs, combine streaming with explicit node removal.

Sources: [compiled streaming evaluators](../src/main/java/org/jsoup/parser/StreamParser.java#L240-L248), [parser copies](../src/main/java/org/jsoup/parser/Parser.java#L15-L20), [stream memory strategy](../src/main/java/org/jsoup/parser/StreamParser.java#L30-L47).

The project uses the MIT license and asks contributors to provide focused changes and runnable bug cases. Its contribution policy rejects AI-written code and issue/PR/discussion copy; this locally generated guide should not be submitted upstream as authored project text.

Security fixes are not backported, so follow the latest supported release guidance. Report vulnerabilities through private advisories or the security email rather than the ordinary issue tracker.

Sources: [license](../LICENSE#L1-L21), [contribution policy](../.github/CONTRIBUTING.md#L5-L18), [security policy](../SECURITY.md#L3-L25).
