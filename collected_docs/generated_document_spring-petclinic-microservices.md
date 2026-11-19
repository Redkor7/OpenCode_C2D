# Spring Petclinic Developer Guide

## Table of Contents

| Chapter | Section navigation |
|---|---|
| [1. Project and Architecture](#1-project-and-architecture) | [System Boundaries](#system-boundaries), [Repository Layout](#repository-layout) |
| [2. Getting Started](#2-getting-started) | [Build the Project](#build-the-project), [Run the Services](#run-the-services), [Use the Examples](#use-the-examples) |
| [3. Config Server](#3-config-server) | [Overview](#overview), [Architecture](#architecture), [API](#api), [Dependencies](#dependencies), [Setup](#setup), [Examples](#examples) |
| [4. Discovery Server](#4-discovery-server) | [Overview](#overview-1), [Architecture](#architecture-1), [API](#api-1), [Dependencies](#dependencies-1), [Setup](#setup-1), [Examples](#examples-1) |
| [5. Customers Service](#5-customers-service) | [Overview](#overview-2), [Architecture](#architecture-2), [API](#api-2), [Dependencies](#dependencies-2), [Setup](#setup-2), [Examples](#examples-2) |
| [6. Visits Service](#6-visits-service) | [Overview](#overview-3), [Architecture](#architecture-3), [API](#api-3), [Dependencies](#dependencies-3), [Setup](#setup-3), [Examples](#examples-3) |
| [7. Vets Service](#7-vets-service) | [Overview](#overview-4), [Architecture](#architecture-4), [API](#api-4), [Dependencies](#dependencies-4), [Setup](#setup-4), [Examples](#examples-4) |
| [8. API Gateway](#8-api-gateway) | [Overview](#overview-5), [Architecture](#architecture-5), [API](#api-5), [Dependencies](#dependencies-5), [Setup](#setup-5), [Examples](#examples-5) |
| [9. Vue Web Interface](#9-vue-web-interface) | [Overview](#overview-6), [Architecture](#architecture-6), [API](#api-6), [Dependencies](#dependencies-6), [Setup](#setup-6), [Examples](#examples-6) |
| [10. Generative AI Service](#10-generative-ai-service) | [Overview](#overview-7), [Architecture](#architecture-7), [API](#api-7), [Dependencies](#dependencies-7), [Setup](#setup-7), [Examples](#examples-7) |
| [11. Admin Server](#11-admin-server) | [Overview](#overview-8), [Architecture](#architecture-8), [API](#api-8), [Dependencies](#dependencies-8), [Setup](#setup-8), [Examples](#examples-8) |
| [12. Operations and Troubleshooting](#12-operations-and-troubleshooting) | [Observe the System](#observe-the-system), [Diagnose Common Failures](#diagnose-common-failures), [Operate Safely](#operate-safely) |
| [13. Testing and Extension](#13-testing-and-extension) | [Run Focused Tests](#run-focused-tests), [Extend Existing Boundaries](#extend-existing-boundaries), [Source References](#source-references) |

# 1. Project and Architecture

## System Boundaries

This project demonstrates a veterinary clinic built from separate Spring Boot applications. Customers manages owners and pets, visits records pet appointments, and vets supplies the veterinarian directory. The gateway serves a Vue browser app and combines owner and visit data for the owner detail screen.

The [parent POM](../pom.xml#L6-L35) sets Spring Boot 4.0.1, Java 17 and Spring Cloud 2025.1.0. The [AI module POM](../spring-petclinic-genai-service/pom.xml#L17-L29) selects Spring AI 2.0.0-M1. These versions describe the checkout; this guide does not claim that the build or runtime has been tested successfully here.

```plantuml
@startuml
actor User
component "Vue UI / API Gateway" as Gateway
component Customers
component Visits
component Vets
component GenAI
component "Config Server" as Config
component "Eureka Discovery" as Eureka
component "Admin Server" as Admin
cloud "AI provider" as AI
database "Customers database" as CDB
database "Visits database" as VDB
database "Vets database" as VetDB
User --> Gateway
Gateway --> Customers
Gateway --> Visits
Gateway --> Vets
Gateway --> GenAI
Customers --> CDB
Visits --> VDB
Vets --> VetDB
GenAI --> Customers : owner and pet tools
GenAI --> Vets : vector rebuild fallback
GenAI --> AI
Gateway ..> Eureka : discovery
Admin ..> Eureka : discovery
Eureka ..> Config : import settings
@enduml
```

The diagram follows the [gateway routes](../spring-petclinic-api-gateway/src/main/resources/application.yml#L20-L45), [owner aggregation](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/boundary/web/ApiGatewayController.java#L54-L82), and [AI provider adapter](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/AIDataProvider.java#L42-L91). Services exchange HTTP requests rather than messages through a checked-in broker. A visit refers to a pet by integer ID, not by a cross-service JPA relation.

## Repository Layout

The [Maven reactor](../pom.xml#L18-L27) builds eight application modules. Each module has its own POM, main Java sources and runtime YAML. The gateway additionally contains the browser interface under its static resources.

| Directory | Main responsibility | Compose host port |
|---|---|---:|
| `spring-petclinic-config-server` | Shared configuration access | 8888 |
| `spring-petclinic-discovery-server` | Eureka service registry | 8761 |
| `spring-petclinic-customers-service` | Owners, pets and pet types | 8081 |
| `spring-petclinic-visits-service` | Visit creation and retrieval | 8082 |
| `spring-petclinic-vets-service` | Veterinarian directory | 8083 |
| `spring-petclinic-genai-service` | Chat and model-callable tools | 8084 |
| `spring-petclinic-api-gateway` | HTTP routes, aggregation and UI | 8080 |
| `spring-petclinic-admin-server` | Admin monitoring interface | 9090 |
| `docker` | Image build and monitoring resources | — |
| `scripts` | Local launch, stop and chaos helpers | — |

Ports in this table come from [Compose](../docker-compose.yml#L1-L161), not from a complete set of local server-port properties. Zipkin, Grafana and Prometheus are also supplied, on host ports 9411, 3030 and 9091 respectively. Most applications fetch additional configuration, so inspect their effective settings before choosing a database or diagnosing an unexpected port.

# 2. Getting Started

## Build the Project

Use a JDK matching the [Java 17 requirement](../pom.xml#L128-L155) and set `JAVA_HOME` to that installation. Run the wrapper from the repository root to build the reactor. Docker workflows require Docker and Compose; Bash helpers also require curl and Unix process commands.

```powershell
java -version
.\mvnw.cmd -version
.\mvnw.cmd clean package
```

For Bash, use `./mvnw clean package` instead. The [CI job](../.github/workflows/maven-build.yml#L15-L29) runs Java 17 with `mvn -B package --file pom.xml`. GenAI also declares the [Spring milestone repository](https://repo.spring.io/milestone), so dependency access matters even before services start.

## Run the Services

Start with Compose when you want the bundled container topology. Its application services use registry images; Grafana and Prometheus build from local contexts. Set a real `OPENAI_API_KEY` in the environment if you intend to call chat, rather than relying on the demo fallback.

```powershell
docker compose up -d --build
docker compose ps
docker compose logs config-server discovery-server api-gateway
```

Compose [waits for Config Server and discovery health](../docker-compose.yml#L9-L46) before launching dependent applications. It does not wait for every domain service before launching gateway. Allow time for registration before trying the clinic workflow.

To build application images from this checkout, use the [buildDocker profile](../pom.xml#L164-L205). It runs a container build during Maven install and uses the shared [Dockerfile](../docker/Dockerfile#L1-L28). That Dockerfile selects the `docker` profile, which points configuration imports at the Config Server container.

```powershell
.\mvnw.cmd clean install -PbuildDocker -DskipTests
docker compose up -d
```

For local JARs, start Config Server, discovery, then the remaining applications in separate terminals. The [launcher source](../scripts/run_all.sh#L89-L104) gives the intended order and explicit ports. Manual startup avoids its process-killing and container-removal behavior.

```powershell
java -jar spring-petclinic-config-server/target/spring-petclinic-config-server-4.0.1.jar --server.port=8888
java -jar spring-petclinic-discovery-server/target/spring-petclinic-discovery-server-4.0.1.jar --server.port=8761
java -jar spring-petclinic-customers-service/target/spring-petclinic-customers-service-4.0.1.jar --server.port=8081
```

Launch visits on 8082, vets on 8083, GenAI on 8084, gateway on 8080 and admin on 9090 using the same artifact naming pattern. The standard local import reads `CONFIG_SERVER_URL` or defaults to Config Server on localhost port 8888. An optional import allows that server to be absent but does not supply the missing database, discovery or management settings.

## Use the Examples

Set one gateway base address in PowerShell, then use the relative routes throughout this guide. Keep this variable in the terminal where you run the examples. Replace sample owner and pet IDs with values returned by your own environment.

```powershell
$base = 'http://localhost:8080'
Invoke-RestMethod "$base/api/customer/owners"
```

Open the base address in a browser for the Vue UI. Infrastructure interfaces use localhost with the ports in the layout table, and the same HTTP scheme. The examples describe intended requests; no application startup, provider call or Maven test run is recorded as a result of generating this document.

# 3. Config Server

## Overview

The `org.springframework.samples.petclinic.config` package provides [ConfigServerApplication](../spring-petclinic-config-server/src/main/java/org/springframework/samples/petclinic/config/ConfigServerApplication.java#L25-L32). It centralizes deployment settings outside the application binaries. Business modules consume those settings rather than storing every runtime value in their own source tree.

## Architecture

The [server configuration](../spring-petclinic-config-server/src/main/resources/application.yml#L1-L11) selects Git by default and offers a native filesystem alternative. Those are alternative backend choices, not two guaranteed active sources. The application delegates request handling to Spring Cloud Config.

```plantuml
@startuml
component "Service config import" as Client
component "ConfigServerApplication" as Server
folder "Git: main branch" as Git
folder "Native: GIT_REPO" as Native
Client --> Server
Server --> Git : default
Server --> Native : native profile
@enduml
```

## API

The Java startup signature is `main(String[] args): void` in the linked application source. Config Server's HTTP endpoints come from `@EnableConfigServer`, not custom clinic controllers. A lookup for `/customers-service/default` asks the framework for that application's default-profile configuration.

## Dependencies

The [module POM](../spring-petclinic-config-server/pom.xml#L22-L53) includes Spring Cloud Config Server and Jolokia. Its external state comes from the configured Git repository or native files. Compose makes this service a health-checked prerequisite for discovery and the client applications.

## Setup

The local YAML sets port 8888 and Git label `main`. Its Git URI targets the external [Petclinic configuration repository](https://github.com/spring-petclinic/spring-petclinic-microservices-config). That remote repository is not part of the inspected checkout, so this guide does not assert its current contents.

## Examples

Request `/customers-service/default` directly on the Config Server port to inspect the settings a customer service receives. This helps explain differences between local YAML and runtime behavior. For filesystem configuration, set `GIT_REPO` and activate the `native` profile when launching the Config Server.

```powershell
$env:GIT_REPO = 'D:/petclinic-config'
java -jar spring-petclinic-config-server/target/spring-petclinic-config-server-4.0.1.jar --spring.profiles.active=native
```

# 4. Discovery Server

## Overview

The `org.springframework.samples.petclinic.discovery` package starts [DiscoveryServerApplication](../spring-petclinic-discovery-server/src/main/java/org/springframework/samples/petclinic/discovery/DiscoveryServerApplication.java#L25-L32). Eureka lets HTTP clients discover an instance by logical service name. This avoids putting a fixed domain-service host in each gateway client.

## Architecture

The server enables Eureka through its main class and imports central settings through [application YAML](../spring-petclinic-discovery-server/src/main/resources/application.yml#L1-L20). Domain services register through their Eureka clients. The gateway's load-balanced clients then use service names when making HTTP requests.

```plantuml
@startuml
component "Domain service" as Domain
component "Eureka server" as Registry
component "Gateway client" as Gateway
Domain --> Registry : register
Gateway --> Registry : locate instance
Gateway --> Domain : business HTTP
@enduml
```

## API

The public startup method is `main(String[] args): void`. Eureka's registry endpoints and UI are framework-provided rather than clinic-specific Java APIs. The [Compose probe](../docker-compose.yml#L17-L33) checks its root on port 8761.

## Dependencies

The [POM](../spring-petclinic-discovery-server/pom.xml#L22-L45) supplies the Eureka server starter, Config client and JAXB runtime. Config Server is its Compose startup dependency. Gateway and business services bring their own Eureka client libraries.

## Setup

Use `CONFIG_SERVER_URL` to change the local configuration import. In the `docker` profile, that import uses hostname `config-server` on port 8888. Port 8761 is expected by Compose and the local launcher, but is not declared directly in this module's local YAML.

## Examples

Open localhost port 8761 to check the Eureka UI after startup. Look for the target domain service before testing a gateway route. A healthy gateway process alone does not show that every downstream name can be resolved.

```powershell
docker compose logs discovery-server customers-service
```

# 5. Customers Service

## Overview

The `org.springframework.samples.petclinic.customers` package contains [CustomersServiceApplication](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/CustomersServiceApplication.java#L25-L32). The `.model` package keeps [Owner](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/model/Owner.java#L37-L85), [Pet](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/model/Pet.java#L34-L55) and [PetType](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/model/PetType.java#L25-L51) together. Owner and pet writes remain inside this service; visits belong to another service.

## Architecture

The `.web` package defines owner and pet controllers plus [ResourceNotFoundException](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/web/ResourceNotFoundException.java#L6-L13), which maps missing resources to 404. The `.web.mapper` package uses [Mapper](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/web/mapper/Mapper.java#L3-L5) and [OwnerEntityMapper](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/web/mapper/OwnerEntityMapper.java#L7-L19) to copy request fields into an owner. The `.config` package supplies [MetricConfig](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/config/MetricConfig.java#L10-L23), adding `application=petclinic` and the timing aspect.

```plantuml
@startuml
entity Owner {
  * id : integer
  first_name : varchar
  last_name : varchar
  telephone : varchar
}
entity Pet {
  * id : integer
  owner_id : integer
  type_id : integer
  birth_date : date
}
entity PetType {
  * id : integer
  name : varchar
}
Owner ||--o{ Pet : pets.owner_id
PetType ||--o{ Pet : pets.type_id
@enduml
```

The [HSQLDB schema](../spring-petclinic-customers-service/src/main/resources/db/hsqldb/schema.sql#L5-L30) enforces these two foreign keys. Owners eagerly load pets and return a name-sorted view. Pets suppress their owner back-reference in JSON to avoid sending a recursive graph.

## API

The table lists the methods in [OwnerResource](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/web/OwnerResource.java#L39-L91) and [PetResource](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/web/PetResource.java#L50-L99). Paths are internal; add `/api/customer` at the gateway. Controllers are package-private implementation classes even though their HTTP routes are externally callable.

| HTTP path | Method and input | Result |
|---|---|---|
| `POST /owners` | `createOwner(OwnerRequest)` | Owner, 201 |
| `GET /owners/{ownerId}` | `findOwner(int ownerId)` | `Optional<Owner>` |
| `GET /owners` | `findAll()` | Owner array |
| `PUT /owners/{ownerId}` | `updateOwner(int ownerId, OwnerRequest)` | No body, 204 |
| `GET /petTypes` | `getPetTypes()` | Pet type array |
| `POST /owners/{ownerId}/pets` | `processCreationForm(PetRequest, int ownerId)` | Pet, 201 |
| `PUT /owners/*/pets/{petId}` | `processUpdateForm(PetRequest, int petId)` | No body, 204 |
| `GET /owners/*/pets/{petId}` | `findPet(int petId)` | Pet detail and owner display name |

[OwnerRequest](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/web/OwnerRequest.java#L6-L14) requires nonblank first name, last name, address, city and telephone. Telephone permits integer digits up to 12, rather than requiring exactly ten digits. [PetRequest](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/web/PetRequest.java#L27-L35) accepts `birthDate` formatted as `yyyy-MM-dd`, constrained to past or present, a name with minimum size one, and `typeId`.

[OwnerRepository](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/model/OwnerRepository.java#L30-L30) supplies inherited JPA persistence. [PetRepository](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/model/PetRepository.java#L35-L48) adds `findPetTypes(): List<PetType>` and `findPetTypeById(int): Optional<PetType>`. The mapper's `map(Owner, OwnerRequest): Owner` mutates and returns the supplied entity.

Pet reads and updates use a wildcard owner segment without validating it against the selected pet. Pet saving sets the type only when lookup succeeds, so callers should fetch valid pet types rather than assume a dedicated invalid-type error. The controller sources implement no delete operation, and the optional owner read should not be documented as an explicit 404 branch.

## Dependencies

The [POM](../spring-petclinic-customers-service/pom.xml#L22-L93) declares MVC, JPA, Config and Eureka for HTTP persistence and runtime integration. It includes HSQLDB and MySQL drivers plus Actuator, Prometheus, Zipkin, datasource observations and Chaos Monkey. Customers does not contact visits to enrich its raw owner response; gateway performs that join.

## Setup

The [local configuration](../spring-petclinic-customers-service/src/main/resources/application.yml#L1-L13) names the application `customers-service`. Use port 8081 to match Compose and import central settings through `CONFIG_SERVER_URL` for a local JAR. SQL resources exist for HSQLDB and MySQL, but their presence does not choose a database URL or active profile.

## Examples

Use this request to create an owner, then keep the returned ID for a pet request. The sample values demonstrate the required shape rather than a pre-existing database row. These commands use the `$base` variable from getting started.

```powershell
$owner = @{
    firstName = 'Alex'; lastName = 'Taylor'
    address = '10 Main Street'; city = 'Madison'
    telephone = '6085550101'
} | ConvertTo-Json
$created = Invoke-RestMethod "$base/api/customer/owners" -Method Post -ContentType 'application/json' -Body $owner
Invoke-RestMethod "$base/api/customer/petTypes"
```

Post `{"name":"Milo","birthDate":"2020-06-15","typeId":1}` to `/api/customer/owners/{ownerId}/pets` after choosing an actual type ID. Edit owner contact fields through the owner PUT route. Use the aggregate gateway endpoint when a screen also needs visit history.

# 6. Visits Service

## Overview

The `org.springframework.samples.petclinic.visits` package starts [VisitsServiceApplication](../spring-petclinic-visits-service/src/main/java/org/springframework/samples/petclinic/visits/VisitsServiceApplication.java#L25-L32). The `.model` package contains [Visit](../spring-petclinic-visits-service/src/main/java/org/springframework/samples/petclinic/visits/model/Visit.java#L31-L49) and [VisitRepository](../spring-petclinic-visits-service/src/main/java/org/springframework/samples/petclinic/visits/model/VisitRepository.java#L33-L38). It owns visit history so clients can retrieve visits independently of customer writes.

## Architecture

The [web resource](../spring-petclinic-visits-service/src/main/java/org/springframework/samples/petclinic/visits/web/VisitResource.java#L44-L81) supports single-pet and batch reads. The `.config` package's [MetricConfig](../spring-petclinic-visits-service/src/main/java/org/springframework/samples/petclinic/visits/config/MetricConfig.java#L10-L23) installs common tags and timing support. The write path stores an integer pet ID without calling customers to verify ownership or existence.

```plantuml
@startuml
class VisitResource
interface VisitRepository
class Visit {
  Integer id
  Date date
  String description
  int petId
}
VisitResource --> VisitRepository
VisitRepository --> Visit
@enduml
```

## API

Add `/api/visit` when calling these paths through gateway. The `*` owner segment is not bound to a Java owner parameter. Creation takes the authoritative pet ID from the URL, overwriting any body value.

| HTTP path | Signature | Result |
|---|---|---|
| `POST /owners/*/pets/{petId}/visits` | `create(Visit visit, int petId): Visit` | Saved visit, 201 |
| `GET /owners/*/pets/{petId}/visits` | `read(int petId): List<Visit>` | Visit array |
| `GET /pets/visits?petId=1,2` | `read(List<Integer> petIds): Visits` | Object containing `items` |

Visit initializes its date to the current date and uses JSON format `yyyy-MM-dd`. Description has a maximum size of 8192; the single-pet routes annotate the pet ID with `@Min(1)`. Repository methods `findByPetId(int)` and `findByPetIdIn(Collection<Integer>)` both return visit lists.

## Dependencies

The [module POM](../spring-petclinic-visits-service/pom.xml#L22-L91) includes MVC, JPA, Config, Eureka and the database drivers. Gateway consumes the batch route to avoid a separate read for each pet. This service does not depend on customer JPA classes.

## Setup

The [YAML](../spring-petclinic-visits-service/src/main/resources/application.yml#L1-L13) imports central settings as `visits-service`. Use port 8082 to match the supplied deployment. Test settings disable Config and Eureka and select HSQLDB SQL initialization files.

## Examples

Create a visit using this JSON body at `/api/visit/owners/1/pets/1/visits`, replacing the sample path IDs. The server derives the pet ID from that path. Read `/api/visit/pets/visits?petId=1,2` when a view needs a batch response.

```json
{
  "date": "2026-01-15",
  "description": "Annual checkup"
}
```

# 7. Vets Service

## Overview

The `org.springframework.samples.petclinic.vets` package starts [VetsServiceApplication](../spring-petclinic-vets-service/src/main/java/org/springframework/samples/petclinic/vets/VetsServiceApplication.java#L27-L35). Its `.model` package includes [Vet](../spring-petclinic-vets-service/src/main/java/org/springframework/samples/petclinic/vets/model/Vet.java#L36-L77), [Specialty](../spring-petclinic-vets-service/src/main/java/org/springframework/samples/petclinic/vets/model/Specialty.java#L27-L48) and [VetRepository](../spring-petclinic-vets-service/src/main/java/org/springframework/samples/petclinic/vets/model/VetRepository.java#L30-L31). The HTTP surface supplies a directory, not veterinarian write operations.

## Architecture

Vets and specialties use an eager many-to-many relationship through `vet_specialties`. The [web resource](../spring-petclinic-vets-service/src/main/java/org/springframework/samples/petclinic/vets/web/VetResource.java#L34-L49) caches the directory read under `vets`. The `.system` package's [CacheConfig](../spring-petclinic-vets-service/src/main/java/org/springframework/samples/petclinic/vets/system/CacheConfig.java#L26-L30) enables that cache behavior only for `production`.

```plantuml
@startuml
class VetResource
interface VetRepository
class Vet
class Specialty
VetResource --> VetRepository : findAll / vets cache
VetRepository --> Vet
Vet "*" -- "*" Specialty : vet_specialties
@enduml
```

## API

`showResourcesVetList(): List<Vet>` handles `GET /vets`. Through gateway the route is `/api/vet/vets`, and the result is a JSON array. The entity returns specialties sorted by name in an unmodifiable list.

## Dependencies

The [POM](../spring-petclinic-vets-service/pom.xml#L22-L112) supplies MVC, JPA, Config, Eureka, Caffeine and cache support. Gateway forwards live directory reads. GenAI can instead search a saved vector snapshot, so its results need not have the same freshness.

## Setup

The [runtime YAML](../spring-petclinic-vets-service/src/main/resources/application.yml#L1-L16) sets the cache name and defaults to `production`. [VetsProperties](../spring-petclinic-vets-service/src/main/java/org/springframework/samples/petclinic/vets/system/VetsProperties.java#L25-L34) binds `vets.cache.ttl` and `vets.cache.heap-size`. The checked-in cache-enabling class does not apply those fields to an expiry policy, so do not infer a guaranteed TTL from the record.

## Examples

Read the directory with the following gateway request. Check the active profile when investigating whether the cache is enabled. Use the live response instead of a chat result when you need the current persisted directory.

```powershell
Invoke-RestMethod "$base/api/vet/vets"
```

# 8. API Gateway

## Overview

The `org.springframework.samples.petclinic.api` package contains [ApiGatewayApplication](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/ApiGatewayApplication.java#L44-L90). It defines load-balanced client beans, browser HTML routing and a default circuit-breaker timeout. The `.application` package separates remote calls through [CustomersServiceClient](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/application/CustomersServiceClient.java#L26-L41) and [VisitsServiceClient](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/application/VisitsServiceClient.java#L30-L57).

## Architecture

The `.boundary.web` package provides [ApiGatewayController](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/boundary/web/ApiGatewayController.java#L36-L82) and [FallbackController](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/boundary/web/FallbackController.java#L9-L18). Owner aggregation first fetches the owner, then retrieves visits for its pets. The visits request alone has a circuit-breaker fallback, allowing the owner detail to remain available without visit history.

```plantuml
@startuml
actor Browser
participant ApiGatewayController as Gateway
participant CustomersServiceClient as Customers
participant VisitsServiceClient as Visits
Browser -> Gateway : GET owner aggregate
Gateway -> Customers : getOwner(ownerId)
Customers --> Gateway : owner and pets
Gateway -> Visits : getVisitsForPets(petIds)
alt visits available
Visits --> Gateway : Visits(items)
else request fails
Gateway -> Gateway : use empty Visits
end
Gateway -> Gateway : attach visits by petId
Gateway --> Browser : owner details
@enduml
```

The `.dto` package uses transport records instead of importing persistence models. [OwnerDetails](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/dto/OwnerDetails.java#L25-L39) provides owner fields and a pet-ID helper; [PetDetails](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/dto/PetDetails.java#L25-L36) creates an empty mutable visit list when needed. [Visits](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/dto/Visits.java#L25-L31), [VisitDetails](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/dto/VisitDetails.java#L21-L26) and [PetType](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/dto/PetType.java#L21-L22) complete the response shapes.

## API

The [YAML routes](../spring-petclinic-api-gateway/src/main/resources/application.yml#L6-L45) remove two path segments before forwarding. Aggregation is a separate controller route, not another proxy prefix. The fallback accepts GET and POST and returns a plain unavailable message with status 503.

| Gateway route | Target or public method |
|---|---|
| `/api/customer/**` | `lb://customers-service` |
| `/api/visit/**` | `lb://visits-service` |
| `/api/vet/**` | `lb://vets-service` |
| `/api/genai/**` | `lb://genai-service` |
| `GET /api/gateway/owners/{ownerId}` | `getOwnerDetails(int): Mono<OwnerDetails>` |
| `GET` or `POST /fallback` | `fallback(): ResponseEntity<String>` |

The customer client exposes `getOwner(int): Mono<OwnerDetails>`. The visit client exposes `getVisitsForPets(List<Integer>): Mono<Visits>`, joining IDs with commas for `/pets/visits`. These are Java collaboration interfaces, not additional browser HTTP routes.

## Dependencies

The [gateway build](../spring-petclinic-api-gateway/pom.xml#L30-L139) declares WebFlux Gateway, reactive Resilience4j, Eureka, Config and monitoring libraries. It also packages the UI's WebJars. Aggregation depends on customer and visit HTTP contracts, without using a gateway database.

## Setup

The Java [default configuration](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/ApiGatewayApplication.java#L84-L89) sets a ten-second time limit. YAML adds a default circuit breaker and one retry for POST responses marked `SERVICE_UNAVAILABLE`. Test duplicate-write behavior rather than assuming that a retried POST is idempotent.

The [HTML handler](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/ApiGatewayApplication.java#L64-L79) serves the SPA entry page for eligible GET requests accepting a concrete HTML-compatible type. It excludes `/api/**`, `/actuator/**`, `/webjars/**` and `/fallback`. This lets browser screen refreshes work without turning API calls into HTML responses.

## Examples

Use `/api/gateway/owners/1` with the shared base variable to request owner details including visits. An empty history may be the visits fallback, not proof that there are no stored visits. The source excerpt below shows the visit-only recovery within the reactive owner flow.

```java
return customersServiceClient.getOwner(ownerId)
    .flatMap(owner ->
        visitsServiceClient.getVisitsForPets(owner.getPetIds())
            .transform(it -> {
                ReactiveCircuitBreaker cb = cbFactory.create("getOwnerDetails");
                return cb.run(it, throwable -> emptyVisitsForPets());
            })
            .map(addVisitsToOwner(owner))
    );
```

# 9. Vue Web Interface

## Overview

The Vue interface is part of the gateway's static resources, not an independent Java module. The [HTML import map](../spring-petclinic-api-gateway/src/main/resources/static/index.html#L14-L35) loads Vue, Vue Router, DOMPurify and marked from local WebJars. Maven therefore packages the browser dependencies with the gateway.

## Architecture

The [router](../spring-petclinic-api-gateway/src/main/resources/static/scripts/router.js#L1-L50) selects page components for owners, pets, visits and vets. The [API helper](../spring-petclinic-api-gateway/src/main/resources/static/scripts/api/client.js#L1-L113) centralizes fetch, decoding, cancellation and timeout errors. [ChatBox](../spring-petclinic-api-gateway/src/main/resources/static/scripts/components/ChatBox.js#L8-L78) keeps browser history and sanitizes Markdown-derived HTML before display.

```plantuml
@startuml
component "HTML import map" as Index
component "Vue Router" as Router
component "Page components" as Pages
component "ChatBox" as Chat
component "api/client.js" as Client
component "Gateway API" as API
Index --> Router
Router --> Pages
Pages --> Client
Chat --> Client
Client --> API
@enduml
```

## API

The browser helper exports `request(url, options = {})`, `jsonRequest(method, body)`, `requireArray(value, message)` and `requireObject(value, message)`. It exposes `ApiError` with status, payload, timeout and cancellation flags. Requests time out after 15000 milliseconds; an empty body becomes null, while a JSON content type triggers JSON decoding.

| Browser path | View |
|---|---|
| `/` | Welcome |
| `/welcome` | Redirect to `/` |
| `/owners` | Owner list |
| `/owners/new` | Owner creation |
| `/owners/details/:ownerId` | Owner aggregate |
| `/owners/:ownerId/edit` | Owner update |
| `/owners/:ownerId/new-pet` | Pet creation |
| `/owners/:ownerId/pets/:petId` | Pet update |
| `/owners/:ownerId/pets/:petId/visits` | Visit form and history |
| `/vets` | Veterinarian directory |

## Dependencies

The [WebJar configuration](../spring-petclinic-api-gateway/pom.xml#L105-L139) includes Vue 3.5.17 and resolves browser packages through Maven. The [version properties](../spring-petclinic-api-gateway/pom.xml#L17-L25) set Vue Router 4.5.1 and Bootstrap 5.3.3. UI requests depend on HTTP contracts rather than shared Java model imports.

## Setup

Serve the interface through gateway so root-relative API and WebJar paths resolve correctly. Chat stores its history in localStorage under `petclinic.chat.messages`. That local history is distinct from server chat memory and does not itself isolate server conversations.

## Examples

Open `/owners`, choose an owner and navigate to the pet or visit form to follow the main clinic workflow. Check browser network requests when the error banner appears. For chat, the existing component calls the shared helper with a JSON string payload as shown here.

```javascript
const answer = await request('/api/genai/chatclient',
    jsonRequest('POST', 'List the pet owners'));
```

# 10. Generative AI Service

## Overview

The `org.springframework.samples.petclinic.genai` package starts [GenAIServiceApplication](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/GenAIServiceApplication.java#L25-L32). [PetclinicChatClient](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/PetclinicChatClient.java#L19-L71) combines a system prompt, chat-memory advisor and tool callbacks. Its tools can change owner and pet records, so chat is not a read-only feature.

## Architecture

[AIBeanConfiguration](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/AIBeanConfiguration.java#L16-L29) creates the simple vector store and load-balanced WebClient builder. [AIDataProvider](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/AIDataProvider.java#L27-L91) connects tools to live customer HTTP calls and vector searches. The package-private [PetclinicTools](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/PetclinicTools.java#L27-L81) defines four annotated callbacks for the model.

```plantuml
@startuml
start
:Receive ApplicationStartedEvent;
if (classpath vectorstore.json exists?) then (yes)
  :Load saved vector store;
else (no)
  :Fetch vets through load-balanced WebClient;
  :Read JSON documents;
  :Add documents to vector store;
  :Save temporary vector file;
endif
stop
@enduml
```

Despite its name, [VectorStoreController](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/VectorStoreController.java#L36-L109) is a startup component rather than a REST controller. Its classpath snapshot avoids normal startup re-embedding but does not refresh with each veterinarian change. The rebuild branch uses POSIX permissions for a temporary file, which needs platform testing before relying on it on Windows.

The `.dto` package holds transport records to avoid importing other services' persistence classes. These include [OwnerDetails](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/dto/OwnerDetails.java#L25-L34), [PetDetails](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/dto/PetDetails.java#L25-L32), [PetRequest](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/dto/PetRequest.java#L27-L34), [PetType](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/dto/PetType.java#L23-L24), [VisitDetails](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/dto/VisitDetails.java#L23-L28), [Vet](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/dto/Vet.java#L25-L30) and [Specialty](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/dto/Specialty.java#L24-L28). Owner details carry pets, while pet details can carry visit details.

## API

`exchange(String query): String` handles `POST /chatclient`. Gateway exposes it at `/api/genai/chatclient`, and the browser posts a JSON string. If processing throws an exception, the method logs it and returns an unavailable message without assigning a distinct failure status.

| Model-callable signature | Behavior |
|---|---|
| `listOwners(): List<OwnerDetails>` | Read current owners from customers |
| `addOwnerToPetclinic(OwnerRequest): OwnerDetails` | Create an owner through customers |
| `listVets(Vet vetRequest): List<String>` | Search vet documents; request may be null |
| `addPetToOwner(int ownerId, PetRequest): PetDetails` | Create a pet through customers |

The provider selects the first discovered customers-service instance and has no explicit empty-instance fallback. Vet retrieval uses top K of 20, or 50 for a null request. The prompt mentions visits, but the registered tools do not implement visit lookup or creation.

The startup signature `loadVetDataToVectorStoreOnStartup(ApplicationStartedEvent): void` can throw `IOException`. Its public helper `convertListToJsonResource(List<Vet>): Resource` returns null after a JSON serialization exception. Neither method is an HTTP endpoint.

## Dependencies

The [POM](../spring-petclinic-genai-service/pom.xml#L23-L81) selects the OpenAI model starter, vector store and Eureka/Config integration. Azure's model starter is commented out. Supplying Azure environment variables alone therefore does not replace the chosen OpenAI starter.

## Setup

The [configuration](../spring-petclinic-genai-service/src/main/resources/application.yml#L1-L45) names the reactive application `genai-service` and defaults to `production`. OpenAI reads `OPENAI_API_KEY`, falls back to `demo`, and configures `gpt-4o-mini` with temperature 0.7. Azure settings reference `AZURE_OPENAI_KEY`, `AZURE_OPENAI_ENDPOINT` and deployment `gpt-4o` for builds selecting that starter.

The non-Docker configuration also permits an optional classpath `creds.yaml`. Keep actual credentials out of committed files and logs. The memory advisor's `.order(10)` controls advisor order; it does not enforce a ten-message memory window.

## Examples

Begin with a read-only question before testing owner or pet creation through tools. This request matches the JSON string body used by the browser. It needs working provider credentials and access to the relevant backing service.

```powershell
$query = 'List the pet owners' | ConvertTo-Json
Invoke-RestMethod "$base/api/genai/chatclient" -Method Post -ContentType 'application/json' -Body $query
```

The provider uses bounded similarity search rather than an exhaustive veterinarian count. The source excerpt below shows its request-limit choice. Use the live vets HTTP endpoint when the task requires the persisted directory instead of a vector match.

```java
int topK = 20;
if (vetRequest == null) {
    topK = 50;
}
SearchRequest sr = SearchRequest.builder()
    .query(vetAsJson)
    .topK(topK)
    .build();
```

# 11. Admin Server

## Overview

The `org.springframework.samples.petclinic.admin` package contains [SpringBootAdminApplication](../spring-petclinic-admin-server/src/main/java/org/springframework/samples/petclinic/admin/SpringBootAdminApplication.java#L23-L31). Its annotations enable Spring Boot Admin and discovery. Operators use its framework UI to inspect applications rather than perform clinic CRUD actions.

## Architecture

Admin uses discovery to find applications and management access to observe them. Its usefulness therefore depends on effective management configuration and reachable service addresses. The module does not add its own business-controller layer.

```plantuml
@startuml
actor Operator
component "Admin UI" as Admin
component Eureka
component "Application management endpoints" as Apps
Operator --> Admin
Admin --> Eureka : discovery
Admin --> Apps : monitor
@enduml
```

## API

The Java entry method is `main(String[] args): void`. Spring Boot Admin provides the UI endpoints, rather than a custom response model in this repository. Compose publishes the service on port 9090.

## Dependencies

The [module POM](../spring-petclinic-admin-server/pom.xml#L18-L63) selects Admin server and UI version 4.0.2. Config, Eureka client, Caffeine and Jolokia support its runtime integration. These dependencies do not couple Admin to the clinic's JPA entities.

## Setup

The [application YAML](../spring-petclinic-admin-server/src/main/resources/application.yml#L1-L13) uses name `admin-server` and imports Config Server. The Docker profile uses the configuration container hostname. If Admin cannot inspect an application, check its effective management exposure and service address first.

## Examples

Open localhost port 9090 after discovery and the application services have started. Correlate the Admin view with service logs when a business request fails. This command inspects the monitoring service without changing application state.

```powershell
docker compose logs admin-server
```

# 12. Operations and Troubleshooting

## Observe the System

The [Prometheus configuration](../docker/prometheus/prometheus.yml#L1-L32) scrapes at 15-second intervals. Its jobs cover Prometheus itself and gateway, customers, visits and vets at `/actuator/prometheus`. GenAI, Admin, discovery and Config Server are not separate scrape jobs in that file.

The [Compose monitoring services](../docker-compose.yml#L116-L161) expose Zipkin on 9411, Grafana on 3030 and Prometheus on 9091. Tracing dependencies exist in several application POMs, but exporter behavior also depends on effective runtime configuration. Prometheus targets container DNS names, so check reachability carefully when mixing host JARs with monitoring containers.

## Diagnose Common Failures

Start diagnosis at the layer nearest the symptom instead of changing business code immediately. Effective Config Server values can explain behavior not visible in a module's local YAML. The table distinguishes expected fallback behavior from startup or routing failures.

| Symptom | Evidence and next check |
|---|---|
| Config Server cannot load settings | Check backend URI, Git label and network access in [server YAML](../spring-petclinic-config-server/src/main/resources/application.yml#L1-L11) |
| Gateway returns unavailable | Check discovery registration, downstream logs and [route prefixes](../spring-petclinic-api-gateway/src/main/resources/application.yml#L20-L45) |
| Owner appears without visits | Inspect visits availability; [aggregation fallback](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/boundary/web/ApiGatewayController.java#L54-L82) intentionally empties the visit result |
| A local service uses the wrong port | Compare remote settings, the launcher and Compose; local YAML often omits the port |
| Chat returns unavailable text | Inspect provider credentials and model access, then customers-service discovery |
| Chat vet results are stale | Check the saved vector snapshot and [startup loader](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/VectorStoreController.java#L49-L90) |
| Vector rebuild fails on Windows | Inspect the temporary file's POSIX attribute use; the normal snapshot branch skips that operation |
| Container image extraction fails | Compare the JAR's supported extraction mode with the [shared Dockerfile](../docker/Dockerfile#L1-L28) |

Several module POMs expose image port 8081 although Compose expects other listening ports. The [visits build](../spring-petclinic-visits-service/pom.xml#L17-L20) also spells its property `docker.exposed.port`, unlike the parent's `docker.image.exposed.port`. Compare image exposure metadata, published container port and Spring's actual listener separately when a running container cannot be reached.

## Operate Safely

The [run helper](../scripts/run_all.sh#L63-L87) checks built JARs, kills matching Petclinic processes and removes existing Compose resources before starting. The [stop helper](../scripts/stop_all.sh#L10-L15) also performs broad process matching and forced container removal. Read both before using them on a machine hosting other Petclinic work.

Compose caps applications and Zipkin at 512M and Grafana/Prometheus at 256M. These values are configured limits, not measured production sizing. Load-test representative traffic before treating this demonstration topology as a capacity plan.

The repository's [chaos instructions](../scripts/chaos/README.md#L5-L24) describe exception, latency, memory and kill-application attacks. Consult their referenced [Chaos Monkey configuration guide](https://codecentric.github.io/chaos-monkey-spring-boot/latest/#_properties) when changing experiments. Enable the intended Spring profile and run fault injection only in an isolated environment.

Chat tools can write customer data, browser history persists in localStorage, and AI advisor debug logging is enabled in local configuration. Review authentication, retention, logs and provider data disclosure before exposing chat to real users. Gateway POST retries and shared chat-memory behavior also deserve explicit safety tests.

# 13. Testing and Extension

## Run Focused Tests

The [CI workflow](../.github/workflows/maven-build.yml#L6-L29) builds pushes and pull requests targeting `main` on Ubuntu with Java 17. Use the full reactor to detect cross-module build problems, then narrow down a failing module. The commands below run tests rather than starting the application fleet.

```powershell
.\mvnw.cmd test
.\mvnw.cmd -pl spring-petclinic-customers-service -am test
.\mvnw.cmd -pl spring-petclinic-api-gateway -am test
```

The checkout includes tests for pet, visit and vet controllers, plus gateway aggregation, fallback, HTML routing and visits-client behavior. The [customers test settings](../spring-petclinic-customers-service/src/test/resources/application-test.yml#L1-L17) disable Config/Eureka and select HSQLDB scripts. Do not infer from that one configuration that every module test is offline or has passed here.

## Extend Existing Boundaries

Put customer database queries in its repository interfaces and request copying in the mapper package. Preserve the visits batch endpoint for screens that need several pets' histories, avoiding one downstream request per pet. Keep gateway and GenAI transport records separate from domain JPA classes.

Add gateway route changes in the existing WebFlux YAML and test prefix stripping and fallback behavior. The gateway's [css profile](../spring-petclinic-api-gateway/pom.xml#L178-L229) unpacks Bootstrap resources and compiles SCSS into CSS. This profile writes CSS under source resources, so run it intentionally and review the resulting diff.

```powershell
.\mvnw.cmd -pl spring-petclinic-api-gateway -Pcss generate-resources
```

Add AI operations through annotated tools and the data provider rather than relying on prompt wording alone. Decide how a changed veterinarian directory should refresh its vector snapshot. Validate tool payloads, duplicate-write handling and conversation isolation before broadening write access.

## Source References

Source links resolve from the final `.opencode/generated_document.md`, and their fragments mark the inspected line ranges. Iteration documents in the deeper temporary directory use that same final-location link base. PlantUML fences describe diagrams and need a suitable renderer for graphical display.

The [documentation structure](tmp/documentation_structure.json) records chapter-to-source dependencies. The guide describes the current working-tree sources, not deleted top-level documentation or unseen remote configuration contents. The project carries the [Apache License](../LICENSE#L1-L5); review that file before redistributing source or derivatives.
