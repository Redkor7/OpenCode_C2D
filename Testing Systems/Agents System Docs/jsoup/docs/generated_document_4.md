# Table of contents

- [1. Start with a local HTML document](#guide-1)
  - [Install the checkout before using its snapshot](#guide-section-2)
  - [Parse, find, and edit without network access](#guide-section-3)
  - [Know what this guide does and does not establish](#guide-section-4)
- [2. Choose a parser and inspect malformed input](#guide-2)
  - [Match the input form to the parsing entry point](#guide-section-6)
  - [Collect errors and retain source coordinates](#guide-section-7)
  - [Control nesting and customize tag behavior](#guide-section-8)
- [3. Extract elements, text nodes, and XPath results](#guide-3)
  - [Pick a selector and handle a missing match](#guide-section-10)
  - [Reuse a query and walk the tree](#guide-section-11)
  - [Choose query compatibility rules deliberately](#guide-section-12)
  - [Use XPath when it fits the extraction](#guide-section-13)
- [4. Modify the DOM, prepare forms, and serialize](#guide-4)
  - [Move nodes intentionally and choose a text view](#guide-section-15)
  - [Edit content and control output formatting](#guide-section-16)
  - [Inspect form data before submitting](#guide-section-17)
- [5. Clean untrusted HTML before storing or presenting it](#guide-5)
  - [Choose a policy and use the cleaned result](#guide-section-19)
  - [Understand the clean-copy boundary](#guide-section-20)
  - [Preserve relative links and share policies safely](#guide-section-21)
- [6. Fetch pages with independent session requests](#guide-6)
  - [Configure a session, then create each request](#guide-section-23)
  - [Set limits and choose how to inspect failures](#guide-section-24)
  - [Understand transport selection and request bodies](#guide-section-25)
- [7. Process large input progressively](#guide-7)
  - [Consume and detach completed records](#guide-section-27)
  - [Distinguish partial documents from completed trees](#guide-section-28)
  - [Close response-backed parsing and handle I/O errors](#guide-section-29)
- [8. Integrate with W3C DOM and optional regex engines](#guide-8)
  - [Convert a document and map XPath hits back to source nodes](#guide-section-31)
  - [Select an XPath factory or regex engine explicitly](#guide-section-32)
- [9. Navigate the packages and extend supported boundaries](#guide-9)
  - [Follow the dependency direction through a document](#guide-section-34)
  - [Locate each package without reading the full API catalogue](#guide-section-35)
  - [Keep the object model distinct from storage entities](#guide-section-36)
  - [Use hooks rather than unsupported cross-package bridges](#guide-section-37)
- [10. Build, troubleshoot, and find deeper references](#guide-10)
  - [Read the build configuration in lifecycle order](#guide-section-39)
  - [Change system properties rather than inventing an environment file](#guide-section-40)
  - [Diagnose the boundary that failed](#guide-section-41)
  - [Run the examples and respect project policies](#guide-section-42)
  - [Open a reference only when you need its detail](#guide-section-43)

<a id="guide-1"></a>

# 1. Start with a local HTML document

jsoup is a Java library for HTML/XML parsing, extraction, modification, cleaning, and HTTP fetching. It builds a mutable document tree; it does not deploy an HTTP service. This checkout identifies itself as `org.jsoup:jsoup:1.24.2-SNAPSHOT`. [Project definition: [pom.xml:L4–10](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L4-L10)]

**Choose a path:** start here for a first parse, use [queries](#guide-3) for extraction, [cleaning](#guide-5) for untrusted HTML, or [sessions](#guide-6) for web requests. For implementation work, begin with the [architecture map](#guide-9). Detailed declarations live in the [API reference](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/reference/api_reference.md), not in this practical guide.

<a id="guide-section-2"></a>

## Install the checkout before using its snapshot

Use Maven with JDK 8 or JDK 11+. The POM defines those build profiles; CI covers JDK 8, 17, and 25. This is a snapshot version, not a claim that the artifact is available from a public repository. [Build profiles: [pom.xml:L392–531](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L392-L531); CI: [build.yml:L7–31](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.github/workflows/build.yml#L7-L31)]

From the repository root, install the checkout into your local Maven repository:

```bash
mvn install
```

Then add its coordinate to a consumer's POM:

```xml
<dependency>
  <groupId>org.jsoup</groupId>
  <artifactId>jsoup</artifactId>
  <version>1.24.2-SNAPSHOT</version>
</dependency>
```

These are instructions, not commands executed during generation. The Maven lifecycle includes tests and compatibility checks. See [building and troubleshooting](#guide-10) before diagnosing a failed install.

<a id="guide-section-3"></a>

## Parse, find, and edit without network access

This complete program reads a string, finds a required link, resolves its URL, and edits its visible text. The base URI supplies resolution context; parsing the string does not fetch that address.

```java
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import org.jsoup.nodes.Element;

public class FirstParse {
    public static void main(String[] args) {
        Document doc = Jsoup.parse(
            "<p><a href='/guide'>Guide</a></p>", "https://example.com/");
        Element link = doc.expectFirst("a[href]");
        System.out.println(link.absUrl("href"));
        link.text("Read the guide");
        doc.outputSettings().prettyPrint(false);
        System.out.println(doc.body().html());
    }
}
```

The calls are defined by [parse(String, String)](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L36-L38), [expectFirst](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L611-L619), [absUrl](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L260-L266), [text(String)](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1720-L1730), [prettyPrint(boolean)](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L451-L454), and [body](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L155-L164). The URL resolves against the supplied base. The last line serializes body content rather than the document wrapper.

<a id="guide-section-4"></a>

## Know what this guide does and does not establish

This is source-based documentation of the checkout, not a runtime certification. No verifier, Maven build, Java compilation, network example, benchmark, or diagram renderer was run for this iteration. Examples show intended call sequences supported by the linked source.

Links use absolute local file URIs so moving a snapshot between `.opencode` and `.opencode/tmp` does not change their destinations. They remain tied to this checkout location. Some Markdown viewers block local file links or do not honor line fragments; the URI still identifies the file and source coordinates.

<a id="guide-2"></a>

# 2. Choose a parser and inspect malformed input

Use the [Jsoup facade](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L25-L437) for ordinary input. Configure a [Parser](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L22-L399) directly when you need XML rules, case settings, diagnostics, custom tags, or position tracking. HTML parsing repairs structure; XML parsing does not apply HTML's known-tag semantics.

<a id="guide-section-6"></a>

## Match the input form to the parsing entry point

| Input | Entry point | Result and ownership |
|---|---|---|
| HTML string and base URI | [parse(String, String)](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L36-L38) | Document; no network request |
| String with XML rules | [parse(String, Parser)](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L64-L66) | Document built by the chosen parser |
| Body fragment | [parseBodyFragment(String, String)](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L296-L298) | Document with fragment content in its body |
| File/path plus charset | [file overload](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L136-L138), [path overload](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L201-L203) | Document; nullable charset enables detection |
| Input stream | [stream overload](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L266-L268) | Document; loading implementation closes the decoded input |
| Progressive input | [StreamParser](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L59-L451) | Partial DOM, advanced by consumption |

Byte decoding belongs to [DataUtil](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/DataUtil.java#L45-L426), not the tokenizer. Its loading path prioritizes a BOM, then uses a supplied charset or detected metadata/XML encoding, with UTF-8 fallback. [Decoding implementation: [DataUtil.java:L223–335](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/DataUtil.java#L223-L335)]

This XML call intentionally selects the `(String, Parser)` overload:

```java
org.jsoup.nodes.Document xml = org.jsoup.Jsoup.parse(
    "<items><item id='a'/></items>", org.jsoup.parser.Parser.xmlParser());
```

Sources: [the matching parse overload](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L64-L66) and [xmlParser()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L396-L398). Do not infer this overload's behavior from the separate `(String, String)` entry point.

<a id="guide-section-7"></a>

## Collect errors and retain source coordinates

Error tracking is opt-in. Position tracking lets nodes report where they originated in the input. Enable both before parsing:

```java
org.jsoup.parser.Parser parser = org.jsoup.parser.Parser.htmlParser()
    .setTrackErrors(20)
    .setTrackPosition(true);
org.jsoup.nodes.Document doc = parser.parseInput("<p>Example", "");
System.out.println(parser.getErrors());
System.out.println(doc.expectFirst("p").sourceRange());
```

The error limit is caller-selected. A zero limit disables tracking; the error list describes the last parse. Sources: [setTrackErrors](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L168-L171), [setTrackPosition](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L197-L200), [parseInput(String, String)](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L77-L79), and [sourceRange()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L955-L957).

<a id="guide-section-8"></a>

## Control nesting and customize tag behavior

[setMaxDepth](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L227-L231) limits the open-element stack, not input bytes or total DOM size. Its default is 512; reaching the limit closes open elements to make room. [Stack handling: [TreeBuilder.java:L226–251](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/TreeBuilder.java#L226-L251)]

Use [tagSet(TagSet)](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L250-L254) to assign a copied configuration. [onNewTag](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/TagSet.java#L213-L219) customizes newly added/cloned tags, and [Tag.set](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Tag.java#L194-L199) applies options such as whitespace preservation or self-closing behavior. These are configuration hooks; you do not need to modify tokenization internals.

For parallel work, make independent configurations with [newInstance()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L51-L53). Ordinary parse calls on one parser serialize through a lock. A [stream parser](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L59-L451) cannot process concurrent inputs. [Concurrency contracts: [Parser.java:L15–20](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L15-L20), [StreamParser.java:L42–49](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L42-L49)]

<a id="guide-3"></a>

# 3. Extract elements, text nodes, and XPath results

Query the DOM after parsing. Element queries return [Elements](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Elements.java#L29-L804); typed node queries can return text, comments, data, and processing instructions. Use [Selector](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L272-L483) for the syntax reference and [Evaluator](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Evaluator.java#L45-L1240) when reusing a compiled query.

<a id="guide-section-10"></a>

## Pick a selector and handle a missing match

| Need | Query or API | Important distinction |
|---|---|---|
| Links with URLs | `a[href]` | Attribute presence |
| Direct child headings | `article > h1` | Not every descendant |
| Elements with a child paragraph | `div:has(> p)` | Relationship test |
| Own text only | `p:containsOwn(hello)` | Excludes descendant text |
| Attribute regex | `img:matchesAttr(src, (?i)\.(png|jpe?g))` | Explicit regex in either query mode |
| Individual nonblank text nodes | `p ::text:not(:blank)` | Use node selection, not element selection |
| Optional match | [selectFirst(String)](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L587-L589) | Returns null if absent |
| Required match | [expectFirst(String)](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L611-L619) | Throws when absent |

Syntax evidence: [Selector.java:L31–159](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L31-L159). The examples above are CSS text. In a Java string, backslashes must be doubled.

This extraction keeps all matching link elements, then obtains the individual text nodes beneath paragraphs:

```java
org.jsoup.nodes.Document doc = org.jsoup.Jsoup.parse(
    "<article><p>Hello <b>world</b></p><a href='/docs'>Docs</a></article>",
    "https://example.com/");
for (org.jsoup.nodes.Element link : doc.select("article a[href]")) {
    System.out.println(link.text() + ": " + link.absUrl("href"));
}
org.jsoup.select.Nodes<org.jsoup.nodes.TextNode> text =
    doc.selectNodes("p ::text:not(:blank)", org.jsoup.nodes.TextNode.class);
System.out.println(text.size());
```

Sources: [select(String)](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L525-L527), [typed selectNodes](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L675-L678), [text()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1557-L1561), and [absUrl](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L260-L266). These collections contain DOM nodes; they are not detached serialized copies.

<a id="guide-section-11"></a>

## Reuse a query and walk the tree

Compile repeated CSS with [evaluatorOf](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L466-L468) and pass the evaluator to [select(Evaluator)](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L537-L539). Use [NodeVisitor](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/NodeVisitor.java#L26-L75) for depth-first callbacks or [NodeFilter](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/NodeFilter.java#L25-L69) to skip, remove, or stop traversal.

The visitor calls `head` before children and `tail` after them. Structural changes during `head` follow a forward-cursor contract; changes during `tail` are not supported. Replacement nodes are not simply revisited as a new head call. [Traversal contract: [NodeVisitor.java:L28–65](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/NodeVisitor.java#L28-L65)]

<a id="guide-section-12"></a>

## Choose query compatibility rules deliberately

The current source defaults to `jsoup.queryMode=legacy`. Set the JVM property before running queries:

```java
System.setProperty("jsoup.queryMode", "check");
```

`check` returns legacy results and reports differences for supported string queries. It does not compare every evaluator, stream, node query, or convenience finder. It runs queries twice and is intended for compatibility assessment.

Web mode changes root inclusion, scope, case rules, and the meaning of `~=`: it becomes whitespace-token matching rather than regex. Prefer `:matchesAttr` for an explicit attribute regex. Future default changes mentioned in source Javadoc are migration plans, not changes already applied to this checkout. [Modes and limits: [Selector.java:L193–263](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L193-L263); property parsing: [current()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/QueryMode.java#L20-L27)]

<a id="guide-section-13"></a>

## Use XPath when it fits the extraction

[selectXpath(String)](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L789-L791) provides an element-level convenience API. Typed XPath overloads can return other node types. Internally, this uses a converted W3C DOM rather than the CSS evaluator pipeline.

For custom namespaces or W3C tooling, use the [bridge workflow](#guide-8) explicitly. Element XPath convenience disables namespace awareness; a new W3C bridge enables it by default. [Bridge settings: [W3CDom.java:L68–95](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L68-L95)]

<a id="guide-4"></a>

# 4. Modify the DOM, prepare forms, and serialize

The DOM is mutable. [Node](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L26-L1097) supplies common tree operations; [Element](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L56-L2205) adds tags, attributes, and children; [Document](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L26-L595) adds output settings, parser context, and connection association. Text, comments, CDATA, data, doctypes, declarations, and processing instructions have distinct node types.

<a id="guide-section-15"></a>

## Move nodes intentionally and choose a text view

| Operation | Meaning |
|---|---|
| [appendChild](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L818-L827) | Reparents an existing node |
| [clone()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L1034-L1057) | Deep copy, rather than a move |
| [shallowClone()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L1065-L1067) | Copy without child content |
| [text()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1557-L1561) | Normalized descendant text |
| [ownText()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1672-L1676) | Normalized own text |
| [wholeText()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1628-L1630) | Whole descendant text |
| [html()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L2032-L2037) | Inner markup |
| [outerHtml()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L886-L890) | Markup including the node itself |

Use [children()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L402-L404) when you want elements only and [childNodes()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L285-L293) when text/comments matter too. [equals](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L991-L995) compares identity; [hasSameValue](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L1014-L1019) compares serialized value.

<a id="guide-section-16"></a>

## Edit content and control output formatting

This replaces a CSS class, appends text without interpreting it as markup, and serializes just the body:

```java
org.jsoup.nodes.Document doc = org.jsoup.Jsoup.parse("<p class='old'>Hello</p>");
doc.expectFirst("p").removeClass("old").addClass("message").appendText(" world");
doc.outputSettings().prettyPrint(false);
String bodyHtml = doc.body().html();
System.out.println(bodyHtml);
```

Sources: [removeClass](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1921-L1929), [addClass](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1906-L1914), [appendText](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L972-L977), and [prettyPrint(boolean)](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L451-L454). Use HTML insertion methods only when you intend to parse markup.

Output defaults are UTF-8, HTML syntax, base entity escaping, and pretty printing. Indentation defaults to one space, outline is off, and maximum padding width is 30. These settings belong to a document. Use [Document.charset](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L270-L273) when the serialized document also needs its encoding declaration updated. [Defaults: [Document.java:L335–353](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L335-L353)]

<a id="guide-section-17"></a>

## Inspect form data before submitting

[FormElement](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/FormElement.java#L22-L161) provides associated controls, copied key/value data, and a prepared request. Calling [submit()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/FormElement.java#L100-L111) does **not** execute HTTP.

```java
org.jsoup.nodes.Document doc = org.jsoup.Jsoup.parse(
    "<form action='/search'><input name='q' value='jsoup'></form>",
    "https://example.com/");
org.jsoup.nodes.FormElement form = doc.forms().get(0);
System.out.println(form.formData());
org.jsoup.Connection request = form.submit();
```

Sources: [forms()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L173-L175), [formData()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/FormElement.java#L118-L155), and [submit()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/FormElement.java#L100-L111). A resolvable base URI is required for a relative form action. Data extraction skips disabled/unnamed controls and unchecked radio/checkbox inputs. A form from a fetched document inherits that document's session when preparing its next request.

<a id="guide-5"></a>

# 5. Clean untrusted HTML before storing or presenting it

Parsing alone does not apply a safelist. [Safelist](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Safelist.java#L73-L695) defines allowed tags, attributes, protocols, and enforced attributes. [Cleaner](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L43-L247) creates a new document by copying permitted body content; the original is unchanged.

<a id="guide-section-19"></a>

## Choose a policy and use the cleaned result

Presets include [none](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Safelist.java#L103-L105), [simpleText](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Safelist.java#L113-L117), [basic](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Safelist.java#L134-L152), [basicWithImages](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Safelist.java#L160-L166), and [relaxed](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Safelist.java#L178-L207). Choose a policy for the HTML context in which the result will be used. Customizing a safelist also changes the security policy.

This example checks input for UI feedback but always uses the normalized output:

```java
org.jsoup.safety.Safelist policy = org.jsoup.safety.Safelist.basic();
String dirty = "<p>Hello <script>bad()</script><a href='/help'>help</a></p>";
boolean valid = org.jsoup.Jsoup.isValid(dirty, policy);
String clean = org.jsoup.Jsoup.clean(dirty, "https://example.com/", policy);
System.out.println(valid);
System.out.println(clean);
```

Sources: [isValid](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L434-L436) and [clean(String, String, Safelist)](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L346-L355). A true validation result is not permission to store the original input. Cleaning applies enforced attributes and normalization. [Validation warning: [Jsoup.java:L413–435](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L413-L435)]

<a id="guide-section-20"></a>

## Understand the clean-copy boundary

```plantuml
@startuml
participant Application
participant Jsoup
participant Cleaner
participant Safelist
participant "New Document" as Clean
Application -> Jsoup : clean(bodyHtml, baseUri, policy)
Jsoup -> Jsoup : parse body fragment
Jsoup -> Cleaner : clean(dirtyDocument)
Cleaner -> Clean : create shell
loop body traversal
  Cleaner -> Safelist : check tags / attributes / protocols
  Cleaner -> Clean : copy allowed content; enforce attributes
end
Cleaner --> Jsoup : clean Document
Jsoup --> Application : clean body HTML
@enduml
```

This is a body-fragment workflow, not a browser sandbox. [clean(Document)](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L62-L70) copies body content and clones output settings. Validation also checks conditions described by its selected overload. [Implementation: [Cleaner.java:L55–132](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L55-L132)]

<a id="guide-section-21"></a>

## Preserve relative links and share policies safely

Provide a base URI and configure [preserveRelativeLinks](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Safelist.java#L426-L429) intentionally. URL protocol checks and relative-link output are distinct concerns.

A cleaner retains the supplied safelist directly. Finish configuring it before sharing concurrent cleaning calls; create a safelist copy for a variant. Later mutations affect later calls. [Lifecycle contract: [Cleaner.java:L38–52](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L38-L52)]

Even [none()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Safelist.java#L103-L105) returns escaped HTML. For plain text, read text from the cleaned document rather than treating an escaped HTML string as a text-extraction API. [HTML versus text: [Jsoup.java:L357–380](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L357-L380)]

<a id="guide-6"></a>

# 6. Fetch pages with independent session requests

[Connection](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L47-L1107) is both an HTTP client contract and a session model. [newSession()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L121-L123) creates defaults/cookie state; [newRequest(String)](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L96-L98) creates an independent request from it. Execution starts at [get()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L464-L464), [post()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L475-L475), or [execute()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L486-L486), not when you configure a URL.

<a id="guide-section-23"></a>

## Configure a session, then create each request

The following method is a complete network example with an explicit checked-I/O boundary. It was not executed:

```java
import java.io.IOException;
import org.jsoup.Connection;
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;

public class FetchTitle {
    public static String fetchTitle(String url) throws IOException {
        Connection session = Jsoup.newSession()
            .userAgent("ExampleReader")
            .timeout(20_000)
            .maxBodySize(2 * 1024 * 1024);
        Document page = session.newRequest(url).get();
        return page.title();
    }
}
```

Sources: [userAgent](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L146-L146), [timeout](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L160-L160), [maxBodySize](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L171-L171), and [title()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L198-L202). Set defaults before sharing the session. Use a new request per concurrent execution; do not share one mutable request.

Cookies remain in the session's in-memory store. Manage or replace that store in long-lived applications rather than allowing unrestricted accumulation. [Session lifecycle: [Connection.java:L20–45](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L20-L45)]

<a id="guide-section-24"></a>

## Set limits and choose how to inspect failures

| Setting | Source default | Practical consequence |
|---|---|---|
| [timeout](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L160-L160) | 30,000 milliseconds | Total request duration; zero disables this limit |
| [maxBodySize](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L171-L171) | 2 MB, uncompressed | Input can be truncated; zero disables this cap |
| [followRedirects](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L185-L185) | Enabled | Redirect handling is normally automatic |
| [ignoreHttpErrors](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L201-L201) | False | HTTP errors normally throw |
| [ignoreContentType](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L211-L211) | False | Unsuitable content is not blindly parsed |

Use [execute()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L486-L486) when you need response metadata before parsing. [statusCode](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L917-L917), [parse](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L952-L952), body accessors, truncation status, and streaming contracts are listed in the [Connection reference](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/reference/api/Connection.md).

[HttpStatusException](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/HttpStatusException.java#L8-L25) and [UnsupportedMimeTypeException](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/UnsupportedMimeTypeException.java#L8-L30) retain HTTP failure context. Do not ignore errors or content type merely to suppress a symptom.

<a id="guide-section-25"></a>

## Understand transport selection and request bodies

Java 11+ can use the `java.net.http` transport with HTTP/2 support. [RequestDispatch](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/RequestDispatch.java#L17-L52) falls back to URLConnection when unavailable/disabled, for SOCKS requests, or when a legacy SSL socket factory is configured. Set `-Djsoup.useHttpClient=false` to request the legacy path. [Selection logic: [RequestDispatch.java:L12–51](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/RequestDispatch.java#L12-L51)]

Request configuration includes headers, cookies, data fields/uploads, raw bodies, proxies, TLS, authentication callbacks, and response progress. See [data(String, String)](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L233-L233), [requestBodyStream](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L328-L330), [auth](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L451-L453), and [onResponseProgress](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L523-L525).

Caller-supplied upload streams need explicit lifecycle handling. The Java 11 raw-body publisher is one-shot; do not assume replay after consumption. Its executor clears per-request proxy state in a finally block. [Transport implementation: [HttpClientExecutor.java:L103–194](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java11/org/jsoup/helper/HttpClientExecutor.java#L103-L194)]

<a id="guide-7"></a>

# 7. Process large input progressively

[StreamParser](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L59-L451) exposes completed elements through an iterator, stream, or selection operations. Merely choosing this API does not reduce retained DOM content. Remove processed nodes when you no longer need them.

<a id="guide-section-27"></a>

## Consume and detach completed records

This example selects each completed table row and removes it after extraction. A real application can supply a reader instead of the demonstration string:

```java
try (org.jsoup.parser.StreamParser parser =
         new org.jsoup.parser.StreamParser(org.jsoup.parser.Parser.htmlParser())) {
    parser.parse("<table><tr><td>A</td></tr><tr><td>B</td></tr></table>", "");
    org.jsoup.nodes.Element row;
    while ((row = parser.selectNext("tr")) != null) {
        System.out.println(row.text());
        row.remove();
    }
}
```

Sources: [parse(String, String)](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L97-L99), [selectNext(String)](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L283-L285), [remove()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L381-L384), and [close()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L173-L177). Initializing the parse does not consume input; selection advances it. The loop ends when no matching element remains.

<a id="guide-section-28"></a>

## Distinguish partial documents from completed trees

```plantuml
@startuml
start
:Initialize input and partial document;
while (Consumer requests another element?) is (yes)
  :Advance tree builder until an element is ready or input ends;
  if (Matching element available?) then (yes)
    :Return completed element;
    :Application extracts data and may detach it;
  else (no)
    :No more matching elements;
    break
  endif
endwhile (no)
:Close input / release parser resources;
stop
@enduml
```

The iterator emits children before parents. [document()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L184-L187) is partial until input is consumed; [complete()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L194-L198) finishes it. Selectors requiring future sibling knowledge—such as `:last-child`—must wait for completion. [Emission and selector limits: [StreamParser.java:L30–57](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L30-L57), [StreamParser.java:L127–157](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L127-L157)]

<a id="guide-section-29"></a>

## Close response-backed parsing and handle I/O errors

For a fetched response, [streamParser()](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L1037-L1039) creates a progressive reader. Close it with try-with-resources, especially when stopping early. Iterators/streams wrap read failures in `UncheckedIOException`; direct selection methods declare checked `IOException`.

These resource and exception contracts matter independently of query syntax. Early termination is not full parse completion. [Ownership: [StreamParser.java:L42–49](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L42-L49), [StreamParser.java:L159–210](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L159-L210)]

<a id="guide-8"></a>

# 8. Integrate with W3C DOM and optional regex engines

The helper package contains the HTTP implementation plus decoding, DOM interoperability, regex, and validation utilities. Prefer the public facade for ordinary parsing; use helpers when their lower-level contract is what your integration needs.

<a id="guide-section-31"></a>

## Convert a document and map XPath hits back to source nodes

[W3CDom](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L55-L609) creates a separate W3C tree. Nodes in that tree retain user-data links to their source jsoup nodes; later edits are not synchronized between the trees.

```java
org.jsoup.nodes.Document source = org.jsoup.Jsoup.parse("<p>Example</p>");
org.jsoup.helper.W3CDom bridge = new org.jsoup.helper.W3CDom().namespaceAware(false);
org.w3c.dom.Document w3c = bridge.fromJsoup(source);
org.w3c.dom.NodeList hits = bridge.selectXpath("//p", w3c);
java.util.List<org.jsoup.nodes.Element> original =
    bridge.sourceNodes(hits, org.jsoup.nodes.Element.class);
System.out.println(original.get(0).text());
```

Sources: [namespaceAware](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L91-L95), [fromJsoup(Document)](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L187-L190), [selectXpath(String, Document)](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L264-L266), and [sourceNodes](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L303-L316). The chosen namespace setting makes this simple XPath independent of the HTML namespace.

An element passed to `fromJsoup` normally supplies context while the surrounding document is converted. Use the `convert(Element, Document)` overload to target only a subtree. [Conversion boundary: [W3CDom.java:L179–255](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L179-L255)]

<a id="guide-section-32"></a>

## Select an XPath factory or regex engine explicitly

| Integration | Configuration | Boundary |
|---|---|---|
| Alternate XPath factory | `javax.xml.xpath.XPathFactory:jsoup` | Optional external factory; not bundled automatically |
| RE2/J regex | Optional `com.google.re2j:re2j:1.8` on classpath | Used when available and enabled |
| Force JDK regex | `-Djsoup.useRe2j=false` | Applies to new regex compilation |
| Existing Java Pattern | [fromPattern](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/Regex.java#L48-L50) | Remains JDK-backed |

Sources: [W3CDom.java:L61–65](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L61-L65), [W3CDom.java:L274–293](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L274-L293), [Regex.java:L10–62](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/Regex.java#L10-L62), and [pom.xml:L626–633](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L626-L633). Do not assume both regex engines accept identical syntax. [Validate](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/Validate.java#L8-L208) and [ValidationException](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/ValidationException.java#L9-L34) provide argument checks; they are not a document-cleaning policy.

<a id="guide-9"></a>

# 9. Navigate the packages and extend supported boundaries

The project is a single Maven library with an in-process architecture. Its package boundaries explain how a request or input becomes a document and then an extraction or cleaned output.

<a id="guide-section-34"></a>

## Follow the dependency direction through a document

```plantuml
@startuml
skinparam componentStyle rectangle
actor Application
component "org.jsoup: facade / contracts" as Core
component "helper: HTTP / decoding" as Helper
component "parser: tokens / tree builders" as Parser
component "nodes: mutable DOM / printer" as Nodes
component "select: queries / traversal" as Select
component "safety: policy / clean copy" as Safety
Application --> Core
Core --> Helper
Core --> Parser
Helper --> Parser
Parser --> Nodes
Application --> Select
Select --> Nodes
Core --> Safety
Safety --> Nodes
Safety --> Select
@enduml
```

The facade delegates to helpers, parser, and cleaner. Tokenizer/tree-builder state machines construct a composite DOM. Visitors traverse it; composed evaluators query it; request executors adapt the HTTP transport. These are in-process patterns, not independently deployed services. [Facade dependencies: [Jsoup.java:L1–18](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L1-L18); construction loop: [TreeBuilder.java:L133–166](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/TreeBuilder.java#L133-L166)]

<a id="guide-section-35"></a>

## Locate each package without reading the full API catalogue

| Stable package ID | Responsibility and primary components | Detailed reference |
|---|---|---|
| `P01 org.jsoup` | [Facade](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L25-L437), [HTTP contracts](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L47-L1107), [progress callback](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Progress.java#L3-L18), HTTP/serialization exceptions | [Core module](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/reference/modules.md#module-1) |
| `P02 org.jsoup.parser` | [Parser](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L22-L399), [streaming](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L59-L451), [tags](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/TagSet.java#L26-L313), diagnostics; tokenizer and HTML/XML tree builders internally | [Parser module](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/reference/modules.md#module-2) |
| `P03 org.jsoup.nodes` | [Document](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L26-L595), [Element](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L56-L2205), leaf nodes, attributes, entities, ranges, forms, printer | [DOM module](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/reference/modules.md#module-3) |
| `P04 org.jsoup.select` | [Selectors](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L272-L483), [evaluators](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Evaluator.java#L45-L1240), [collections](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Elements.java#L29-L804), [traversal](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/NodeTraversor.java#L18-L175) | [Selection module](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/reference/modules.md#module-4) |
| `P05 org.jsoup.safety` | [Policy](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Safelist.java#L73-L695) and [clean-copy processing](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L43-L247) | [Safety module](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/reference/modules.md#module-5) |
| `P06 org.jsoup.helper` | [HTTP implementation](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/HttpConnection.java#L59-L1473), [decoding](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/DataUtil.java#L45-L426), [W3C bridge](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L55-L609), [regex](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/Regex.java#L19-L119), validation/authentication | [Helper module](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/reference/modules.md#module-6) |
| `P07 org.jsoup.internal` | Shared implementation support; not supported for consumers | [Internal module](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/reference/modules.md#module-7) |
| `P08 org.jsoup.examples` | [Plain-text formatting](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/HtmlToPlainText.java#L29-L153), [link listing](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/ListLinks.java#L18-L60), [Wikipedia extraction](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/Wikipedia.java#L16-L30) | [Examples module](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/reference/modules.md#module-8) |

The Java 11 overlay contains module metadata and HTTP/authentication adapters. The named module exports the six public library packages, not `internal` or `examples`. [Module descriptor: [module-info.java:L1–12](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java11/module-info.java#L1-L12)]

<a id="guide-section-36"></a>

## Keep the object model distinct from storage entities

```plantuml
@startuml
class Node
class Element
class Document
class FormElement
class Attributes
class Attribute
Node <|-- Element
Element <|-- Document
Element <|-- FormElement
Element o-- Node : child nodes
Node --> Node : parent
Element --> Attributes
Attributes o-- Attribute
@enduml
```

This is an in-memory object model, not a database schema. Optional [Range](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Range.java#L16-L538) information associates nodes/attributes with source spans; it is not persistent storage. [Tree model: [Node.java:L26–42](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L26-L42), [Element.java:L56–97](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L56-L97), [Document.java:L26–58](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L26-L58), [FormElement.java:L22–36](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/FormElement.java#L22-L36)]

<a id="guide-section-37"></a>

## Use hooks rather than unsupported cross-package bridges

Supported customization includes parser/tag configuration, evaluator/visitor/filter behavior, safelist policy, request authentication/progress, TLS/proxies, and W3C/XPath integration. See the [module reference](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/reference/modules.md) for incoming/outgoing dependencies and setup per package.

Internal utilities serve specific jobs:

| Utility group | Implementation role |
|---|---|
| [ControllableInputStream](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/ControllableInputStream.java#L21-L322), [SimpleBufferedInput](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/SimpleBufferedInput.java#L17-L204), [SimpleStreamReader](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/SimpleStreamReader.java#L21-L98) | Controlled reads, buffering, decoding support |
| [StringUtil](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/StringUtil.java#L19-L455), [Normalizer](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/Normalizer.java#L14-L49), [QuietAppendable](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/QuietAppendable.java#L11-L92) | String processing, normalization, append-error handling |
| [SoftPool](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/SoftPool.java#L15-L66) | Thread-local, soft-referenced reuse of objects |
| [LineMap](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/LineMap.java#L8-L79), [NamespaceBindings](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/NamespaceBindings.java#L11-L103) | Coordinates and scoped namespace bindings |
| [QueryMode](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/QueryMode.java#L9-L28), [CssMatching](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/CssMatching.java#L21-L252), [LegacyMatching](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/LegacyMatching.java#L18-L102), [SharedConstants](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/SharedConstants.java#L7-L27) | Query migration rules and shared implementation constants |

Do not import these as stable application APIs. Internal bridges may be public to allow jsoup packages to collaborate; the POM excludes the internal package from API compatibility guarantees. [Boundary: [package-info.java:L1–8](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/package-info.java#L1-L8), [pom.xml:L332–341](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L332-L341)]

<a id="guide-10"></a>

# 10. Build, troubleshoot, and find deeper references

Implementation changes should be checked against the source tree, build profiles, and tests rather than inferred from documentation alone. The following map keeps developer configuration separate from runtime properties.

<a id="guide-section-39"></a>

## Read the build configuration in lifecycle order

| Area | Source and role |
|---|---|
| Encoding/compiler/signature checks | [pom.xml:L34–158](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L34-L158); Java 8 base and Android API 21 checks with explicit exclusions |
| Packaging | [pom.xml:L159–278](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L159-L278); sources, Javadoc, multi-release JAR, examples classifier, OSGi metadata |
| Tests and API comparison | [pom.xml:L281–365](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L281-L365); Surefire/Failsafe; compatibility baseline 1.23.2 |
| Build profiles | [pom.xml:L392–584](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L392-L584); Java 8, Java 11+ overlay, signing, long-running tests |
| Dependencies | [pom.xml:L586–646](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L586-L646); JUnit 5.14.4, Gson 2.14.0, Netty test dependencies/BOM 4.2.19.Final; provided JSpecify 1.0.1; optional RE2/J 1.8 |
| Packaged resource | [org.jsoup_jsoup.pro:L1–1](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/resources/META-INF/proguard/org.jsoup_jsoup.pro#L1-L1); optional RE2/J warning suppression |
| Automation | [build.yml:L1–32](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.github/workflows/build.yml#L1-L32); build matrix; security/fuzz/update workflows in the [inventory](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/reference/repository_inventory.md) |

On JDK 11+, the base compiles with release 8 and the overlay with release 11 into versioned output. Tests use classpath configuration for the overlay. The signature checks do not prove every Android application needs no extra setup.

To exercise the configured tests, contributors can run these commands from the repository root. They were **not** run in this assignment:

```bash
mvn test
mvn verify
mvn verify -Plong-running
```

Surefire uses `-Xss640k`; Failsafe excludes the long-running group until its profile clears the exclusion. Tests mirror library packages, with HTTP/TLS/proxy/authentication and Java 11 packaging integration tests. Fixtures cover HTML/XML, BOM/charset, printer expectations, fuzz regressions, and local TLS. [Test configuration: [pom.xml:L281–315](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L281-L315), [pom.xml:L559–564](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L559-L564)]

<a id="guide-section-40"></a>

## Change system properties rather than inventing an environment file

Production property reads cover `jsoup.queryMode`, `jsoup.useHttpClient`, `jsoup.useRe2j`, and `javax.xml.xpath.XPathFactory:jsoup`. Their behavior is documented in [queries](#guide-3), [HTTP](#guide-6), and [integration](#guide-8). No production environment-variable configuration layer was found. Per-operation settings remain on parser, connection, safelist, or document objects.

<a id="guide-section-41"></a>

## Diagnose the boundary that failed

| Symptom | First action |
|---|---|
| Relative URLs are empty or form action fails | Pass a correct base URI; inspect [absUrl](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L260-L266) and [form action resolution](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/FormElement.java#L100-L111) |
| No match | Check nullable [selectFirst](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L587-L589) results before dereferencing; inspect query mode and scope |
| HTTP or MIME failure | Inspect response status/type; error-ignoring options change policy, not the response |
| Missing trailing content | Check body cap and response truncation status in the [Connection reference](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/reference/api/Connection.md) |
| I/O failure during stream consumption | Observe the checked/unchecked distinction and close resources; see [progressive parsing](#guide-7) |
| XPath misses namespace-qualified content | Review [namespace awareness](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L91-L95) and the selected conversion path |
| Entities remain after cleaning | Clean output is HTML; use cleaned-DOM text extraction for plain text |
| Legacy transport selected unexpectedly | Check JVM property, runtime availability, SOCKS, and legacy SSL-factory fallback |
| Internal package is inaccessible on module path | It is intentionally not exported; use supported customization points |

For optimization, first bound input/time and retained state. Reuse compiled queries, create independent concurrent requests/parsers, and detach streamed records when appropriate. No performance number or improvement factor is established by this guide.

<a id="guide-section-42"></a>

## Run the examples and respect project policies

The examples classifier has [HtmlToPlainText](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/HtmlToPlainText.java#L33-L55) as its main entry point. After packaging, a source-derived invocation is:

```bash
java -jar target/jsoup-1.24.2-SNAPSHOT-examples.jar https://example.com/
java -cp target/jsoup-1.24.2-SNAPSHOT-examples.jar org.jsoup.examples.ListLinks https://example.com/
```

Artifact configuration: [pom.xml:L227–245](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L227-L245). [ListLinks](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/ListLinks.java#L19-L48) reads a URL argument. [Wikipedia](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/Wikipedia.java#L17-L25) currently fetches a hard-coded Wikipedia URL; do not infer argument handling from its class comment. The plain-text formatter is a demonstration, not a browser renderer.

The project is MIT licensed. Its contribution policy requires focused reproductions/discussion and prohibits submitting AI-generated code or prose upstream. Do not submit this local generated guide as an upstream contribution. [License: [LICENSE:L1–21](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/LICENSE#L1-L21); contribution rules: [CONTRIBUTING.md:L5–18](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.github/CONTRIBUTING.md#L5-L18)]

Security fixes are not backported. Use private vulnerability reporting through GitHub advisories or `security@jsoup.org`. Custom safelist policy errors and unrelated system trust-boundary failures are outside the stated jsoup guarantee. [Security policy: [SECURITY.md:L3–25](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/SECURITY.md#L3-L25)]

<a id="guide-section-43"></a>

## Open a reference only when you need its detail

- [Module reference](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/reference/modules.md): purpose, architecture, public API, dependencies, setup, and examples for each package.
- [Public API index](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/reference/api_reference.md): per-type declarations with exact overload signatures and source-derived parameter/return/exception notes. Tables and literal HTML examples retain structure.
- [Repository inventory](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/reference/repository_inventory.md): files grouped by source root and configuration area, including tests/resources.
- [Documentation plan](file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/tmp/documentation_structure.json): machine-readable sections and their dependent source files.

The main guide remains usable without reading those appendices. The appendices add declaration-level depth; they do not imply that examples were compiled or runtime behavior was independently verified.
