# jsoup: a practical repository guide

## Table of contents

- [1. Start here: parse, extract, change, and clean HTML](#chapter-1)
  - [Start here — Install the library and run the first program](#chapter-1-install-the-library-and-run-the-first-program)
  - [Start here — Choose the next task](#chapter-1-choose-the-next-task)
- [2. Parse HTML, XML, fragments, and progressive input](#chapter-2)
  - [Parse HTML, XML, fragments, and progressive input — Overview](#chapter-2-overview)
  - [Parse HTML, XML, fragments, and progressive input — Architecture](#chapter-2-architecture)
  - [Parse HTML, XML, fragments, and progressive input — API](#chapter-2-api)
  - [Parse HTML, XML, fragments, and progressive input — Dependencies](#chapter-2-dependencies)
  - [Parse HTML, XML, fragments, and progressive input — Setup](#chapter-2-setup)
  - [Parse HTML, XML, fragments, and progressive input — Examples](#chapter-2-examples)
- [3. Work with the DOM, forms, and serialized output](#chapter-3)
  - [Work with the DOM, forms, and serialized output — Overview](#chapter-3-overview)
  - [Work with the DOM, forms, and serialized output — Architecture](#chapter-3-architecture)
  - [Work with the DOM, forms, and serialized output — API](#chapter-3-api)
  - [Work with the DOM, forms, and serialized output — Dependencies](#chapter-3-dependencies)
  - [Work with the DOM, forms, and serialized output — Setup](#chapter-3-setup)
  - [Work with the DOM, forms, and serialized output — Examples](#chapter-3-examples)
- [4. Find content with selectors and traverse nodes](#chapter-4)
  - [Find content with selectors and traverse nodes — Overview](#chapter-4-overview)
  - [Find content with selectors and traverse nodes — Architecture](#chapter-4-architecture)
  - [Find content with selectors and traverse nodes — API](#chapter-4-api)
    - [Choose the right selector](#chapter-4-choose-the-right-selector)
  - [Find content with selectors and traverse nodes — Dependencies](#chapter-4-dependencies)
  - [Find content with selectors and traverse nodes — Setup](#chapter-4-setup)
  - [Find content with selectors and traverse nodes — Examples](#chapter-4-examples)
- [5. Fetch pages safely with sessions and one-shot bodies](#chapter-5)
  - [Fetch pages safely with sessions and one-shot bodies — Overview](#chapter-5-overview)
  - [Fetch pages safely with sessions and one-shot bodies — Architecture](#chapter-5-architecture)
  - [Fetch pages safely with sessions and one-shot bodies — API](#chapter-5-api)
  - [Fetch pages safely with sessions and one-shot bodies — Dependencies](#chapter-5-dependencies)
  - [Fetch pages safely with sessions and one-shot bodies — Setup](#chapter-5-setup)
  - [Fetch pages safely with sessions and one-shot bodies — Examples](#chapter-5-examples)
- [6. Clean untrusted HTML with a configured Safelist](#chapter-6)
  - [Clean untrusted HTML with a configured Safelist — Overview](#chapter-6-overview)
  - [Clean untrusted HTML with a configured Safelist — Architecture](#chapter-6-architecture)
  - [Clean untrusted HTML with a configured Safelist — API](#chapter-6-api)
  - [Clean untrusted HTML with a configured Safelist — Dependencies](#chapter-6-dependencies)
  - [Clean untrusted HTML with a configured Safelist — Setup](#chapter-6-setup)
  - [Clean untrusted HTML with a configured Safelist — Examples](#chapter-6-examples)
- [7. Integrate input decoding, W3C DOM, XPath, and regex](#chapter-7)
  - [Integrate input decoding, W3C DOM, XPath, and regex — Overview](#chapter-7-overview)
  - [Integrate input decoding, W3C DOM, XPath, and regex — Architecture](#chapter-7-architecture)
  - [Integrate input decoding, W3C DOM, XPath, and regex — API](#chapter-7-api)
  - [Integrate input decoding, W3C DOM, XPath, and regex — Dependencies](#chapter-7-dependencies)
  - [Integrate input decoding, W3C DOM, XPath, and regex — Setup](#chapter-7-setup)
  - [Integrate input decoding, W3C DOM, XPath, and regex — Examples](#chapter-7-examples)
- [8. Maintain internal support without depending on it](#chapter-8)
  - [Maintain internal support without depending on it — Overview](#chapter-8-overview)
  - [Maintain internal support without depending on it — Architecture](#chapter-8-architecture)
  - [Maintain internal support without depending on it — API](#chapter-8-api)
  - [Maintain internal support without depending on it — Dependencies](#chapter-8-dependencies)
  - [Maintain internal support without depending on it — Setup](#chapter-8-setup)
  - [Maintain internal support without depending on it — Examples](#chapter-8-examples)
- [9. Run the bundled example applications](#chapter-9)
  - [Run the bundled example applications — Overview](#chapter-9-overview)
  - [Run the bundled example applications — Architecture](#chapter-9-architecture)
  - [Run the bundled example applications — API](#chapter-9-api)
  - [Run the bundled example applications — Dependencies](#chapter-9-dependencies)
  - [Run the bundled example applications — Setup](#chapter-9-setup)
  - [Run the bundled example applications — Examples](#chapter-9-examples)
- [10. Navigate the repository and build configuration](#chapter-10)
  - [Navigate the repository and build configuration — Source map and module boundaries](#chapter-10-source-map-and-module-boundaries)
  - [Navigate the repository and build configuration — Build lifecycle and compatibility](#chapter-10-build-lifecycle-and-compatibility)
  - [Navigate the repository and build configuration — Configuration files and CI](#chapter-10-configuration-files-and-ci)
- [11. Test, troubleshoot, and choose performance trade-offs](#chapter-11)
  - [Test, troubleshoot, and choose performance trade-offs — Run the right checks](#chapter-11-run-the-right-checks)
  - [Test, troubleshoot, and choose performance trade-offs — Diagnose common failures](#chapter-11-diagnose-common-failures)
  - [Test, troubleshoot, and choose performance trade-offs — Optimize only the state you need](#chapter-11-optimize-only-the-state-you-need)
  - [Test, troubleshoot, and choose performance trade-offs — Report a security issue through the private route](#chapter-11-report-a-security-issue-through-the-private-route)
- [12. Use the linked API reference instead of a declaration dump](#chapter-12)
  - [Use the linked API reference instead of a declaration dump — Find an exact overload or contract](#chapter-12-find-an-exact-overload-or-contract)
  - [Use the linked API reference instead of a declaration dump — Runnable example index](#chapter-12-runnable-example-index)
  - [Use the linked API reference instead of a declaration dump — Link behavior and portability](#chapter-12-link-behavior-and-portability)

<a id="chapter-1"></a>
# 1. Start here: parse, extract, change, and clean HTML

jsoup is an **in-process Java HTML/XML library**. Use it to fetch markup, parse a document tree, extract content with CSS or XPath, edit the tree, and clean untrusted body HTML. It is not a hosted API server. This checkout is **org.jsoup:jsoup:1.24.2-SNAPSHOT**, not a guarantee of a published snapshot. [pom.xml:L4-10](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L4-L10)

Begin with a local string; no server or network connection is needed. The complete program below resolves a relative link, changes its text, serializes the body, and cleans separate untrusted input.

[QuickStart.java — complete program](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/tmp/examples/QuickStart.java)

```java
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import org.jsoup.nodes.Element;
import org.jsoup.safety.Safelist;

public class QuickStart {
    public static void main(String[] args) {
        Document doc = Jsoup.parse(
            "<main><a href='/guide'>Guide</a></main>", "https://example.com/");
        Element link = doc.selectFirst("main a[href]");
        if (link == null) {
            System.err.println("No link found");
            return;
        }
        System.out.println(link.absUrl("href"));
        link.text("Read the guide");
        doc.outputSettings().prettyPrint(false);
        System.out.println(doc.body().html());
        String safe = Jsoup.clean("<p>Hello<script>alert(1)</script></p>",
            "https://example.com/", Safelist.basic());
        System.out.println(safe);
    }
}
```


The contracts used are [Jsoup.parse:L36-38](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L36-L38), [Element.selectFirst:L587-589](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L587-L589), [Node.absUrl:L260-266](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L260-L266), [Element.text:L1720-1730](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1720-L1730), [Document.outputSettings:L534-536](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L534-L536), [Element.html:L2032-2037](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L2032-L2037), and [Jsoup.clean:L346-355](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L346-L355). An absent first match is nullable; the program checks it before use.

<a id="chapter-1-install-the-library-and-run-the-first-program"></a>
## Install the library and run the first program

Use Maven and a JDK. The POM defines a Java 8 base and a Java 11+ multi-release profile; CI covers JDK 8, 17, and 25. For the full overlay build, use a configured JDK 11+ profile rather than assuming every intermediate JDK activates the same build. [pom.xml:L392-531](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L392-L531) [.github/workflows/build.yml:L6-31](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.github/workflows/build.yml#L6-L31)

In the repository root, build this checkout:

```bash
mvn package
```

Save the program as `QuickStart.java` in the repository root, then compile and run it against the resulting jar. On Windows, replace the runtime classpath separator `:` with `;`.

```bash
javac -cp target/jsoup-1.24.2-SNAPSHOT.jar QuickStart.java
java -cp target/jsoup-1.24.2-SNAPSHOT.jar:. QuickStart
```

The jar version comes from [pom.xml:L6-8](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L6-L8). These are instructions, not a claim that the commands succeeded in this environment. All complete sample files are also linked in the guide; when using a linked file directly, compile that file and place its containing directory on the runtime classpath.

For another Maven project, run `mvn install` on this checkout first, then add a dependency with group `org.jsoup`, artifact `jsoup`, and version `1.24.2-SNAPSHOT`. Installing locally avoids assuming a public snapshot repository is configured. [pom.xml:L6-8](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L6-L8)

<a id="chapter-1-choose-the-next-task"></a>
## Choose the next task

| Your task | Read next |
|---|---|
| Parse files, XML, fragments, or large input | [Parsing and streaming](#chapter-2) |
| Change content, attributes, forms, or output | [Working with the DOM](#chapter-3) |
| Find elements/text and walk the tree | [Selection and traversal](#chapter-4) |
| Fetch pages or reuse cookies | [HTTP sessions](#chapter-5) |
| Accept HTML from users | [Safelist cleaning](#chapter-6) |
| Integrate W3C DOM, XPath, or regex engines | [Helpers](#chapter-7) |
| Find an overload without reading a declaration dump | [Linked API reference](#chapter-12) |

Java syntax, HTML elements/attributes, and basic CSS selectors are enough for the first tasks. XML namespaces, XPath factories, and transport internals can wait until you need them.

<a id="chapter-2"></a>
# 2. Parse HTML, XML, fragments, and progressive input

<a id="chapter-2-overview"></a>
## Overview

The core facade is [Jsoup:L1-437](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L1-L437); configurable parsing lives in [Parser:L1-399](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L1-L399). String parsing uses HTML rules unless you supply another parser. File/path/stream overloads add decoding; a base URI is metadata for URL resolution, not a request to fetch a page.

Use full-document parsing for ordinary input, body-fragment parsing for content destined for an existing body, context-fragment parsing for a list of nodes, and progressive parsing when you want to consume completed elements before the whole input is read. [Jsoup.parseBodyFragment:L296-298](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L296-L298) [Parser.parseFragmentInput:L124-126](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L124-L126)

<a id="chapter-2-architecture"></a>
## Architecture

```plantuml
@startuml
class Jsoup
class DataUtil
class Parser
abstract class TreeBuilder
class HtmlTreeBuilder
class XmlTreeBuilder
class Tokeniser
class CharacterReader
class StreamParser
Jsoup --> DataUtil : bytes / files
Jsoup --> Parser : character input
DataUtil --> Parser : decoded characters
Parser --> TreeBuilder
TreeBuilder <|-- HtmlTreeBuilder
TreeBuilder <|-- XmlTreeBuilder
TreeBuilder --> CharacterReader
TreeBuilder --> Tokeniser
StreamParser --> TreeBuilder : independent builder, stepped input
@enduml
```


The tree builder initializes a document, reader, tokenizer and open-element stack, then processes tokens until EOF and closes parse resources. HTML insertion modes and tokenizer states are separate internal state machines. XML builds a simpler tree without HTML tag semantics. [src/main/java/org/jsoup/parser/TreeBuilder.java:L43-165](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/TreeBuilder.java#L43-L165) [HtmlTreeBuilderState:L1-1810](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/HtmlTreeBuilderState.java#L1-L1810) [TokeniserState:L1-1977](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/TokeniserState.java#L1-L1977) [Parser.xmlParser:L396-398](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L396-L398)

<a id="chapter-2-api"></a>
## API

| Operation | Inputs → result; important limit |
|---|---|
| [Jsoup.parse:L36-38](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L36-L38) | HTML string and location → document |
| [Jsoup.parse:L251-253](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L251-L253) | File path, nullable charset, location, parser → document; checked I/O failure |
| [Parser.parseInput:L89-96](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L89-L96) | Character reader and location → document; reader I/O failures use unchecked I/O exceptions |
| [Parser.parseFragmentInput:L124-126](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L124-L126) | Fragment, nullable context element, location → node list |
| [Parser.parseAttributes:L107-114](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L107-L114) | Attribute fragment → normalized attributes |
| [Parser.setTrackErrors:L168-171](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L168-L171) | Maximum retained errors → same parser; zero disables |
| [Parser.setTrackPosition:L197-200](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L197-L200) | Enable source ranges → same parser |
| [Parser.setMaxDepth:L227-231](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L227-L231) | Positive open-element limit → same parser |
| [StreamParser.selectNext:L283-285](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L283-L285) | Query → next ready element or null; checked I/O failure |
| [StreamParser.complete:L194-198](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L194-L198) | Finish input → completed document |

Case preservation is configured by [ParseSettings:L1-84](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/ParseSettings.java#L1-L84). Tags and namespace-aware tag policies are represented by [Tag:L1-413](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Tag.java#L1-L413) and [TagSet:L1-313](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/TagSet.java#L1-L313); the parser copies a supplied tag set so parse-time additions do not mutate the caller's template. Errors and ranges are exposed through [ParseError:L1-63](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/ParseError.java#L1-L63), [ParseErrorList:L1-50](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/ParseErrorList.java#L1-L50) and [Range:L1-538](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Range.java#L1-L538).

<a id="chapter-2-dependencies"></a>
## Dependencies

Incoming callers are the facade, HTTP responses, DOM fragment mutations, and applications. Outgoing collaborators are nodes, input helpers, and selector evaluators for progressive queries. The parser serializes ordinary parse calls using a lock; use [Parser.newInstance:L51-53](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L51-L53) to copy its configuration for independent parallel parsing. [src/main/java/org/jsoup/parser/Parser.java:L15-96](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L15-L96)

<a id="chapter-2-setup"></a>
## Setup

Error and position tracking start disabled. The depth-setting contract documents a default of 512 and rejects values below one. Enable tracking before parsing, then inspect the last parse's errors. File inputs support `.gz`/`.z`; nullable charset allows detection, with UTF-8 fallback. [src/main/java/org/jsoup/parser/Parser.java:L155-265](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L155-L265) [src/main/java/org/jsoup/Jsoup.java:L125-285](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L125-L285)

**Progressive parsing does not automatically discard the tree.** Completed children are emitted before parents; remove processed subtrees to reduce retained memory. A stream parser is not safe for concurrent inputs. Close it on early exit. Selectors depending on future siblings, such as last-child or only-child, require completion before evaluation. [src/main/java/org/jsoup/parser/StreamParser.java:L30-57](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L30-L57)

<a id="chapter-2-examples"></a>
## Examples

[ParseAndStream.java — complete program](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/tmp/examples/ParseAndStream.java)

```java
import java.io.IOException;
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import org.jsoup.nodes.Element;
import org.jsoup.parser.Parser;
import org.jsoup.parser.StreamParser;

public class ParseAndStream {
    public static void main(String[] args) {
        Parser parser = Parser.htmlParser().setTrackErrors(10).setTrackPosition(true);
        Document doc = parser.parseInput("<p>Example", "");
        System.out.println("Tracked errors: " + parser.getErrors().size());
        System.out.println(doc.body().text());
        Document xml = Jsoup.parse("<items><item id='1'/></items>", Parser.xmlParser());
        System.out.println(xml.select("item").size());
        try (StreamParser stream = new StreamParser(Parser.htmlParser())) {
            stream.parse("<ul><li>one</li><li>two</li></ul>", "");
            Element item;
            while ((item = stream.selectNext("li")) != null) {
                System.out.println(item.text());
                item.remove();
            }
        } catch (IOException e) {
            System.err.println("Cannot finish parsing: " + e.getMessage());
        }
    }
}
```


This program first collects diagnostics, then parses XML, then consumes and removes completed list items. Its error limit is an example, not a required setting. Progressive resources close through try-with-resources, including on failure. Contracts: [Parser.parseInput:L77-79](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L77-L79), [Parser.getErrors:L178-180](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L178-L180), [Jsoup.parse:L64-66](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L64-L66), [StreamParser.parse:L97-99](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L97-L99), [Node.remove:L381-384](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L381-L384).

<a id="chapter-3"></a>
# 3. Work with the DOM, forms, and serialized output

<a id="chapter-3-overview"></a>
## Overview

The DOM is the mutable document model shared by parsers, queries and cleaning. [Document:L1-595](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L1-L595) extends [Element:L1-2205](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1-L2205), which extends [Node:L1-1097](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L1-L1097). Element children and all child nodes are different views: text and comments are nodes, not elements.

<a id="chapter-3-architecture"></a>
## Architecture

```plantuml
@startuml
class Node
class Element
class Document
class FormElement
abstract class LeafNode
class TextNode
class CDataNode
class Attributes
Node <|-- Element
Element <|-- Document
Element <|-- FormElement
Node <|-- LeafNode
LeafNode <|-- TextNode
TextNode <|-- CDataNode
Element --> Attributes
Node "0..1 parent" o-- "0..* children" Node
@enduml
```


Text, raw data, comments, CDATA, document types, declarations and processing instructions retain distinct node representations. Start with concrete types rather than internal storage hooks: [TextNode:L1-120](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/TextNode.java#L1-L120), [DataNode:L1-63](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/DataNode.java#L1-L63), [Comment:L1-81](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Comment.java#L1-L81), [CDataNode:L1-39](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/CDataNode.java#L1-L39), [DocumentType:L1-119](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/DocumentType.java#L1-L119), [XmlDeclaration:L1-91](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/XmlDeclaration.java#L1-L91), [ProcessingInstruction:L1-147](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/ProcessingInstruction.java#L1-L147).

This entity diagram describes in-memory relationships, not database tables:

```plantuml
@startuml
entity Element
entity Attributes
entity Attribute
entity Document
entity OutputSettings
Element ||--o| Attributes : attribute container
Attributes ||--o{ Attribute : entries
Document ||--|| OutputSettings : serialization
@enduml
```


Sources: [Attributes:L1-779](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Attributes.java#L1-L779), [Attribute:L1-325](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Attribute.java#L1-L325), [Document.OutputSettings:L335-528](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L335-L528).

<a id="chapter-3-api"></a>
## API

| Task | Public operations and result |
|---|---|
| Navigate | [Node.childNode:L276-278](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L276-L278) returns any child node; [Element.children:L402-404](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L402-L404) returns element children |
| Insert | [Element.appendElement:L923-925](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L923-L925) returns the new child; [Element.appendText:L972-977](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L972-L977) appends literal text |
| Set content | [Element.text:L1720-1730](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1720-L1730) replaces content with text; [Element.html:L2074-2078](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L2074-L2078) parses markup in context |
| Set metadata | [Element.attr:L285-288](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L285-L288) and class/dataset operations update the element |
| Read content | [Element.text:L1557-1561](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1557-L1561) normalizes text; [Element.wholeText:L1628-1630](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1628-L1630) retains whole-text whitespace |
| Serialize | [Element.html:L2032-2037](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L2032-L2037) gives inner markup; [Node.outerHtml:L886-890](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L886-L890) includes the node |
| Copy/remove | [Node.clone:L1034-1057](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L1034-L1057) copies a subtree; [Node.remove:L381-384](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L381-L384) detaches it |
| Prepare a form | [FormElement.submit:L100-111](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/FormElement.java#L100-L111) returns a configured connection, not an already-sent response |

Attributes support iteration, case-insensitive access and datasets; [Entities:L1-433](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Entities.java#L1-L433) handles escaping/unescaping. Source ranges report original input locations when parser tracking was enabled; editing the DOM is not a new source parse.

<a id="chapter-3-dependencies"></a>
## Dependencies

Applications, parsers, selectors and cleaners all use nodes. Nodes in turn use the parser for fragments/tags, traversal for walks/output, HTTP for forms and helpers for XPath. [Element:L1-2205](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1-L2205) therefore connects multiple packages rather than forming an isolated persistence layer.

<a id="chapter-3-setup"></a>
## Setup

Change the owning document's [Document.outputSettings:L534-536](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L534-L536) for charset, HTML/XML syntax, escape mode, pretty-printing, indentation, outline and padding. Output configuration is separate from input decoding and source tracking.

For forms, supply a base URI so relative actions resolve. Submission inherits the document session where available. [FormElement.formData:L118-155](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/FormElement.java#L118-L155) returns a copy and skips disabled/unnamed controls and unchecked radio/checkbox inputs; edit the DOM before preparing the submission. [src/main/java/org/jsoup/nodes/FormElement.java:L90-155](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/FormElement.java#L90-L155)

<a id="chapter-3-examples"></a>
## Examples

Run [QuickStart](#chapter-1) to see text mutation, URL resolution and compact serialization together. To extend it, add a child through the returned element and set its text rather than constructing escaped markup by hand. The relevant operations are [Element.appendElement:L923-925](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L923-L925) and [Element.text:L1720-1730](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1720-L1730).

For a form workflow, locate a form in the parsed document, edit controls, prepare its submission connection, then deliberately execute it. Preparing and sending are separate actions; this avoids an accidental network request while inspecting form data. [Document.expectForm:L185-192](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L185-L192) [FormElement.submit:L100-111](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/FormElement.java#L100-L111) [Connection.execute:L486-486](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L486-L486)

<a id="chapter-4"></a>
# 4. Find content with selectors and traverse nodes

<a id="chapter-4-overview"></a>
## Overview

Use a CSS query when you can describe the content's structure; use a visitor or filter when processing needs explicit entry/exit control. [Selector:L1-483](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L1-L483) documents query syntax. [Elements:L1-804](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Elements.java#L1-L804) and [Nodes:L1-345](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Nodes.java#L1-L345) are result collections with bulk operations, not automatically independent copies of the DOM.

<a id="chapter-4-architecture"></a>
## Architecture

```plantuml
@startuml
class Selector
class QueryParser
abstract class Evaluator
class Collector
class NodeTraversor
interface NodeVisitor
interface NodeFilter
Selector --> QueryParser : compile string
QueryParser --> Evaluator
Selector --> Collector : apply against root
Collector --> Evaluator
NodeTraversor --> NodeVisitor : head / tail
NodeTraversor --> NodeFilter : continue / skip / remove / stop
@enduml
```


Evaluator combinations encode logical/structural relationships. The snapshot also retains legacy query parsing and compatibility comparison paths. [CombiningEvaluator:L1-175](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/CombiningEvaluator.java#L1-L175) [StructuralEvaluator:L1-291](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/StructuralEvaluator.java#L1-L291) [LegacyQueryParser:L1-101](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/LegacyQueryParser.java#L1-L101) [QueryCompat:L1-108](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/QueryCompat.java#L1-L108)

<a id="chapter-4-api"></a>
## API

| Need | Use |
|---|---|
| All element matches | [Element.select:L525-527](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L525-L527) → element collection |
| Optional/required first | [Element.selectFirst:L587-589](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L587-L589) → nullable element; [Element.expectFirst:L611-619](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L611-L619) throws if absent |
| Text/comments/other nodes | [Element.selectNodes:L675-678](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L675-L678) → typed node collection |
| Match self or ancestors | [Element.is:L735-737](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L735-L737) → boolean; [Element.closest:L755-757](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L755-L757) → nullable element |
| Reuse compiled queries | [Selector.evaluatorOf:L466-468](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L466-L468) → evaluator |
| Visit every node | [NodeVisitor:L1-75](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/NodeVisitor.java#L1-L75) receives node and relative depth; entry is required, exit defaults to no-op |
| Control a walk | [NodeFilter:L1-69](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/NodeFilter.java#L1-L69) returns continue, skip children, skip entirely, remove, or stop |

Skipping children still calls the filter's exit callback; skipping entirely does not. [src/main/java/org/jsoup/select/NodeFilter.java:L5-23](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/NodeFilter.java#L5-L23)

<a id="chapter-4-choose-the-right-selector"></a>
### Choose the right selector

| Query | Meaning |
|---|---|
| `a[href]` | Element with a link attribute |
| `article > h1` | Direct-child heading |
| `section:has(h2)` | Section with a matching descendant |
| `p:contains(jsoup)` | Normalized case-insensitive text containment |
| `img:matchesAttr(src, regex)` | Regex on an attribute, available in both query modes |
| `p ::text` | Individual text nodes; use node-selection APIs |
| `::comment:contains(TODO)` | Comment nodes matching content |

The complete syntax, combinators, structural selectors, escaping and regex rules are in [src/main/java/org/jsoup/select/Selector.java:L40-191](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L40-L191). Double backslashes when embedding a CSS regex in a Java string.

<a id="chapter-4-dependencies"></a>
## Dependencies

Queries depend on nodes, query parsing/token queues, evaluator implementations, regex and matching helpers. Streaming parsing also uses evaluators; cleaning uses traversal. For repeated queries over many documents, compile once and reuse the evaluator rather than reparsing the same string. [Evaluator:L1-1240](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Evaluator.java#L1-L1240) [Collector:L1-107](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Collector.java#L1-L107)

<a id="chapter-4-setup"></a>
## Setup

Set Java system property `jsoup.queryMode` before compiling/running queries. This checkout defaults to `legacy`; `web` changes scope/case/attribute semantics, and `check` returns legacy results while reporting supported differences to standard error. Invalid values throw. [QueryMode:L1-28](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/QueryMode.java#L1-L28)

In Web mode, results exclude the starting element itself; relationships may refer outside its subtree, and namespace/case rules differ. `~=` becomes whitespace-token matching instead of legacy regex matching; prefer `:matchesAttr` for attribute regexes across modes. Check mode does not compare every node, stream, evaluator or convenience-finder API and adds the cost of running supported queries twice. [src/main/java/org/jsoup/select/Selector.java:L193-260](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L193-L260)

<a id="chapter-4-examples"></a>
## Examples

[SelectAndTraverse.java — complete program](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/tmp/examples/SelectAndTraverse.java)

```java
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import org.jsoup.nodes.Node;
import org.jsoup.nodes.TextNode;
import org.jsoup.select.Evaluator;
import org.jsoup.select.NodeVisitor;
import org.jsoup.select.Nodes;
import org.jsoup.select.Selector;

public class SelectAndTraverse {
    public static void main(String[] args) {
        Document doc = Jsoup.parse("<article><p>First</p><p>Second</p></article>");
        Evaluator paragraphs = Selector.evaluatorOf("article > p");
        System.out.println(doc.select(paragraphs).text());
        Nodes<TextNode> text = doc.selectNodes("article ::text", TextNode.class);
        System.out.println("Text nodes: " + text.size());
        NodeVisitor visitor = new NodeVisitor() {
            @Override
            public void head(Node node, int depth) {
                if (node instanceof TextNode) {
                    System.out.println(depth + ": " + ((TextNode) node).getWholeText());
                }
            }
        };
        visitor.traverse(doc);
    }
}
```


This program demonstrates reusable evaluation, typed text-node selection and a visitor. Its entry callback prints only text nodes; it does not depend on browser rendering. Source contracts: [Selector.evaluatorOf:L466-468](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L466-L468), [Element.select:L537-539](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L537-L539), [Element.selectNodes:L675-678](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L675-L678), [NodeVisitor.traverse:L72-74](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/NodeVisitor.java#L72-L74).

<a id="chapter-5"></a>
# 5. Fetch pages safely with sessions and one-shot bodies

<a id="chapter-5-overview"></a>
## Overview

[Connection:L1-1107](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L1-L1107) is the application-facing contract for sessions, requests and responses. A connection object does not hold a socket open for its lifetime; actual I/O begins on execution. Configure shared session defaults first, then make a new request per operation/thread. [src/main/java/org/jsoup/Connection.java:L35-45](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L35-L45)

<a id="chapter-5-architecture"></a>
## Architecture

```plantuml
@startuml
actor Application
participant "Connection session" as S
participant "New request" as Q
participant RequestDispatch as D
participant "HTTP executor" as E
participant "Response" as R
Application -> S : newRequest(url)
S --> Application : Q
Application -> Q : configure, execute
Q -> D : choose transport
D -> E : execute
E --> Q : headers and body stream
Q --> Application : R
Application -> R : readFully then parse
R --> Application : Document
@enduml
```


The dispatcher prefers the Java 11 HTTP client when available and enabled. A custom SSL socket factory or SOCKS proxy requires URLConnection; reflective loading/construction failures also fall back. [RequestDispatch:L1-52](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/RequestDispatch.java#L1-L52) The overlay consists of [HttpClientExecutor:L1-241](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java11/org/jsoup/helper/HttpClientExecutor.java#L1-L241) and [RequestAuthHandler:L1-35](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java11/org/jsoup/helper/RequestAuthHandler.java#L1-L35); the base transport is [UrlConnectionExecutor:L1-130](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/UrlConnectionExecutor.java#L1-L130).

<a id="chapter-5-api"></a>
## API

| Operation | Parameters → result |
|---|---|
| [Jsoup.connect:L94-96](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L94-L96) | HTTP(S) URL → new configured connection |
| [Jsoup.newSession:L121-123](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L121-L123) | No arguments → reusable session |
| [Connection.newRequest:L96-98](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L96-L98) | URL → new request sharing session cookies/settings |
| [Connection.timeout:L160-160](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L160-L160) | Milliseconds → fluent connection |
| [Connection.maxBodySize:L171-171](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L171-L171) | Byte cap → fluent connection |
| [Connection.get:L464-464](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L464-L464) / [Connection.post:L475-475](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L475-L475) | Execute and parse → document; checked I/O errors |
| [Connection.execute:L486-486](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L486-L486) | Execute → response metadata/body handle |
| [Connection.readFully:L1004-1006](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L1004-L1006) | Buffer response → response, before repeated body access |
| [Connection.streamParser:L1037-1039](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L1037-L1039) | Response body → progressive parser; caller closes |

The connection also exposes HTTP methods, headers, cookies/stores, redirects, proxy/SSL settings, error policy, data/upload streams, request bodies, post charset, parser selection, authentication and progress callbacks. See the [complete linked reference](#chapter-12) for overloads and nested request/response/key-value contracts. [RequestAuthenticator:L1-92](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/RequestAuthenticator.java#L1-L92) accepts authentication context and returns nullable credentials; [Progress:L1-18](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Progress.java#L1-L18) receives processed/total/percent/context.

HTTP status failures carry URL/status through [HttpStatusException:L1-25](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/HttpStatusException.java#L1-L25); unsupported MIME carries URL/type through [UnsupportedMimeTypeException:L1-30](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/UnsupportedMimeTypeException.java#L1-L30). I/O operations otherwise expose their declared checked exceptions.

<a id="chapter-5-dependencies"></a>
## Dependencies

Incoming: facade, applications and form submissions. Outgoing: JDK networking, cookies, authentication, parsers and controlled input decoding. A session's new requests share the cookie manager and copied settings, but not request data or request body. Share the session, **never an executing request**; execution rejects concurrent use of the same request. [src/main/java/org/jsoup/helper/HttpConnection.java:L648-666](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/HttpConnection.java#L648-L666) [src/main/java/org/jsoup/helper/HttpConnection.java:L903-904](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/HttpConnection.java#L903-L904)

<a id="chapter-5-setup"></a>
## Setup

The source defaults to GET, 30,000 milliseconds timeout, 2 MiB maximum body, redirects enabled, HTML parsing and an in-memory cookie manager. `-Djsoup.useHttpClient=false` forces the URLConnection transport. These are Java settings/properties, not environment-variable requirements. [src/main/java/org/jsoup/helper/HttpConnection.java:L635-646](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/HttpConnection.java#L635-L646) [RequestDispatch:L1-52](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/RequestDispatch.java#L1-L52)

**Body lifetime:** an unbuffered response stream is normally consumable once. Buffer before the first parse/read if you need multiple representations. Ordinary parse closes the response resources; progressive parsing transfers closing responsibility to the caller. Check truncation when body completeness matters. [src/main/java/org/jsoup/helper/HttpConnection.java:L1035-1093](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/HttpConnection.java#L1035-L1093) [src/main/java/org/jsoup/helper/HttpConnection.java:L1143-1182](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/HttpConnection.java#L1143-L1182)

Redirect rules preserve methods for 307/308, change POST to GET for 301/302, and change non-HEAD to GET for 303. Automatic replay of streamed request bodies is rejected. Cross-origin redirects clear sensitive explicit authorization/cookie headers and request cookies. [src/main/java/org/jsoup/helper/HttpConnection.java:L872-953](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/HttpConnection.java#L872-L953)

<a id="chapter-5-examples"></a>
## Examples

[FetchPage.java — complete program](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/tmp/examples/FetchPage.java)

```java
import java.io.IOException;
import org.jsoup.Connection;
import org.jsoup.HttpStatusException;
import org.jsoup.Jsoup;
import org.jsoup.UnsupportedMimeTypeException;
import org.jsoup.nodes.Document;

public class FetchPage {
    public static void main(String[] args) {
        if (args.length != 1) {
            System.err.println("Usage: FetchPage https://example.com/");
            return;
        }
        Connection session = Jsoup.newSession().timeout(20_000).userAgent("ExampleReader");
        try {
            Connection.Response response = session.newRequest(args[0]).execute();
            response.readFully(); // buffer before asking for multiple representations
            Document doc = response.parse();
            System.out.println(doc.title());
            System.out.println("Bytes: " + response.bodyAsBytes().length);
            System.out.println("Truncated: " + response.isTruncated());
        } catch (HttpStatusException e) {
            System.err.println("HTTP status: " + e.getStatusCode());
        } catch (UnsupportedMimeTypeException e) {
            System.err.println("Unsupported MIME: " + e.getMimeType());
        } catch (IOException e) {
            System.err.println("Request failed: " + e.getMessage());
        }
    }
}
```


Run it with one HTTP(S) URL after compiling as described in [getting started](#chapter-1). It buffers deliberately before parsing and reading bytes, reports truncation, and separates status, MIME and general I/O failures. Source contracts: [Connection:L1-1107](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L1-L1107), [HttpStatusException.getStatusCode:L18-20](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/HttpStatusException.java#L18-L20), [UnsupportedMimeTypeException.getMimeType:L18-20](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/UnsupportedMimeTypeException.java#L18-L20).

<a id="chapter-6"></a>
# 6. Clean untrusted HTML with a configured Safelist

<a id="chapter-6-overview"></a>
## Overview

[Safelist:L1-695](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Safelist.java#L1-L695) defines permitted tags, attributes, protocols and enforced values. [Cleaner:L1-247](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L1-L247) copies permitted body content into a new document without modifying the original. Cleaning produces normalized **HTML**, not plain text and not a browser-rendered page.

<a id="chapter-6-architecture"></a>
## Architecture

```plantuml
@startuml
start
:Parse dirty body content;
:Create clean document shell;
:Traverse source nodes;
if (Allowed element?) then (yes)
  :Copy shell and safe attributes;
  :Apply enforced attributes;
else (no)
  :Omit element wrapper;
endif
:Copy text and policy-permitted data;
:Discard other disallowed nodes;
:Serialize clean body;
stop
@enduml
```


This summarizes the visitor's per-node actions. Text is copied, data depends on its parent's permission, and comments/instructions are discarded by the cleaning visitor. [src/main/java/org/jsoup/safety/Cleaner.java:L135-235](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L135-L235)

<a id="chapter-6-api"></a>
## API

| Task | Contract |
|---|---|
| Choose a preset | `none`, `simpleText`, `basic`, `basicWithImages`, `relaxed` return policies: [Safelist:L1-695](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Safelist.java#L1-L695) |
| Create variants | Copy constructor makes a separate policy; tags/attributes/protocols/enforced-value editors return the policy |
| Clean a fragment | [Jsoup.clean:L346-355](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L346-L355) → safe body HTML string |
| Clean a document body | [Cleaner.clean:L62-70](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L62-L70) → new document with cloned output settings |
| Validate | [Jsoup.isValid:L434-436](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L434-L436) → boolean; not a substitute for cleaning |
| Preserve relative URLs | [Safelist.preserveRelativeLinks:L426-429](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Safelist.java#L426-L429) configures URL output behavior |

**Always store/render the cleaned result**, even when validation succeeds. Normalization applies enforced attributes and resolves parsing differences. With a no-tags policy the result remains escaped HTML; obtain text from a cleaned document if you need plain text. [src/main/java/org/jsoup/Jsoup.java:L357-435](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L357-L435)

<a id="chapter-6-dependencies"></a>
## Dependencies

The facade and applications call the cleaner; it depends on parsers, nodes, traversal and URL validation. A configured cleaner may be shared concurrently, but it uses the supplied policy by reference. Configure it first; copy a policy for variants rather than mutating one shared by active callers. [src/main/java/org/jsoup/safety/Cleaner.java:L23-53](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L23-L53)

<a id="chapter-6-setup"></a>
## Setup

Start with the preset appropriate to the intended body content, then review any added tags, attributes and protocols as security-sensitive configuration. A base URI enables relative URL resolution. The convenience overload has specific handling for preserved relative links without a base; do not assume all overloads have identical preprocessing. [src/main/java/org/jsoup/Jsoup.java:L335-411](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L335-L411)

The security policy separates vulnerabilities in jsoup guarantees from application trust-boundary mistakes or a risky custom policy. [SECURITY.md:L21-25](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/SECURITY.md#L21-L25)

<a id="chapter-6-examples"></a>
## Examples

[QuickStart](#chapter-1) includes a complete cleaning example using the basic policy. To produce plain text, use a cleaner with the no-tags policy and then extract text from the cleaned document; the facade's own example contrasts those results. [src/main/java/org/jsoup/Jsoup.java:L366-380](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L366-L380)

Do not treat a successful validation boolean as authorization to keep the original markup. The valid-input workflow remains **validate for feedback → clean/normalize → persist or display the cleaned result**. [src/main/java/org/jsoup/Jsoup.java:L413-435](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L413-L435)

<a id="chapter-7"></a>
# 7. Integrate input decoding, W3C DOM, XPath, and regex

<a id="chapter-7-overview"></a>
## Overview

The helper package contains the HTTP implementation described above plus adapters for byte input, JDK XML APIs, validation and optional regex engines. Use public integration contracts rather than transport internals. [DataUtil:L1-426](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/DataUtil.java#L1-L426) [W3CDom:L1-609](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L1-L609) [Regex:L1-119](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/Regex.java#L1-L119) [Validate:L1-208](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/Validate.java#L1-L208)

<a id="chapter-7-architecture"></a>
## Architecture

```plantuml
@startuml
class DataUtil
class Parser
class W3CDom
class "jsoup Document" as J
class "W3C Document" as W
class XPathFactory
class Regex
class Re2jRegex
class "JDK Pattern" as P
DataUtil --> Parser : decoded input
Parser --> J
W3CDom --> J : source nodes
W3CDom --> W : converted tree
W3CDom --> XPathFactory
Regex --> Re2jRegex : optional
Regex --> P : fallback or wrapped pattern
@enduml
```


The bridge attaches source-node user data so W3C XPath results can map back into the original jsoup tree. It is a conversion adapter, not another HTML parser. [src/main/java/org/jsoup/helper/W3CDom.java:L51-105](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L51-L105) [W3CDom.sourceNodes:L303-316](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L303-L316)

<a id="chapter-7-api"></a>
## API

| Integration | Parameters → result |
|---|---|
| Byte/file loading | [DataUtil:L1-426](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/DataUtil.java#L1-L426) load methods accept location/stream, charset, base URI and optional parser → document |
| Progressive file | [DataUtil.streamParser:L139-151](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/DataUtil.java#L139-L151) → closeable progressive parser |
| W3C conversion | [W3CDom.convert:L103-105](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L103-L105) takes jsoup document → W3C document |
| W3C output | [W3CDom.asString:L126-155](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L126-L155) takes W3C document and optional output properties → string |
| Convenient XPath | [Element.selectXpath:L789-791](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L789-L791) → element collection; typed overload supports node results |
| Direct XPath | [W3CDom.selectXpath:L274-294](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L274-L294) → W3C node list |
| Regex abstraction | [Regex.compile:L35-45](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/Regex.java#L35-L45) → wrapper; matcher exposes `find` |
| Preconditions | [Validate:L1-208](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/Validate.java#L1-L208) checks arguments/required values; [ValidationException:L1-34](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/ValidationException.java#L1-L34) reports violations |

<a id="chapter-7-dependencies"></a>
## Dependencies

The bridge uses JAXP and W3C DOM; the Java module requires `java.xml` transitively. re2j is an optional dependency, JSpecify is provided for annotations. Neither is a network service. [src/main/java11/module-info.java:L1-12](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java11/module-info.java#L1-L12) [pom.xml:L618-633](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L618-L633)

<a id="chapter-7-setup"></a>
## Setup

Byte decoding can detect charset; a BOM overrides an explicitly supplied charset for the progressive file helper. That helper closes itself if setup fails. [src/main/java/org/jsoup/helper/DataUtil.java:L125-150](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/DataUtil.java#L125-L150)

W3C conversion defaults to namespace-aware operation; convenient element XPath disables namespace-awareness for simplicity. Use the bridge directly when controlling namespaces or mapping typed source nodes. An alternate XPath factory can be selected with Java property `javax.xml.xpath.XPathFactory:jsoup`; the source's external implementation example is not a bundled dependency. [src/main/java/org/jsoup/helper/W3CDom.java:L61-95](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L61-L95)

If re2j is present, the wrapper prefers it unless `-Djsoup.useRe2j=false` is set. Wrapping an existing JDK pattern keeps the JDK engine. Invalid compiled string patterns are translated into validation failures; module/availability checks can fall back. [Regex:L1-119](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/Regex.java#L1-L119)

<a id="chapter-7-examples"></a>
## Examples

[BridgeDom.java — complete program](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/tmp/examples/BridgeDom.java)

```java
import org.jsoup.Jsoup;
import org.jsoup.helper.W3CDom;
import org.jsoup.nodes.Document;

public class BridgeDom {
    public static void main(String[] args) {
        Document source = Jsoup.parse("<p>Bridge</p>");
        System.out.println(source.selectXpath("//p").text());
        org.w3c.dom.Document target = W3CDom.convert(source);
        System.out.println(W3CDom.asString(target, null));
    }
}
```


This complete program queries the original tree and independently converts it to W3C DOM for serialization. Its contracts are [Element.selectXpath:L789-791](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L789-L791), [W3CDom.convert:L103-105](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L103-L105) and [W3CDom.asString:L126-155](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L126-L155). Serialization failures can surface as [SerializationException:L1-48](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/SerializationException.java#L1-L48); conversion output is not a substitute for safelist cleaning.

<a id="chapter-8"></a>
# 8. Maintain internal support without depending on it

<a id="chapter-8-overview"></a>
## Overview

`org.jsoup.internal` is unsupported application API, even when a class is public for cross-package access. The module does not export it and API comparison excludes it. The same caution applies to explicitly documented cross-package hooks outside that package, including [NodeInternals:L1-76](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/NodeInternals.java#L1-L76) and [EvaluatorInternals:L1-108](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/EvaluatorInternals.java#L1-L108). [src/main/java11/module-info.java:L1-12](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java11/module-info.java#L1-L12) [pom.xml:L332-341](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L332-L341)

<a id="chapter-8-architecture"></a>
## Architecture

```plantuml
@startuml
package "parser / nodes / select / helper" as Callers
package "internal support" {
  class StringUtil
  class SoftPool
  class LineMap
  class NamespaceBindings
  class ControllableInputStream
  class QueryMode
}
Callers --> StringUtil
StringUtil --> SoftPool
Callers --> LineMap
Callers --> NamespaceBindings
Callers --> ControllableInputStream
Callers --> QueryMode
@enduml
```


The utilities support shared mechanics, not independent deployable components. [StringUtil:L1-455](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/StringUtil.java#L1-L455) and [Normalizer:L1-49](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/Normalizer.java#L1-L49) handle strings/case; [SoftPool:L1-66](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/SoftPool.java#L1-L66) supports reusable objects; [LineMap:L1-79](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/LineMap.java#L1-L79) records source lines; [NamespaceBindings:L1-103](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/NamespaceBindings.java#L1-L103) resolves namespace state. Controlled and buffered I/O lives in [ControllableInputStream:L1-322](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/ControllableInputStream.java#L1-L322), [SimpleBufferedInput:L1-204](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/SimpleBufferedInput.java#L1-L204) and [SimpleStreamReader:L1-98](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/SimpleStreamReader.java#L1-L98); [QuietAppendable:L1-92](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/QuietAppendable.java#L1-L92) supports output.

<a id="chapter-8-api"></a>
## API

There is **no supported user API** in the internal package. Maintainers can follow the source links, but applications should use parser/tag configuration, selector evaluators, visitors/filters, safelists, callbacks and output settings.

Query-mode and matching helpers include [QueryMode:L1-28](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/QueryMode.java#L1-L28), [CssMatching:L1-252](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/CssMatching.java#L1-L252) and [LegacyMatching:L1-102](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/LegacyMatching.java#L1-L102). Shared property keys are defined in [SharedConstants:L1-27](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/SharedConstants.java#L1-L27); use the documented settings, not imports of those constants.

<a id="chapter-8-dependencies"></a>
## Dependencies

These utilities serve several public packages and depend on JDK strings, collections and I/O. Cross-package access explains some public visibility; visibility alone is not a promise of extension compatibility. [src/main/java/org/jsoup/internal/SharedConstants.java:L3-7](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/SharedConstants.java#L3-L7)

<a id="chapter-8-setup"></a>
## Setup

The relevant Java properties are `jsoup.queryMode`, `jsoup.useHttpClient` and `jsoup.useRe2j`. Their behavior belongs to [selection](#chapter-4), [HTTP](#chapter-5) and [helpers](#chapter-7), respectively. No separate internal-service environment is required. [src/main/java/org/jsoup/internal/SharedConstants.java:L20-24](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/SharedConstants.java#L20-L24)

<a id="chapter-8-examples"></a>
## Examples

For compatibility assessment, configure the documented query-mode property before running queries, rather than importing an internal enum into application code. The accepted values and diagnostics are described in [selection setup](#chapter-4-setup). [QueryMode:L1-28](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/QueryMode.java#L1-L28)

For custom tag handling, use the public [TagSet.onNewTag:L213-219](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/TagSet.java#L213-L219) callback and parser tag-set configuration instead of modifying tokenizer internals.

<a id="chapter-9"></a>
# 9. Run the bundled example applications

<a id="chapter-9-overview"></a>
## Overview

The examples package demonstrates application composition. [ListLinks:L1-60](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/ListLinks.java#L1-L60) lists link/media/import URLs, [HtmlToPlainText:L1-153](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/HtmlToPlainText.java#L1-L153) produces lightly formatted text through visitor callbacks, and [Wikipedia:L1-30](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/Wikipedia.java#L1-L30) extracts homepage news-headline links using `#mp-itn b a`—not tables.

<a id="chapter-9-architecture"></a>
## Architecture

```plantuml
@startuml
actor User
participant "Example main" as Main
participant Jsoup
participant "DOM selection / visitor" as Work
User -> Main : arguments
Main -> Jsoup : fetch and parse URL
Jsoup --> Main : document
Main -> Work : select or traverse
Work --> Main : extracted content
Main --> User : console output
@enduml
```


This is a fetch/extract/print workflow, not a crawler or scheduled ingestion service. [src/main/java/org/jsoup/examples/ListLinks.java:L19-48](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/ListLinks.java#L19-L48) [src/main/java/org/jsoup/examples/HtmlToPlainText.java:L33-67](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/HtmlToPlainText.java#L33-L67)

<a id="chapter-9-api"></a>
## API

Link listing requires one URL. Plain-text conversion requires a URL and accepts an optional CSS selector. Wikipedia's Javadoc advertises a URL argument, but its implementation ignores arguments and fetches the hardcoded English homepage; its current news selector is site-specific. [ListLinks.main:L19-48](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/ListLinks.java#L19-L48) [HtmlToPlainText.main:L33-55](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/HtmlToPlainText.java#L33-L55) [Wikipedia.main:L17-25](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/Wikipedia.java#L17-L25)

<a id="chapter-9-dependencies"></a>
## Dependencies

Examples compose the facade, DOM, selectors, visitors and validation helpers. The normal jar excludes them. A separate examples classifier jar includes the classes and names the plain-text application as its manifest main class. [pom.xml:L199-248](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L199-L248)

<a id="chapter-9-setup"></a>
## Setup

Build the project with Maven, then run the examples jar from the repository root. These applications require outbound network access and depend on the target site's markup. [pom.xml:L227-245](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L227-L245)

<a id="chapter-9-examples"></a>
## Examples

List links and then convert paragraph content to lightly formatted text:

```bash
java -cp target/jsoup-1.24.2-SNAPSHOT-examples.jar org.jsoup.examples.ListLinks https://example.com/
java -jar target/jsoup-1.24.2-SNAPSHOT-examples.jar https://example.com/ "p"
```

Invocation contracts: [src/main/java/org/jsoup/examples/ListLinks.java:L11-24](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/ListLinks.java#L11-L24) [src/main/java/org/jsoup/examples/HtmlToPlainText.java:L17-42](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/HtmlToPlainText.java#L17-L42). These commands illustrate use; they do not assert network results or successful execution.

<a id="chapter-10"></a>
# 10. Navigate the repository and build configuration

<a id="chapter-10-source-map-and-module-boundaries"></a>
## Source map and module boundaries

| Area | Responsibility and entry source |
|---|---|
| Core | Facade, connection contract, progress/errors: [Jsoup:L1-437](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L1-L437) |
| Parser | HTML/XML, tokenization, settings, tags and progressive input: [Parser:L1-399](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L1-L399) |
| Nodes | Tree, attributes, forms, ranges and output: [Node:L1-1097](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L1-L1097) |
| Select | Queries, evaluators, collections and traversal: [Selector:L1-483](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L1-L483) |
| Safety | Policy and clean-copy traversal: [Cleaner:L1-247](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L1-L247) |
| Helper | HTTP, decoding, W3C bridge, regex and validation: [DataUtil:L1-426](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/DataUtil.java#L1-L426) |
| Internal | Unsupported shared support: [SharedConstants:L1-27](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/SharedConstants.java#L1-L27) |
| Examples | Runnable compositions including news-headline extraction: [Wikipedia:L1-30](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/Wikipedia.java#L1-L30) |
| Java 11 overlay | Module descriptor and HTTP/authentication implementation: [src/main/java11/module-info.java:L1-12](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java11/module-info.java#L1-L12) |
| Tests | Mirrored unit suites, integrations and Java 11 cases: [pom.xml:L448-527](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L448-L527) |

The full inventory is available at [repository_structure.json](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/tmp/repository_structure.json). The link points to the artifact itself and is independent of where this Markdown is copied.

<a id="chapter-10-build-lifecycle-and-compatibility"></a>
## Build lifecycle and compatibility

The POM separately compiles package metadata and Java 8 production classes, adds the Java 11 overlay on the matching JDK profile, writes OSGi metadata and assembles a multi-release jar. It also attaches source/Javadoc artifacts. Animal Sniffer checks configured API compatibility; japicmp compares against 1.23.2 with explicit exclusions for internal/deprecated surface. [pom.xml:L39-390](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L39-L390)

The Java module exports core/helper/nodes/parser/safety/select, requires Java XML transitively and has static requirements for JSpecify and Java HTTP. Internal/examples packages are not exported by it. [src/main/java11/module-info.java:L1-12](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java11/module-info.java#L1-L12)

| Dependency | Version/scope | Purpose |
|---|---|---|
| JSpecify | 1.0.1, provided | Nullability annotations |
| re2j | 1.8, optional compile | Optional regex engine |
| JUnit Jupiter | 5.14.4, test | Tests |
| Gson | 2.14.0, test | Entity-generation tooling |
| Netty codec-http/handler | test, BOM 4.2.19.Final | Integration HTTP/SSL servers |

Dependency authority: [pom.xml:L586-646](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L586-L646). Maven plugins handle compilation, resources, jar/source/Javadoc packaging, OSGi manifest, compatibility checks, testing, release/publishing and optional signing; these are build tools, not runtime services.

<a id="chapter-10-configuration-files-and-ci"></a>
## Configuration files and CI

The POM sets UTF-8 source encoding, test exclusions and JDK-activated profiles. The `long-running` profile removes the default Failsafe exclusion. Signing is enabled through `performRelease=true`; publishing uses Maven server ID `central`. [pom.xml:L34-37](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L34-L37) [pom.xml:L366-374](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L366-L374) [pom.xml:L533-583](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L533-L583)

The build workflow tests Linux/Windows/macOS with JDK 8/17/25. CodeQL uses Java security-and-quality queries; CIFuzz builds JVM fuzzers on pull requests and runs its configured interval. Workflow presence is not a pass result. [.github/workflows/build.yml:L6-31](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.github/workflows/build.yml#L6-L31) [.github/workflows/codeql.yml:L9-30](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.github/workflows/codeql.yml#L9-L30) [.github/workflows/cifuzz.yml:L1-26](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.github/workflows/cifuzz.yml#L1-L26)

`.gitattributes` normalizes text to LF; `.gitignore` excludes build and IDE metadata. They are checkout settings, not application configuration. License terms and security reporting have their own files. [.gitattributes:L1-1](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.gitattributes#L1-L1) [.gitignore:L1-13](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.gitignore#L1-L13) [LICENSE:L1-21](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/LICENSE#L1-L21) [SECURITY.md:L1-29](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/SECURITY.md#L1-L29)

<a id="chapter-11"></a>
# 11. Test, troubleshoot, and choose performance trade-offs

<a id="chapter-11-run-the-right-checks"></a>
## Run the right checks

From the repository root:

```bash
mvn test
mvn verify
mvn verify -Plong-running
```

Surefire handles normal tests with the configured stack setting. Failsafe binds integration-test/verify, excluding long-running tests by default; the final command clears that exclusion through the profile. Java 11 test sources/classpath are activated by the multi-release profile. [pom.xml:L281-316](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L281-L316) [pom.xml:L448-527](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L448-L527) [pom.xml:L559-564](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L559-L564)

Start a regression in the matching suite: [src/test/java/org/jsoup/JsoupTest.java:L1-30](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/test/java/org/jsoup/JsoupTest.java#L1-L30), [src/test/java/org/jsoup/parser/StreamParserTest.java:L1-30](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/test/java/org/jsoup/parser/StreamParserTest.java#L1-L30), [src/test/java/org/jsoup/safety/CleanerTest.java:L1-30](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/test/java/org/jsoup/safety/CleanerTest.java#L1-L30), [src/test/java/org/jsoup/select/QueryCompatTest.java:L1-30](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/test/java/org/jsoup/select/QueryCompatTest.java#L1-L30), or [src/test/java11/org/jsoup/helper/HttpClientExecutorTest.java:L1-30](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/test/java11/org/jsoup/helper/HttpClientExecutorTest.java#L1-L30).

<a id="chapter-11-diagnose-common-failures"></a>
## Diagnose common failures

| Symptom | Check and action |
|---|---|
| Empty absolute URL | Was there a base URI and usable attribute? [Node.absUrl:L260-266](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L260-L266) returns empty string on failure |
| Missing element | Optional-first can return null; required-first throws. Inspect parsed DOM and query mode: [Element.selectFirst:L587-589](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L587-L589) |
| Changed selector results | Review scope/case/namespace and `~=` semantics; use supported check-mode comparisons: [src/main/java/org/jsoup/select/Selector.java:L193-260](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L193-L260) |
| Status/MIME exception | Inspect response metadata rather than treating every error as transport failure: [HttpStatusException:L1-25](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/HttpStatusException.java#L1-L25) [UnsupportedMimeTypeException:L1-30](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/UnsupportedMimeTypeException.java#L1-L30) |
| Incomplete body | Inspect truncation and the configured maximum; default cap is 2 MiB: [src/main/java/org/jsoup/helper/HttpConnection.java:L635-646](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/HttpConnection.java#L635-L646) |
| Cannot reread response | Buffer before first consumption; do not parse an already-consumed live stream: [src/main/java/org/jsoup/helper/HttpConnection.java:L1035-1093](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/HttpConnection.java#L1035-L1093) |
| Concurrent request rejected | Make a request per thread from the shared session: [src/main/java/org/jsoup/helper/HttpConnection.java:L903-904](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/HttpConnection.java#L903-L904) |
| Wrong last/only-child during streaming | Complete the input before predicates requiring future sibling knowledge: [src/main/java/org/jsoup/parser/StreamParser.java:L53-56](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L53-L56) |
| Streamed upload redirect fails | Automatic replay is prohibited; decide whether to resend manually with a fresh stream: [src/main/java/org/jsoup/helper/HttpConnection.java:L928-931](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/HttpConnection.java#L928-L931) |
| Cleaned output is escaped | It is HTML, not decoded plain text. Extract text from the cleaned document: [src/main/java/org/jsoup/Jsoup.java:L366-380](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L366-L380) |
| Invalid mode setting | `legacy`, `web`, `check` are accepted; unknown values throw: [QueryMode:L1-28](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/QueryMode.java#L1-L28) |

<a id="chapter-11-optimize-only-the-state-you-need"></a>
## Optimize only the state you need

Reuse sessions for settings/cookies and compiled evaluators for repeated queries. Use independent parser copies to avoid serializing parallel work through one parser lock. Enable bounded errors/source tracking when needed, not as an assumed requirement. For large inputs, remove processed subtrees during progressive parsing; a stream alone does not bound retained DOM memory. [src/main/java/org/jsoup/helper/HttpConnection.java:L648-666](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/HttpConnection.java#L648-L666) [src/main/java/org/jsoup/parser/Parser.java:L15-96](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L15-L96) [src/main/java/org/jsoup/parser/StreamParser.java:L30-57](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L30-L57)

Check mode intentionally adds comparison overhead. Regex engine choice changes the implementation; wrapping an existing JDK pattern preserves the JDK engine. Response-progress byte counts for decompressed bodies currently do not align with transport Content-Length, so do not treat them as exact transport-byte progress. These are source-informed trade-offs, not measured speedup claims. [src/main/java/org/jsoup/select/Selector.java:L224-235](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L224-L235) [Regex:L1-119](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/Regex.java#L1-L119) [src/main/java/org/jsoup/helper/HttpConnection.java:L976-990](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/HttpConnection.java#L976-L990)

<a id="chapter-11-report-a-security-issue-through-the-private-route"></a>
## Report a security issue through the private route

The security policy says fixes are not backported and asks users to run at least the latest release; the snapshot version alone does not establish that status. Report suspected vulnerabilities through private GitHub advisories or `security@jsoup.org`, with reproduction details. Custom safelist risks and application trust-boundary errors are explicitly distinguished from jsoup guarantees. [SECURITY.md:L3-25](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/SECURITY.md#L3-L25)

For user HTML, always retain/use normalized clean output rather than the original validated string. [src/main/java/org/jsoup/Jsoup.java:L413-435](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L413-L435)

<a id="chapter-12"></a>
# 12. Use the linked API reference instead of a declaration dump

<a id="chapter-12-find-an-exact-overload-or-contract"></a>
## Find an exact overload or contract

Open the [complete source API navigator](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/tmp/api_reference.html) to expand a type and follow an exact declaration to its implementation and adjacent Javadoc. The navigator includes public declarations in both the base and Java 11 overlay sources. It keeps reference signatures separate from the complete runnable examples in this guide.

The source is the contract authority for parameter types, nullable annotations, return values, declared exceptions and inherited behavior. Constructors have no return value; void methods return no value. Inherited jsoup methods belong to their declaring type; inherited JDK collection/Object methods are not redefined by this guide.

| Task family | Source reference |
|---|---|
| Facade and overloads | [Jsoup:L1-437](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L1-L437) |
| Sessions, HTTP methods, request/response/key-value interfaces | [Connection:L1-1107](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L1-L1107) |
| Parsing, settings, tags, errors and streaming | [Parser:L1-399](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L1-L399), [ParseSettings:L1-84](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/ParseSettings.java#L1-L84), [TagSet:L1-313](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/TagSet.java#L1-L313), [StreamParser:L1-451](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L1-L451) |
| Tree mutation, navigation, attributes and output | [Node:L1-1097](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L1-L1097), [Element:L1-2205](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1-L2205), [Attributes:L1-779](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Attributes.java#L1-L779), [Document:L1-595](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L1-L595) |
| CSS syntax, evaluator predicates and result collections | [Selector:L1-483](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L1-L483), [Evaluator:L1-1240](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Evaluator.java#L1-L1240), [Elements:L1-804](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Elements.java#L1-L804), [Nodes:L1-345](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Nodes.java#L1-L345) |
| Traversal callbacks | [NodeVisitor:L1-75](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/NodeVisitor.java#L1-L75), [NodeFilter:L1-69](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/NodeFilter.java#L1-L69), [NodeTraversor:L1-175](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/NodeTraversor.java#L1-L175) |
| Safelist policy and cleaner | [Safelist:L1-695](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Safelist.java#L1-L695), [Cleaner:L1-247](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L1-L247) |
| Input, W3C/XPath, regex and validation | [DataUtil:L1-426](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/DataUtil.java#L1-L426), [W3CDom:L1-609](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L1-L609), [Regex:L1-119](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/Regex.java#L1-L119), [Validate:L1-208](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/Validate.java#L1-L208) |
| Authentication and progress | [RequestAuthenticator:L1-92](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/RequestAuthenticator.java#L1-L92), [Progress:L1-18](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Progress.java#L1-L18) |

<a id="chapter-12-runnable-example-index"></a>
## Runnable example index

| Program | Prerequisite | What it demonstrates |
|---|---|---|
| [QuickStart.java — complete program](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/tmp/examples/QuickStart.java) | Built jar, no network | Parse, resolve URL, change content, clean HTML |
| [ParseAndStream.java — complete program](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/tmp/examples/ParseAndStream.java) | Built jar, no network | Diagnostics, XML, progressive removal and closing |
| [SelectAndTraverse.java — complete program](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/tmp/examples/SelectAndTraverse.java) | Built jar, no network | Compiled query, typed node results, visitor |
| [FetchPage.java — complete program](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/tmp/examples/FetchPage.java) | Built jar and HTTP(S) URL | Session request, buffering, error handling, truncation |
| [BridgeDom.java — complete program](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/tmp/examples/BridgeDom.java) | Built jar, no network | XPath and W3C conversion/serialization |

Compile each program using its matching filename/class and run it as in [getting started](#chapter-1). The linked files are complete programs, unlike the optional reference signatures.

<a id="chapter-12-link-behavior-and-portability"></a>
## Link behavior and portability

Source and artifact links use absolute `file:` URLs into this checkout, with source line ranges in labels/fragments. They do not depend on whether this document is opened from its canonical directory or a staged evaluation directory. A local Markdown viewer may require permission to open file links; after moving the checkout, regenerate the links or locate the named repository-relative source path manually. Line fragments identify the range but editor/viewer support for jumping to them varies.

