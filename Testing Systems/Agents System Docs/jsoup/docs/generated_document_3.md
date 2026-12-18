# jsoup developer guide

## Table of contents

- [1. Extract your first result](#chapter-1)
  - [1.1 Get a working dependency](#section-1-1)
  - [1.2 Parse once, query, then edit](#section-1-2)
  - [1.3 Pick the next decision](#section-1-3)
- [2. Choose an input strategy](#chapter-2)
  - [2.1 HTML repairs structure; XML preserves vocabulary](#section-2-1)
  - [2.2 Stream records when you can release them](#section-2-2)
  - [2.3 Keep parser configuration separate from concurrent work](#section-2-3)
- [3. Query and edit deliberately](#chapter-3)
  - [3.1 Decide what a match means](#section-3-1)
  - [3.2 Distinguish a live node from a list of results](#section-3-2)
  - [3.3 Choose text, markup, and form semantics explicitly](#section-3-3)
- [4. Clean at the trust boundary](#chapter-4)
  - [4.1 Parsing and validation are not cleaning](#section-4-1)
  - [4.2 Use a policy whose output context you understand](#section-4-2)
- [5. Separate sessions from requests](#chapter-5)
  - [5.1 Share defaults, not an executing request](#section-5-1)
  - [5.2 Bound resource use before fetching](#section-5-2)
  - [5.3 Know whether an example sends traffic](#section-5-3)
- [6. Cross an integration boundary](#chapter-6)
  - [6.1 Convert only when the receiving API requires it](#section-6-1)
  - [6.2 Extend behavior at the supported seams](#section-6-2)
  - [6.3 Avoid accidental dependence on internals](#section-6-3)
- [7. Build and debug a change](#chapter-7)
  - [7.1 Follow the actual source boundaries](#section-7-1)
  - [7.2 Separate executed checks from compatibility promises](#section-7-2)
  - [7.3 Diagnose the boundary before loosening a limit](#section-7-3)
  - [7.4 Respect contribution and security policy](#section-7-4)
- [8. API and package navigation](#chapter-8)
  - [8.1 Look up a contract without reading an inventory](#section-8-1)
  - [8.2 Understand the evidence and link model](#section-8-2)

<a id="chapter-1"></a>
# 1. Extract your first result

jsoup turns HTML or XML into a Java object tree that you can query, edit and serialize. It also provides an HTTP client and a safelist-based HTML cleaner. This checkout is **org.jsoup:jsoup:1.24.2-SNAPSHOT**, a development version rather than a promise of availability from a public artifact repository. [pom.xml](docs_iteration_3/source/pom.xml.html#L4-L10 "pom.xml:L4-10")

<a id="section-1-1"></a>
## 1.1 Get a working dependency

Use Maven with JDK 8 or JDK 11+. From the repository root:

```bash
mvn verify
mvn install
```

`verify` runs the configured checks and produces JARs; `install` additionally makes this snapshot available to local Maven consumers. Add the following dependency only after installation, or when your configured repository actually supplies it:

```xml
<dependency>
  <groupId>org.jsoup</groupId>
  <artifactId>jsoup</artifactId>
  <version>1.24.2-SNAPSHOT</version>
</dependency>
```

The POM has Java 8 and Java 11+ profiles, not a Java 9/10 compilation profile. The validation run for this guide used JDK 21; see [build evidence](#section-7-2) for the exact scope. [pom.xml](docs_iteration_3/source/pom.xml.html#L392-L531 "pom.xml:L392-531")

<a id="section-1-2"></a>
## 1.2 Parse once, query, then edit

This complete program extracts article metadata and replaces a heading as **text**, not as HTML. It deliberately selects Web query behavior before compiling its evaluator.

[ExtractArticles.java](docs_iteration_3/examples/ExtractArticles.java)

```java
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import org.jsoup.nodes.Element;
import org.jsoup.select.Evaluator;
import org.jsoup.select.Selector;

public class ExtractArticles {
    public static void main(String[] args) {
        System.setProperty("jsoup.queryMode", "web");
        String html = "<main><article><h2> Release notes </h2>"
            + "<a href='releases'>Read more</a></article></main>";
        Document doc = Jsoup.parse(html, "https://docs.example.invalid/");
        Evaluator articles = Selector.evaluatorOf("main > article");
        for (Element article : doc.select(articles)) {
            String title = article.expectFirst("h2").text();
            String url = article.expectFirst("a[href]").absUrl("href");
            article.attr("data-title", title);
            System.out.println(title + " | " + url);
        }
        doc.expectFirst("h2").text("Reviewed <release>");
        System.out.println(doc.expectFirst("h2").outerHtml());
    }
}
```

Observed offline output:

```text
Release notes | https://docs.example.invalid/releases
<h2>Reviewed &lt;release&gt;</h2>
```

The `https://docs.example.invalid/` base URI is **illustrative data**, not a reachable page or a network test. It exists only to demonstrate relative URL resolution.

The important distinction is between [Element.text](docs_iteration_3/source/src/main/java/org/jsoup/nodes/Element.java.html#L1720-L1730 "src/main/java/org/jsoup/nodes/Element.java:L1720-1730"), which inserts text and escapes it on output, and HTML fragment insertion, which parses markup. Extraction uses the separate [Element.text](docs_iteration_3/source/src/main/java/org/jsoup/nodes/Element.java.html#L1557-L1561 "src/main/java/org/jsoup/nodes/Element.java:L1557-1561") getter. Exact facade overload: [Jsoup.parse](docs_iteration_3/source/src/main/java/org/jsoup/Jsoup.java.html#L36-L38 "src/main/java/org/jsoup/Jsoup.java:L36-38").

<a id="section-1-3"></a>
## 1.3 Pick the next decision

| Your task | Start here |
|---|---|
| Decide between HTML, XML, files, and progressive input | [Choose an input strategy](#chapter-2) |
| Fix a query or change a result without losing ownership | [Query and edit deliberately](#chapter-3) |
| Accept user-submitted markup | [Clean at the trust boundary](#chapter-4) |
| Fetch many pages with bounded requests | [Separate sessions from requests](#chapter-5) |
| Use XPath, W3C DOM, or custom traversal | [Cross an integration boundary](#chapter-6) |
| Change the library or reproduce a bug | [Build and debug](#chapter-7) |
| Find signatures or package internals | [API and package navigation](#chapter-8) |

<a id="chapter-2"></a>
# 2. Choose an input strategy

<a id="section-2-1"></a>
## 2.1 HTML repairs structure; XML preserves vocabulary

The parser owns the transition from characters to nodes. HTML parsing applies HTML semantics and creates a balanced document; XML parsing builds a simpler tree without interpreting tags as HTML. Choose based on the input contract, not the filename alone. A tolerant HTML tree is useful for scraping imperfect pages; it is not evidence that the original input was valid or safe.

Use [Parser.htmlParser](docs_iteration_3/source/src/main/java/org/jsoup/parser/Parser.java.html#L387-L389 "src/main/java/org/jsoup/parser/Parser.java:L387-389") or [Parser.xmlParser](docs_iteration_3/source/src/main/java/org/jsoup/parser/Parser.java.html#L396-L398 "src/main/java/org/jsoup/parser/Parser.java:L396-398"). The explicit alternate-parser entry point is [Jsoup.parse](docs_iteration_3/source/src/main/java/org/jsoup/Jsoup.java.html#L50-L52 "src/main/java/org/jsoup/Jsoup.java:L50-52"); its `html`, `baseUri`, and `parser` parameters return a Document.

Byte inputs add a separate decision: decoding happens before tree building. File/Path/InputStream overloads accept a charset name and base URI; a null charset requests detection. The loader gives a BOM precedence, inspects declarations when appropriate, and falls back to UTF-8. An encoding mistake cannot be repaired by changing the CSS query. [DataUtil.java](docs_iteration_3/source/src/main/java/org/jsoup/helper/DataUtil.java.html#L251-L320 "src/main/java/org/jsoup/helper/DataUtil.java:L251-320")

<a id="section-2-2"></a>
## 2.2 Stream records when you can release them

A full parse retains a DOM for repeated queries and edits. Progressive parsing is useful when your work can finish one record at a time: completed elements can be inspected and removed while the input continues. Removal is your responsibility; streaming alone does not impose a fixed memory bound.

[StreamCatalog.java](docs_iteration_3/examples/StreamCatalog.java)

```java
import java.io.IOException;
import org.jsoup.nodes.Element;
import org.jsoup.parser.Parser;
import org.jsoup.parser.StreamParser;

public class StreamCatalog {
    public static void main(String[] args) throws IOException {
        String xml = "<catalog><record><name>Alpha</name></record>"
            + "<record><name>Beta</name></record></catalog>";
        try (StreamParser input = new StreamParser(Parser.xmlParser())) {
            input.parse(xml, "");
            Element record;
            int count = 0;
            while ((record = input.selectNext("record")) != null) {
                System.out.println(record.expectFirst("name").text());
                record.remove();
                count++;
            }
            System.out.println("processed=" + count);
        }
    }
}
```

Observed offline output:

```text
Alpha
Beta
processed=2
```

[StreamParser.selectNext](docs_iteration_3/source/src/main/java/org/jsoup/parser/StreamParser.java.html#L283-L285 "src/main/java/org/jsoup/parser/StreamParser.java:L283-285") returns the next matching element or null and declares IOException. Iterators/streams instead expose read failures as UncheckedIOException. Use try-with-resources when ending early. Future-sibling queries such as `:last-child` need a completed parse; the parser cannot know that a later sibling will not arrive. [StreamParser.java](docs_iteration_3/source/src/main/java/org/jsoup/parser/StreamParser.java.html#L30-L57 "src/main/java/org/jsoup/parser/StreamParser.java:L30-57")

<a id="section-2-3"></a>
## 2.3 Keep parser configuration separate from concurrent work

One Parser serializes parse calls using a lock. Copying its configuration gives each worker independent tree-building state rather than contending on one instance. StreamParser is not safe for concurrent inputs.

Error tracking helps diagnose malformed input; position tracking connects resulting nodes back to original input locations. A maximum-depth setting limits the open stack by closing elements, not by rejecting the whole input. These are different controls and should not be treated as interchangeable validation. [Parser.java](docs_iteration_3/source/src/main/java/org/jsoup/parser/Parser.java.html#L15-L20 "src/main/java/org/jsoup/parser/Parser.java:L15-20") [Parser.java](docs_iteration_3/source/src/main/java/org/jsoup/parser/Parser.java.html#L163-L239 "src/main/java/org/jsoup/parser/Parser.java:L163-239")

The parser package contains settings/errors/tag metadata around the HTML/XML builders and their tokeniser states. Those internals explain tree correction; normal consumers should stay at the parser entry points. [Parser contracts and source map](docs_iteration_3/packages.md#package-parser).

<a id="chapter-3"></a>
# 3. Query and edit deliberately

<a id="section-3-1"></a>
## 3.1 Decide what a match means

Use element queries for elements, node queries for text/comments/data, and traversal callbacks when the operation needs entry/exit context rather than a selector result. The selection package composes evaluators and collects matches over the DOM; it is not a separate stored index.

| Question | Appropriate API |
|---|---|
| All matching elements? | [Element.select](docs_iteration_3/source/src/main/java/org/jsoup/nodes/Element.java.html#L525-L527 "src/main/java/org/jsoup/nodes/Element.java:L525-527") → Elements; empty if unmatched |
| First optional result? | [Element.selectFirst](docs_iteration_3/source/src/main/java/org/jsoup/nodes/Element.java.html#L587-L589 "src/main/java/org/jsoup/nodes/Element.java:L587-589") → nullable Element |
| Missing data should abort? | [Element.expectFirst](docs_iteration_3/source/src/main/java/org/jsoup/nodes/Element.java.html#L611-L619 "src/main/java/org/jsoup/nodes/Element.java:L611-619") → Element or IllegalArgumentException |
| Actual text/comment nodes? | [Element.selectNodes](docs_iteration_3/source/src/main/java/org/jsoup/nodes/Element.java.html#L643-L645 "src/main/java/org/jsoup/nodes/Element.java:L643-645") → Nodes |
| Repeated query across documents? | [Selector.evaluatorOf](docs_iteration_3/source/src/main/java/org/jsoup/select/Selector.java.html#L466-L468 "src/main/java/org/jsoup/select/Selector.java:L466-468") → reusable evaluator |

This checkout defaults to `jsoup.queryMode=legacy`. In `web`, a query returns descendants rather than also including a matching starting element, and Web case/scope rules apply. `[attr~=value]` changes from legacy regex matching to whitespace-token matching; use `:matchesAttr(attr, regex)` when regex is your intent. `check` returns legacy results while reporting differences for supported string queries; it does not check every query API. [Selector.java](docs_iteration_3/source/src/main/java/org/jsoup/select/Selector.java.html#L193-L263 "src/main/java/org/jsoup/select/Selector.java:L193-263")

<a id="section-3-2"></a>
## 3.2 Distinguish a live node from a list of results

The nodes package provides a mutable object graph: Document extends Element, which extends Node. Element owns attributes and child nodes; text, comments, data, CDATA and declarations are separate node kinds. A query returns references into that graph. Moving a child reparents it; cloning produces an independent copy. Collection membership and tree ownership are therefore different concerns.

```plantuml
@startuml
!pragma layout smetana
entity Node
entity Element
entity Document
entity Attributes
Node |o--o{ Node : parent / children
Element --|> Node
Document --|> Element
Element ||--o| Attributes
@enduml
```

[Rendered diagram](docs_iteration_3/diagrams/diagram_01.svg)

This is an in-memory relationship diagram, not a database schema. [Node](docs_iteration_3/source/src/main/java/org/jsoup/nodes/Node.java.html#L26-L1097 "src/main/java/org/jsoup/nodes/Node.java:L26-1097") [Element](docs_iteration_3/source/src/main/java/org/jsoup/nodes/Element.java.html#L56-L2205 "src/main/java/org/jsoup/nodes/Element.java:L56-2205")

For node collections, operations can affect both the list and DOM. [Nodes.asList](docs_iteration_3/source/src/main/java/org/jsoup/select/Nodes.java.html#L72-L74 "src/main/java/org/jsoup/select/Nodes.java:L72-74") gives a new list with the same live nodes, not cloned nodes. Clone explicitly if later edits must be isolated.

<a id="section-3-3"></a>
## 3.3 Choose text, markup, and form semantics explicitly

Normalized descendant text is useful for extraction; whole text retains whitespace; inner and outer HTML serve serialization. Output settings govern syntax, charset, entity escaping and pretty printing. Source ranges describe the original parse, not the positions in newly generated output. [DOM API](docs_iteration_3/api/org/jsoup/nodes/package-summary.html).

Forms are another ownership boundary: parser-associated controls need not all be descendants of the form. Use the form's control/data APIs rather than assuming a subtree-only model. [FormElement.formData](docs_iteration_3/source/src/main/java/org/jsoup/nodes/FormElement.java.html#L118-L155 "src/main/java/org/jsoup/nodes/FormElement.java:L118-155") returns copied submitted key/value data; [FormElement.submit](docs_iteration_3/source/src/main/java/org/jsoup/nodes/FormElement.java.html#L100-L111 "src/main/java/org/jsoup/nodes/FormElement.java:L100-111") prepares a Connection but does not execute it. A resolvable action/base URI is required.

If a result looks wrong, check query mode, context, node kind and base URI before adding broader selectors. [Selection contracts](docs_iteration_3/packages.md#package-select) and [DOM contracts](docs_iteration_3/packages.md#package-nodes) include signatures and extension points.

<a id="chapter-4"></a>
# 4. Clean at the trust boundary

<a id="section-4-1"></a>
## 4.1 Parsing and validation are not cleaning

A parsed document can still contain unsafe markup. The safety package separates policy from execution: Safelist defines permitted tags, attributes, protocols and enforced attributes; Cleaner traverses the input body and copies permitted content into a new document.

The practical benefit of that copy is that you can retain the original for diagnostics while only storing or presenting the cleaned result. A validation boolean is useful UI feedback, but it does not apply enforced attributes or replace normalization. Always use cleaned output before reuse. [Jsoup.java](docs_iteration_3/source/src/main/java/org/jsoup/Jsoup.java.html#L413-L435 "src/main/java/org/jsoup/Jsoup.java:L413-435")

```plantuml
@startuml
start
:Parse submitted HTML;
:Create clean document shell;
:Traverse source body;
if (Allowed tag?) then (yes)
  :Copy tag and allowed attributes;
  :Enforce policy attributes;
else (no)
  :Omit tag, continue traversal;
endif
:Return normalized body HTML;
stop
@enduml
```

[Rendered diagram](docs_iteration_3/diagrams/diagram_02.svg)

Rejected tags do not imply that every descendant text node is discarded. The traversal and copy rules are implemented in [Cleaner.CleaningVisitor](docs_iteration_3/source/src/main/java/org/jsoup/safety/Cleaner.java.html#L138-L180 "src/main/java/org/jsoup/safety/Cleaner.java:L138-180").

<a id="section-4-2"></a>
## 4.2 Use a policy whose output context you understand

[CleanSubmission.java](docs_iteration_3/examples/CleanSubmission.java)

```java
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import org.jsoup.safety.Cleaner;
import org.jsoup.safety.Safelist;

public class CleanSubmission {
    public static void main(String[] args) {
        String submitted = "<p>Use <b>strong passwords</b>"
            + "<img src=x onerror=alert(1)></p>";
        Cleaner cleaner = new Cleaner(Safelist.basic());
        Document clean = cleaner.clean(Jsoup.parse(submitted));
        System.out.println(clean.body().html());
        System.out.println(clean.text());
    }
}
```

Observed offline output:

```text
<p>Use <b>strong passwords</b></p>
Use strong passwords
```

This policy permits basic body formatting, not arbitrary insertion into scripts, CSS or attributes. Even the none policy returns escaped **HTML**, not plain text; retrieve text from the cleaned document when plain text is needed.

Configure a shared safelist before sharing its cleaner: the cleaner holds the supplied policy directly, so later mutations change later behavior. Copy policies when deriving variants. Relative-link preservation and a meaningful base URI affect protocol checks. [Safety contracts](docs_iteration_3/packages.md#package-safety).

<a id="chapter-5"></a>
# 5. Separate sessions from requests

<a id="section-5-1"></a>
## 5.1 Share defaults, not an executing request

The root Connection interface and helper HttpConnection implementation model a session plus independent requests. Configure defaults before concurrent use, then create a fresh request for each operation. The shared cookie store preserves session state, but it can also grow indefinitely in a long-lived application.

```plantuml
@startuml
actor Application
participant Session
participant Request
participant Transport
participant DataUtil
Application -> Session : newRequest(url)
Session --> Application : request with shared cookie store
Application -> Request : execute()
Request -> Transport : send HTTP request
Transport --> Request : response
Request --> Application : Response
Application -> Request : response.parse()
Request -> DataUtil : decode then build DOM
DataUtil --> Application : Document via response
@enduml
```

[Rendered diagram](docs_iteration_3/diagrams/diagram_03.svg)

[Connection.newRequest](docs_iteration_3/source/src/main/java/org/jsoup/Connection.java.html#L96-L98 "src/main/java/org/jsoup/Connection.java:L96-98") creates a request; [Connection.execute](docs_iteration_3/source/src/main/java/org/jsoup/Connection.java.html#L486-L486 "src/main/java/org/jsoup/Connection.java:L486-486") performs it and returns a Response, declaring IOException. Neither session construction nor request configuration opens a socket. [Connection.java](docs_iteration_3/source/src/main/java/org/jsoup/Connection.java.html#L23-L45 "src/main/java/org/jsoup/Connection.java:L23-45")

<a id="section-5-2"></a>
## 5.2 Bound resource use before fetching

The default timeout is 30,000 milliseconds total request duration; zero means infinite. The default uncompressed body limit is 2MB; exceeding it truncates input, while zero removes the bound. Redirect following defaults true. HTTP-error and content-type ignore flags default false and deliberately change error policy when enabled. [Connection.java](docs_iteration_3/source/src/main/java/org/jsoup/Connection.java.html#L148-L211 "src/main/java/org/jsoup/Connection.java:L148-211")

Authentication callbacks, progress callbacks, headers, uploads, proxy/TLS settings and cookie stores are public customization points. HTTP status and unsupported-MIME exceptions expose request failure details; serialization failures have a separate exception type. [Connection API](docs_iteration_3/api/org/jsoup/Connection.html).

The Java 11 transport is selected when available and enabled. A custom legacy socket factory or SOCKS proxy requires the URLConnection transport; `jsoup.useHttpClient=false` also selects it. HTTP/2 support does not guarantee HTTP/2 negotiation for every server. [RequestDispatch.java](docs_iteration_3/source/src/main/java/org/jsoup/helper/RequestDispatch.java.html#L22-L50 "src/main/java/org/jsoup/helper/RequestDispatch.java:L22-50")

<a id="section-5-3"></a>
## 5.3 Know whether an example sends traffic

[RequestPreview.java](docs_iteration_3/examples/RequestPreview.java) prepares a session/request using an **illustrative, intentionally non-resolving** `service.example.invalid` address. Its observed offline output is:

```text
https://service.example.invalid/feed
Prepared only; no request executed.
```

[FetchMetadata.java](docs_iteration_3/examples/FetchMetadata.java) is the corresponding complete executable HTTP example. It accepts a URL supplied by the caller and was compiled, **not run against an external URL**. Its core calls are:

```java
Connection.Response response = Jsoup.newSession().timeout(15000)
    .maxBodySize(1024 * 1024).newRequest(args[0]).execute();
System.out.println(response.statusCode());
System.out.println(response.parse().title());
```

The fragment is extracted from the compiled complete program. Handle IOException and inspect response metadata in application code. Follow the specific Response method's buffering/consumption contract before combining streaming and repeated body reads. [HTTP implementation contracts](docs_iteration_3/packages.md#package-helper).

<a id="chapter-6"></a>
# 6. Cross an integration boundary

<a id="section-6-1"></a>
## 6.1 Convert only when the receiving API requires it

W3CDom creates a separate W3C DOM for XML toolsets. It retains user-data links to source nodes, but edits do not synchronize between the trees. That makes conversion an interoperability boundary, not another view onto mutable jsoup objects. [W3CDom.java](docs_iteration_3/source/src/main/java/org/jsoup/helper/W3CDom.java.html#L179-L219 "src/main/java/org/jsoup/helper/W3CDom.java:L179-219")

[ConvertForXml.java](docs_iteration_3/examples/ConvertForXml.java) parses a small XML catalog, converts it, and selects records with XPath. Observed offline output:

```text
catalog
Alpha
```

W3C conversion is namespace-aware by default; the Element XPath convenience path disables awareness for convenience. An alternate XPathFactory can be supplied through `javax.xml.xpath.XPathFactory:jsoup`; the project does not bundle an XPath>1 provider. For ordinary extraction, CSS avoids introducing a second tree. [Helper API](docs_iteration_3/api/org/jsoup/helper/package-summary.html).

<a id="section-6-2"></a>
## 6.2 Extend behavior at the supported seams

Choose a seam based on the task:

- **Parsing vocabulary:** settings, tag sets and new-tag customizers. They alter parser configuration rather than registering global plugins.
- **Repeated selection:** compile an evaluator once; custom visitors/filters suit operations needing entry/exit or skip/remove/stop control.
- **Cleaning policy:** derive a safelist, then configure it before concurrent sharing.
- **I/O and integration:** session authentication/progress/cookie APIs, explicit decoding choices, W3C conversion, or a supplied XPath provider.

The helper Regex abstraction uses re2j when available and enabled; `jsoup.useRe2j=false` selects JDK regex. An already supplied JDK Pattern retains its engine. Validate and ValidationException provide argument checking, not document sanitization. [Helper contracts](docs_iteration_3/packages.md#package-helper).

<a id="section-6-3"></a>
## 6.3 Avoid accidental dependence on internals

`org.jsoup.internal` supports string normalization/pooling, buffered and controllable input/output, source lines/namespaces, and query-mode matching. It is not exported by the Java module and is excluded from compatibility checking. Public visibility for cross-package access is not a user API promise. The same caution applies to implementation-access classes such as NodeInternals and EvaluatorInternals. [module-info.java](docs_iteration_3/source/src/main/java11/module-info.java.html#L1-L12 "src/main/java11/module-info.java:L1-12") [pom.xml](docs_iteration_3/source/pom.xml.html#L332-L341 "pom.xml:L332-341")

That boundary matters when upgrading: a public parser/DOM/selector contract is a better dependency than the current buffer, printer or matching implementation. [Internal source guide](docs_iteration_3/packages.md#package-internal).

<a id="chapter-7"></a>
# 7. Build and debug a change

<a id="section-7-1"></a>
## 7.1 Follow the actual source boundaries

The repository is one Maven library, with Java 8 base sources in `src/main/java`, Java 11-specific code in `src/main/java11`, mirrored test trees, and input/output fixtures in `src/test/resources`. There is no application server or database to configure.

The root facade delegates; parser creates the DOM; nodes own mutable state; select reads/traverses it; safety copies permitted body content; helper handles transport/decoding/interoperability; internal supplies unsupported utilities; examples show runnable workflows. These boundaries explain where to add a test before changing behavior. [Complete file inventory](docs_iteration_3/repository_structure.json).

Build configuration resides in the POM: compiler profiles, Java/Android signature checks, JAR/OSGi/module metadata, Javadoc/source/example artifacts, unit/integration tests, API comparison, signing and publication. GitHub files configure build, CodeQL, fuzzing and dependency updates. [Build configuration](docs_iteration_3/source/pom.xml.html#L39-L583).

<a id="section-7-2"></a>
## 7.2 Separate executed checks from compatibility promises

| Executed check | Result in this generation |
|---|---|
| Maven 3.9.11 `verify`, JDK 21.0.6 | BUILD SUCCESS |
| Surefire unit tests | 2648 tests; 0 failures, 0 errors, 0 skipped |
| Failsafe integration tests | 55 tests; 0 failures, 0 errors, 0 skipped |
| Java 11 overlay | Compiler execution and versioned HttpClientExecutor class verified |
| Multi-release JAR | MultiReleaseJarIT passed, including versioned class loading from the packaged JAR |
| API generation | Maven `javadoc:javadoc` succeeded; bundled API was generated from this snapshot |
| Documentation tasks | Six programs compiled against the built JAR; five offline programs executed; FetchMetadata not executed |
| Visuals and navigation | Every PlantUML block rendered to SVG; local source and asset anchors validated from both document locations |

The build ran on a source-identical isolated copy beneath `.opencode`, so no build output was written into the original source tree. It does not establish Java 8/11 runtime behavior, every operating system, or the long-running profile. The test log includes a connection-abort stack trace, but the reported test results and Maven exit status are successful. [Commands, logs and source hashes](docs_iteration_3/validation.json).

For your next change, run the focused test first, then verification:

```bash
mvn -Dtest=org.jsoup.parser.ParserTest test
mvn verify
mvn -Plong-running verify
```

The long-running command is **guidance, not an executed check in this generation**. The project already has HTML/XML/parser, DOM/printer, selector-mode, safelist, decoding/W3C, local HTTP/TLS and multi-release tests.

<a id="section-7-3"></a>
## 7.3 Diagnose the boundary before loosening a limit

| Symptom | First check |
|---|---|
| Empty absolute URL | Was a base URI supplied, and does the attribute exist? |
| Missing or unexpected match | Query mode, context, case rules and node kind |
| Truncated page or timeout | Body-size/timeout settings and actual response metadata |
| Streaming last-child error | Has parsing reached completion? |
| Growing memory | Retained streamed nodes and session cookie lifetime |
| Escaped characters after cleaning | HTML serialization versus plain-text retrieval |
| Different regex behavior | Optional engine selection versus a supplied JDK Pattern |

Increasing limits or ignoring status/MIME errors changes resource/security policy; it is not a substitute for diagnosing the input. [Exact API contracts](docs_iteration_3/api/index.html) describe failure modes and defaults.

<a id="section-7-4"></a>
## 7.4 Respect contribution and security policy

Report version/runtime details with a minimal runnable reproduction; discuss design changes before proposing a PR. The repository does not accept AI-generated code or AI-written issue/PR/discussion copy. This local guide is not an upstream submission. [CONTRIBUTING.md](docs_iteration_3/source/.github/CONTRIBUTING.md.html#L3-L18 ".github/CONTRIBUTING.md:L3-18")

Security fixes are not backported. Use a supported latest release and report suspected vulnerabilities privately through GitHub Security Advisories or security@jsoup.org. Custom safelist/application-integration mistakes are outside the stated jsoup guarantee boundary. [SECURITY.md](docs_iteration_3/source/SECURITY.md.html#L3-L25 "SECURITY.md:L3-25")

License and historical archive: [MIT license](docs_iteration_3/source/LICENSE.html), [change archive](docs_iteration_3/source/change-archive.txt.html).

<a id="chapter-8"></a>
# 8. API and package navigation

<a id="section-8-1"></a>
## 8.1 Look up a contract without reading an inventory

The [generated API](docs_iteration_3/api/index.html) contains full signatures, overload-specific parameters/returns/exceptions, inherited methods and source documentation. The [package companion](docs_iteration_3/packages.md) provides the standardized module chapters, dependency/configuration boundaries, diagrams and examples without interrupting this task-first guide.

| Package | Responsibility and reference |
|---|---|
| `org.jsoup` | [Facade, Connection, progress and errors](docs_iteration_3/packages.md#package-root) |
| `org.jsoup.parser` | [HTML/XML and progressive parsing](docs_iteration_3/packages.md#package-parser) |
| `org.jsoup.nodes` | [DOM, forms, attributes/entities, source ranges and output](docs_iteration_3/packages.md#package-nodes) |
| `org.jsoup.select` | [Query grammar/evaluators, result collections and traversal](docs_iteration_3/packages.md#package-select) |
| `org.jsoup.safety` | [Policy-driven body cleaning](docs_iteration_3/packages.md#package-safety) |
| `org.jsoup.helper` | [HTTP, decoding, W3C/XPath, regex and validation](docs_iteration_3/packages.md#package-helper) |
| `org.jsoup.internal` | [Unsupported implementation infrastructure](docs_iteration_3/packages.md#package-internal) |
| `org.jsoup.examples` | [ListLinks, HtmlToPlainText and Wikipedia workflows](docs_iteration_3/packages.md#package-examples) |

The examples package demonstrates retrieval→selection→formatting. The built examples JAR has HtmlToPlainText as its main class; ListLinks also has a main entry point. The formatter's getPlainText helper is package-private. Do not treat example programs as a general management CLI. [Example contracts](docs_iteration_3/packages.md#package-examples).

<a id="section-8-2"></a>
## 8.2 Understand the evidence and link model

Source links open a **verbatim, line-anchored local source snapshot** inside the documentation bundle, not an upstream version that might differ. Each source page records its repository path and SHA-256. Links are relative to a bundled `docs_iteration_3` directory; matching bundles sit beside both saved document locations, so neither the drive letter nor archive depth is embedded in the Markdown.

Keep the document and its adjacent bundle together when moving or publishing them. Example `.invalid` URLs are labeled data and were never fetched; executable HTTP samples require caller-supplied authorized URLs. JAR links in the companion identify **actually built artifacts**; reproduction commands name the outputs expected from that build.

<analysis_results>

Iteration 3 refreshes the supplied depth-5 repository map and tree-sitter evidence, verifies source hashes, cites exact overloads, and separates task navigation from standardized package reference. Javadoc and implementation comments remain distinct. All eight packages are covered. Validation distinguishes Maven/Java-11-overlay checks on JDK 21, offline task runs, rendered diagrams and unexecuted external HTTP samples. Prior review findings informed the new structure; no performance results or untested platform guarantees are inferred.

</analysis_results>
