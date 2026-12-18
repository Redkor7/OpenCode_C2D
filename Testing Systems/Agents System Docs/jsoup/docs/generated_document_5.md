# jsoup: task-oriented repository guide

Iteration 2 · development snapshot reference

## Table of contents

- [1. Choose a jsoup workflow](#1-choose-a-jsoup-workflow)
  - [Find the shortest path to your task](#find-the-shortest-path-to-your-task)
  - [Follow the document through the library](#follow-the-document-through-the-library)
- [2. Install and extract data](#2-install-and-extract-data)
  - [Select a compatible build JDK and dependency](#select-a-compatible-build-jdk-and-dependency)
  - [Extract titles and resolved links from local markup](#extract-titles-and-resolved-links-from-local-markup)
  - [Avoid the first three integration mistakes](#avoid-the-first-three-integration-mistakes)
- [3. Navigate sources and build profiles](#3-navigate-sources-and-build-profiles)
  - [Locate a behavior before editing it](#locate-a-behavior-before-editing-it)
  - [Understand what Maven packages and checks](#understand-what-maven-packages-and-checks)
  - [Distinguish runtime options from test dependencies](#distinguish-runtime-options-from-test-dependencies)
- [4. Choose parse inputs and HTTP contracts](#4-choose-parse-inputs-and-http-contracts)
  - [Overview](#overview)
    - [Use the facade rather than constructing implementation helpers](#use-the-facade-rather-than-constructing-implementation-helpers)
    - [Component roles in org.jsoup](#component-roles-in-orgjsoup)
  - [Architecture](#architecture)
    - [Trace facade delegation for each input category](#trace-facade-delegation-for-each-input-category)
  - [API](#api)
    - [Match the input type to its public signature](#match-the-input-type-to-its-public-signature)
  - [Dependencies](#dependencies)
  - [Setup](#setup)
    - [Configure one request without mutating an executing peer](#configure-one-request-without-mutating-an-executing-peer)
  - [Examples](#examples)
    - [Build a reusable extraction function with an explicit failure boundary](#build-a-reusable-extraction-function-with-an-explicit-failure-boundary)
- [5. Control HTML XML and progressive parsing](#5-control-html-xml-and-progressive-parsing)
  - [Overview](#overview-1)
    - [Choose tree semantics before tuning performance](#choose-tree-semantics-before-tuning-performance)
    - [Component roles in org.jsoup.parser](#component-roles-in-orgjsoupparser)
  - [Architecture](#architecture-1)
    - [Follow tokenization and element completion](#follow-tokenization-and-element-completion)
  - [API](#api-1)
    - [Pick diagnostics, fragments or incremental consumption](#pick-diagnostics-fragments-or-incremental-consumption)
  - [Dependencies](#dependencies-1)
  - [Setup](#setup-1)
    - [Configure a parser once and clone for independent concurrent work](#configure-a-parser-once-and-clone-for-independent-concurrent-work)
  - [Examples](#examples-1)
    - [Process records while releasing completed subtrees](#process-records-while-releasing-completed-subtrees)
- [6. Edit documents without confusing text and HTML](#6-edit-documents-without-confusing-text-and-html)
  - [Overview](#overview-2)
    - [Keep the tree model and output representation distinct](#keep-the-tree-model-and-output-representation-distinct)
    - [Component roles in org.jsoup.nodes](#component-roles-in-orgjsoupnodes)
  - [Architecture](#architecture-2)
    - [Model relationships rather than a database schema](#model-relationships-rather-than-a-database-schema)
  - [API](#api-2)
    - [Choose extraction, mutation or serialization deliberately](#choose-extraction-mutation-or-serialization-deliberately)
  - [Dependencies](#dependencies-2)
  - [Setup](#setup-2)
    - [Preserve input metadata only when you need it](#preserve-input-metadata-only-when-you-need-it)
  - [Examples](#examples-2)
    - [Edit a copy and compare inner versus outer markup](#edit-a-copy-and-compare-inner-versus-outer-markup)
- [7. Select elements and non-element nodes](#7-select-elements-and-non-element-nodes)
  - [Overview](#overview-3)
    - [Compile a query for the result type you need](#compile-a-query-for-the-result-type-you-need)
    - [Component roles in org.jsoup.select](#component-roles-in-orgjsoupselect)
  - [Architecture](#architecture-3)
    - [Separate query compilation from repeated matching](#separate-query-compilation-from-repeated-matching)
  - [API](#api-3)
    - [Select by relationship, value or node kind](#select-by-relationship-value-or-node-kind)
  - [Dependencies](#dependencies-3)
  - [Setup](#setup-3)
    - [Migrate query semantics without silently changing old evaluators](#migrate-query-semantics-without-silently-changing-old-evaluators)
  - [Examples](#examples-3)
    - [Reuse an evaluator and extract actionable comment nodes](#reuse-an-evaluator-and-extract-actionable-comment-nodes)
- [8. Clean untrusted HTML before storage or display](#8-clean-untrusted-html-before-storage-or-display)
  - [Overview](#overview-4)
    - [Treat the safelist as your allowed-content policy](#treat-the-safelist-as-your-allowed-content-policy)
    - [Component roles in org.jsoup.safety](#component-roles-in-orgjsoupsafety)
  - [Architecture](#architecture-4)
    - [Copy accepted content instead of editing the original in place](#copy-accepted-content-instead-of-editing-the-original-in-place)
  - [API](#api-4)
    - [Normalize even when validation succeeds](#normalize-even-when-validation-succeeds)
  - [Dependencies](#dependencies-4)
  - [Setup](#setup-4)
    - [Freeze policy before concurrent reuse](#freeze-policy-before-concurrent-reuse)
  - [Examples](#examples-4)
    - [Return both validation feedback and the normalized value](#return-both-validation-feedback-and-the-normalized-value)
- [9. Fetch decode and integrate with external APIs](#9-fetch-decode-and-integrate-with-external-apis)
  - [Overview](#overview-5)
    - [Keep transport and application policy separate](#keep-transport-and-application-policy-separate)
    - [Component roles in org.jsoup.helper](#component-roles-in-orgjsouphelper)
  - [Architecture](#architecture-5)
    - [Follow a request into the parser](#follow-a-request-into-the-parser)
  - [API](#api-5)
    - [Choose a response consumption mode before reading](#choose-a-response-consumption-mode-before-reading)
  - [Dependencies](#dependencies-5)
  - [Setup](#setup-5)
    - [Bound requests and understand engine selection](#bound-requests-and-understand-engine-selection)
  - [Examples](#examples-5)
    - [Reuse a session but fail explicitly on truncated content](#reuse-a-session-but-fail-explicitly-on-truncated-content)
    - [Convert local content for namespace-simple XPath consumers](#convert-local-content-for-namespace-simple-xpath-consumers)
- [10. Maintain internal stream string and query support](#10-maintain-internal-stream-string-and-query-support)
  - [Overview](#overview-6)
    - [Treat internal public types as cross-package plumbing](#treat-internal-public-types-as-cross-package-plumbing)
    - [Component roles in org.jsoup.internal](#component-roles-in-orgjsoupinternal)
  - [Architecture](#architecture-6)
    - [See which consumer owns each internal concern](#see-which-consumer-owns-each-internal-concern)
  - [API](#api-6)
    - [Prefer stable configuration entry points over internal calls](#prefer-stable-configuration-entry-points-over-internal-calls)
  - [Dependencies](#dependencies-6)
  - [Setup](#setup-6)
    - [Recycle temporary state without sharing unsafe buffers](#recycle-temporary-state-without-sharing-unsafe-buffers)
  - [Examples](#examples-6)
    - [Change query behavior through its documented switch](#change-query-behavior-through-its-documented-switch)
- [11. Run the bundled example applications](#11-run-the-bundled-example-applications)
  - [Overview](#overview-7)
    - [Choose a demonstration rather than a production crawler](#choose-a-demonstration-rather-than-a-production-crawler)
    - [Component roles in org.jsoup.examples](#component-roles-in-orgjsoupexamples)
  - [Architecture](#architecture-7)
    - [Follow URL arguments through fetch and traversal](#follow-url-arguments-through-fetch-and-traversal)
  - [API](#api-7)
    - [Locate entry points and reusable formatting behavior](#locate-entry-points-and-reusable-formatting-behavior)
  - [Dependencies](#dependencies-7)
  - [Setup](#setup-7)
    - [Produce the classifier with the checkout version](#produce-the-classifier-with-the-checkout-version)
  - [Examples](#examples-7)
    - [List references from a URL you intend to fetch](#list-references-from-a-url-you-intend-to-fetch)
- [12. Diagnose failures and contribute safely](#12-diagnose-failures-and-contribute-safely)
  - [Match a symptom to the responsible boundary](#match-a-symptom-to-the-responsible-boundary)
  - [Optimize the operation you actually repeat](#optimize-the-operation-you-actually-repeat)
  - [Use the repository's build and reporting workflow](#use-the-repositorys-build-and-reporting-workflow)
  - [Understand source navigation and generation evidence](#understand-source-navigation-and-generation-evidence)

<a id="1-choose-a-jsoup-workflow"></a>
# 1. Choose a jsoup workflow

jsoup is a Java library for fetching, parsing, querying, editing and cleaning HTML/XML. It runs inside the caller's process: its state is a document tree and, when needed, HTTP request/session state—not a server, database or browser runtime. This checkout declares `org.jsoup:jsoup:1.24.2-SNAPSHOT`; distinguish that development snapshot from a published release. [pom.xml](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L4-L10>) ([L4–10](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/pom.xml.html#L4>))

<a id="find-the-shortest-path-to-your-task"></a>
## Find the shortest path to your task

| Your task | Start here | Important choice |
|---|---|---|
| Extract links or text from a string/file | [Quick start](#2-install-and-extract-data), then [DOM operations](#6-edit-documents-without-confusing-text-and-html) | Supply a base URI when resolving links. |
| Query elements, comments or XML instructions | [Selector guide](#7-select-elements-and-non-element-nodes) | Element queries and node queries return different types. |
| Process a large input progressively | [Parser guide](#5-control-html-xml-and-progressive-parsing) | Remove processed subtrees; streaming alone retains the DOM. |
| Reuse cookies and inspect HTTP responses | [HTTP helpers](#9-fetch-decode-and-integrate-with-external-apis) | Separate session settings from each executing request. |
| Display untrusted user HTML | [Cleaning guide](#8-clean-untrusted-html-before-storage-or-display) | Store/render the cleaned output, not merely validated input. |
| Convert to W3C DOM or use XPath | [Integration helpers](#9-fetch-decode-and-integrate-with-external-apis) | Choose namespace behavior deliberately. |
| Modify library internals | [Maintainer boundaries](#10-maintain-internal-stream-string-and-query-support) | Public internal hooks are not compatibility promises. |

<a id="follow-the-document-through-the-library"></a>
## Follow the document through the library

[`Jsoup`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L25-L437>) ([L25–437](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Jsoup.java.html#L25>)) is the facade. Byte sources pass through [`DataUtil`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/DataUtil.java#L45-L426>) ([L45–426](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/DataUtil.java.html#L45>)) to [`Parser`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L22-L399>) ([L22–399](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L22>)), producing [`Document`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L26-L595>) ([L26–595](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Document.java.html#L26>))/[`Element`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L56-L2205>) ([L56–2205](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L56>)) trees. [`Selector`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L272-L483>) ([L272–483](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Selector.java.html#L272>)) evaluates predicates over that tree; DOM methods modify it; serialization writes text or markup. [`Cleaner`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L43-L247>) ([L43–247](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Cleaner.java.html#L43>)) instead copies allowed body content into a new document.

```plantuml
@startuml
actor Caller
component "Jsoup facade" as J
component "HTTP / DataUtil" as H
component "Parser" as P
component "Document tree" as D
component "Selector / traversal" as Q
component "Cleaner + Safelist" as C
Caller --> J
J --> H : URL / byte input
J --> P : character input
H --> P : decoded characters
P --> D : construct
Q --> D : query / traverse
C --> D : read dirty, create clean
Caller --> Q
Caller --> C
@enduml
```

The facade, parser strategy, token/tree state machines, visitor callbacks and evaluator composition are observable code structures, not separate deployed services. Start with the guide's task contracts; use the [full API appendix](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/api_reference.md>) only when you need an exact overload or lower-level hook.

<a id="2-install-and-extract-data"></a>
# 2. Install and extract data

<a id="select-a-compatible-build-jdk-and-dependency"></a>
## Select a compatible build JDK and dependency

The Maven build activates a Java 8 base profile on JDK 8 and a multi-release profile on JDK 11+. A JDK 17 installation follows the latter path; do not assume JDK 9 or 10 activates the same compilation setup. [pom.xml](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L392-L531>) ([L392–531](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/pom.xml.html#L392>))

To consume **this checkout's snapshot**, first make it available in your local Maven repository or an explicitly configured artifact repository. The following dependency uses the source version, not an assertion that the snapshot is published:

```xml
<dependency>
  <groupId>org.jsoup</groupId>
  <artifactId>jsoup</artifactId>
  <version>1.24.2-SNAPSHOT</version>
</dependency>
```

Coordinates come from [pom.xml](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L6-L8>) ([L6–8](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/pom.xml.html#L6>)). From the checkout root, Maven's standard installation command builds/installs that artifact and runs configured lifecycle checks:

```bash
mvn install
```

See [build configuration](#3-navigate-sources-and-build-profiles) before changing test/profile settings.

<a id="extract-titles-and-resolved-links-from-local-markup"></a>
## Extract titles and resolved links from local markup

This complete consumer entry point makes the URI decision explicit, iterates query results safely without assuming a first match, and returns both text and absolute link destinations. Save it as `ExtractLinks.java` in a Java consumer project that has the dependency above.

```java
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import org.jsoup.nodes.Element;
import org.jsoup.select.Elements;

public final class ExtractLinks {
    public static void main(String[] args) {
        String input = "<title>Guides</title>"
            + "<main><a href='/start'>Start here</a><a href='help'>Help</a></main>";
        Document document = Jsoup.parse(input, "https://example.com/docs/");
        Elements links = document.select("main a[href]");
        System.out.println(document.title());
        for (Element link : links) {
            System.out.println(link.text() + " -> " + link.absUrl("href"));
        }
    }
}
```

Contracts: [`Jsoup.parse()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L36-L38>) ([L36–38](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Jsoup.java.html#L36>)), [`Element.select()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L525-L527>) ([L525–527](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L525>)), [`Document.title()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L198-L202>) ([L198–202](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Document.java.html#L198>)), [`Element.text()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1557-L1561>) ([L1557–1561](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L1557>)), [`Node.absUrl()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L260-L266>) ([L260–266](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Node.java.html#L260>)). The base URI resolves `/start` and `help`; parsing the string does not fetch either destination. This is data extraction, not sanitization.

<a id="avoid-the-first-three-integration-mistakes"></a>
## Avoid the first three integration mistakes

1. Use [`Element.selectFirst()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L587-L589>) ([L587–589](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L587>)) only when you handle its nullable result, or [`Element.expectFirst()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L611-L619>) ([L611–619](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L611>)) when absence should abort with an argument error.
2. Use [`Element.text()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1557-L1561>) ([L1557–1561](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L1557>)) for extracted data and [`Element.html()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L2032-L2037>) ([L2032–2037](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L2032>))/[`Node.outerHtml()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L886-L890>) ([L886–890](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Node.java.html#L886>)) for markup. A string containing `<b>` is not interchangeable with plain text.
3. Use [`Jsoup.clean()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L346-L355>) ([L346–355](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Jsoup.java.html#L346>)) before presenting untrusted HTML. A successfully parsed tree is not evidence that the HTML meets your application's allowed-content policy.

<a id="3-navigate-sources-and-build-profiles"></a>
# 3. Navigate sources and build profiles

<a id="locate-a-behavior-before-editing-it"></a>
## Locate a behavior before editing it

| Source boundary | What belongs there |
|---|---|
| `src/main/java/org/jsoup/` | Facade, HTTP interfaces, progress callback and public exceptions. |
| `parser/` | HTML/XML tokenization/tree construction, parser settings, tag behavior and progressive parsing. |
| `nodes/` | Mutable tree, attributes, node variants, serialization and source ranges. |
| `select/` | CSS parsing/evaluation, typed node collections, bulk operations and traversal. |
| `safety/` | Allowed-content policy and copying cleaner. |
| `helper/` | HTTP/session implementation, input decoding, authentication, regex, validation and W3C DOM/XPath. |
| `internal/` | Unsupported shared string, stream, namespace, source-coordinate and query utilities. |
| `examples/` | Standalone demonstration programs, packaged separately. |
| `src/main/java11/` | Multi-release HTTP client and request-authentication implementations. |
| `src/test/java/`, `src/test/java11/`, `src/test/resources/` | Tests and fixtures, including integration support. |
| `src/main/resources/` | ProGuard warning configuration for optional RE2/J. |
| `.github/` | CI, contribution guidance, funding metadata and dependency updates. |

The depth-limited toolkit result and full file inventory are in [repository_structure.json](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/tmp/repository_structure.json>). The supplied directory-only utility does not list every deep Java file at depth five; the inventory supplements it.

<a id="understand-what-maven-packages-and-checks"></a>
## Understand what Maven packages and checks

The build produces a Java 8 base and, on JDK 11+, a Java 11 overlay under the multi-release jar layout. The jar manifest declares multi-release support. Java 11 tests are added to the test sources/classpath; Javadoc, sources and an examples classifier are attached separately. [pom.xml](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L159-L248>) ([L159–248](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/pom.xml.html#L159>)) [pom.xml](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L392-L531>) ([L392–531](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/pom.xml.html#L392>))

| Build concern | Configured mechanism and limit |
|---|---|
| Base/API compatibility | Compiler profiles plus Animal Sniffer Java 8 and Android API 21 checks with explicit desugaring/overlay ignores. This is not unconditional Android support for every optional transport. |
| OSGi | Felix manifest generation exports `org.jsoup.*`; JSpecify import is optional. |
| Tests | Surefire unit tests, Failsafe integration-test/verify goals; `long-running` clears the default excluded integration group. |
| Released API comparison | japicmp compares against 1.23.2; internal and selected deprecated APIs are excluded. |
| Publication | Central publishing configuration and a signing profile activated by `performRelease=true`. |

Exact configuration: [pom.xml](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L39-L158>) ([L39–158](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/pom.xml.html#L39>)) [pom.xml](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L249-L375>) ([L249–375](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/pom.xml.html#L249>)) [pom.xml](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L533-L584>) ([L533–584](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/pom.xml.html#L533>)).

The Java 11 module descriptor exports the six supported public packages, requires `java.xml` transitively and declares static requirements for JSpecify and `java.net.http`. It does not export `org.jsoup.internal` or the examples package. [src/main/java11/module-info.java](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java11/module-info.java#L1-L12>) ([L1–12](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java11/module-info.java.html#L1>))

<a id="distinguish-runtime-options-from-test-dependencies"></a>
## Distinguish runtime options from test dependencies

| Dependency | Checkout version/scope | Why it is present |
|---|---|---|
| JSpecify | 1.0.1, provided | Nullness annotations. |
| RE2/J | 1.8, optional compile | Alternative regex engine when available and enabled. |
| JUnit Jupiter | 5.14.4, test | Tests. |
| Gson | 2.14.0, test | Entity-data tooling. |
| Netty HTTP codec / handler | Test; BOM 4.2.19.Final | HTTP/TLS integration-test server support. |

See [pom.xml](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L586-L646>) ([L586–646](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/pom.xml.html#L586>)). There is no database/server application framework in this dependency list.

The ProGuard resource only suppresses `com.google.re2j.**` warnings; it does not install RE2/J or declare keep rules for reflective HTTP helpers. [src/main/resources/META-INF/proguard/org.jsoup_jsoup.pro](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/resources/META-INF/proguard/org.jsoup_jsoup.pro#L1-L1>) ([L1–1](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/resources/META-INF/proguard/org.jsoup_jsoup.pro.html#L1>))

Build CI runs Maven compile/verify across Ubuntu, Windows and macOS with JDK 8, 17 and 25. CodeQL configures Java security-and-quality analysis, CIFuzz builds/runs JVM fuzzers, and Dependabot schedules Maven/GitHub Actions updates. [.github/workflows/build.yml](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.github/workflows/build.yml#L1-L32>) ([L1–32](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/.github/workflows/build.yml.html#L1>)) [.github/workflows/codeql.yml](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.github/workflows/codeql.yml#L1-L30>) ([L1–30](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/.github/workflows/codeql.yml.html#L1>)) [.github/workflows/cifuzz.yml](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.github/workflows/cifuzz.yml#L1-L26>) ([L1–26](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/.github/workflows/cifuzz.yml.html#L1>)) [.github/dependabot.yml](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.github/dependabot.yml#L1-L20>) ([L1–20](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/.github/dependabot.yml.html#L1>))

Repository text/ignore rules are in [.gitattributes](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.gitattributes#L1-L1>) ([L1–1](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/.gitattributes.html#L1>)) and [.gitignore](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.gitignore#L1-L13>) ([L1–13](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/.gitignore.html#L1>)); licensing and historical changes are in [LICENSE](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/LICENSE#L1-L21>) ([L1–21](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/LICENSE.html#L1>)) and [change-archive.txt](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/change-archive.txt#L1-L35>) ([L1–35](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/change-archive.txt.html#L1>)).

<a id="4-choose-parse-inputs-and-http-contracts"></a>
# 4. Choose parse inputs and HTTP contracts

<a id="overview"></a>
## Overview


<a id="use-the-facade-rather-than-constructing-implementation-helpers"></a>
### Use the facade rather than constructing implementation helpers

[`Jsoup`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L25-L437>) ([L25–437](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Jsoup.java.html#L25>)) chooses the parser/data/HTTP/cleaning entry point and returns ordinary DOM or connection objects. [`Connection`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L47-L1107>) ([L47–1107](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L47>)) describes sessions, individual requests and responses; [`Progress`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Progress.java#L3-L18>) ([L3–18](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Progress.java.html#L3>)) receives response progress. HTTP-status, MIME-type and serialization exceptions preserve distinct failure categories.

Keep fetching, parsing and cleaning conceptually separate: `connect` configures HTTP, a terminal request operation executes it, and cleaning is an explicit allowed-content operation—not a side effect of parsing.


<a id="component-roles-in-orgjsoup"></a>
### Component roles in org.jsoup

`org.jsoup` contains the following implementation units. Public visibility alone does not establish a supported extension contract.

| Component | Responsibility |
|---|---|
| [`Connection`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L47-L1107>) ([L47–1107](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L47>)) | The Connection interface is a convenient HTTP client and session object to fetch content from the web, and parse them into Documents.  |
| [`HttpStatusException`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/HttpStatusException.java#L8-L25>) ([L8–25](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/HttpStatusException.java.html#L8>)) | Signals that a HTTP request resulted in a not OK HTTP response.  |
| [`Jsoup`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L25-L437>) ([L25–437](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Jsoup.java.html#L25>)) | The core public access point to the jsoup functionality.  |
| [`Progress`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Progress.java#L3-L18>) ([L3–18](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Progress.java.html#L3>)) | Receives processed/total byte counts, percent, and caller-supplied progress context.  |
| [`SerializationException`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/SerializationException.java#L7-L48>) ([L7–48](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/SerializationException.java.html#L7>)) | A SerializationException is raised whenever serialization of a DOM element fails. This exception usually wraps an `java.io.IOException` that may be thrown due to an inaccessible output stream.  |
| [`UnsupportedMimeTypeException`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/UnsupportedMimeTypeException.java#L8-L30>) ([L8–30](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/UnsupportedMimeTypeException.java.html#L8>)) | Signals that a HTTP response returned a mime type that is not supported.  |

<a id="architecture"></a>
## Architecture


<a id="trace-facade-delegation-for-each-input-category"></a>
### Trace facade delegation for each input category

```plantuml
@startuml
actor Caller
participant Jsoup
participant Parser
participant DataUtil
participant HttpConnection
participant Cleaner
Caller -> Jsoup : parse(String, baseUri)
Jsoup -> Parser : parse(...)
Caller -> Jsoup : parse(Path, charset, baseUri)
Jsoup -> DataUtil : load(...)
Caller -> Jsoup : connect(url)
Jsoup -> HttpConnection : connect(url)
Caller -> Jsoup : clean(bodyHtml, baseUri, safelist)
Jsoup -> Parser : parse body fragment
Jsoup -> Cleaner : copy allowed content
@enduml
```

These are alternative entry paths, not an automatic multi-step request. See [`Jsoup`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L25-L437>) ([L25–437](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Jsoup.java.html#L25>)).


<a id="api"></a>
## API


<a id="match-the-input-type-to-its-public-signature"></a>
### Match the input type to its public signature

| Task | Signature and parameter/return contract |
|---|---|
| Parse text | [`Jsoup.parse()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L36-L38>) ([L36–38](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Jsoup.java.html#L36>)) — `Document parse(String html, String baseUri)`; base URI resolves relative links. |
| Choose HTML/XML behavior | [`Jsoup.parse()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L50-L52>) ([L50–52](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Jsoup.java.html#L50>)) — `Document parse(String html, String baseUri, Parser parser)`; returns the configured parser's tree. |
| Load a path | [`Jsoup.parse()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L201-L203>) ([L201–203](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Jsoup.java.html#L201>)) — `Document parse(Path path, String charsetName, String baseUri) throws IOException`; nullable charset enables detection. |
| Parse stream input | [`Jsoup.parse()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L266-L268>) ([L266–268](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Jsoup.java.html#L266>)) — `Document parse(InputStream in, String charsetName, String baseUri) throws IOException`; this overload documents closure after reading. |
| Create a session | [`Jsoup.newSession()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L121-L123>) ([L121–123](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Jsoup.java.html#L121>)) — `Connection newSession()`; settings/cookies persist, requests are created separately. |
| Prepare a URL request | [`Jsoup.connect()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L94-L96>) ([L94–96](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Jsoup.java.html#L94>)) — `Connection connect(String url)`; expects HTTP or HTTPS. |
| Execute and parse | [`Connection.get()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L464-L464>) ([L464–464](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L464>)) / [`Connection.post()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L475-L475>) ([L475–475](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L475>)) — return `Document`, declare `IOException`. |
| Inspect response first | [`Connection.execute()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L486-L486>) ([L486–486](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L486>)) — `Response execute() throws IOException`; exposes status, headers and body consumption choices. |

`Connection.Method`, `Base<T>`, `Request`, `Response`, and `KeyVal` define methods, common headers/cookies, request settings, response consumption and form/upload data. [`HttpStatusException`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/HttpStatusException.java#L8-L25>) ([L8–25](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/HttpStatusException.java.html#L8>)) and [`UnsupportedMimeTypeException`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/UnsupportedMimeTypeException.java#L8-L30>) ([L8–30](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/UnsupportedMimeTypeException.java.html#L8>)) extend I/O failures; [`SerializationException`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/SerializationException.java#L7-L48>) ([L7–48](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/SerializationException.java.html#L7>)) wraps output failures. Consult the specific overload before taking ownership of input streams: the parser-taking stream overload tells the caller to close it ([`Jsoup.parse()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L283-L285>) ([L283–285](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Jsoup.java.html#L283>))).


The [complete org.jsoup declaration reference](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/api_reference.md#orgjsoup>) includes every extracted public declaration, overload, parameter/return/exception comment and full original Javadoc. The task contracts above are the recommended starting points, not a replacement compatibility definition.

<a id="dependencies"></a>
## Dependencies


The facade calls `parser`, `nodes`, `safety` and HTTP/data helpers. The public connection contract also refers to TLS, cookies, proxy, parser and authentication/progress abstractions from the JDK and jsoup helper package. Applications/examples are incoming callers. JSpecify supplies nullness metadata, not an application boot framework.


<a id="setup"></a>
## Setup


<a id="configure-one-request-without-mutating-an-executing-peer"></a>
### Configure one request without mutating an executing peer

The facade has no environment-file bootstrap. Supply base URI and optional charset/parser directly. Create a session with common settings, then call [`Connection.newRequest()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L87-L87>) ([L87–87](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L87>)) for each operation. The session can be shared across threads; do not concurrently execute/parse the same request object ([`Jsoup.newSession()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L121-L123>) ([L121–123](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Jsoup.java.html#L121>))).

Use [`Connection.data()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L233-L233>) ([L233–233](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L233>)) for fields, the upload overloads for stream-backed file parts, and [`Connection.requestBody()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L308-L308>) ([L308–308](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L308>)) for an explicit body. Choose parser and response limits on the request. Authentication and cookie-store integration are covered in [HTTP helpers](#9-fetch-decode-and-integrate-with-external-apis).


<a id="examples"></a>
## Examples


<a id="build-a-reusable-extraction-function-with-an-explicit-failure-boundary"></a>
### Build a reusable extraction function with an explicit failure boundary

This complete class separates the reusable parse operation from its command-line demonstration. The helper accepts markup and the URI it came from; it returns resolved URLs and lets the caller decide what to do with them.

```java
import java.util.List;
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;

public final class LinkExtractor {
    public static List<String> extract(String html, String baseUri) {
        Document document = Jsoup.parse(html, baseUri);
        return document.select("a[href]").eachAttr("abs:href");
    }

    public static void main(String[] args) {
        System.out.println(extract("<a href='guide'>Guide</a>",
            "https://example.com/docs/"));
    }
}
```

Contracts: [`Jsoup.parse()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L36-L38>) ([L36–38](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Jsoup.java.html#L36>)), [`Element.select()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L525-L527>) ([L525–527](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L525>)), [`Elements.eachAttr()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Elements.java#L112-L119>) ([L112–119](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Elements.java.html#L112>)). There is no need to construct `HttpConnection` to parse a string, and this utility does not claim that discovered URLs are safe to fetch.


<a id="5-control-html-xml-and-progressive-parsing"></a>
# 5. Control HTML XML and progressive parsing

<a id="overview-1"></a>
## Overview


<a id="choose-tree-semantics-before-tuning-performance"></a>
### Choose tree semantics before tuning performance

[`Parser`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L22-L399>) ([L22–399](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L22>)) selects HTML or XML construction. HTML token/tree states repair real-world markup; [`XmlTreeBuilder`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/XmlTreeBuilder.java#L40-L278>) ([L40–278](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/XmlTreeBuilder.java.html#L40>)) avoids those HTML DOM rules. [`ParseSettings`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/ParseSettings.java#L13-L84>) ([L13–84](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/ParseSettings.java.html#L13>)) controls ASCII name/case handling, [`Tag`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Tag.java#L19-L413>) ([L19–413](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Tag.java.html#L19>))/[`TagSet`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/TagSet.java#L26-L313>) ([L26–313](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/TagSet.java.html#L26>)) configure tag behavior, and error/range controls expose diagnostics.

[`StreamParser`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L59-L451>) ([L59–451](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/StreamParser.java.html#L59>)) adds progressive access to completed elements, not a different tree model. Internal token, state, reader and foreign-name helpers implement these paths; they are not a classpath plugin system.


<a id="component-roles-in-orgjsoupparser"></a>
### Component roles in org.jsoup.parser

`org.jsoup.parser` contains the following implementation units. Public visibility alone does not establish a supported extension contract.

| Component | Responsibility |
|---|---|
| [`CharacterReader`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/CharacterReader.java#L22-L768>) ([L22–768](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/CharacterReader.java.html#L22>)) | CharacterReader consumes tokens off a string. Used internally by jsoup. API subject to changes.  |
| [`ForeignNames`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/ForeignNames.java#L12-L70>) ([L12–70](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/ForeignNames.java.html#L12>)) | Applies the SVG and MathML name casing rules used when parsing HTML. Package-private implementation. |
| [`HtmlTagOptions`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/HtmlTagOptions.java#L12-L70>) ([L12–70](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/HtmlTagOptions.java.html#L12>)) | Parser-only tag options used by the HTML tree builder. Package-private implementation. |
| [`HtmlTreeBuilder`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/HtmlTreeBuilder.java#L33-L1328>) ([L33–1328](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/HtmlTreeBuilder.java.html#L33>)) | HTML Tree Builder; creates a DOM from Tokens.  |
| [`HtmlTreeBuilderState`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/HtmlTreeBuilderState.java#L27-L1810>) ([L27–1810](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/HtmlTreeBuilderState.java.html#L27>)) | The Tree Builder's current state. Each state embodies the processing for the state, and transitions to other states. Package-private implementation. |
| [`ParseError`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/ParseError.java#L6-L63>) ([L6–63](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/ParseError.java.html#L6>)) | A Parse Error records an error in the input HTML that occurs in either the tokenisation or the tree building phase.  |
| [`ParseErrorList`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/ParseErrorList.java#L10-L50>) ([L10–50](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/ParseErrorList.java.html#L10>)) | A container for ParseErrors.  |
| [`Parser`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L22-L399>) ([L22–399](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L22>)) | Parses HTML or XML into a [org.jsoup.nodes.Document](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Document.java.html#L26>). Generally, it is simpler to use one of the parse methods in [org.jsoup.Jsoup](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Jsoup.java.html#L25>).  |
| [`ParseSettings`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/ParseSettings.java#L13-L84>) ([L13–84](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/ParseSettings.java.html#L13>)) | Controls parser case settings, to optionally preserve tag and/or attribute name case. Case conversion uses ASCII rules. Programmatic name normalization also trims surrounding ASCII whitespace.  |
| [`StreamParser`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L59-L451>) ([L59–451](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/StreamParser.java.html#L59>)) | A StreamParser provides a progressive parse of its input. As each Element is completed, it is emitted via a Stream or Iterator interface. Elements returned will be complete with all their children, and an (empty) next sibling, if applicable.  |
| [`Tag`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Tag.java#L19-L413>) ([L19–413](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Tag.java.html#L19>)) | A Tag represents an Element's name and configured options, common throughout the Document. Options may affect the parse and output.  |
| [`TagSet`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/TagSet.java#L26-L313>) ([L26–313](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/TagSet.java.html#L26>)) | A TagSet controls the [Tag](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Tag.java.html#L19>) configuration for a Document's parse, and its serialization. It contains the initial defaults, and after the parse, any additionally discovered tags.  |
| [`Token`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Token.java#L19-L678>) ([L19–678](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Token.java.html#L19>)) | Parse tokens for the Tokeniser. Package-private implementation. |
| [`TokenData`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/TokenData.java#L12-L91>) ([L12–91](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/TokenData.java.html#L12>)) | A value holder for Tokens, as the stream is Tokenized. Can hold a String or a StringBuilder. Package-private implementation. |
| [`Tokeniser`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Tokeniser.java#L16-L454>) ([L16–454](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Tokeniser.java.html#L16>)) | Readers the input stream into tokens. Package-private implementation. |
| [`TokeniserState`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/TokeniserState.java#L13-L1977>) ([L13–1977](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/TokeniserState.java.html#L13>)) | States and transition activations for the Tokeniser. Package-private implementation. |
| [`TokenQueue`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/TokenQueue.java#L10-L574>) ([L10–574](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/TokenQueue.java.html#L10>)) | A character reader with helpers focusing on parsing CSS selectors. Used internally by jsoup. API subject to changes.  |
| [`TreeBuilder`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/TreeBuilder.java#L23-L408>) ([L23–408](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/TreeBuilder.java.html#L23>)) | Initializes parse state and manages token processing, document and open-element state. Package-private implementation. |
| [`XmlTreeBuilder`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/XmlTreeBuilder.java#L40-L278>) ([L40–278](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/XmlTreeBuilder.java.html#L40>)) | Use the `XmlTreeBuilder` when you want to parse XML without any of the HTML DOM rules being applied to the document.  |

<a id="architecture-1"></a>
## Architecture


<a id="follow-tokenization-and-element-completion"></a>
### Follow tokenization and element completion

```plantuml
@startuml
start
:Initialize selected TreeBuilder and CharacterReader;
while (tokens remain?) is (yes)
  :TokeniserState consumes input into token;
  :TreeBuilder handles token using current state;
  :Update Document and open-element stack;
  if (streaming element completed?) then (yes)
    :Make completed element available to consumer;
  endif
endwhile (no)
:Finish parse and release input resources;
stop
@enduml
```

Source paths: [`TreeBuilder`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/TreeBuilder.java#L23-L408>) ([L23–408](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/TreeBuilder.java.html#L23>)), [`Tokeniser`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Tokeniser.java#L16-L454>) ([L16–454](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Tokeniser.java.html#L16>)), [`TokeniserState`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/TokeniserState.java#L13-L1977>) ([L13–1977](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/TokeniserState.java.html#L13>)), [`HtmlTreeBuilderState`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/HtmlTreeBuilderState.java#L27-L1810>) ([L27–1810](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/HtmlTreeBuilderState.java.html#L27>)), [`StreamParser`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L59-L451>) ([L59–451](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/StreamParser.java.html#L59>)). Streaming consumption drives progress and may suspend while the partial document remains accessible.


<a id="api-1"></a>
## API


<a id="pick-diagnostics-fragments-or-incremental-consumption"></a>
### Pick diagnostics, fragments or incremental consumption

| Task | Signature and outcome |
|---|---|
| Parse a reader | [`Parser.parseInput()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L89-L96>) ([L89–96](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L89>)) — `Document parseInput(Reader inputHtml, String baseUri)`; returns a full tree. |
| Parse a context-dependent fragment | [`Parser.parseFragmentInput()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L124-L126>) ([L124–126](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L124>)) — `List<Node> parseFragmentInput(String fragment, Element context, String baseUri)`; context may be null. |
| Collect errors | [`Parser.setTrackErrors()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L168-L171>) ([L168–171](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L168>)) / [`Parser.getErrors()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L178-L180>) ([L178–180](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L178>)) — set an integer maximum and retrieve `ParseErrorList`. |
| Attach source spans | [`Parser.setTrackPosition()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L197-L200>) ([L197–200](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L197>)) — boolean control; node/attribute ranges then describe original input. |
| Bound open-element depth | [`Parser.setMaxDepth()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L227-L231>) ([L227–231](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L227>)) — accepts at least one, returns the parser; defaults to 512. |
| Customize tags | [`Parser.tagSet()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L250-L254>) ([L250–254](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L250>)) — accepts/copies `TagSet`, returns parser; [`TagSet.onNewTag()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/TagSet.java#L213-L219>) ([L213–219](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/TagSet.java.html#L213>)) registers a tag customizer. |
| Find successive completed matches | [`StreamParser.selectNext()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L283-L285>) ([L283–285](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/StreamParser.java.html#L283>)) — `Element selectNext(String query) throws IOException`; returns null at exhaustion. |
| Finish remaining input | [`StreamParser.complete()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L194-L198>) ([L194–198](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/StreamParser.java.html#L194>)) — `Document complete() throws IOException`; [`StreamParser.close()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L173-L177>) ([L173–177](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/StreamParser.java.html#L173>)) releases resources. |

The depth limit removes newly open elements when reached; it does not preserve arbitrary nesting. Source ranges are input coordinates, not a promise to remap edited output.


The [complete org.jsoup.parser declaration reference](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/api_reference.md#orgjsoupparser>) includes every extracted public declaration, overload, parameter/return/exception comment and full original Javadoc. The task contracts above are the recommended starting points, not a replacement compatibility definition.

<a id="dependencies-1"></a>
## Dependencies


The parser constructs `nodes`, uses shared normalization/line/namespace/pool helpers, and validates inputs through `helper`. Streaming reuses `select` evaluators. Facade/data-loading code calls this package. The parser itself does not fetch URLs.


<a id="setup-1"></a>
## Setup


<a id="configure-a-parser-once-and-clone-for-independent-concurrent-work"></a>
### Configure a parser once and clone for independent concurrent work

[`Parser.htmlParser()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L387-L389>) ([L387–389](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L387>)) is the HTML starting point; [`Parser.xmlParser()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L396-L398>) ([L396–398](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L396>)) opts out of HTML DOM rules. Supply a copied tag set with [`Parser.tagSet()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L250-L254>) ([L250–254](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L250>)) or register a customizer through [`TagSet.onNewTag()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/TagSet.java#L213-L219>) ([L213–219](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/TagSet.java.html#L213>)). Newly discovered tags are retained in the parser's tag set.

A parser synchronizes concurrent parse calls; use [`Parser.newInstance()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L51-L53>) ([L51–53](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L51>)) for independent concurrent parsing configurations. Streaming parser inputs are not concurrently reusable. Exhausted input closes automatically; use try-with-resources when stopping early.

Streaming `:last-child`, `:nth-last-child`, `:only-child` and other sibling-final tests cannot know whether later siblings will arrive. Complete the parse first if the query requires that knowledge ([`StreamParser`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L59-L451>) ([L59–451](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/StreamParser.java.html#L59>))).


<a id="examples-1"></a>
## Examples


<a id="process-records-while-releasing-completed-subtrees"></a>
### Process records while releasing completed subtrees

This complete Java 8-compatible entry point demonstrates incremental processing with explicit resource ownership. The string is a small stand-in for a larger reader-backed input; removing each processed paragraph prevents those processed subtrees from accumulating.

```java
import java.io.IOException;
import org.jsoup.nodes.Element;
import org.jsoup.parser.Parser;
import org.jsoup.parser.StreamParser;

public final class StreamParagraphs {
    public static void main(String[] args) throws IOException {
        Parser configuration = Parser.htmlParser().setTrackErrors(20);
        try (StreamParser input = new StreamParser(configuration)) {
            input.parse("<section><p>one</p><p>two</p></section>", "");
            Element paragraph;
            while ((paragraph = input.selectNext("p")) != null) {
                System.out.println(paragraph.text());
                paragraph.remove();
            }
        }
    }
}
```

Contracts: [`Parser.htmlParser()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L387-L389>) ([L387–389](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L387>)), [`Parser.setTrackErrors()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L168-L171>) ([L168–171](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L168>)), [`StreamParser.parse()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L97-L99>) ([L97–99](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/StreamParser.java.html#L97>)), [`StreamParser.selectNext()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L283-L285>) ([L283–285](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/StreamParser.java.html#L283>)), [`Element.text()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1557-L1561>) ([L1557–1561](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L1557>)), [`Node.remove()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L381-L384>) ([L381–384](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Node.java.html#L381>)). Completed children can be emitted before parents; the partial DOM should not be treated as final output. I/O-backed iterator/stream consumers can surface `UncheckedIOException`, while direct methods declare their documented checked failures.


<a id="6-edit-documents-without-confusing-text-and-html"></a>
# 6. Edit documents without confusing text and HTML

<a id="overview-2"></a>
## Overview


<a id="keep-the-tree-model-and-output-representation-distinct"></a>
### Keep the tree model and output representation distinct

[`Node`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L26-L1097>) ([L26–1097](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Node.java.html#L26>)) owns parent/child tree behavior; [`Element`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L56-L2205>) ([L56–2205](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L56>)) adds tag/attribute/query/mutation operations; [`Document`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L26-L595>) ([L26–595](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Document.java.html#L26>)) adds head/body/title, parser/connection association and output settings. [`FormElement`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/FormElement.java#L22-L161>) ([L22–161](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/FormElement.java.html#L22>)) links controls with request preparation.

Leaf variants distinguish text/CDATA, raw script/style data, comments, doctypes, declarations and processing instructions. Attributes preserve their own naming/case rules; source ranges track original positions. Printers/utilities implement serialization; public `NodeInternals` exists for cross-package access, not application extension.


<a id="component-roles-in-orgjsoupnodes"></a>
### Component roles in org.jsoup.nodes

`org.jsoup.nodes` contains the following implementation units. Public visibility alone does not establish a supported extension contract.

| Component | Responsibility |
|---|---|
| [`Attribute`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Attribute.java#L20-L325>) ([L20–325](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Attribute.java.html#L20>)) | Represents one attribute as a key/value pair. Keys preserve case and are trimmed of surrounding ASCII whitespace when created or changed.  |
| [`Attributes`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Attributes.java#L46-L779>) ([L46–779](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Attributes.java.html#L46>)) | The attributes of an Element.  |
| [`CDataNode`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/CDataNode.java#L8-L39>) ([L8–39](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/CDataNode.java.html#L8>)) | A Character Data node, to support CDATA sections.  |
| [`Comment`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Comment.java#L13-L81>) ([L13–81](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Comment.java.html#L13>)) | A comment node.  |
| [`DataNode`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/DataNode.java#L9-L63>) ([L9–63](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/DataNode.java.html#L9>)) | A data node, for contents of style, script tags etc, where contents should not show in text().  |
| [`Document`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L26-L595>) ([L26–595](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Document.java.html#L26>)) | A HTML Document.  |
| [`DocumentType`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/DocumentType.java#L13-L119>) ([L13–119](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/DocumentType.java.html#L13>)) | A `<!DOCTYPE>` node.  |
| [`Element`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L56-L2205>) ([L56–2205](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L56>)) | An HTML Element consists of a tag name, attributes, and child nodes (including text nodes and other elements). Case-insensitive name lookups and name trimming use ASCII rules.  |
| [`Entities`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Entities.java#L26-L433>) ([L26–433](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Entities.java.html#L26>)) | HTML entities, and escape routines. Source: W3C HTML named character references.  |
| [`EntitiesData`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/EntitiesData.java#L6-L18>) ([L6–18](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/EntitiesData.java.html#L6>)) | Holds packed data that represents Entity name=value pairs. Parsed by Entities, created by BuildEntities. Package-private implementation. |
| [`FormElement`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/FormElement.java#L22-L161>) ([L22–161](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/FormElement.java.html#L22>)) | An HTML Form Element provides ready access to the form fields/controls that are associated with it. It also allows a form to easily be submitted.  |
| [`LeafNode`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/LeafNode.java#L12-L204>) ([L12–204](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/LeafNode.java.html#L12>)) | A node that does not hold any children. E.g.: [TextNode](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/TextNode.java.html#L12>), [DataNode](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/DataNode.java.html#L9>), [Comment](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Comment.java.html#L13>).  |
| [`Node`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L26-L1097>) ([L26–1097](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Node.java.html#L26>)) | The base, abstract Node model. [Element](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L56>), [Document](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Document.java.html#L26>), [Comment](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Comment.java.html#L13>), [TextNode](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/TextNode.java.html#L12>), et al., are instances of Node.  |
| [`NodeInternals`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/NodeInternals.java#L11-L76>) ([L11–76](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/NodeInternals.java.html#L11>)) | Internal hooks used by the parser and cleaner to attach source ranges to nodes and attributes.  |
| [`NodeIterator`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/NodeIterator.java#L17-L122>) ([L17–122](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/NodeIterator.java.html#L17>)) | Iterate through a Node and its tree of descendants, in document order, and returns nodes of the specified type. This iterator supports structural changes to the tree during the traversal, such as [Node#remove()](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Node.java.html#L381>), [Node#replaceWith(Node)](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Node.java.html#L533>), [Node#wrap(String)](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Node.java.html#L460>), etc.  |
| [`NodeUtils`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/NodeUtils.java#L20-L69>) ([L20–69](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/NodeUtils.java.html#L20>)) | Internal helpers for Nodes, to keep the actual node APIs relatively clean. A jsoup internal class, so don't use it as there is no contract API. Package-private implementation. |
| [`Printer`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Printer.java#L14-L256>) ([L14–256](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Printer.java.html#L14>)) | Base Printer Package-private implementation. |
| [`ProcessingInstruction`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/ProcessingInstruction.java#L16-L147>) ([L16–147](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/ProcessingInstruction.java.html#L16>)) | A processing instruction with a target and data, such as `<?marker name="country-options"?>`.  |
| [`Range`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Range.java#L16-L538>) ([L16–538](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Range.java.html#L16>)) | A Range tracks the source offsets where a Node starts or ends. Line and column coordinates are derived from the line map retained during parsing. To track these positions, enable [org.jsoup.parser.Parser#setTrackPosition(boolean)](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L197>) before parsing.  |
| [`TextNode`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/TextNode.java#L12-L120>) ([L12–120](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/TextNode.java.html#L12>)) | A text node.  |
| [`XmlDeclaration`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/XmlDeclaration.java#L12-L91>) ([L12–91](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/XmlDeclaration.java.html#L12>)) | An XML declaration, such as `<?xml version="1.0"?>`, or a markup declaration, such as `<!ELEMENT ...>`. Use [ProcessingInstruction](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/ProcessingInstruction.java.html#L16>) for other `<?target data?>` nodes. Declaration values are available through `#attributes()` and `#attr(String)`.  |

<a id="architecture-2"></a>
## Architecture


<a id="model-relationships-rather-than-a-database-schema"></a>
### Model relationships rather than a database schema

```plantuml
@startuml
abstract class Node
class Element
class Document
class FormElement
abstract class LeafNode
class TextNode
class DataNode
class Attributes
class Attribute
class Tag
class Range
Node <|-- Element
Element <|-- Document
Element <|-- FormElement
Node <|-- LeafNode
LeafNode <|-- TextNode
LeafNode <|-- DataNode
Node "0..1" <-- "0..*" Node : parent / children
Element --> Attributes
Attributes --> Attribute
Element --> Tag
Node --> Range : optional source span
@enduml
```

This is the in-memory entity relationship model. Other leaf-node variants follow the same base relationship. Evidence: [`Node`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L26-L1097>) ([L26–1097](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Node.java.html#L26>)), [`Element`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L56-L2205>) ([L56–2205](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L56>)), [`LeafNode`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/LeafNode.java#L12-L204>) ([L12–204](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/LeafNode.java.html#L12>)), [`Attributes`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Attributes.java#L46-L779>) ([L46–779](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Attributes.java.html#L46>)), [`Range`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Range.java#L16-L538>) ([L16–538](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Range.java.html#L16>)).


<a id="api-2"></a>
## API


<a id="choose-extraction-mutation-or-serialization-deliberately"></a>
### Choose extraction, mutation or serialization deliberately

| Task | Public contract |
|---|---|
| Read normalized visible text | [`Element.text()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1557-L1561>) ([L1557–1561](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L1557>)) — `String text()`; raw `DataNode` content is not visible text. |
| Set literal text | [`Element.text()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1720-L1730>) ([L1720–1730](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L1720>)) — `Element text(String text)`; do not pass it markup expecting element creation. |
| Read inner markup | [`Element.html()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L2032-L2037>) ([L2032–2037](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L2032>)) — `String html()`; excludes the element's own start/end tags. |
| Replace inner markup | [`Element.html()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L2074-L2078>) ([L2074–2078](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L2074>)) — `Element html(String html)`; parses and replaces descendants. |
| Serialize the whole node | [`Node.outerHtml()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L886-L890>) ([L886–890](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Node.java.html#L886>)) — `String outerHtml()`; appendable overload returns its target. |
| Access body content | [`Document.body()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L155-L164>) ([L155–164](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Document.java.html#L155>)) — `Element body()`; recognizes `<body>` or `<frameset>`. |
| Configure serialization | [`Document.outputSettings()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L534-L536>) ([L534–536](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Document.java.html#L534>)) — `OutputSettings outputSettings()`; accessor, not the same-named backing field. |
| Prepare a form submission | [`FormElement.submit()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/FormElement.java#L100-L111>) ([L100–111](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/FormElement.java.html#L100>)) — `Connection submit()`; resolves action and inherits the document's connection/session, but does not execute. |
| Inspect outgoing form fields | [`FormElement.formData()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/FormElement.java#L118-L155>) ([L118–155](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/FormElement.java.html#L118>)) — `List<Connection.KeyVal> formData()`; returned list is a copy. |

[`Node.clone()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L1034-L1057>) ([L1034–1057](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Node.java.html#L1034>)) copies a node and descendants; [`Node.shallowClone()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L1065-L1067>) ([L1065–1067](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Node.java.html#L1065>)) omits descendants. [`NodeIterator`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/NodeIterator.java#L17-L122>) ([L17–122](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/NodeIterator.java.html#L17>)) supports structural changes during document-order traversal. Use attribute APIs rather than assuming an arbitrary `Map` view has identical normalization/source-range behavior.


The [complete org.jsoup.nodes declaration reference](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/api_reference.md#orgjsoupnodes>) includes every extracted public declaration, overload, parameter/return/exception comment and full original Javadoc. The task contracts above are the recommended starting points, not a replacement compatibility definition.

<a id="dependencies-2"></a>
## Dependencies


DOM code depends on parser/tag/fragment behavior, selector/traversal collections, helper validation/W3C conversion/requests, and internal normalization/serialization facilities. Parsing, queries and cleaning all consume or produce these tree objects.


<a id="setup-2"></a>
## Setup


<a id="preserve-input-metadata-only-when-you-need-it"></a>
### Preserve input metadata only when you need it

Enable [`Parser.setTrackPosition()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L197-L200>) ([L197–200](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L197>)) before parsing to obtain [`Node.sourceRange()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L955-L957>) ([L955–957](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Node.java.html#L955>)) and [`Attributes.sourceRange()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Attributes.java#L462-L467>) ([L462–467](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Attributes.java.html#L462>)). A later DOM edit is not a new source-to-output map. HTML parser settings usually normalize names; preserve-case/XML settings and case-sensitive attribute comparisons require deliberate handling.

[`Document.OutputSettings`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L335-L528>) ([L335–528](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Document.java.html#L335>)) controls charset, escape mode, HTML/XML syntax, pretty printing, outline formatting, indentation and maximum padding width. Change these through the document accessor, then serialize. Form action resolution requires a meaningful base URI; review the target/settings before executing a prepared request.


<a id="examples-2"></a>
## Examples


<a id="edit-a-copy-and-compare-inner-versus-outer-markup"></a>
### Edit a copy and compare inner versus outer markup

This complete entry point keeps the original document unchanged, edits a cloned document, wraps the selected paragraph and serializes without pretty printing. The `<article>` literal is markup passed to `wrap`, not lost documentation formatting.

```java
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import org.jsoup.nodes.Element;

public final class EditDocument {
    public static void main(String[] args) {
        Document original = Jsoup.parse("<p>Hello <b>reader</b></p>");
        Document edited = original.clone();
        Element paragraph = edited.expectFirst("p");
        paragraph.attr("class", "message").appendText("!");
        paragraph.wrap("<article class='card'></article>");
        edited.outputSettings().prettyPrint(false);
        System.out.println("Text: " + paragraph.text());
        System.out.println("Inner: " + paragraph.html());
        System.out.println("Outer: " + paragraph.outerHtml());
        System.out.println("Body: " + edited.body().html());
        System.out.println("Original: " + original.body().html());
    }
}
```

Contracts: [`Document.clone()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L285-L291>) ([L285–291](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Document.java.html#L285>)), [`Element.expectFirst()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L611-L619>) ([L611–619](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L611>)), [`Element.attr()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L285-L288>) ([L285–288](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L285>)), [`Element.appendText()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L972-L977>) ([L972–977](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L972>)), [`Element.wrap()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1086-L1089>) ([L1086–1089](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L1086>)), [`Document.outputSettings()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L534-L536>) ([L534–536](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Document.java.html#L534>)), [`Document.OutputSettings.prettyPrint()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L451-L454>) ([L451–454](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Document.java.html#L451>)), [`Document.body()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L155-L164>) ([L155–164](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Document.java.html#L155>)), [`Element.html()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L2032-L2037>) ([L2032–2037](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L2032>)), [`Node.outerHtml()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L886-L890>) ([L886–890](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Node.java.html#L886>)). Collection mutations can also modify this same DOM; see the selector chapter before treating result lists as detached snapshots.


<a id="7-select-elements-and-non-element-nodes"></a>
# 7. Select elements and non-element nodes

<a id="overview-3"></a>
## Overview


<a id="compile-a-query-for-the-result-type-you-need"></a>
### Compile a query for the result type you need

[`Selector`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L272-L483>) ([L272–483](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Selector.java.html#L272>))/[`QueryParser`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/QueryParser.java#L34-L776>) ([L34–776](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/QueryParser.java.html#L34>)) build [`Evaluator`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Evaluator.java#L45-L1240>) ([L45–1240](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Evaluator.java.html#L45>)) trees; [`Collector`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Collector.java#L19-L107>) ([L19–107](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Collector.java.html#L19>)) and internal query operations execute them. [`Elements`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Elements.java#L29-L804>) ([L29–804](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Elements.java.html#L29>)) provides element bulk operations; [`Nodes`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Nodes.java#L29-L345>) ([L29–345](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Nodes.java.html#L29>)) generalizes them to other node types. Visitors/filters offer depth-first traversal when a query is not the right abstraction.

Results reference the tree: collection `set`, `remove` and `replaceAll` operations can mutate the DOM. Query-mode compatibility machinery is internal, and `EvaluatorInternals` is explicitly not supported API.


<a id="component-roles-in-orgjsoupselect"></a>
### Component roles in org.jsoup.select

`org.jsoup.select` contains the following implementation units. Public visibility alone does not establish a supported extension contract.

| Component | Responsibility |
|---|---|
| [`Collector`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Collector.java#L19-L107>) ([L19–107](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Collector.java.html#L19>)) | Collects elements and nodes that match an evaluator.  |
| [`CombiningEvaluator`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/CombiningEvaluator.java#L17-L175>) ([L17–175](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/CombiningEvaluator.java.html#L17>)) | Base combining (and, or) evaluator.  |
| [`Elements`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Elements.java#L29-L804>) ([L29–804](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Elements.java.html#L29>)) | A list of [Element](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L56>)s, with methods that act on every element in the list.  |
| [`Evaluator`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Evaluator.java#L45-L1240>) ([L45–1240](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Evaluator.java.html#L45>)) | An Evaluator tests if an element (or a node) meets the selector's requirements. Obtain an evaluator for a given CSS selector with [css)](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Selector.java.html#L466>). If you are executing the same selector on many elements (or documents), it can be more efficient to compile and reuse an Evaluator than to reparse the selector on each invocation of select().  |
| [`EvaluatorInternals`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/EvaluatorInternals.java#L17-L108>) ([L17–108](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/EvaluatorInternals.java.html#L17>)) | Shared query operations for [Element](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L56>), [Collector](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Collector.java.html#L19>), and [org.jsoup.parser.StreamParser](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/StreamParser.java.html#L59>). Public for access between jsoup packages; not a supported user API. String-query methods report compatibility differences when in check mode.  |
| [`HasEvaluator`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/HasEvaluator.java#L15-L125>) ([L15–125](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/HasEvaluator.java.html#L15>)) | Evaluates the relative selectors inside `:has()`. Package-private implementation. |
| [`LegacyQueryParser`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/LegacyQueryParser.java#L18-L101>) ([L18–101](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/LegacyQueryParser.java.html#L18>)) | Parses attribute selectors in legacy query mode. Scheduled for removal with legacy mode in 1.26.1. Package-private implementation. |
| [`NodeEvaluator`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/NodeEvaluator.java#L13-L140>) ([L13–140](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/NodeEvaluator.java.html#L13>)) | Base implementation for selectors that test non-element nodes. Package-private implementation. |
| [`NodeFilter`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/NodeFilter.java#L25-L69>) ([L25–69](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/NodeFilter.java.html#L25>)) | A controllable Node visitor interface. Execute via `#traverse(Node)`.  |
| [`Nodes`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Nodes.java#L29-L345>) ([L29–345](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Nodes.java.html#L29>)) | A list of [Node](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Node.java.html#L26>) objects, with methods that act on every node in the list.  |
| [`NodeTraversor`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/NodeTraversor.java#L18-L175>) ([L18–175](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/NodeTraversor.java.html#L18>)) | A depth-first node traversor. Use to walk through all nodes under and including the specified root node, in document order. The [int)](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/NodeVisitor.java.html#L50>) and [int)](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/NodeVisitor.java.html#L63>) methods will be called for each node.  |
| [`NodeVisitor`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/NodeVisitor.java#L26-L75>) ([L26–75](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/NodeVisitor.java.html#L26>)) | Node visitor interface, used to walk the DOM and visit each node. Execute via `#traverse(Node)` or [Node#traverse(NodeVisitor)](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Node.java.html#L828>). The traversal is depth-first.  |
| [`QueryCompat`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/QueryCompat.java#L15-L108>) ([L15–108](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/QueryCompat.java.html#L15>)) | Runs queries in Web mode to report compatibility differences, while callers retain legacy results. Scheduled for removal with check mode in 1.26.1. Package-private implementation. |
| [`QueryParser`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/QueryParser.java#L34-L776>) ([L34–776](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/QueryParser.java.html#L34>)) | Parses a CSS selector into an Evaluator tree.  |
| [`Selector`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L272-L483>) ([L272–483](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Selector.java.html#L272>)) | Find elements and nodes using CSS selectors.  |
| [`StructuralEvaluator`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/StructuralEvaluator.java#L16-L291>) ([L16–291](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/StructuralEvaluator.java.html#L16>)) | Base structural evaluator. Package-private implementation. |

<a id="architecture-3"></a>
## Architecture


<a id="separate-query-compilation-from-repeated-matching"></a>
### Separate query compilation from repeated matching

```plantuml
@startuml
actor Caller
participant Selector
participant QueryParser
participant Evaluator
participant Collector
participant "DOM" as D
Caller -> Selector : evaluatorOf(css)
Selector -> QueryParser : parse(css)
QueryParser --> Caller : Evaluator
Caller -> Collector : collect(evaluator, root)
Collector -> D : visit candidates
Collector -> Evaluator : matches(root, candidate)
Collector --> Caller : Elements
@enduml
```

The public element-selection convenience paths reuse this compilation/evaluation structure, with internal fast paths and compatibility checks. Sources: [`Selector.evaluatorOf()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L466-L468>) ([L466–468](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Selector.java.html#L466>)), [`Collector.collect()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Collector.java#L29-L36>) ([L29–36](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Collector.java.html#L29>)), [`Element.select()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L537-L539>) ([L537–539](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L537>)).


<a id="api-3"></a>
## API


<a id="select-by-relationship-value-or-node-kind"></a>
### Select by relationship, value or node kind

| Need | Entry point or query |
|---|---|
| All matching elements | [`Element.select()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L525-L527>) ([L525–527](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L525>)) — `Elements select(String cssQuery)`. |
| First match or absence | [`Element.selectFirst()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L587-L589>) ([L587–589](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L587>)) — nullable `Element`; [`Element.expectFirst()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L611-L619>) ([L611–619](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L611>)) throws if absent. |
| Reuse a query | [`Selector.evaluatorOf()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L466-L468>) ([L466–468](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Selector.java.html#L466>)) — `Evaluator evaluatorOf(String css)`; pass it to [`Element.select()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L537-L539>) ([L537–539](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L537>)). |
| Typed non-element results | [`Element.selectNodes()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L675-L678>) ([L675–678](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L675>)) — `<T extends Node> Nodes<T> selectNodes(String cssQuery, Class<T> type)`. |
| Bulk extraction | [`Elements.eachText()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Elements.java#L255-L262>) ([L255–262](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Elements.java.html#L255>)) / [`Elements.eachAttr()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Elements.java#L112-L119>) ([L112–119](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Elements.java.html#L112>)) — lists of text/attribute strings. |
| Controllable traversal | [`NodeFilter.head()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/NodeFilter.java#L48-L48>) ([L48–48](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/NodeFilter.java.html#L48>)) / [`NodeFilter.tail()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/NodeFilter.java#L57-L59>) ([L57–59](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/NodeFilter.java.html#L57>)) — `FilterResult` chooses continue, skipping, removal or stop. |
| Unconditional visitation | [`NodeVisitor.head()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/NodeVisitor.java#L50-L50>) ([L50–50](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/NodeVisitor.java.html#L50>)) / [`NodeVisitor.tail()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/NodeVisitor.java#L63-L65>) ([L63–65](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/NodeVisitor.java.html#L63>)) — depth-first entry/exit callbacks. |

Examples of supported syntax: `a[href]`, `article > a`, `h1 + p`, `h1 ~ p`, `:is(h1,h2)`, `div:has(> p)`, `a:not(.hidden)`, `li:nth-child(2n+1)`, `p:containsOwn(text)` and `img:matchesAttr(src, regex)`. Node queries add `::text`, `::comment`, `::data`, `::cdata` and `::pi(target)`. See [src/main/java/org/jsoup/select/Selector.java](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L31-L159>) ([L31–159](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Selector.java.html#L31>)) for the full syntax and content filters.

Escape CSS identifiers through [`Selector.escapeCssIdentifier()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L434-L436>) ([L434–436](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Selector.java.html#L434>)) when embedding arbitrary names. Java string literals require their own backslash escaping; regex arguments are not CSS-unescaped. See [src/main/java/org/jsoup/select/Selector.java](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L178-L191>) ([L178–191](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Selector.java.html#L178>)).


The [complete org.jsoup.select declaration reference](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/api_reference.md#orgjsoupselect>) includes every extracted public declaration, overload, parameter/return/exception comment and full original Javadoc. The task contracts above are the recommended starting points, not a replacement compatibility definition.

<a id="dependencies-3"></a>
## Dependencies


Selection depends on DOM nodes, parser token helpers, regex/validation helpers and shared query/case/namespace rules. Incoming callers include DOM convenience methods and streaming parser queries. XPath is a W3C/JAXP integration path, not this CSS parser.


<a id="setup-3"></a>
## Setup


<a id="migrate-query-semantics-without-silently-changing-old-evaluators"></a>
### Migrate query semantics without silently changing old evaluators

The JVM property `jsoup.queryMode` accepts `legacy`, `web` or `check`; this checkout defaults to `legacy` and rejects invalid values ([`QueryMode.current()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/QueryMode.java#L20-L27>) ([L20–27](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/QueryMode.java.html#L20>))). A compiled evaluator captures its behavior when created.

| Behavior | Legacy | Web |
|---|---|---|
| Starting element | Can be returned if it matches | Selection results contain descendants only |
| Relationship scope | Ancestors stop at queried root | Relations may inspect outside it; results stay within it |
| Attribute `~=` | Regex match | Whitespace-separated token match |
| Class/ID case | Classes ignore Unicode case, IDs exact | Exact except ASCII case folding for quirks selectors |
| Tag/attribute names | ASCII case-insensitive | HTML ignores ASCII case; XML/foreign names exact |

For attribute regexes across modes, use `:matchesAttr`. Literal-value flags `i` and `s` control value case, not attribute-name matching. Check mode returns legacy results and reports common string-query differences to standard error; streams, node queries, supplied evaluators and convenience finders do not all receive these checks. It adds extra execution overhead. Source: [src/main/java/org/jsoup/select/Selector.java](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L193-L263>) ([L193–263](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Selector.java.html#L193>)).


<a id="examples-3"></a>
## Examples


<a id="reuse-an-evaluator-and-extract-actionable-comment-nodes"></a>
### Reuse an evaluator and extract actionable comment nodes

This complete entry point demonstrates two result types over the same document. The evaluator selects links; the typed node query returns comments directly rather than their containing elements.

```java
import org.jsoup.Jsoup;
import org.jsoup.nodes.Comment;
import org.jsoup.nodes.Document;
import org.jsoup.select.Evaluator;
import org.jsoup.select.Nodes;
import org.jsoup.select.Selector;

public final class QueryContent {
    public static void main(String[] args) {
        Document document = Jsoup.parse(
            "<main><a href='/guide'>Guide</a><!-- TODO: review --></main>",
            "https://example.com/");
        Evaluator links = Selector.evaluatorOf("main a[href]");
        System.out.println(document.select(links).eachAttr("abs:href"));
        Nodes<Comment> notes = document.selectNodes(
            "::comment:contains(TODO)", Comment.class);
        for (Comment note : notes) {
            System.out.println(note.getData());
        }
    }
}
```

Contracts: [`Selector.evaluatorOf()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L466-L468>) ([L466–468](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Selector.java.html#L466>)), [`Element.select()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L537-L539>) ([L537–539](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L537>)), [`Elements.eachAttr()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Elements.java#L112-L119>) ([L112–119](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Elements.java.html#L112>)), [`Element.selectNodes()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L675-L678>) ([L675–678](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L675>)), [`Comment.getData()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Comment.java#L30-L32>) ([L30–32](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Comment.java.html#L30>)). If instead you want containers with TODO comments, use an element query such as `div:has(> ::comment:contains(TODO))`.


<a id="8-clean-untrusted-html-before-storage-or-display"></a>
# 8. Clean untrusted HTML before storage or display

<a id="overview-4"></a>
## Overview


<a id="treat-the-safelist-as-your-allowed-content-policy"></a>
### Treat the safelist as your allowed-content policy

[`Safelist`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Safelist.java#L73-L695>) ([L73–695](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Safelist.java.html#L73>)) specifies allowed tags, attributes, enforced attributes and URL protocols. [`Cleaner`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L43-L247>) ([L43–247](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Cleaner.java.html#L43>)) walks a parsed body and copies accepted content into a new document. This policy-based normalization is separate from extracting text and is not a promise to make arbitrary application trust-boundary mistakes safe.

Start from `none`, `simpleText`, `basic`, `basicWithImages` or `relaxed`, then review any added tags/attributes/protocols. A broad custom safelist is a security-policy change, not merely a formatting preference.


<a id="component-roles-in-orgjsoupsafety"></a>
### Component roles in org.jsoup.safety

`org.jsoup.safety` contains the following implementation units. Public visibility alone does not establish a supported extension contract.

| Component | Responsibility |
|---|---|
| [`Cleaner`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L43-L247>) ([L43–247](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Cleaner.java.html#L43>)) | The [Safelist](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Safelist.java.html#L73>)-based HTML cleaner. Use to ensure that end-user provided HTML contains only the elements and attributes that you are expecting; no junk, and no cross-site scripting attacks!  |
| [`Safelist`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Safelist.java#L73-L695>) ([L73–695](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Safelist.java.html#L73>)) | Safelists define what HTML (elements and attributes) to allow through a [Cleaner](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Cleaner.java.html#L43>). Everything else is removed.  |

<a id="architecture-4"></a>
## Architecture


<a id="copy-accepted-content-instead-of-editing-the-original-in-place"></a>
### Copy accepted content instead of editing the original in place

```plantuml
@startuml
actor Application
participant Jsoup
participant Parser
participant Cleaner
participant Safelist
participant "clean Document" as D
Application -> Jsoup : clean(body, baseUri, policy)
Jsoup -> Parser : parseBodyFragment
Jsoup -> Cleaner : clean(dirty)
Cleaner -> D : create shell
loop source body nodes
  Cleaner -> Safelist : allowed tag / attribute / protocol?
  Cleaner -> D : copy accepted content, enforce attributes
end
Cleaner --> Jsoup : new clean Document
Jsoup --> Application : clean body HTML
@enduml
```

Discarding an element wrapper does not automatically discard all descendant text. Script/style data nodes have a safe-parent condition; comments/declarations are not ordinary retained text. Sources: [`Cleaner.clean()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L62-L70>) ([L62–70](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Cleaner.java.html#L62>)) and [src/main/java/org/jsoup/safety/Cleaner.java](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L138-L234>) ([L138–234](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Cleaner.java.html#L138>)).


<a id="api-4"></a>
## API


<a id="normalize-even-when-validation-succeeds"></a>
### Normalize even when validation succeeds

| Task | Signature and outcome |
|---|---|
| Clean a fragment | [`Jsoup.clean()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L346-L355>) ([L346–355](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Jsoup.java.html#L346>)) — `String clean(String bodyHtml, String baseUri, Safelist safelist)`; returns serialized body HTML. |
| Clean to a document | [`Cleaner.clean()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L62-L70>) ([L62–70](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Cleaner.java.html#L62>)) — `Document clean(Document dirtyDocument)`; original is not modified; output settings are cloned. |
| Validate a document body | [`Cleaner.isValid()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L94-L101>) ([L94–101](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Cleaner.java.html#L94>)) — boolean result; it is not the normalized output. |
| Validate body markup | [`Cleaner.isValidBodyHtml()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L124-L133>) ([L124–133](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Cleaner.java.html#L124>)) — boolean result also accounts for parsing errors. |
| Extend policy | [`Safelist.addTags()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Safelist.java#L254-L264>) ([L254–264](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Safelist.java.html#L254>)), [`Safelist.addAttributes()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Safelist.java#L303-L318>) ([L303–318](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Safelist.java.html#L303>)), [`Safelist.addProtocols()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Safelist.java#L455-L471>) ([L455–471](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Safelist.java.html#L455>)), [`Safelist.addEnforcedAttribute()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Safelist.java#L379-L392>) ([L379–392](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Safelist.java.html#L379>)) — configure accepted names, URL schemes and mandatory values. |
| Preserve relative URLs | [`Safelist.preserveRelativeLinks()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Safelist.java#L426-L429>) ([L426–429](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Safelist.java.html#L426>)) — does not turn off protocol checks. |

The implementation copies body content rather than arbitrary document/head structures. Use the concrete cleaner contract when deciding whether it suits a full-document workflow ([`Cleaner.clean()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L62-L70>) ([L62–70](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Cleaner.java.html#L62>))). Even no-tags output is still escaped HTML; obtain plain text from the clean document when that is the required representation.


The [complete org.jsoup.safety declaration reference](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/api_reference.md#orgjsoupsafety>) includes every extracted public declaration, overload, parameter/return/exception comment and full original Javadoc. The task contracts above are the recommended starting points, not a replacement compatibility definition.

<a id="dependencies-4"></a>
## Dependencies


Cleaning uses DOM/attributes/ranges, parser diagnostics, validation and node visitation. The facade and application code are incoming callers. No separate sanitizer server or third-party HTML sanitizer is configured.


<a id="setup-4"></a>
## Setup


<a id="freeze-policy-before-concurrent-reuse"></a>
### Freeze policy before concurrent reuse

A cleaner retains the supplied safelist directly; later policy mutations affect later cleaning calls. Configure it before sharing; use the safelist copy constructor for a variant. The cleaner may then be reused across documents and concurrent threads with stable configuration ([`Cleaner`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L43-L247>) ([L43–247](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Cleaner.java.html#L43>))).

Always store or render the normalized result even if validation returns true, so enforced attributes and parser normalization are applied. Supply a meaningful base URI when relative-link resolution matters.


<a id="examples-4"></a>
## Examples


<a id="return-both-validation-feedback-and-the-normalized-value"></a>
### Return both validation feedback and the normalized value

This complete class separates user feedback from the value that may be persisted or displayed. It keeps the original only as input, makes normalization unconditional and distinguishes cleaned HTML from text.

```java
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import org.jsoup.safety.Cleaner;
import org.jsoup.safety.Safelist;

public final class NormalizeUserHtml {
    public static void main(String[] args) {
        String input = "<p>Hello <b>friend</b><script>alert(1)</script></p>";
        Document dirty = Jsoup.parseBodyFragment(input, "https://example.com/");
        Cleaner cleaner = new Cleaner(Safelist.basic());
        boolean acceptedWithoutRemoval = cleaner.isValid(dirty);
        Document normalized = cleaner.clean(dirty);
        String valueToStore = normalized.body().html();
        System.out.println("Validation feedback: " + acceptedWithoutRemoval);
        System.out.println("HTML to store: " + valueToStore);
        System.out.println("Plain text: " + normalized.text());
    }
}
```

Contracts: [`Jsoup.parseBodyFragment()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L296-L298>) ([L296–298](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Jsoup.java.html#L296>)), [`Safelist.basic()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Safelist.java#L134-L152>) ([L134–152](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Safelist.java.html#L134>)), [`Cleaner.isValid()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L94-L101>) ([L94–101](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Cleaner.java.html#L94>)), [`Cleaner.clean()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L62-L70>) ([L62–70](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Cleaner.java.html#L62>)), [`Document.body()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Document.java#L155-L164>) ([L155–164](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Document.java.html#L155>)), [`Element.html()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L2032-L2037>) ([L2032–2037](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L2032>)), [`Element.text()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1557-L1561>) ([L1557–1561](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L1557>)). Do not replace `valueToStore` with `input` after validation.


<a id="9-fetch-decode-and-integrate-with-external-apis"></a>
# 9. Fetch decode and integrate with external APIs

<a id="overview-5"></a>
## Overview


<a id="keep-transport-and-application-policy-separate"></a>
### Keep transport and application policy separate

[`HttpConnection`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/HttpConnection.java#L59-L1473>) ([L59–1473](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/HttpConnection.java.html#L59>)) implements session settings, requests, responses and parsing. Dispatch/executor helpers choose the JDK transport; Java 11 overlay classes add HTTP/2-capable client execution and request authentication. [`DataUtil`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/DataUtil.java#L45-L426>) ([L45–426](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/DataUtil.java.html#L45>)) decodes byte/file input, while URL/cookie/authentication support handles request details.

[`W3CDom`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L55-L609>) ([L55–609](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/W3CDom.java.html#L55>)) bridges to W3C DOM/JAXP XPath. [`Regex`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/Regex.java#L19-L119>) ([L19–119](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/Regex.java.html#L19>)) selects JDK or optional RE2/J regex. [`Validate`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/Validate.java#L8-L208>) ([L8–208](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/Validate.java.html#L8>))/[`ValidationException`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/ValidationException.java#L9-L34>) ([L9–34](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/ValidationException.java.html#L9>)) enforce input expectations. These are integration mechanisms, not remote endpoints exposed by jsoup.


<a id="component-roles-in-orgjsouphelper"></a>
### Component roles in org.jsoup.helper

`org.jsoup.helper` contains the following implementation units. Public visibility alone does not establish a supported extension contract.

| Component | Responsibility |
|---|---|
| [`AuthenticationHandler`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/AuthenticationHandler.java#L14-L90>) ([L14–90](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/AuthenticationHandler.java.html#L14>)) | Handles per request Authenticator-based authentication. Loads the class `org.jsoup.helper.RequestAuthHandler` if per-request Authenticators are supported (Java 9+), or installs a system-wide Authenticator that delegates to a request ThreadLocal. Package-private implementation. |
| [`CookieUtil`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/CookieUtil.java#L27-L120>) ([L27–120](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/CookieUtil.java.html#L27>)) | Helper functions to support the Cookie Manager / Cookie Storage in HttpConnection. Package-private implementation. |
| [`DataUtil`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/DataUtil.java#L45-L426>) ([L45–426](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/DataUtil.java.html#L45>)) | Internal static utilities for handling data.  |
| [`HttpConnection`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/HttpConnection.java#L59-L1473>) ([L59–1473](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/HttpConnection.java.html#L59>)) | Implementation of [Connection](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L47>).  |
| [`Re2jRegex`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/Re2jRegex.java#L6-L53>) ([L6–53](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/Re2jRegex.java.html#L6>)) | re2j-backed Regex implementation; must only be touched when re2j is on the classpath. Package-private implementation. |
| [`Regex`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/Regex.java#L19-L119>) ([L19–119](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/Regex.java.html#L19>)) | A regular expression abstraction. Allows jsoup to optionally use the re2j regular expression engine (linear time) instead of the JDK's backtracking regex implementation.  |
| [`RequestAuthenticator`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/RequestAuthenticator.java#L14-L92>) ([L14–92](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/RequestAuthenticator.java.html#L14>)) | A `RequestAuthenticator` is used in [Connection](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L47>) to authenticate if required to proxies and web servers. See [Connection#auth(RequestAuthenticator)](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L451>).  |
| [`RequestDispatch`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/RequestDispatch.java#L17-L52>) ([L17–52](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/RequestDispatch.java.html#L17>)) | Handles requests using either HttpClient (available in JVM 11+) or HttpURLConnection. During initialization, the HttpClientExecutor class is used if it can be instantiated, unless the system property [SharedConstants#UseHttpClient](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/SharedConstants.java.html#L22>) is explicitly set to `false`. Package-private implementation. |
| [`RequestExecutor`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/RequestExecutor.java#L14-L28>) ([L14–28](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/RequestExecutor.java.html#L14>)) | A shim interface to support both HttpURLConnection and HttpClient implementations, in a multi-version jar. Package-private implementation. |
| [`UrlBuilder`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/UrlBuilder.java#L23-L114>) ([L23–114](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/UrlBuilder.java.html#L23>)) | A utility class to normalize input URLs. jsoup internal; API subject to change. Package-private implementation. |
| [`UrlConnectionExecutor`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/UrlConnectionExecutor.java#L22-L130>) ([L22–130](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/UrlConnectionExecutor.java.html#L22>)) | Execute HTTP requests using the HttpURLConnection implementation. The HttpClient is used by default if available; set system property `jsoup.useHttpClient` to `false` to explicitly prefer the HttpUrlConnection. Package-private implementation. |
| [`Validate`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/Validate.java#L8-L208>) ([L8–208](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/Validate.java.html#L8>)) | Validators to check that method arguments meet expectations.  |
| [`ValidationException`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/ValidationException.java#L9-L34>) ([L9–34](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/ValidationException.java.html#L9>)) | Validation exceptions, as thrown by the methods in [Validate](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/Validate.java.html#L8>).  |
| [`W3CDom`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L55-L609>) ([L55–609](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/W3CDom.java.html#L55>)) | Helper class to transform a [org.jsoup.nodes.Document](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Document.java.html#L26>) to a [org.w3c.dom.Document](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Document.java.html#L26>), for integration with toolsets that use the W3C DOM.  |
| [`HttpClientExecutor`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java11/org/jsoup/helper/HttpClientExecutor.java#L34-L241>) ([L34–241](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java11/org/jsoup/helper/HttpClientExecutor.java.html#L34>)) | Executes requests using the HttpClient, for http/2 support. Enabled by default when available. To disable, set property `jsoup.useHttpClient` to `false`. Package-private implementation. |
| [`RequestAuthHandler`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java11/org/jsoup/helper/RequestAuthHandler.java#L9-L35>) ([L9–35](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java11/org/jsoup/helper/RequestAuthHandler.java.html#L9>)) | A per-request authentication shim, used in Java 9+. Package-private implementation. |

<a id="architecture-5"></a>
## Architecture


<a id="follow-a-request-into-the-parser"></a>
### Follow a request into the parser

```plantuml
@startuml
actor Caller
participant HttpConnection
participant RequestDispatch
participant "selected RequestExecutor" as E
participant DataUtil
participant Parser
Caller -> HttpConnection : execute()
HttpConnection -> RequestDispatch : choose transport
RequestDispatch --> HttpConnection : HttpClientExecutor / UrlConnectionExecutor
HttpConnection -> E : execute request
E --> HttpConnection : response + input
Caller -> HttpConnection : response.parse()
HttpConnection -> DataUtil : decode input
DataUtil -> Parser : character input
Parser --> Caller : Document
@enduml
```

[`RequestDispatch`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/RequestDispatch.java#L17-L52>) ([L17–52](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/RequestDispatch.java.html#L17>)) prefers the available/enabled Java 11 client. Explicit disabling, a custom SSL socket factory or a SOCKS proxy selects URLConnection; reflective client construction failure also falls back. The two transports are alternatives in one library, not separate services.


<a id="api-5"></a>
## API


<a id="choose-a-response-consumption-mode-before-reading"></a>
### Choose a response consumption mode before reading

| Task | Contract and lifetime |
|---|---|
| Keep session state | [`Connection.newRequest()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L96-L98>) ([L96–98](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L96>)) — `Connection newRequest(String url)`; makes an independent request with common settings/cookies. |
| Inspect/fetch | [`Connection.execute()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L486-L486>) ([L486–486](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L486>)) — returns `Response`; status and content-type errors remain distinct I/O failures. |
| Parse once | [`Connection.Response.parse()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L952-L952>) ([L952–952](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L952>)) — `Document parse() throws IOException`. |
| Read repeatedly | [`Connection.Response.readFully()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L1004-L1006>) ([L1004–1006](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L1004>)) — buffers the body; returns response; use before repeated parsing/access. |
| Stream raw content | [`Connection.Response.bodyStream()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L1030-L1030>) ([L1030–1030](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L1030>)) — `BufferedInputStream bodyStream()`; caller closes it, other body-consumption methods generally cannot be mixed. |
| Parse incrementally | [`Connection.Response.streamParser()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L1037-L1039>) ([L1037–1039](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L1037>)) — prepares `StreamParser`, declares `IOException`. |
| Detect incomplete content | [`Connection.Response.isTruncated()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L1015-L1017>) ([L1015–1017](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L1015>)) — authoritative after consuming body through the limit/end, otherwise false is provisional. |
| Plug in authentication | [`RequestAuthenticator.authenticate()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/RequestAuthenticator.java#L23-L24>) ([L23–24](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/RequestAuthenticator.java.html#L23>)) — `PasswordAuthentication authenticate(Context auth)`; nullable credentials. |
| Report progress | [`Progress.onProgress()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Progress.java#L17-L17>) ([L17–17](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Progress.java.html#L17>)) — processed/total/percent plus response context. |
| Convert and query W3C DOM | [`W3CDom.fromJsoup()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L187-L190>) ([L187–190](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/W3CDom.java.html#L187>)) returns W3C `Document`; [`W3CDom.selectXpath()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L264-L266>) ([L264–266](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/W3CDom.java.html#L264>)) returns `NodeList`; [`W3CDom.sourceNodes()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L303-L316>) ([L303–316](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/W3CDom.java.html#L303>)) maps back to source nodes. |

Choose [`Connection.requestBody()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L308-L308>) ([L308–308](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L308>)) for a string body or [`Connection.requestBodyStream()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L328-L330>) ([L328–330](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L328>)) for stream-backed request content. File-upload data uses the dedicated `data` overloads; avoid conflating form fields with a raw body.


The [complete org.jsoup.helper declaration reference](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/api_reference.md#orgjsouphelper>) includes every extracted public declaration, overload, parameter/return/exception comment and full original Javadoc. The task contracts above are the recommended starting points, not a replacement compatibility definition.

<a id="dependencies-5"></a>
## Dependencies


Uses core connection/progress contracts, DOM/parser packages, internal streams/strings and JDK HTTP/network/TLS/cookie/charset/XML APIs. RE2/J is optional; JSpecify annotates contracts. Incoming calls come from facade, document/form helpers and applications.

[`W3CDom.XPathFactoryProperty`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L65-L65>) ([L65–65](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/W3CDom.java.html#L65>)) names the JAXP XPath factory property. Authentication, cookie stores, progress handlers, parsers and TLS context are programmatic integration boundaries—not classpath plugin registries.


<a id="setup-5"></a>
## Setup


<a id="bound-requests-and-understand-engine-selection"></a>
### Bound requests and understand engine selection

The request constructor defaults to a 30,000 ms timeout, 2 MiB maximum body, GET, redirect following, gzip acceptance, HTML parsing and an in-memory cookie manager. Copies retain settings/cookie manager but not request data/body, and use a copied parser instance. [src/main/java/org/jsoup/helper/HttpConnection.java](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/HttpConnection.java#L635-L667>) ([L635–667](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/HttpConnection.java.html#L635>))

* `jsoup.useHttpClient=false`: JVM system property forcing URLConnection; otherwise use the Java 11 client when available ([`RequestDispatch`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/RequestDispatch.java#L17-L52>) ([L17–52](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/RequestDispatch.java.html#L17>))).
* `jsoup.useRe2j=false`: JVM system property selecting JDK regex even when optional RE2/J is accessible. Without RE2/J, JDK regex is used automatically ([`Regex`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/Regex.java#L19-L119>) ([L19–119](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/Regex.java.html#L19>))).
* Timeout and body size are request settings. Zero means no timeout/unlimited size respectively; do not turn off bounds merely to conceal incomplete downloads ([`HttpConnection.Request.timeout()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/HttpConnection.java#L691-L696>) ([L691–696](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/HttpConnection.java.html#L691>)), [`HttpConnection.Request.maxBodySize()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/HttpConnection.java#L703-L708>) ([L703–708](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/HttpConnection.java.html#L703>))).

These are not environment variables. A size-limited parse may return a truncated document; check the response's truncation flag after consuming it.


<a id="examples-5"></a>
## Examples


<a id="reuse-a-session-but-fail-explicitly-on-truncated-content"></a>
### Reuse a session but fail explicitly on truncated content

This complete command-line class requires one intended HTTP(S) URL. It prepares a fresh request, buffers the response, checks whether the configured maximum omitted content and only then parses. It makes a real network request if executed.

```java
import java.io.IOException;
import org.jsoup.Connection;
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;

public final class FetchTitle {
    public static void main(String[] args) throws IOException {
        if (args.length != 1) {
            throw new IllegalArgumentException("Usage: FetchTitle <http-or-https-url>");
        }
        Connection session = Jsoup.newSession()
            .timeout(10_000).maxBodySize(1_000_000);
        Connection.Response response = session.newRequest(args[0]).execute();
        response.readFully();
        if (response.isTruncated()) {
            throw new IOException("Response exceeded the configured body limit");
        }
        Document document = response.parse();
        System.out.println(response.statusCode() + ": " + document.title());
    }
}
```

Contracts: [`Jsoup.newSession()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Jsoup.java#L121-L123>) ([L121–123](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Jsoup.java.html#L121>)), [`Connection.timeout()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L160-L160>) ([L160–160](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L160>)), [`Connection.maxBodySize()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L171-L171>) ([L171–171](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L171>)), [`Connection.newRequest()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L96-L98>) ([L96–98](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L96>)), [`Connection.execute()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L486-L486>) ([L486–486](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L486>)), [`Connection.Response.readFully()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L1004-L1006>) ([L1004–1006](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L1004>)), [`Connection.Response.isTruncated()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L1015-L1017>) ([L1015–1017](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L1015>)), [`Connection.Response.parse()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L952-L952>) ([L952–952](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L952>)). Buffering enables repeat access but uses memory; for large downloads choose a streaming path instead.

<a id="convert-local-content-for-namespace-simple-xpath-consumers"></a>
### Convert local content for namespace-simple XPath consumers

This complete entry point disables namespace-aware conversion for an unprefixed XPath expression. With namespace-aware conversion, choose an expression suited to the resulting namespace structure.

```java
import org.jsoup.Jsoup;
import org.jsoup.helper.W3CDom;
import org.w3c.dom.NodeList;

public final class ConvertForXPath {
    public static void main(String[] args) {
        W3CDom bridge = new W3CDom().namespaceAware(false);
        org.w3c.dom.Document document =
            bridge.fromJsoup(Jsoup.parse("<p>first</p><p>second</p>"));
        NodeList matches = bridge.selectXpath("//p", document);
        System.out.println(matches.getLength());
    }
}
```

Contracts: [`W3CDom.namespaceAware()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L91-L95>) ([L91–95](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/W3CDom.java.html#L91>)), [`W3CDom.fromJsoup()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L187-L190>) ([L187–190](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/W3CDom.java.html#L187>)), [`W3CDom.selectXpath()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/W3CDom.java#L264-L266>) ([L264–266](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/W3CDom.java.html#L264>)). For direct source-element XPath results, [`Element.selectXpath()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L789-L791>) ([L789–791](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L789>)) is the higher-level alternative.


<a id="10-maintain-internal-stream-string-and-query-support"></a>
# 10. Maintain internal stream string and query support

<a id="overview-6"></a>
## Overview


<a id="treat-internal-public-types-as-cross-package-plumbing"></a>
### Treat internal public types as cross-package plumbing

`org.jsoup.internal` holds shared algorithms, not a supported application utility library. Public types include stream limits/decoding, pooled temporary buffers, string/name normalization, line/namespace state, query-mode/case matching, appendable error adaptation and shared constants.

These helpers are needed by multiple packages, which explains their visibility. Maven excludes internal APIs from compatibility enforcement; do not build consumer extensions against them.


<a id="component-roles-in-orgjsoupinternal"></a>
### Component roles in org.jsoup.internal

`org.jsoup.internal` contains the following implementation units. Public visibility alone does not establish a supported extension contract.

| Component | Responsibility |
|---|---|
| [`ControllableInputStream`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/ControllableInputStream.java#L21-L322>) ([L21–322](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/ControllableInputStream.java.html#L21>)) | Controls input size, timeout and progress while buffering incoming bytes.  |
| [`CssMatching`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/CssMatching.java#L21-L252>) ([L21–252](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/CssMatching.java.html#L21>)) | Shares CSS matching rules between selectors and class checks. Public for access between jsoup packages; not a supported user API.  |
| [`LegacyMatching`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/LegacyMatching.java#L18-L102>) ([L18–102](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/LegacyMatching.java.html#L18>)) | Legacy class and attribute matching, with helpers for parsing and formatting attribute selectors. Public for access between jsoup packages; not a supported user API. Scheduled for removal with legacy query mode in 1.26.1.  |
| [`LineMap`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/LineMap.java#L8-L79>) ([L8–79](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/LineMap.java.html#L8>)) | Maps source offsets to line and column coordinates. Jsoup internal; API subject to change.  |
| [`NamespaceBindings`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/NamespaceBindings.java#L11-L103>) ([L11–103](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/NamespaceBindings.java.html#L11>)) | Tracks namespace prefix bindings across nested element scopes. Jsoup internal; API subject to change.  |
| [`Normalizer`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/Normalizer.java#L14-L49>) ([L14–49](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/Normalizer.java.html#L14>)) | Util methods for normalizing strings. Jsoup internal use only, please don't depend on this API.  |
| [`QueryMode`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/QueryMode.java#L9-L28>) ([L9–28](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/QueryMode.java.html#L9>)) | Selects query behavior during migration to Web DOM semantics. Defaults to Legacy in 1.24.1 and Web in 1.25.1. Shall be removed in 1.26.1, when only Web behavior remains. Public for access between jsoup packages; not a supported user API.  |
| [`QuietAppendable`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/QuietAppendable.java#L11-L92>) ([L11–92](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/QuietAppendable.java.html#L11>)) | A jsoup internal class to wrap an Appendable and throw IOExceptions as SerializationExceptions.  |
| [`SharedConstants`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/SharedConstants.java#L7-L27>) ([L7–27](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/SharedConstants.java.html#L7>)) | jsoup constants used between packages. Do not use as they may change without warning. Users will not be able to see this package when modules are enabled.  |
| [`SimpleBufferedInput`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/SimpleBufferedInput.java#L17-L204>) ([L17–204](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/SimpleBufferedInput.java.html#L17>)) | A simple implementation of a buffered input stream, in which we can control the byte[] buffer to recycle it. Not safe for use between threads; no sync or locks. The buffer is borrowed on initial demand in fill. Package-private implementation. |
| [`SimpleStreamReader`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/SimpleStreamReader.java#L21-L98>) ([L21–98](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/SimpleStreamReader.java.html#L21>)) | A simple decoding InputStreamReader that recycles internal buffers.  |
| [`SoftPool`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/SoftPool.java#L15-L66>) ([L15–66](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/SoftPool.java.html#L15>)) | A SoftPool is a ThreadLocal that holds a SoftReference to a pool of initializable objects. This allows us to reuse expensive objects (buffers, etc.) between invocations (the ThreadLocal), but also for those objects to be reaped if they are no longer in use.  |
| [`StringUtil`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/StringUtil.java#L19-L455>) ([L19–455](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/StringUtil.java.html#L19>)) | A minimal String utility class. Designed for **internal** jsoup use only - the API and outcome may change without notice.  |

<a id="architecture-6"></a>
## Architecture


<a id="see-which-consumer-owns-each-internal-concern"></a>
### See which consumer owns each internal concern

```plantuml
@startuml
component "HTTP / DataUtil" as H
component "Parser / nodes" as P
component "Selection" as S
component "ControllableInputStream / SimpleStreamReader" as I
component "SoftPool" as B
component "Normalizer / StringUtil / LineMap / NamespaceBindings" as N
component "QueryMode / CssMatching / LegacyMatching" as Q
H --> I
I --> B
P --> N
S --> Q
@enduml
```

The arrows group actual consuming responsibilities; byte decoding is mediated through data utilities. See [`ControllableInputStream`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/ControllableInputStream.java#L21-L322>) ([L21–322](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/ControllableInputStream.java.html#L21>)), [`SimpleStreamReader`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/SimpleStreamReader.java#L21-L98>) ([L21–98](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/SimpleStreamReader.java.html#L21>)), [`SoftPool`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/SoftPool.java#L15-L66>) ([L15–66](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/SoftPool.java.html#L15>)), [`LineMap`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/LineMap.java#L8-L79>) ([L8–79](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/LineMap.java.html#L8>)), [`NamespaceBindings`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/NamespaceBindings.java#L11-L103>) ([L11–103](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/NamespaceBindings.java.html#L11>)), [`CssMatching`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/CssMatching.java#L21-L252>) ([L21–252](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/CssMatching.java.html#L21>)).


<a id="api-6"></a>
## API


<a id="prefer-stable-configuration-entry-points-over-internal-calls"></a>
### Prefer stable configuration entry points over internal calls

| Internal concern | Application-facing alternative |
|---|---|
| Byte limits / timeout | [`Connection.maxBodySize()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L171-L171>) ([L171–171](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L171>)) and [`Connection.timeout()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L160-L160>) ([L160–160](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L160>)) rather than constructing internal wrappers. |
| Case and tag normalization | [`Parser.settings()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L207-L210>) ([L207–210](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L207>)) / [`ParseSettings`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/ParseSettings.java#L13-L84>) ([L13–84](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/ParseSettings.java.html#L13>)) rather than calling `Normalizer`. |
| Source offsets | [`Parser.setTrackPosition()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L197-L200>) ([L197–200](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L197>)) and [`Node.sourceRange()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L955-L957>) ([L955–957](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Node.java.html#L955>)) rather than directly managing `LineMap`. |
| Query behavior | The documented `jsoup.queryMode` property plus freshly compiled [`Evaluator`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Evaluator.java#L45-L1240>) ([L45–1240](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Evaluator.java.html#L45>)) objects. |
| Output failures | Handle [`SerializationException`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/SerializationException.java#L7-L48>) ([L7–48](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/SerializationException.java.html#L7>)) instead of depending on `QuietAppendable`. |

The complete public declarations are retained in the appendix for maintainers, but they are not recommended consumer entry points. Compatibility exclusion: [pom.xml](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L332-L341>) ([L332–341](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/pom.xml.html#L332>)).


The [complete org.jsoup.internal declaration reference](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/api_reference.md#orgjsoupinternal>) includes every extracted public declaration, overload, parameter/return/exception comment and full original Javadoc. The task contracts above are the recommended starting points, not a replacement compatibility definition.

<a id="dependencies-6"></a>
## Dependencies


Uses JDK I/O/charset buffers, references/thread locals, strings and collections, with core/parser/select callbacks where necessary. Incoming dependencies span HTTP/data helpers, parser, DOM and queries. No external service or persistent cache is represented by these utilities.


<a id="setup-6"></a>
## Setup


<a id="recycle-temporary-state-without-sharing-unsafe-buffers"></a>
### Recycle temporary state without sharing unsafe buffers

[`SoftPool`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/SoftPool.java#L15-L66>) ([L15–66](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/SoftPool.java.html#L15>)) uses thread-local soft-referenced pools and is intended for static storage/reuse of temporary objects. [`SimpleBufferedInput`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/SimpleBufferedInput.java#L17-L204>) ([L17–204](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/SimpleBufferedInput.java.html#L17>)) explicitly avoids synchronization and is not safe to share between threads. [`SimpleStreamReader`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/SimpleStreamReader.java#L21-L98>) ([L21–98](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/SimpleStreamReader.java.html#L21>)) borrows/returns shared buffer-pool storage and closes its underlying input on close.

[`SharedConstants`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/SharedConstants.java#L7-L27>) ([L7–27](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/SharedConstants.java.html#L7>)) holds the three documented JVM property names and implementation keys. There is no supported environment-variable setup for this package.


<a id="examples-6"></a>
## Examples


<a id="change-query-behavior-through-its-documented-switch"></a>
### Change query behavior through its documented switch

Use the complete selector consumer in [the query example](#reuse-an-evaluator-and-extract-actionable-comment-nodes), setting `jsoup.queryMode` before constructing the evaluator. Do not import an internal enum to configure a consumer:

```bash
java -Djsoup.queryMode=web -cp "<consumer-and-jsoup-classpath>" QueryContent
```

Replace the placeholder classpath with your project's compiled consumer and jsoup jar paths using the platform's classpath separator. [`QueryMode.current()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/QueryMode.java#L20-L27>) ([L20–27](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/QueryMode.java.html#L20>)) recognizes the property, and [`Evaluator`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Evaluator.java#L45-L1240>) ([L45–1240](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Evaluator.java.html#L45>)) captures the chosen behavior at construction. This launch pattern avoids introducing a second concurrent programmatic configuration writer.


<a id="11-run-the-bundled-example-applications"></a>
# 11. Run the bundled example applications

<a id="overview-7"></a>
## Overview


<a id="choose-a-demonstration-rather-than-a-production-crawler"></a>
### Choose a demonstration rather than a production crawler

[`HtmlToPlainText`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/HtmlToPlainText.java#L29-L153>) ([L29–153](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/examples/HtmlToPlainText.java.html#L29>)) converts fetched HTML to lightly formatted plain text; [`ListLinks`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/ListLinks.java#L18-L60>) ([L18–60](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/examples/ListLinks.java.html#L18>)) reports links/media/import references; [`Wikipedia`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/Wikipedia.java#L16-L30>) ([L16–30](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/examples/Wikipedia.java.html#L16>)) fetches Wikipedia and selects linked news headlines. These are standalone examples, not browser execution, a scheduler or a service framework.

The default production jar excludes examples. The `examples` classifier includes library/example classes and names `HtmlToPlainText` as its manifest main class. [pom.xml](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L199-L248>) ([L199–248](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/pom.xml.html#L199>))


<a id="component-roles-in-orgjsoupexamples"></a>
### Component roles in org.jsoup.examples

`org.jsoup.examples` contains the following implementation units. Public visibility alone does not establish a supported extension contract.

| Component | Responsibility |
|---|---|
| [`HtmlToPlainText`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/HtmlToPlainText.java#L29-L153>) ([L29–153](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/examples/HtmlToPlainText.java.html#L29>)) | HTML to plain-text. This example program demonstrates the use of jsoup to convert HTML input to lightly-formatted plain-text. That is divergent from the general goal of jsoup's .text() methods, which is to get clean data from a scrape.  |
| [`ListLinks`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/ListLinks.java#L18-L60>) ([L18–60](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/examples/ListLinks.java.html#L18>)) | Example program to list links from a URL.  |
| [`Wikipedia`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/Wikipedia.java#L16-L30>) ([L16–30](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/examples/Wikipedia.java.html#L16>)) | A simple example, used on the jsoup website.  |

<a id="architecture-7"></a>
## Architecture


<a id="follow-url-arguments-through-fetch-and-traversal"></a>
### Follow URL arguments through fetch and traversal

```plantuml
@startuml
actor User
participant "Example main" as E
participant Jsoup
participant "Document" as D
participant "Selector / NodeVisitor" as Q
User -> E : command-line arguments
E -> Jsoup : fetch URL
Jsoup --> E : Document
E -> Q : select / traverse D
Q -> D : read content
E --> User : console output
@enduml
```

Per-program behavior is defined by [`HtmlToPlainText.main()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/HtmlToPlainText.java#L33-L55>) ([L33–55](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/examples/HtmlToPlainText.java.html#L33>)), [`ListLinks.main()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/ListLinks.java#L19-L48>) ([L19–48](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/examples/ListLinks.java.html#L19>)) and [`Wikipedia.main()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/Wikipedia.java#L17-L25>) ([L17–25](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/examples/Wikipedia.java.html#L17>)).


<a id="api-7"></a>
## API


<a id="locate-entry-points-and-reusable-formatting-behavior"></a>
### Locate entry points and reusable formatting behavior

* [`ListLinks.main()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/ListLinks.java#L19-L48>) ([L19–48](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/examples/ListLinks.java.html#L19>)) accepts one URL, fetches it and prints selected media/import/link information.
* [`HtmlToPlainText.main()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/HtmlToPlainText.java#L33-L55>) ([L33–55](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/examples/HtmlToPlainText.java.html#L33>)) accepts a URL plus an optional selector; the package-private [`HtmlToPlainText.getPlainText()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/HtmlToPlainText.java#L62-L67>) ([L62–67](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/examples/HtmlToPlainText.java.html#L62>)) implements traversal-based formatting, not a public consumer API.
* [`Wikipedia.main()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/Wikipedia.java#L17-L25>) ([L17–25](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/examples/Wikipedia.java.html#L17>)) fetches the source-defined Wikipedia URL and selects `#mp-itn b a` headlines; it does not read a URL from its argument array.

All mains are Java command-line entry points; the formatter is intentionally simplistic and is not the same contract as DOM `text()` extraction.


The [complete org.jsoup.examples declaration reference](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/api_reference.md#orgjsoupexamples>) includes every extracted public declaration, overload, parameter/return/exception comment and full original Javadoc. The task contracts above are the recommended starting points, not a replacement compatibility definition.

<a id="dependencies-7"></a>
## Dependencies


Depends on the facade, DOM/selection/visitor APIs and the JDK. The examples classifier is configured to include jsoup classes, not an additional CLI framework. Example URLs introduce an external network dependency when run.


<a id="setup-7"></a>
## Setup


<a id="produce-the-classifier-with-the-checkout-version"></a>
### Produce the classifier with the checkout version

`mvn package` produces the configured examples artifact as part of packaging. With this checkout's version/classifier, the jar path is `target/jsoup-1.24.2-SNAPSHOT-examples.jar`. Coordinates/classifier: [pom.xml](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L6-L8>) ([L6–8](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/pom.xml.html#L6>)) [pom.xml](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L227-L246>) ([L227–246](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/pom.xml.html#L227>)).


<a id="examples-7"></a>
## Examples


<a id="list-references-from-a-url-you-intend-to-fetch"></a>
### List references from a URL you intend to fetch

After packaging, invoke the explicit main class so the command does not depend on the classifier's default main:

```bash
java -cp target/jsoup-1.24.2-SNAPSHOT-examples.jar org.jsoup.examples.ListLinks https://example.com/
```

The argument and output contract is in [`ListLinks.main()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/examples/ListLinks.java#L19-L48>) ([L19–48](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/examples/ListLinks.java.html#L19>)). For application-specific extraction logic, adapt the smaller complete consumer in [the quick start](#extract-titles-and-resolved-links-from-local-markup) rather than treating console output as a stable machine interface.


<a id="12-diagnose-failures-and-contribute-safely"></a>
# 12. Diagnose failures and contribute safely

<a id="match-a-symptom-to-the-responsible-boundary"></a>
## Match a symptom to the responsible boundary

| Symptom | Inspect first | Action |
|---|---|---|
| Links/forms do not resolve | Base URI; [`Node.absUrl()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Node.java#L260-L266>) ([L260–266](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Node.java.html#L260>)) / [`FormElement.submit()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/FormElement.java#L100-L111>) ([L100–111](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/FormElement.java.html#L100>)) | Supply the source URI; inspect the resolved target before submitting. |
| HTML tree/case differs from XML expectations | [`Parser.htmlParser()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L387-L389>) ([L387–389](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L387>)) / [`Parser.xmlParser()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L396-L398>) ([L396–398](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L396>)) / [`ParseSettings`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/ParseSettings.java#L13-L84>) ([L13–84](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/ParseSettings.java.html#L13>)) | Select semantics before changing selectors. |
| Queries changed after migration | [`QueryMode.current()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/internal/QueryMode.java#L20-L27>) ([L20–27](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/internal/QueryMode.java.html#L20>)) and [`Evaluator`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Evaluator.java#L45-L1240>) ([L45–1240](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Evaluator.java.html#L45>)) | Compare with check mode; rebuild evaluators after property changes. |
| Final-sibling queries fail mid-stream | [`StreamParser`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/StreamParser.java#L59-L451>) ([L59–451](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/StreamParser.java.html#L59>)) | Complete input before evaluating final sibling position. |
| Streaming still retains memory | Processed subtree references | Remove completed elements and avoid retaining them in consumer collections. |
| HTTP or MIME failure | [`HttpStatusException`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/HttpStatusException.java#L8-L25>) ([L8–25](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/HttpStatusException.java.html#L8>)) / [`UnsupportedMimeTypeException`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/UnsupportedMimeTypeException.java#L8-L30>) ([L8–30](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/UnsupportedMimeTypeException.java.html#L8>)) | Inspect request URL, status and content type; do not blindly suppress errors. |
| A response parses but is incomplete | [`Connection.Response.isTruncated()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L1015-L1017>) ([L1015–1017](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L1015>)) | Check after consumption and decide whether to reject/retry with suitable bounds. |
| HTTP client selection is surprising | [`RequestDispatch`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/RequestDispatch.java#L17-L52>) ([L17–52](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/RequestDispatch.java.html#L17>)) | Check Java 11 overlay availability, property, socket factory and proxy type. |
| Regex syntax differs by deployment | [`Regex`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/helper/Regex.java#L19-L119>) ([L19–119](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/helper/Regex.java.html#L19>)) | Check optional RE2/J and its property; use an engine-compatible pattern. |
| Cleaned output is escaped | [`Cleaner.clean()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L62-L70>) ([L62–70](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Cleaner.java.html#L62>)) / [`Element.text()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/nodes/Element.java#L1557-L1561>) ([L1557–1561](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/nodes/Element.java.html#L1557>)) | Distinguish HTML output from plain-text extraction. |
| Source spans are absent | [`Parser.setTrackPosition()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L197-L200>) ([L197–200](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L197>)) | Enable tracking before parsing. |

<a id="optimize-the-operation-you-actually-repeat"></a>
## Optimize the operation you actually repeat

Compile repeated CSS queries once with [`Selector.evaluatorOf()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/select/Selector.java#L466-L468>) ([L466–468](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/select/Selector.java.html#L466>)). Reuse stable parser configuration through [`Parser.newInstance()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L51-L53>) ([L51–53](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L51>)), and common HTTP settings/cookies through session-created requests. Use progressive parsing plus subtree removal for large inputs; choose buffered responses only when repeat body access is required. These are source-backed usage choices, not measured speedup claims.

Keep request timeouts/body limits and parser depth limits appropriate to the application. Do not mutate a shared safelist during concurrent cleaning. The relevant boundaries are [`Connection.timeout()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L160-L160>) ([L160–160](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L160>)), [`Connection.maxBodySize()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L171-L171>) ([L171–171](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L171>)), [`Parser.setMaxDepth()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/parser/Parser.java#L227-L231>) ([L227–231](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/parser/Parser.java.html#L227>)), [`Cleaner`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/safety/Cleaner.java#L43-L247>) ([L43–247](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/safety/Cleaner.java.html#L43>)) and [`Connection.Response.readFully()`](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/src/main/java/org/jsoup/Connection.java#L1004-L1006>) ([L1004–1006](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/src/main/java/org/jsoup/Connection.java.html#L1004>)).

<a id="use-the-repositorys-build-and-reporting-workflow"></a>
## Use the repository's build and reporting workflow

Maintainer commands for unit tests, configured lifecycle checks and opt-in long-running integration tests:

```bash
mvn test
mvn verify
mvn verify -Plong-running
```

Their configuration is in [pom.xml](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L281-L365>) ([L281–365](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/pom.xml.html#L281>)) and [pom.xml](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/pom.xml#L559-L584>) ([L559–584](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/pom.xml.html#L559>)); CI invocations are in [.github/workflows/build.yml](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.github/workflows/build.yml#L27-L31>) ([L27–31](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/.github/workflows/build.yml.html#L27>)). API checks, multi-release packaging and dependency scopes are explained in Chapter 3.

Report correctness issues with runtime/version details and a small runnable reproduction. Discuss API/design changes before a focused pull request. The upstream policy rejects AI-generated code and AI-written issue/PR/discussion copy; this local generated guide should not be submitted as human-authored contribution material. [.github/CONTRIBUTING.md](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.github/CONTRIBUTING.md#L5-L18>) ([L5–18](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/.github/CONTRIBUTING.md.html#L5>))

Security fixes are not back-ported; the security policy asks users to run at least the latest release. Report suspected security violations privately through advisories or `security@jsoup.org`, with reproduction details and coordinated disclosure. Custom-safelist risks and application trust-boundary mistakes are outside the stated jsoup guarantee. [SECURITY.md](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/SECURITY.md#L1-L29>) ([L1–29](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/source/SECURITY.md.html#L1>))

<a id="understand-source-navigation-and-generation-evidence"></a>
## Understand source navigation and generation evidence

Every code citation has two destinations: the original checkout file and an adjacent **Lx–y** link to a read-only HTML source snapshot with actual `Lx` anchors. Absolute local file URIs keep these destinations unchanged when this Markdown is copied between `.opencode/` and `.opencode/tmp/`. A Markdown viewer may restrict local-file navigation; open the file in a local browser/editor in that case. The source pages include a direct original-file link and SHA-256 fingerprint.

The [generation manifest](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/tmp/generation_manifest_iteration_2.json>) records this generator's operations, input hashes, output locations and intentionally out-of-scope checks. [AST evidence](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/tmp/code_insights_iteration_2.json>) stores declaration kinds and original line spans. Examples above are complete consumer illustrations; the manifest, rather than a source-code inference, records their execution status.

This is a task guide for the inspected snapshot. The [separate API appendix](<file:///D:/VSOpenCode/C2D_skills/java-doc-test/jsoup/.opencode/api_reference.md>) preserves overload-level details, full formatted Javadoc and the untouched original source comments, including HTML literals and multi-line examples. Public internal hooks remain unsupported even though their declarations appear there.
