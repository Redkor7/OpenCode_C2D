# jsoup Developer Guide

## Table of Contents

- [1. Project Overview](#1-project-overview)
- [2. Getting Started](#2-getting-started)
- [3. Public Facade](#3-public-facade): [Overview](#overview), [Architecture](#architecture), [API](#api), [Dependencies](#dependencies), [Setup](#setup), [Examples](#examples)
- [4. Parsing Engine](#4-parsing-engine): [Overview](#overview-1), [Architecture](#architecture-1), [API](#api-1), [Dependencies](#dependencies-1), [Setup](#setup-1), [Examples](#examples-1)
- [5. Document Model](#5-document-model): [Overview](#overview-2), [Architecture](#architecture-2), [API](#api-2), [Dependencies](#dependencies-2), [Setup](#setup-2), [Examples](#examples-2)
- [6. Selection and Traversal](#6-selection-and-traversal): [Overview](#overview-3), [Architecture](#architecture-3), [API](#api-3), [Dependencies](#dependencies-3), [Setup](#setup-3), [Examples](#examples-3)
- [7. HTML Safety](#7-html-safety): [Overview](#overview-4), [Architecture](#architecture-4), [API](#api-4), [Dependencies](#dependencies-4), [Setup](#setup-4), [Examples](#examples-4)
- [8. Transport and Integration](#8-transport-and-integration): [Overview](#overview-5), [Architecture](#architecture-5), [API](#api-5), [Dependencies](#dependencies-5), [Setup](#setup-5), [Examples](#examples-5)
- [9. Internal Utilities](#9-internal-utilities): [Overview](#overview-6), [Architecture](#architecture-6), [API](#api-6), [Dependencies](#dependencies-6), [Setup](#setup-6), [Examples](#examples-6)
- [10. Runnable Examples](#10-runnable-examples): [Overview](#overview-7), [Architecture](#architecture-7), [API](#api-7), [Dependencies](#dependencies-7), [Setup](#setup-7), [Examples](#examples-7)
- [11. Development and Troubleshooting](#11-development-and-troubleshooting)

# 1. Project Overview

jsoup is a Java library for fetching, parsing, querying, changing, and cleaning HTML and XML. This checkout declares `org.jsoup:jsoup:1.24.2-SNAPSHOT`; it is not a claim about the latest published release ([pom.xml:L4-10](../pom.xml#L4-L10)).

Start with the facade for ordinary input, then use the document model to inspect results. Read the parser and transport chapters when you need custom parsing rules or request settings ([Jsoup.java:L20-95](../src/main/java/org/jsoup/Jsoup.java#L20-L95)).

| Repository location | Responsibility |
|---|---|
| `src/main/java/org/jsoup` | Public entry points, connection contracts, callbacks, and exceptions |
| `src/main/java/org/jsoup/parser` | HTML/XML parsing, tokens, tag rules, diagnostics, and progressive parsing |
| `src/main/java/org/jsoup/nodes` | Mutable document tree and output serialization |
| `src/main/java/org/jsoup/select` | CSS selection, result collections, and tree traversal |
| `src/main/java/org/jsoup/safety` | Allow-list HTML cleaning |
| `src/main/java/org/jsoup/helper` | HTTP, input decoding, authentication, W3C conversion, and regex integration |
| `src/main/java/org/jsoup/internal` | Unsupported implementation utilities shared across packages |
| `src/main/java/org/jsoup/examples` | Runnable usage demonstrations |
| `src/main/java11` | Java 11 HTTP implementation and module descriptor |
| `src/test/java`, `src/test/java11`, `src/test/resources` | Tests and fixtures |
| `.github/workflows/build.yml` | Cross-platform Java build matrix |

The library has no application server to start. Its public API connects input decoding and parsing to a mutable DOM, with selectors and cleaning operating on that tree ([Jsoup.java:L136-138](../src/main/java/org/jsoup/Jsoup.java#L136-L138), [Parser.java:L89-96](../src/main/java/org/jsoup/parser/Parser.java#L89-L96), [Cleaner.java:L62-69](../src/main/java/org/jsoup/safety/Cleaner.java#L62-L69)).

```plantuml
@startuml
actor Application
component "Jsoup facade" as J
component "HTTP / DataUtil" as H
component "Parser / TreeBuilder" as P
component "nodes DOM" as D
component "select" as S
component "safety Cleaner" as C
Application --> J
J --> H : URL or byte input
J --> P : string input
H --> P : decoded input
P --> D : build
S --> D : query / traverse
C --> D : copy allowed content
@enduml
```

The API tables below describe the main workflow contracts rather than every overload. For declaration-level navigation, the accompanying [source inventory](tmp/source_inventory.json) records Tree-sitter-extracted signatures and line ranges across both production source roots.

# 2. Getting Started

Use Maven with JDK 8 or JDK 11+ to build the profiles defined here. Prefer JDK 17 for a development build that also compiles the Java 11 overlay; the CI matrix tests Java 8, 17, and 25 ([pom.xml:L392-531](../pom.xml#L392-L531), [build.yml:L7-31](../.github/workflows/build.yml#L7-L31)).

Run these commands from the repository root to test and install this snapshot. Installation makes the exact checkout version available to a local Maven consumer; publishing it to a remote repository is a separate release concern ([pom.xml:L6-8](../pom.xml#L6-L8), [pom.xml:L291-316](../pom.xml#L291-L316)).

```powershell
Set-Location 'D:\VSOpenCode\C2D_skills\java-doc-test\jsoup'
mvn test
mvn verify
mvn install
```

After local installation, add this dependency to a consuming Maven project. Match the snapshot version to this checkout rather than substituting an unverified release number ([pom.xml:L6-8](../pom.xml#L6-L8)).

```xml
<dependency>
  <groupId>org.jsoup</groupId>
  <artifactId>jsoup</artifactId>
  <version>1.24.2-SNAPSHOT</version>
</dependency>
```

This complete example parses an in-memory string, so it needs no network service. Its output is `Hello jsoup`, demonstrating the difference between markup input and extracted text ([Jsoup.java:L77-79](../src/main/java/org/jsoup/Jsoup.java#L77-L79), [Element.java:L1557-1561](../src/main/java/org/jsoup/nodes/Element.java#L1557-L1561)).

```java
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;

public class ParseExample {
    public static void main(String[] args) {
        Document doc = Jsoup.parse("<p>Hello <b>jsoup</b></p>");
        System.out.println(doc.body().text());
    }
}
```

# 3. Public Facade

## Overview

The `org.jsoup` package provides the normal entry point for applications. [Jsoup](../src/main/java/org/jsoup/Jsoup.java#L25-L437) wraps parsing, sessions, and cleaning, while [Connection](../src/main/java/org/jsoup/Connection.java#L47-L1107) defines the fluent HTTP contract.

## Architecture

The facade delegates work rather than keeping a separate application model. Parsing yields a document, while a connection can return either a parsed document or a response for explicit body handling ([Jsoup.java:L36-51](../src/main/java/org/jsoup/Jsoup.java#L36-L51), [Connection.java:L464-486](../src/main/java/org/jsoup/Connection.java#L464-L486)).

```plantuml
@startuml
class Jsoup
interface Connection
interface "Connection.Response" as Response
class Document
class Parser
Jsoup ..> Parser : parse
Jsoup ..> Connection : connect / newSession
Connection ..> Response : execute
Connection ..> Document : get / post
Response ..> Document : parse
@enduml
```

## API

| Signature | Parameters and result | Contract |
|---|---|---|
| `Jsoup.parse(String html, String baseUri)` | Markup and URL context → `Document` | Balances HTML and resolves relative URLs using context |
| `Jsoup.parse(String html, String baseUri, Parser parser)` | Markup, URL context, parsing policy → `Document` | Supports alternate XML parsing |
| `Jsoup.parse(File/Path input, String charsetName, String baseUri)` | Input, nullable charset, URL context → `Document` | Throws `IOException`; null enables charset detection |
| `Jsoup.parse(InputStream in, String charsetName, String baseUri)` | Byte input and context → `Document` | Decodes input through the loading helper |
| `Jsoup.parseBodyFragment(String html, String baseUri)` | Body markup and context → `Document` | Creates a shell with the fragment in its body |
| `Jsoup.connect(String url)` | HTTP(S) URL → `Connection` | Configure before executing |
| `Jsoup.newSession()` | No arguments → reusable `Connection` session | Share settings and cookies via new requests |
| `Connection.get()` / `post()` | Configured request → `Document` | Executes and parses; throws `IOException` |
| `Connection.execute()` | Configured request → `Response` | Inspect status, headers, bytes, or parse explicitly |
| `Jsoup.clean(String html, Safelist policy)` | Body markup and policy → `String` | Returns HTML, not decoded plain text |

Sources: [parse overloads:L36-284](../src/main/java/org/jsoup/Jsoup.java#L36-L284), [fragment and cleaning:L296-410](../src/main/java/org/jsoup/Jsoup.java#L296-L410), [execution contracts:L455-486](../src/main/java/org/jsoup/Connection.java#L455-L486).

Use [Progress](../src/main/java/org/jsoup/Progress.java) through the response-progress callback when monitoring reads. Handle [HttpStatusException](../src/main/java/org/jsoup/HttpStatusException.java#L8-L25), [UnsupportedMimeTypeException](../src/main/java/org/jsoup/UnsupportedMimeTypeException.java#L8-L30), and ordinary I/O failures at the network boundary; [SerializationException](../src/main/java/org/jsoup/SerializationException.java#L7-L48) represents unchecked serialization failures.

## Dependencies

The facade calls the parser, nodes, helper, and safety packages. These are parts of the same artifact, not separately deployed services ([Jsoup imports:L3-9](../src/main/java/org/jsoup/Jsoup.java#L3-L9)).

## Setup

Supply a base URI when relative links or form actions need an absolute URL. Share a session between threads only by creating a separate request per operation; do not share an executing request ([Jsoup.java:L99-122](../src/main/java/org/jsoup/Jsoup.java#L99-L122), [FormElement.java:L90-110](../src/main/java/org/jsoup/nodes/FormElement.java#L90-L110)).

## Examples

Create a session to reuse cookies and request defaults without reusing mutable request state. This network example requires outbound HTTPS and propagates I/O failures to its caller ([Jsoup session example:L99-122](../src/main/java/org/jsoup/Jsoup.java#L99-L122)).

```java
import java.io.IOException;
import org.jsoup.Connection;
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;

public class FetchExample {
    public static void main(String[] args) throws IOException {
        Connection session = Jsoup.newSession().timeout(20000);
        Document doc = session.newRequest("https://jsoup.org/").get();
        System.out.println(doc.title());
    }
}
```

# 4. Parsing Engine

## Overview

The `org.jsoup.parser` package turns character input into nodes using HTML or XML rules. [Parser](../src/main/java/org/jsoup/parser/Parser.java#L22-L399) supplies configuration, while [StreamParser](../src/main/java/org/jsoup/parser/StreamParser.java#L30-L75) exposes progressive consumption when a complete tree would be costly.

## Architecture

[CharacterReader](../src/main/java/org/jsoup/parser/CharacterReader.java#L22-L768) supports character scanning, and the tokenizer emits tokens for the tree builder. [HtmlTreeBuilder](../src/main/java/org/jsoup/parser/HtmlTreeBuilder.java#L33-L1328) implements HTML construction rules, while [XmlTreeBuilder](../src/main/java/org/jsoup/parser/XmlTreeBuilder.java#L40-L278) preserves a simpler XML tree.

```plantuml
@startuml
participant Application as A
participant Parser as P
participant TreeBuilder as B
participant Tokeniser as T
participant Document as D
A -> P : parseInput(input, baseUri)
P -> B : parse(input, baseUri, parser)
loop consume input
  B -> T : read token
  T --> B : Token
  B -> D : insert / update nodes
end
B --> P : Document
P --> A : Document
@enduml
```

## API

| Signature | Parameters → result | Purpose |
|---|---|---|
| `Parser.htmlParser()` / `xmlParser()` | None → `Parser` | Choose normalization rules |
| `parseInput(String/Reader input, String baseUri)` | Input and URL context → `Document` | Build a complete tree |
| `parseFragmentInput(String/Reader fragment, Element context, String baseUri)` | Markup and nullable context → `List<Node>` | Respect the insertion context |
| `parseAttributes(String input)` | Attribute text → `Attributes` | Parse without a surrounding tag |
| `setTrackErrors(int maxErrors)` | Maximum retained diagnostics → `Parser` | Zero disables tracking |
| `getErrors()` | None → `ParseErrorList` | Inspect the last parse diagnostics |
| `setTrackPosition(boolean enabled)` | Position policy → `Parser` | Attach source locations to nodes |
| `settings(ParseSettings settings)` | Case policy → `Parser` | Control name preservation |
| `setMaxDepth(int maxDepth)` | Depth ≥ 1 → `Parser` | Limit the open-element stack |
| `tagSet(TagSet tags)` | Tag definitions → `Parser` | Copies the supplied tag set |
| `newInstance()` | None → independent `Parser` | Copy configuration for parallel work |
| `StreamParser.parse(Reader input, String baseUri)` | Input and context → `StreamParser` | Defer reading until consumed |
| `selectNext(String query)` | Selector → nullable `Element` | Advance to the next completed match |
| `complete()` / `completeFragment()` | None → `Document` / `List<Node>` | Finish remaining input |
| `stop()` / `close()` | None → parser / void | Stop iteration and release input |

Sources: [Parser configuration:L77-265](../src/main/java/org/jsoup/parser/Parser.java#L77-L265), [parser factories:L382-398](../src/main/java/org/jsoup/parser/Parser.java#L382-L398), [stream operations:L78-209](../src/main/java/org/jsoup/parser/StreamParser.java#L78-L209), [stream selection:L275-300](../src/main/java/org/jsoup/parser/StreamParser.java#L275-L300).

[Tag](../src/main/java/org/jsoup/parser/Tag.java#L19-L413) and [TagSet](../src/main/java/org/jsoup/parser/TagSet.java#L26-L313) define tag behavior, including custom definitions. [ParseSettings](../src/main/java/org/jsoup/parser/ParseSettings.java#L13-L84), [ParseError](../src/main/java/org/jsoup/parser/ParseError.java#L6-L63), and [ParseErrorList](../src/main/java/org/jsoup/parser/ParseErrorList.java#L10-L50) expose case policy and diagnostics; [TokenQueue](../src/main/java/org/jsoup/parser/TokenQueue.java#L10-L574) supports string token consumption.

## Dependencies

The parser creates nodes and uses helper validation plus internal utilities. Progressive selection also uses selector evaluators, so streaming does not provide a separate SAX-only object model ([StreamParser imports:L3-28](../src/main/java/org/jsoup/parser/StreamParser.java#L3-L28)).

## Setup

Configure diagnostics before parsing because position tracking is off by default. A parser serializes concurrent parse calls; create copies for concurrent throughput ([Parser.java:L15-20](../src/main/java/org/jsoup/parser/Parser.java#L15-L20), [Parser.java:L163-199](../src/main/java/org/jsoup/parser/Parser.java#L163-L199)).

Streaming emits children before their completed parents and retains nodes unless you remove them. Close the parser when stopping early, and finish input before relying on selectors such as `:last-child` that require all siblings ([StreamParser.java:L30-56](../src/main/java/org/jsoup/parser/StreamParser.java#L30-L56), [StreamParser.java:L127-177](../src/main/java/org/jsoup/parser/StreamParser.java#L127-L177)).

## Examples

Use a fresh XML parser when case and tree structure should follow XML rather than HTML normalization. Error and position tracking help diagnose how input produced the tree ([Parser.java:L168-199](../src/main/java/org/jsoup/parser/Parser.java#L168-L199), [Parser.java:L391-398](../src/main/java/org/jsoup/parser/Parser.java#L391-L398)).

```java
import org.jsoup.nodes.Document;
import org.jsoup.parser.Parser;

public class XmlExample {
    public static void main(String[] args) {
        Parser parser = Parser.xmlParser().setTrackErrors(20)
            .setTrackPosition(true);
        Document doc = parser.parseInput("<Items><Item id='1'/></Items>", "");
        System.out.println(doc.outerHtml());
        System.out.println(parser.getErrors());
    }
}
```

Process one completed record at a time to avoid retaining every record in the DOM. Removing each record is the memory-saving step; merely using the progressive API does not discard it ([StreamParser.java:L30-47](../src/main/java/org/jsoup/parser/StreamParser.java#L30-L47)).

```java
import java.io.IOException;
import org.jsoup.nodes.Element;
import org.jsoup.parser.Parser;
import org.jsoup.parser.StreamParser;

public class StreamExample {
    public static void main(String[] args) throws IOException {
        try (StreamParser stream = new StreamParser(Parser.xmlParser())) {
            stream.parse("<items><item>A</item><item>B</item></items>", "");
            Element item;
            while ((item = stream.selectNext("item")) != null) {
                System.out.println(item.text());
                item.remove();
            }
        }
    }
}
```

# 5. Document Model

## Overview

The `org.jsoup.nodes` package owns the mutable document tree. [Node](../src/main/java/org/jsoup/nodes/Node.java#L26-L1097) provides tree operations, [Element](../src/main/java/org/jsoup/nodes/Element.java#L56-L2205) adds attributes and selectors, and [Document](../src/main/java/org/jsoup/nodes/Document.java#L26-L595) adds document-wide structure and output policy.

## Architecture

Parent-child links make structural changes visible to later selection and serialization. A document is also an element, so ordinary element operations remain available at the root ([Node removal:L381-384](../src/main/java/org/jsoup/nodes/Node.java#L381-L384), [Document declaration:L26-58](../src/main/java/org/jsoup/nodes/Document.java#L26-L58)).

```plantuml
@startuml
abstract class Node
class Element
class Document
class FormElement
abstract class LeafNode
class TextNode
class Attributes
Node <|-- Element
Node <|-- LeafNode
Element <|-- Document
Element <|-- FormElement
LeafNode <|-- TextNode
Node "0..1 parent" o-- "0..* children" Node
Element --> Attributes
Document --> "Document.OutputSettings"
@enduml
```

## API

| Signature | Parameters → result | Use |
|---|---|---|
| `Document.head()` / `body()` | None → `Element` | Access document structure |
| `Document.title()` / `title(String title)` | None → `String` / title → void | Read or set the page title |
| `Element.text()` / `text(String text)` | None → `String` / text → `Element` | Extract normalized text or set text content |
| `Element.html()` / `html(String html)` | None → `String` / markup → `Element` | Read or replace inner markup |
| `Element.append(String html)` | Markup → `Element` | Parse and append a fragment |
| `Node.attr(String key)` / `attr(String key, String value)` | Attribute lookup/update | Read or mutate an attribute |
| `Node.remove()` | None → void | Detach this node |
| `Node.outerHtml()` | None → `String` | Serialize this node and its descendants |
| `Node.sourceRange()` | None → `Range` | Inspect tracked source coordinates |
| `Document.outputSettings()` | None → `OutputSettings` | Configure serialization |
| `FormElement.formData()` | None → `List<Connection.KeyVal>` | Copy successful control values |
| `FormElement.submit()` | None → configured `Connection` | Prepare a request; does not execute it |

Sources: [Document structure:L135-216](../src/main/java/org/jsoup/nodes/Document.java#L135-L216), [Element mutation:L998-1003](../src/main/java/org/jsoup/nodes/Element.java#L998-L1003), [text:L1557-1730](../src/main/java/org/jsoup/nodes/Element.java#L1557-L1730), [HTML:L2032-2078](../src/main/java/org/jsoup/nodes/Element.java#L2032-L2078), [Node attributes:L124-166](../src/main/java/org/jsoup/nodes/Node.java#L124-L166), [serialization and ranges:L886-957](../src/main/java/org/jsoup/nodes/Node.java#L886-L957), [forms:L90-154](../src/main/java/org/jsoup/nodes/FormElement.java#L90-L154).

[Attribute](../src/main/java/org/jsoup/nodes/Attribute.java#L20-L325) and [Attributes](../src/main/java/org/jsoup/nodes/Attributes.java#L46-L779) represent attribute entries and collections. [TextNode](../src/main/java/org/jsoup/nodes/TextNode.java#L12-L120), [DataNode](../src/main/java/org/jsoup/nodes/DataNode.java#L9-L63), [Comment](../src/main/java/org/jsoup/nodes/Comment.java#L13-L81), [CDataNode](../src/main/java/org/jsoup/nodes/CDataNode.java#L8-L39), [DocumentType](../src/main/java/org/jsoup/nodes/DocumentType.java#L13-L119), [XmlDeclaration](../src/main/java/org/jsoup/nodes/XmlDeclaration.java#L12-L91), and [ProcessingInstruction](../src/main/java/org/jsoup/nodes/ProcessingInstruction.java#L16-L147) retain distinct kinds of content.

[Entities](../src/main/java/org/jsoup/nodes/Entities.java#L26-L433) provides entity escaping support, and [Range](../src/main/java/org/jsoup/nodes/Range.java#L16-L538) models source positions and attribute ranges. [NodeIterator](../src/main/java/org/jsoup/nodes/NodeIterator.java#L17-L122) provides node iteration, while [NodeInternals](../src/main/java/org/jsoup/nodes/NodeInternals.java#L11-L76) exposes implementation-oriented cross-package operations.

## Dependencies

Nodes use parser tag definitions, selection evaluators, and helper utilities. [FormElement](../src/main/java/org/jsoup/nodes/FormElement.java#L90-L110) bridges the DOM to a request and inherits the owning document's connection settings when preparing submission.

## Setup

Set output policy on the document before serialization to control formatting and escaping. Defaults include UTF-8, HTML syntax, base escape mode, pretty printing, and one-space indentation ([Document.java:L335-352](../src/main/java/org/jsoup/nodes/Document.java#L335-L352)).

Choose XML syntax explicitly when that is the required output form. This also sets XHTML entity escape mode; source range reporting requires position tracking during parsing ([Document.java:L414-434](../src/main/java/org/jsoup/nodes/Document.java#L414-L434), [Parser.java:L183-199](../src/main/java/org/jsoup/parser/Parser.java#L183-L199)).

## Examples

Change attributes and append content through DOM methods, then choose compact output for storage or transport. The final body markup contains the modified link and appended paragraph ([Element attribute:L285-303](../src/main/java/org/jsoup/nodes/Element.java#L285-L303), [Element append:L998-1003](../src/main/java/org/jsoup/nodes/Element.java#L998-L1003)).

```java
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import org.jsoup.nodes.Element;

public class EditExample {
    public static void main(String[] args) {
        Document doc = Jsoup.parse("<a href='/old'>Old</a>");
        Element link = doc.expectFirst("a");
        link.attr("href", "/new").text("New");
        doc.body().append("<p>Saved</p>");
        doc.outputSettings().prettyPrint(false);
        System.out.println(doc.body().html());
    }
}
```

# 6. Selection and Traversal

## Overview

The `org.jsoup.select` package finds content and supports controlled walks over the tree. [Selector](../src/main/java/org/jsoup/select/Selector.java#L272-L483) compiles and applies CSS queries, [Elements](../src/main/java/org/jsoup/select/Elements.java#L29-L804) wraps element results, and [Nodes](../src/main/java/org/jsoup/select/Nodes.java#L29-L345) supports typed node collections.

## Architecture

[QueryParser](../src/main/java/org/jsoup/select/QueryParser.java#L34-L776) builds [Evaluator](../src/main/java/org/jsoup/select/Evaluator.java#L45-L1240) predicates that collectors apply to nodes. [CombiningEvaluator](../src/main/java/org/jsoup/select/CombiningEvaluator.java#L17-L175) combines conditions, while [Collector](../src/main/java/org/jsoup/select/Collector.java#L19-L107) gathers matches.

```plantuml
@startuml
class Selector
class QueryParser
abstract class Evaluator
class CombiningEvaluator
class Collector
class Elements
Selector --> QueryParser
QueryParser --> Evaluator
Evaluator <|-- CombiningEvaluator
Selector --> Collector
Collector --> Evaluator : matches
Collector --> Elements : results
@enduml
```

## API

| Signature | Parameters → result | Use |
|---|---|---|
| `Element.select(String cssQuery)` | Selector → `Elements` | Collect element matches |
| `Element.selectFirst(String cssQuery)` | Selector → nullable `Element` | Return the first match or null |
| `Element.expectFirst(String cssQuery)` | Selector → `Element` | Require a match or throw |
| `Element.selectStream(String cssQuery)` | Selector → `Stream<Element>` | Consume matches lazily |
| `Element.selectNodes(String cssQuery, Class<T> type)` | Selector and node type → `Nodes<T>` | Select non-element nodes too |
| `Element.selectXpath(String xpath)` | XPath expression → `Elements` | Query through W3C conversion |
| `Selector.evaluatorOf(String css)` | Selector → `Evaluator` | Reuse a parsed selector |
| `Evaluator.matches(Element root, Element element)` | Query root and candidate → boolean | Implement custom matching |
| `NodeTraversor.traverse(NodeVisitor visitor, Node root)` | Visitor and root → void | Receive head/tail callbacks |
| `NodeTraversor.filter(NodeFilter filter, Node root)` | Filter and root → `FilterResult` | Skip, remove, continue, or stop |

Sources: [Element selection:L525-808](../src/main/java/org/jsoup/nodes/Element.java#L525-L808), [Selector:L284-468](../src/main/java/org/jsoup/select/Selector.java#L284-L468), [Evaluator:L83-98](../src/main/java/org/jsoup/select/Evaluator.java#L83-L98), [NodeTraversor:L30-174](../src/main/java/org/jsoup/select/NodeTraversor.java#L30-L174).

[NodeVisitor](../src/main/java/org/jsoup/select/NodeVisitor.java#L26-L75) supplies entry and exit callbacks without filtering decisions. [NodeFilter](../src/main/java/org/jsoup/select/NodeFilter.java#L25-L69) adds traversal control, and [EvaluatorInternals](../src/main/java/org/jsoup/select/EvaluatorInternals.java#L17-L108) supports internal matching and streaming integration.

## Dependencies

Selectors read the nodes package and use parser token utilities plus internal matching helpers. XPath selection additionally delegates to the W3C DOM bridge rather than treating XPath as CSS ([Element.java:L789-808](../src/main/java/org/jsoup/nodes/Element.java#L789-L808), [W3CDom.java:L264-316](../src/main/java/org/jsoup/helper/W3CDom.java#L264-L316)).

## Setup

This checkout reads `jsoup.queryMode` with `legacy`, `web`, or `check` values, defaulting to `legacy`. Use `check` to return legacy results while reporting differences from Web mode; invalid values throw an argument error ([QueryMode.java:L3-27](../src/main/java/org/jsoup/internal/QueryMode.java#L3-L27)).

Be explicit about result mutation because collection operations can change the DOM. The no-argument `remove()` detaches matched nodes but keeps them in the result list; `deselect` removes a result without detaching its node ([Nodes.java:L76-96](../src/main/java/org/jsoup/select/Nodes.java#L76-L96), [Nodes.java:L236-255](../src/main/java/org/jsoup/select/Nodes.java#L236-L255)).

## Examples

Compile a selector once when applying the same query to several roots or documents. Reusing the evaluator avoids repeating query parsing and still returns ordinary DOM elements ([Selector.java:L455-468](../src/main/java/org/jsoup/select/Selector.java#L455-L468)).

```java
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import org.jsoup.nodes.Element;
import org.jsoup.select.Evaluator;
import org.jsoup.select.Selector;

public class SelectExample {
    public static void main(String[] args) {
        Evaluator query = Selector.evaluatorOf("a[href]");
        Document doc = Jsoup.parse("<a href='/guide'>Guide</a>");
        for (Element link : doc.select(query)) {
            System.out.println(link.attr("href") + ": " + link.text());
        }
    }
}
```

# 7. HTML Safety

## Overview

The `org.jsoup.safety` package cleans untrusted HTML through an allow-list policy. [Safelist](../src/main/java/org/jsoup/safety/Safelist.java#L73-L695) defines permitted content, and [Cleaner](../src/main/java/org/jsoup/safety/Cleaner.java#L23-L69) copies accepted body content into a new document without modifying the original.

## Architecture

Cleaning parses before filtering, so the policy acts on the document tree rather than raw strings. A visitor copies allowed elements and attributes and retains text, with protocol checks and enforced attributes handled through the safelist ([Cleaner.java:L138-210](../src/main/java/org/jsoup/safety/Cleaner.java#L138-L210)).

```plantuml
@startuml
start
:Parse untrusted body HTML;
:Create clean document shell;
:Traverse input body;
if (Allowed element?) then (yes)
  :Copy element and permitted attributes;
else (no)
  :Discard unsafe node representation;
endif
:Retain permitted child content;
:Apply output settings;
:Serialize clean body HTML;
stop
@enduml
```

## API

| Signature | Parameters → result | Use |
|---|---|---|
| `Safelist.none()` / `simpleText()` | None → `Safelist` | Choose very limited markup |
| `Safelist.basic()` / `basicWithImages()` / `relaxed()` | None → `Safelist` | Start from predefined policies |
| `new Safelist(Safelist copy)` | Existing policy → new policy | Customize without altering the original |
| `addTags(String... tags)` | Tag names → `Safelist` | Permit additional elements |
| `addAttributes(String tag, String... attributes)` | Tag and attribute names → `Safelist` | Permit attributes |
| `addProtocols(String tag, String attr, String... protocols)` | URL attribute policy → `Safelist` | Restrict URL schemes |
| `addEnforcedAttribute(String tag, String attr, String value)` | Required attribute → `Safelist` | Normalize output attributes |
| `preserveRelativeLinks(boolean preserve)` | Relative-link policy → `Safelist` | Control retained link form |
| `new Cleaner(Safelist policy)` | Allow-list → cleaner | Uses the supplied policy directly |
| `clean(Document dirty)` | Input document → new `Document` | Copies safe body content |
| `isValid(Document dirty)` / `isValidBodyHtml(String html)` | Input → boolean | Validation feedback, not sanitized output |

Sources: [Safelist factories:L103-246](../src/main/java/org/jsoup/safety/Safelist.java#L103-L246), [policy methods:L254-471](../src/main/java/org/jsoup/safety/Safelist.java#L254-L471), [Cleaner API:L38-132](../src/main/java/org/jsoup/safety/Cleaner.java#L38-L132).

## Dependencies

Cleaning depends on nodes, parser fragment support, and traversal callbacks. It creates a new shell and clones output settings, so it does not serve as a whole-document-preserving transformation ([Cleaner.java:L55-69](../src/main/java/org/jsoup/safety/Cleaner.java#L55-L69)).

## Setup

Configure the policy before sharing a cleaner across threads, and avoid concurrent policy mutation. The cleaner keeps the original policy reference; use a policy copy for variants ([Cleaner.java:L38-40](../src/main/java/org/jsoup/safety/Cleaner.java#L38-L40)).

Always store or render cleaned output even if validation succeeds. Cleaning normalizes the HTML and applies enforced attributes, while removing a few selected tags is not a replacement for sanitization ([Cleaner.java:L72-89](../src/main/java/org/jsoup/safety/Cleaner.java#L72-L89), [Nodes.java:L84-85](../src/main/java/org/jsoup/select/Nodes.java#L84-L85)).

## Examples

Use a predefined policy to retain basic formatting while dropping content outside that policy. The returned string remains HTML; obtain text from a cleaned document if plain text is required ([Jsoup.java:L357-388](../src/main/java/org/jsoup/Jsoup.java#L357-L388)).

```java
import org.jsoup.Jsoup;
import org.jsoup.safety.Safelist;

public class CleanExample {
    public static void main(String[] args) {
        String input = "<p>Hello <b>reader</b></p><script>alert(1)</script>";
        String safe = Jsoup.clean(input, Safelist.basic());
        System.out.println(safe);
    }
}
```

# 8. Transport and Integration

## Overview

The `org.jsoup.helper` package implements input and external-system boundaries. [HttpConnection](../src/main/java/org/jsoup/helper/HttpConnection.java#L59-L408) implements connection contracts, [DataUtil](../src/main/java/org/jsoup/helper/DataUtil.java#L45-L194) loads and decodes input, and [W3CDom](../src/main/java/org/jsoup/helper/W3CDom.java#L52-L105) bridges to standard XML APIs.

## Architecture

Request dispatch selects the Java 11 HTTP client when available and enabled, otherwise it uses the URLConnection executor. SOCKS proxies or a configured SSL socket factory force the URLConnection route ([RequestDispatch.java:L12-50](../src/main/java/org/jsoup/helper/RequestDispatch.java#L12-L50)).

```plantuml
@startuml
class HttpConnection
class RequestDispatch
abstract class RequestExecutor
class UrlConnectionExecutor
class HttpClientExecutor
HttpConnection --> RequestDispatch
RequestDispatch --> RequestExecutor : choose
RequestExecutor <|-- UrlConnectionExecutor
RequestExecutor <|-- HttpClientExecutor
note right of HttpClientExecutor
Java 11 overlay
end note
@enduml
```

## API

| Signature | Parameters → result | Purpose |
|---|---|---|
| `Connection.timeout(int millis)` | Time budget → `Connection` | Bound request time |
| `maxBodySize(int bytes)` | Response-size limit → `Connection` | Bound retained body size |
| `data(String key, String value)` | Form/query pair → `Connection` | Add request data |
| `data(String key, String filename, InputStream input)` | Upload part → `Connection` | Configure multipart data |
| `header(String name, String value)` / `cookie(String name, String value)` | Header/cookie → `Connection` | Customize request context |
| `auth(RequestAuthenticator handler)` | Nullable callback → `Connection` | Supply server/proxy credentials |
| `Response.parse()` | None → `Document` | Parse the response |
| `Response.readFully()` / `isTruncated()` | None → `Response` / boolean | Buffer and inspect size-limit truncation |
| `Response.bodyStream()` | None → `BufferedInputStream` | Consume response bytes directly |
| `Response.streamParser()` | None → `StreamParser` | Parse the response progressively |
| `DataUtil.streamParser(Path input, Charset charset, String baseUri, Parser parser)` | Path, nullable charset, context, parser → `StreamParser` | Stream a decoded local input |
| `W3CDom.convert(org.jsoup.nodes.Document input)` | jsoup document → W3C document | Integrate XML tools |
| `W3CDom.selectXpath(String xpath, Node context)` | Expression and W3C context → `NodeList` | Execute XPath |
| `W3CDom.sourceNodes(NodeList nodes, Class<T> type)` | W3C results and jsoup type → `List<T>` | Map results back |
| `Regex.compile(String regex)` | Pattern text → `Regex` | Use optional RE2/J or JDK regex |

Sources: [Connection request options:L146-451](../src/main/java/org/jsoup/Connection.java#L146-L451), [response API:L911-1039](../src/main/java/org/jsoup/Connection.java#L911-L1039), [DataUtil:L123-151](../src/main/java/org/jsoup/helper/DataUtil.java#L123-L151), [W3CDom:L264-316](../src/main/java/org/jsoup/helper/W3CDom.java#L264-L316), [Regex:L28-58](../src/main/java/org/jsoup/helper/Regex.java#L28-L58).

[RequestAuthenticator](../src/main/java/org/jsoup/helper/RequestAuthenticator.java#L14-L92) receives a context for server or proxy challenges and returns credentials. [Validate](../src/main/java/org/jsoup/helper/Validate.java#L8-L208) centralizes precondition checks, with [ValidationException](../src/main/java/org/jsoup/helper/ValidationException.java#L9-L34) reporting invalid arguments.

## Dependencies

The POM declares JSpecify as provided and RE2/J as optional; JUnit, Gson, and Netty dependencies are test-scoped. The Java module exports public packages, requires `java.xml` transitively, and declares static requirements for JSpecify and `java.net.http` ([pom.xml:L586-646](../pom.xml#L586-L646), [module-info.java:L1-12](../src/main/java11/module-info.java#L1-L12)).

## Setup

Set `-Djsoup.useHttpClient=false` to select the URLConnection transport. Set `-Djsoup.useRe2j=false` to force JDK regex when RE2/J is present; absent RE2/J also falls back to JDK patterns ([RequestDispatch.java:L33-50](../src/main/java/org/jsoup/helper/RequestDispatch.java#L33-L50), [Regex.java:L10-61](../src/main/java/org/jsoup/helper/Regex.java#L10-L61)).

Choose how to consume a response before reading its body, because raw streams and buffered parsing have different ownership paths. Close raw streams and progressive parsers when done, particularly after early termination ([Connection.java:L944-1039](../src/main/java/org/jsoup/Connection.java#L944-L1039), [StreamParser.java:L42-49](../src/main/java/org/jsoup/parser/StreamParser.java#L42-L49)).

## Examples

Convert a parsed document when another library expects a standard W3C DOM. This keeps XML integration at the boundary instead of replacing the application's jsoup model ([W3CDom.java:L103-105](../src/main/java/org/jsoup/helper/W3CDom.java#L103-L105)).

```java
import org.jsoup.Jsoup;
import org.jsoup.helper.W3CDom;

public class DomBridgeExample {
    public static void main(String[] args) {
        org.jsoup.nodes.Document source = Jsoup.parse("<p>Shared data</p>");
        org.w3c.dom.Document standard = W3CDom.convert(source);
        System.out.println(standard.getDocumentElement().getNodeName());
    }
}
```

# 9. Internal Utilities

## Overview

The `org.jsoup.internal` package shares implementation machinery across public packages. Its package warning explicitly rejects API stability, so applications should not treat public visibility here as a supported extension contract ([package-info.java:L1-6](../src/main/java/org/jsoup/internal/package-info.java#L1-L6)).

## Architecture

Internal utilities support input control, matching, naming, and output without defining a second public DOM. The module descriptor does not export this package, reinforcing its implementation-only role ([module-info.java:L1-12](../src/main/java11/module-info.java#L1-L12)).

```plantuml
@startuml
package "org.jsoup.internal" {
  class ControllableInputStream
  class SimpleStreamReader
  class CssMatching
  class StringUtil
  class LineMap
}
component helper
component parser
component nodes
component select
helper ..> ControllableInputStream
helper ..> SimpleStreamReader
parser ..> StringUtil
nodes ..> LineMap
select ..> CssMatching
@enduml
```

## API

[ControllableInputStream](../src/main/java/org/jsoup/internal/ControllableInputStream.java#L21-L322) manages read limits, timeout checks, truncation, and progress. [SimpleBufferedInput](../src/main/java/org/jsoup/internal/SimpleBufferedInput.java) and [SimpleStreamReader](../src/main/java/org/jsoup/internal/SimpleStreamReader.java#L21-L98) support buffered byte input and character decoding.

[CssMatching](../src/main/java/org/jsoup/internal/CssMatching.java#L21-L252) and [LegacyMatching](../src/main/java/org/jsoup/internal/LegacyMatching.java#L18-L102) implement matching semantics, while [NamespaceBindings](../src/main/java/org/jsoup/internal/NamespaceBindings.java#L11-L103) manages namespace context. [Normalizer](../src/main/java/org/jsoup/internal/Normalizer.java#L14-L49) and [StringUtil](../src/main/java/org/jsoup/internal/StringUtil.java#L19-L455) provide shared string operations.

[LineMap](../src/main/java/org/jsoup/internal/LineMap.java#L8-L79) supports source coordinates, [QuietAppendable](../src/main/java/org/jsoup/internal/QuietAppendable.java#L11-L92) wraps output appending, and [SoftPool](../src/main/java/org/jsoup/internal/SoftPool.java#L15-L66) reuses pooled objects. [SharedConstants](../src/main/java/org/jsoup/internal/SharedConstants.java#L7-L27) centralizes cross-package constants, and [QueryMode](../src/main/java/org/jsoup/internal/QueryMode.java#L9-L28) reads the migration policy.

## Dependencies

These utilities rely on JDK facilities and selected jsoup contracts such as progress callbacks and nodes. They are implementation support for the other packages rather than independently configurable modules ([ControllableInputStream imports:L3-14](../src/main/java/org/jsoup/internal/ControllableInputStream.java#L3-L14)).

## Setup

Use the system-property strings described in the selection and integration chapters without importing internal constants. No additional application environment variables are defined for these utilities ([SharedConstants.java:L20-24](../src/main/java/org/jsoup/internal/SharedConstants.java#L20-L24)).

## Examples

Select the migration mode through a JVM property instead of calling the internal enum. Set the property before the queries you intend to compare ([QueryMode.java:L17-27](../src/main/java/org/jsoup/internal/QueryMode.java#L17-L27)).

```powershell
java -Djsoup.queryMode=check -cp 'target/classes' org.jsoup.examples.ListLinks https://jsoup.org/
```

# 10. Runnable Examples

## Overview

The `org.jsoup.examples` package demonstrates real library workflows as command-line programs. [ListLinks](../src/main/java/org/jsoup/examples/ListLinks.java#L18-L60) extracts page links and related resources, [HtmlToPlainText](../src/main/java/org/jsoup/examples/HtmlToPlainText.java#L29-L153) formats readable text, and [Wikipedia](../src/main/java/org/jsoup/examples/Wikipedia.java#L16-L30) extracts page content.

## Architecture

Examples compose public parsing, selection, and traversal APIs rather than adding production services. The examples classifier provides a runnable JAR whose entry point is the text formatter ([pom.xml:L227-246](../pom.xml#L227-L246)).

```plantuml
@startuml
actor Developer
component ListLinks
component HtmlToPlainText
component Wikipedia
component "Public jsoup API" as API
Developer --> ListLinks : URL
Developer --> HtmlToPlainText : URL / selector
Developer --> Wikipedia
ListLinks --> API
HtmlToPlainText --> API
Wikipedia --> API
@enduml
```

## API

The examples expose `public static void main(String[] args)` or its varargs equivalent and throw `IOException` for network failures. Their argument validation and output are demonstrations to adapt, not a separate stable command framework ([ListLinks.java:L19-48](../src/main/java/org/jsoup/examples/ListLinks.java#L19-L48), [HtmlToPlainText.java:L33-55](../src/main/java/org/jsoup/examples/HtmlToPlainText.java#L33-L55), [Wikipedia.java:L17-25](../src/main/java/org/jsoup/examples/Wikipedia.java#L17-L25)).

## Dependencies

The examples depend on the public jsoup API and network access to their chosen pages. Maven excludes them from the main JAR and source JAR while building a separate examples artifact ([pom.xml:L181-245](../pom.xml#L181-L245)).

## Setup

Compile before invoking examples from the class directory, or package to create the runnable examples JAR. The snapshot version in the filename follows the project version in this checkout ([pom.xml:L8](../pom.xml#L8), [pom.xml:L227-246](../pom.xml#L227-L246)).

## Examples

Run link extraction to inspect a page, or use the runnable artifact to obtain formatted text. Both commands below use the included implementations rather than an invented application entry point ([ListLinks.java:L19-48](../src/main/java/org/jsoup/examples/ListLinks.java#L19-L48), [HtmlToPlainText.java:L33-55](../src/main/java/org/jsoup/examples/HtmlToPlainText.java#L33-L55)).

```powershell
mvn compile
java -cp target/classes org.jsoup.examples.ListLinks https://jsoup.org/
mvn package
java -jar target/jsoup-1.24.2-SNAPSHOT-examples.jar https://jsoup.org/
```

# 11. Development and Troubleshooting

Run `mvn test` for unit tests and `mvn verify` for the full configured verification lifecycle. Failsafe runs integration tests, excludes the `long-running` group by default, and the `long-running` profile removes that exclusion ([pom.xml:L281-316](../pom.xml#L281-L316), [pom.xml:L559-564](../pom.xml#L559-L564)).

The build checks Java 8 and Android API compatibility with Animal Sniffer and checks binary/source API compatibility with japicmp against `1.23.2`. The Java 11+ profile compiles a Java 8 base plus a Java 11 overlay, while packaging sets the multi-release JAR flag and generates OSGi metadata ([pom.xml:L90-158](../pom.xml#L90-L158), [pom.xml:L199-270](../pom.xml#L199-L270), [pom.xml:L317-365](../pom.xml#L317-L365), [pom.xml:L440-531](../pom.xml#L440-L531)).

| Symptom | Check or action | Source |
|---|---|---|
| No match from `selectFirst` | Handle null, or use `expectFirst` when absence is an error | [Element.java:L577-619](../src/main/java/org/jsoup/nodes/Element.java#L577-L619) |
| Relative URL or form action fails | Pass a usable base URI while parsing | [FormElement.java:L90-110](../src/main/java/org/jsoup/nodes/FormElement.java#L90-L110) |
| Text looks garbled | Review explicit charset, byte-order mark, and declared charset handling | [DataUtil.java:L123-194](../src/main/java/org/jsoup/helper/DataUtil.java#L123-L194) |
| HTTP or MIME exception | Inspect response policy before deliberately enabling ignore flags | [Connection.java:L194-211](../src/main/java/org/jsoup/Connection.java#L194-L211) |
| Response content ends early | Review the body-size limit and response truncation flag | [Connection.java:L1009-1017](../src/main/java/org/jsoup/Connection.java#L1009-L1017) |
| Streaming last-sibling selector differs | Complete parsing before evaluating sibling-finality conditions | [StreamParser.java:L53-56](../src/main/java/org/jsoup/parser/StreamParser.java#L53-L56) |
| Streaming still consumes much memory | Remove processed nodes instead of retaining the growing DOM | [StreamParser.java:L34-36](../src/main/java/org/jsoup/parser/StreamParser.java#L34-L36) |
| Serialized HTML is reformatted | Review document output settings; disable pretty printing if needed | [Document.java:L437-453](../src/main/java/org/jsoup/nodes/Document.java#L437-L453) |
| Java 11 HTTP behavior needs isolation | Retry with `-Djsoup.useHttpClient=false` | [RequestDispatch.java:L33-50](../src/main/java/org/jsoup/helper/RequestDispatch.java#L33-L50) |
| Query-mode value is rejected | Use `legacy`, `web`, or `check` | [QueryMode.java:L20-26](../src/main/java/org/jsoup/internal/QueryMode.java#L20-L26) |

For throughput, reuse compiled evaluators and create independent parser copies for parallel parsing. For large inputs, release processed streaming elements and avoid selectors that require future siblings ([Selector.java:L455-468](../src/main/java/org/jsoup/select/Selector.java#L455-L468), [Parser.java:L47-53](../src/main/java/org/jsoup/parser/Parser.java#L47-L53), [StreamParser.java:L30-56](../src/main/java/org/jsoup/parser/StreamParser.java#L30-L56)).

The repository is MIT-licensed, and its security policy says fixes are not back-ported. Report suspected security issues privately through the channels in [SECURITY.md:L3-23](../SECURITY.md#L3-L23), and check the [project site](https://jsoup.org/) for project information ([LICENSE](../LICENSE), [pom.xml:L9-19](../pom.xml#L9-L19)).
