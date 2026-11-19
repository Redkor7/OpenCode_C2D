# Spring Petclinic Microservices Guide

## Table of Contents

| Chapter | Topics |
|---|---|
| [1. Project and Architecture](#1-project-and-architecture) | [System Design](#system-design), [Repository Map](#repository-map) |
| [2. Getting Started](#2-getting-started) | [Build Requirements](#build-requirements), [Container Startup](#container-startup), [Local Java Startup](#local-java-startup) |
| [3. Config Server](#3-config-server) | [Overview](#overview), [Architecture](#architecture), [API](#api), [Dependencies](#dependencies), [Setup](#setup), [Examples](#examples) |
| [4. Discovery Server](#4-discovery-server) | [Overview](#overview-1), [Architecture](#architecture-1), [API](#api-1), [Dependencies](#dependencies-1), [Setup](#setup-1), [Examples](#examples-1) |
| [5. Customers Service](#5-customers-service) | [Overview](#overview-2), [Architecture](#architecture-2), [API](#api-2), [Dependencies](#dependencies-2), [Setup](#setup-2), [Examples](#examples-2) |
| [6. Visits Service](#6-visits-service) | [Overview](#overview-3), [Architecture](#architecture-3), [API](#api-3), [Dependencies](#dependencies-3), [Setup](#setup-3), [Examples](#examples-3) |
| [7. Vets Service](#7-vets-service) | [Overview](#overview-4), [Architecture](#architecture-4), [API](#api-4), [Dependencies](#dependencies-4), [Setup](#setup-4), [Examples](#examples-4) |
| [8. API Gateway](#8-api-gateway) | [Overview](#overview-5), [Architecture](#architecture-5), [API](#api-5), [Dependencies](#dependencies-5), [Setup](#setup-5), [Examples](#examples-5) |
| [9. Vue Web Interface](#9-vue-web-interface) | [Overview](#overview-6), [Architecture](#architecture-6), [API](#api-6), [Dependencies](#dependencies-6), [Setup](#setup-6), [Examples](#examples-6) |
| [10. Generative AI Service](#10-generative-ai-service) | [Overview](#overview-7), [Architecture](#architecture-7), [API](#api-7), [Dependencies](#dependencies-7), [Setup](#setup-7), [Examples](#examples-7) |
| [11. Admin Server](#11-admin-server) | [Overview](#overview-8), [Architecture](#architecture-8), [API](#api-8), [Dependencies](#dependencies-8), [Setup](#setup-8), [Examples](#examples-8) |
| [12. Operations and Troubleshooting](#12-operations-and-troubleshooting) | [Metrics and Tracing](#metrics-and-tracing), [Failure Diagnosis](#failure-diagnosis), [Operational Safety](#operational-safety) |
| [13. Testing and Extension](#13-testing-and-extension) | [Test Workflows](#test-workflows), [Extension Points](#extension-points), [Source and Scope](#source-and-scope) |

# 1. Project and Architecture

## System Design

Spring Petclinic demonstrates a veterinary clinic split into independently launched services. Customers owns people and pets, visits owns visit records, and vets owns the veterinarian directory. The gateway serves the browser app and joins owner data with visit data so the UI can render one detail view.

The [parent build](../pom.xml#L6-L35) declares Spring Boot 4.0.1, Java 17 and Spring Cloud 2025.1.0. The [GenAI build](../spring-petclinic-genai-service/pom.xml#L17-L29) adds Spring AI 2.0.0-M1. These are checked-in versions, not a claim that dependencies or applications have been built successfully in this environment.

```plantuml
@startuml
actor User
component "Vue browser app" as UI
component "API Gateway" as Gateway
component Customers
component Visits
component Vets
component GenAI
component "Config Server" as Config
component "Eureka Discovery" as Eureka
component "Admin Server" as Admin
cloud "AI provider" as AI
database "Customers SQL" as CDB
database "Visits SQL" as VDB
database "Vets SQL" as VetDB
User --> UI
UI --> Gateway : HTTP
Gateway --> Customers
Gateway --> Visits
Gateway --> Vets
Gateway --> GenAI
Customers --> CDB
Visits --> VDB
Vets --> VetDB
GenAI --> Customers : tools
GenAI --> Vets : fallback vector initialization
GenAI --> AI
Gateway ..> Eureka : lookup
Admin ..> Eureka : discovery
Eureka ..> Config : configuration import
@enduml
```

The diagram summarizes the [gateway routes](../spring-petclinic-api-gateway/src/main/resources/application.yml#L20-L45), [aggregation controller](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/boundary/web/ApiGatewayController.java#L54-L82), and [AI data access](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/AIDataProvider.java#L42-L91). Service interaction here uses HTTP and discovery rather than a checked-in message-broker topology. Each persistence service keeps its own model; visit-to-pet linkage crosses the service boundary as an integer identifier.

## Repository Map

The [reactor module list](../pom.xml#L18-L27) is the build boundary for the Java applications. The table maps those modules to their runtime roles. Port values below are Compose host mappings, not values guaranteed by every module's local YAML.

| Directory | Responsibility | Compose host port |
|---|---|---:|
| `spring-petclinic-config-server` | External configuration backend | 8888 |
| `spring-petclinic-discovery-server` | Eureka registry | 8761 |
| `spring-petclinic-customers-service` | Owners, pets and pet types | 8081 |
| `spring-petclinic-visits-service` | Visit writes and reads | 8082 |
| `spring-petclinic-vets-service` | Veterinarian directory | 8083 |
| `spring-petclinic-genai-service` | Chat and tool-assisted actions | 8084 |
| `spring-petclinic-api-gateway` | Routing, aggregation and static UI | 8080 |
| `spring-petclinic-admin-server` | Spring Boot Admin UI | 9090 |
| `docker` | Shared Dockerfile, Prometheus and Grafana resources | — |
| `scripts` | Local process and Chaos Monkey helpers | — |

The [Compose definition](../docker-compose.yml#L1-L161) also exposes Zipkin on 9411, Grafana on 3030 and Prometheus on 9091. Most application YAML files import remote configuration, so the repository alone does not define the complete deployment environment. Inspect the Config Server response before assuming database credentials, management exposure or Eureka addresses.

# 2. Getting Started

## Build Requirements

Install Java 17 or higher and point `JAVA_HOME` at that JDK, as directed by the [build's Java rule](../pom.xml#L128-L155). Use the checked-in Maven wrapper to build the reactor. Container workflows also require Docker with Compose; the shell helpers require Bash, curl and Unix process tools.

Run these commands from the repository root in PowerShell to check the toolchain and build with tests:

```powershell
java -version
.\mvnw.cmd -version
.\mvnw.cmd clean package
```

The equivalent Bash build is `./mvnw clean package`. The [CI workflow](../.github/workflows/maven-build.yml#L15-L29) uses Java 17 and `mvn -B package --file pom.xml`. A build needs access to dependency repositories, including the GenAI module's milestone repository.

## Container Startup

The application entries in Compose use registry images, while Grafana and Prometheus have local build contexts. Use Compose for the bundled topology when those images and external configuration are available. Set a real AI key if chat is required; a missing or demo key is not a usable provider credential.

```powershell
# Supply OPENAI_API_KEY in your environment before enabling real AI requests.
docker compose up -d --build
docker compose ps
docker compose logs config-server discovery-server api-gateway
```

Open the gateway at `http://localhost:8080` after services are ready. Compose [waits for Config Server and Eureka health](../docker-compose.yml#L9-L46), but gateway startup does not wait for every domain service to become healthy. Early calls can therefore fail while downstream registration completes.

To build application images from this checkout, the [buildDocker profile](../pom.xml#L164-L205) invokes the container executable during Maven's install phase. The shared [Dockerfile](../docker/Dockerfile#L1-L28) sets the `docker` Spring profile and launches the packaged application. Treat this as a separate build workflow from pulling the unpinned registry images.

```powershell
.\mvnw.cmd clean install -PbuildDocker -DskipTests
docker compose up -d
```

## Local Java Startup

Start Config Server first, then discovery, then domain services, gateway and admin. The [local launcher](../scripts/run_all.sh#L89-L104) assigns explicit ports in that order. Running each JAR yourself avoids the launcher's broad process-killing and container cleanup steps.

For example, after packaging, run each command in its own PowerShell window:

```powershell
java -jar spring-petclinic-config-server/target/spring-petclinic-config-server-4.0.1.jar --server.port=8888
java -jar spring-petclinic-discovery-server/target/spring-petclinic-discovery-server-4.0.1.jar --server.port=8761
java -jar spring-petclinic-customers-service/target/spring-petclinic-customers-service-4.0.1.jar --server.port=8081
```

Use the same naming pattern for visits on 8082, vets on 8083, GenAI on 8084, gateway on 8080 and admin on 9090. Most services support `CONFIG_SERVER_URL`, defaulting to `http://localhost:8888/`. An optional import tolerates a missing Config Server but does not replace the settings that server normally supplies.

# 3. Config Server

## Overview

The `org.springframework.samples.petclinic.config` package hosts [ConfigServerApplication](../spring-petclinic-config-server/src/main/java/org/springframework/samples/petclinic/config/ConfigServerApplication.java#L25-L32). Its purpose is to centralize configuration outside the service binaries. The module delegates configuration serving to Spring Cloud Config rather than implementing custom business endpoints.

## Architecture

The [server YAML](../spring-petclinic-config-server/src/main/resources/application.yml#L1-L11) chooses a Git backend and supports a native filesystem backend. This keeps deployment values separate from Java domain code. The diagram shows the two alternative sources, not two sources that are always active together.

```plantuml
@startuml
component "ConfigServerApplication" as Server
folder "Git backend: main" as Git
folder "Native backend: GIT_REPO" as Native
component "Service config import" as Client
Client --> Server
Server --> Git : default backend
Server --> Native : native profile
@enduml
```

## API

The public Java entry point is `main(String[] args): void`, linked in the application source above. HTTP configuration endpoints come from the `@EnableConfigServer` framework integration. For a configuration lookup example, request `/customers-service/default`; the checked-in code does not define a custom response DTO for that framework endpoint.

## Dependencies

The [module POM](../spring-petclinic-config-server/pom.xml#L22-L53) brings in Spring Cloud Config Server and Jolokia. Its outgoing configuration dependency is the configured Git repository or native directory. Other applications import configuration from this service at startup.

## Setup

The checked-in server port is 8888 and the default Git label is `main`. The configured repository is [spring-petclinic-microservices-config](https://github.com/spring-petclinic/spring-petclinic-microservices-config). That repository is external to this checkout, so its contents are not treated as locally verified evidence in this guide.

## Examples

Use this Bash command to inspect the remote settings served to customers. It is useful when local ports or database settings differ from expectations. To use local files instead, activate the `native` profile and set `GIT_REPO` to the directory referenced by `searchLocations`.

```bash
curl http://localhost:8888/customers-service/default
```

# 4. Discovery Server

## Overview

The `org.springframework.samples.petclinic.discovery` package contains [DiscoveryServerApplication](../spring-petclinic-discovery-server/src/main/java/org/springframework/samples/petclinic/discovery/DiscoveryServerApplication.java#L25-L32). It enables Eureka so clients can find service instances without hard-coding host addresses in gateway Java code. The application itself has no clinic domain model.

## Architecture

The discovery server imports centralized settings using its [application YAML](../spring-petclinic-discovery-server/src/main/resources/application.yml#L1-L20). Gateway clients then resolve logical service names through the load-balancer integration. Registration and lookup are framework responsibilities rather than custom controller methods.

```plantuml
@startuml
component "Config Server" as Config
component "DiscoveryServerApplication" as Eureka
component "Domain service" as Domain
component "Gateway WebClient" as Client
Eureka --> Config : config import
Domain --> Eureka : registration
Client --> Eureka : instance lookup
Client --> Domain : HTTP request
@enduml
```

## API

The module exposes `main(String[] args): void` as its startup signature. Eureka's HTTP registry and UI are supplied by the server starter. The [Compose health probe](../docker-compose.yml#L17-L33) checks the root URL on port 8761.

## Dependencies

The [POM](../spring-petclinic-discovery-server/pom.xml#L22-L45) declares the Eureka server starter, Config client and JAXB runtime. Discovery depends on Config Server in Compose startup ordering. Business services and gateway use Eureka client dependencies in their own modules.

## Setup

Set `CONFIG_SERVER_URL` for non-default local configuration access. The `docker` profile changes the import to `http://config-server:8888`. The local YAML does not itself assign port 8761; Compose and the local launch script expect that port, so confirm the effective server setting.

## Examples

Check the Eureka page before testing gateway calls that use logical names. A running gateway cannot resolve a domain service that has not registered. This request checks the same root address used by the Compose probe.

```bash
curl -f http://localhost:8761/
```

# 5. Customers Service

## Overview

The `org.springframework.samples.petclinic.customers` package starts [CustomersServiceApplication](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/CustomersServiceApplication.java#L25-L32). The `.model` package owns [Owner](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/model/Owner.java#L37-L85), [Pet](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/model/Pet.java#L34-L55), [PetType](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/model/PetType.java#L25-L51), and their persistence repositories. This boundary keeps owner and pet writes together while visit history remains in the visits service.

## Architecture

The `.web` package contains package-private REST controllers and request records, plus [ResourceNotFoundException](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/web/ResourceNotFoundException.java#L6-L13) for HTTP 404 errors. The `.web.mapper` package separates request copying through [Mapper](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/web/mapper/Mapper.java#L3-L5) and [OwnerEntityMapper](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/web/mapper/OwnerEntityMapper.java#L7-L19). The `.config` package's [MetricConfig](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/config/MetricConfig.java#L10-L23) adds the `application=petclinic` tag and a timing aspect.

```plantuml
@startuml
entity owners {
  * id : integer
  first_name : varchar
  last_name : varchar
  telephone : varchar
}
entity pets {
  * id : integer
  owner_id : integer
  type_id : integer
  birth_date : date
}
entity types {
  * id : integer
  name : varchar
}
owners ||--o{ pets : owns
types ||--o{ pets : classifies
@enduml
```

The [HSQLDB schema](../spring-petclinic-customers-service/src/main/resources/db/hsqldb/schema.sql#L5-L30) enforces owner and type foreign keys within this service. Owner loading eagerly fetches pets and returns them sorted by name. The pet's owner reference is excluded from JSON to avoid returning a back-reference loop.

## API

The following paths are internal service paths; prepend `/api/customer` when calling through the gateway. The owner methods are implemented in [OwnerResource](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/web/OwnerResource.java#L39-L91), and pet methods in [PetResource](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/web/PetResource.java#L50-L99). A `*` matches an owner path segment but does not bind or verify that owner in the read/update methods.

| HTTP path | Java method and parameters | Return / explicit success |
|---|---|---|
| `POST /owners` | `createOwner(OwnerRequest ownerRequest)` | Owner JSON, 201 |
| `GET /owners/{ownerId}` | `findOwner(int ownerId)` | `Optional<Owner>` |
| `GET /owners` | `findAll()` | Owner array |
| `PUT /owners/{ownerId}` | `updateOwner(int ownerId, OwnerRequest ownerRequest)` | No body, 204 |
| `GET /petTypes` | `getPetTypes()` | Pet type array |
| `POST /owners/{ownerId}/pets` | `processCreationForm(PetRequest petRequest, int ownerId)` | Pet JSON, 201 |
| `PUT /owners/*/pets/{petId}` | `processUpdateForm(PetRequest petRequest, int petId)` | No body, 204 |
| `GET /owners/*/pets/{petId}` | `findPet(int petId)` | Pet detail with owner display name |

The [owner request](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/web/OwnerRequest.java#L6-L14) requires nonblank first name, last name, address, city and telephone. Telephone accepts integer digits with at most 12 digits, not a fixed ten-digit format. The [pet request](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/web/PetRequest.java#L27-L35) uses `birthDate` in `yyyy-MM-dd`, a past-or-present date constraint, a name length minimum of one, and `typeId`.

The [OwnerRepository](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/model/OwnerRepository.java#L30-L30) inherits JPA operations. [PetRepository](../spring-petclinic-customers-service/src/main/java/org/springframework/samples/petclinic/customers/model/PetRepository.java#L35-L48) adds `findPetTypes(): List<PetType>` and `findPetTypeById(int): Optional<PetType>`. Pet saving only sets the type when that lookup succeeds, so clients should fetch valid types rather than rely on a dedicated invalid-type error contract.

## Dependencies

The [module POM](../spring-petclinic-customers-service/pom.xml#L22-L93) supplies MVC, JPA, Config, Eureka, HSQLDB and MySQL drivers. It also declares Actuator, Prometheus, Zipkin, datasource observations and Chaos Monkey. Incoming requests come directly or through gateway; this service does not call visits to enrich its owner responses.

## Setup

The [local YAML](../spring-petclinic-customers-service/src/main/resources/application.yml#L1-L13) names the service `customers-service` and imports Config Server settings. Use port 8081 to match Compose and the launch script. Both HSQLDB and MySQL initialization resources exist, but driver presence alone does not select a database profile or URL.

## Examples

Create an owner with this JSON body at `POST /api/customer/owners`. Keep the returned identifier for a later pet creation call. The values here are illustrative request data, not a claim that the database contains this owner.

```json
{
  "firstName": "Alex",
  "lastName": "Taylor",
  "address": "10 Main Street",
  "city": "Madison",
  "telephone": "6085550101"
}
```

Then fetch valid pet types and send `{"name":"Milo","birthDate":"2020-06-15","typeId":1}` to `/api/customer/owners/{ownerId}/pets`, replacing identifiers with actual results. Use the owner update route to edit contact fields. No delete route is implemented in these controllers.

# 6. Visits Service

## Overview

The `org.springframework.samples.petclinic.visits` package starts [VisitsServiceApplication](../spring-petclinic-visits-service/src/main/java/org/springframework/samples/petclinic/visits/VisitsServiceApplication.java#L25-L32). Its `.model` package holds [Visit](../spring-petclinic-visits-service/src/main/java/org/springframework/samples/petclinic/visits/model/Visit.java#L31-L49) and [VisitRepository](../spring-petclinic-visits-service/src/main/java/org/springframework/samples/petclinic/visits/model/VisitRepository.java#L33-L38). Keeping visit history separate lets the gateway fetch it in a batch for all pets of one owner.

## Architecture

The [web resource](../spring-petclinic-visits-service/src/main/java/org/springframework/samples/petclinic/visits/web/VisitResource.java#L44-L81) writes visits and queries them by pet identifier. The `.config` package provides [MetricConfig](../spring-petclinic-visits-service/src/main/java/org/springframework/samples/petclinic/visits/config/MetricConfig.java#L10-L23), which adds the shared application tag and timed aspect. There is no customer-service lookup in visit creation to validate owner or pet existence.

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
note right of Visit
petId is a cross-service identifier,
not a JPA relationship to customers.
end note
@enduml
```

## API

Prefix internal paths with `/api/visit` at the gateway. The owner segment in the visit route is a wildcard, not a method parameter. The controller overwrites a posted `petId` with the path value before saving.

| HTTP path | Java signature | Return / explicit success |
|---|---|---|
| `POST /owners/*/pets/{petId}/visits` | `create(Visit visit, int petId)` | Visit JSON, 201 |
| `GET /owners/*/pets/{petId}/visits` | `read(int petId)` | Visit array |
| `GET /pets/visits?petId=1,2` | `read(List<Integer> petIds)` | Object with `items` visit array |

The entity initializes `date` to the current date and formats it as `yyyy-MM-dd`. Description has a maximum size of 8192, and the single-pet route parameters carry `@Min(1)`. The repository exposes `findByPetId(int): List<Visit>` and `findByPetIdIn(Collection<Integer>): List<Visit>` for the two read shapes.

## Dependencies

The [POM](../spring-petclinic-visits-service/pom.xml#L22-L91) declares MVC, JPA, Config, Eureka, Actuator and database drivers. Gateway aggregation depends on the batch read endpoint. Visit storage has no JPA dependency on the customers module's entities.

## Setup

The [application configuration](../spring-petclinic-visits-service/src/main/resources/application.yml#L1-L13) imports remote settings under `visits-service`. Use port 8082 to match the supplied topology. The test configuration selects HSQLDB SQL resources and disables Config and Eureka.

## Examples

Send this body to `POST /api/visit/owners/1/pets/1/visits` after selecting a real pet identifier. The server derives `petId` from the URL. Read `/api/visit/pets/visits?petId=1,2` when a caller needs visits for multiple pets in one response.

```json
{
  "date": "2026-01-15",
  "description": "Annual checkup"
}
```

# 7. Vets Service

## Overview

The `org.springframework.samples.petclinic.vets` package starts [VetsServiceApplication](../spring-petclinic-vets-service/src/main/java/org/springframework/samples/petclinic/vets/VetsServiceApplication.java#L27-L35). Its `.model` package contains [Vet](../spring-petclinic-vets-service/src/main/java/org/springframework/samples/petclinic/vets/model/Vet.java#L36-L77), [Specialty](../spring-petclinic-vets-service/src/main/java/org/springframework/samples/petclinic/vets/model/Specialty.java#L27-L48) and [VetRepository](../spring-petclinic-vets-service/src/main/java/org/springframework/samples/petclinic/vets/model/VetRepository.java#L30-L31). The service provides a directory rather than veterinarian write endpoints.

## Architecture

Veterinarians and specialties have an eager many-to-many relationship through `vet_specialties`. The [web resource](../spring-petclinic-vets-service/src/main/java/org/springframework/samples/petclinic/vets/web/VetResource.java#L34-L49) loads the directory with a cache annotation. The `.system` package enables caching through [CacheConfig](../spring-petclinic-vets-service/src/main/java/org/springframework/samples/petclinic/vets/system/CacheConfig.java#L26-L30) only under `production`.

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

`GET /vets` invokes `showResourcesVetList(): List<Vet>` and returns the directory. Use `/api/vet/vets` through the gateway. Specialty output is sorted by name and exposed as an unmodifiable list by the entity method linked above.

## Dependencies

The [module build](../spring-petclinic-vets-service/pom.xml#L22-L112) includes MVC, JPA, cache support, Caffeine, Config and Eureka. The gateway consumes live directory data, while GenAI can use its embedded vector snapshot. Those two views need not reflect the same freshness.

## Setup

The [YAML](../spring-petclinic-vets-service/src/main/resources/application.yml#L1-L16) sets cache name `vets` and defaults to the `production` profile. [VetsProperties](../spring-petclinic-vets-service/src/main/java/org/springframework/samples/petclinic/vets/system/VetsProperties.java#L25-L34) binds `vets.cache.ttl` and `vets.cache.heap-size`. The checked-in cache configuration enables caching but does not use those fields to build an expiry policy, so a TTL guarantee cannot be inferred from the record alone.

## Examples

Fetch the veterinarian directory with this gateway request. The response is an array rather than an object with an `items` wrapper. When testing caching behavior, confirm the active profile because the cache-enabling configuration is profile-specific.

```bash
curl http://localhost:8080/api/vet/vets
```

# 8. API Gateway

## Overview

The `org.springframework.samples.petclinic.api` package contains [ApiGatewayApplication](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/ApiGatewayApplication.java#L44-L90), which configures load-balanced clients, SPA handling and the default circuit-breaker time limit. The `.application` package provides [CustomersServiceClient](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/application/CustomersServiceClient.java#L26-L41) and [VisitsServiceClient](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/application/VisitsServiceClient.java#L30-L57). These clients isolate downstream HTTP calls from the aggregation controller.

## Architecture

The `.boundary.web` package contains [ApiGatewayController](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/boundary/web/ApiGatewayController.java#L36-L82) for aggregation and [FallbackController](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/boundary/web/FallbackController.java#L9-L18) for an unavailable-service response. Aggregation first loads the owner, then requests visits for the owner's pet IDs. The circuit breaker wraps the visits request only, allowing an owner response with empty visit lists when visits fail.

```plantuml
@startuml
actor Browser
participant ApiGatewayController as Gateway
participant CustomersServiceClient as Customers
participant VisitsServiceClient as Visits
Browser -> Gateway : GET /api/gateway/owners/{ownerId}
Gateway -> Customers : getOwner(ownerId)
Customers --> Gateway : owner and pets
Gateway -> Visits : getVisitsForPets(petIds)
alt visits succeed
  Visits --> Gateway : Visits(items)
else visits fail
  Gateway -> Gateway : emptyVisitsForPets()
end
Gateway -> Gateway : match each visit by petId
Gateway --> Browser : enriched owner
@enduml
```

The `.dto` package keeps transport models separate from persistence entities. [OwnerDetails](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/dto/OwnerDetails.java#L25-L39) carries owner fields and pet IDs for aggregation; [PetDetails](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/dto/PetDetails.java#L25-L36) initializes missing visit lists. [Visits](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/dto/Visits.java#L25-L31), [VisitDetails](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/dto/VisitDetails.java#L21-L26) and [PetType](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/dto/PetType.java#L21-L22) represent the downstream response shapes.

## API

The [route configuration](../spring-petclinic-api-gateway/src/main/resources/application.yml#L6-L45) strips two path segments before forwarding to each logical service. Keep these prefixes distinct from the aggregation endpoint. The fallback endpoint supports GET and POST and returns HTTP 503 with a plain message.

| Gateway path | Destination / behavior |
|---|---|
| `/api/customer/**` | `lb://customers-service`, strip `/api/customer` |
| `/api/visit/**` | `lb://visits-service`, strip `/api/visit` |
| `/api/vet/**` | `lb://vets-service`, strip `/api/vet` |
| `/api/genai/**` | `lb://genai-service`, strip `/api/genai` |
| `GET /api/gateway/owners/{ownerId}` | `getOwnerDetails(int): Mono<OwnerDetails>` |
| `GET` or `POST /fallback` | `fallback(): ResponseEntity<String>`, 503 |

The customer client exposes `getOwner(int): Mono<OwnerDetails>`. The visit client exposes `getVisitsForPets(List<Integer>): Mono<Visits>` and joins pet IDs with commas for `/pets/visits`. These are internal Java collaborators, not separate browser-facing HTTP endpoints.

## Dependencies

The [gateway POM](../spring-petclinic-api-gateway/pom.xml#L30-L139) brings in WebFlux Gateway, reactive Resilience4j, Eureka, Config, monitoring and WebJars. Customer and visit services supply aggregation data; vets and GenAI are routed independently. No direct database dependency is needed for gateway aggregation.

## Setup

The Java default [time limiter](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/ApiGatewayApplication.java#L84-L89) is ten seconds. YAML default filters configure a circuit breaker and one retry for POST responses with `SERVICE_UNAVAILABLE`. Because the retry includes POST, callers should not assume write retries are inherently idempotent.

The [HTML router](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/ApiGatewayApplication.java#L64-L79) returns the SPA entry page for eligible GET requests with a concrete HTML-compatible Accept value. It excludes `/api/**`, `/actuator/**`, `/webjars/**` and `/fallback`. This prevents browser refreshes of UI routes from being confused with API requests.

## Examples

Read an owner with visits through the aggregation URL rather than the raw customers URL. Use an actual owner ID from the owner list. An empty visits list may indicate the graceful fallback, not proof that the pet has no recorded visits.

```bash
curl http://localhost:8080/api/gateway/owners/1
```

The following source excerpt illustrates why a visits outage does not discard an already loaded owner. It is copied from the linked aggregation method. The enclosing method handles the HTTP mapping and returns the reactive result.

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

The browser UI ships as static resources inside the gateway rather than as a separate Maven module. The [HTML import map](../spring-petclinic-api-gateway/src/main/resources/static/index.html#L14-L35) loads Vue, Vue Router, DOMPurify and marked from WebJars. This keeps browser dependencies in Maven's build instead of requiring a checked-in Node build pipeline.

## Architecture

The [router](../spring-petclinic-api-gateway/src/main/resources/static/scripts/router.js#L1-L50) maps screens to JavaScript page components. The shared [HTTP client](../spring-petclinic-api-gateway/src/main/resources/static/scripts/api/client.js#L1-L113) handles request timeout, cancellation and response decoding. The [chat component](../spring-petclinic-api-gateway/src/main/resources/static/scripts/components/ChatBox.js#L8-L78) stores local message history and sanitizes rendered Markdown before inserting HTML.

```plantuml
@startuml
component "index.html / import map" as Index
component "Vue Router" as Router
component "Owner, Pet, Visit, Vet pages" as Pages
component "api/client.js" as Client
component "ChatBox" as Chat
component "Gateway HTTP API" as Gateway
Index --> Router
Router --> Pages
Pages --> Client
Chat --> Client
Client --> Gateway
@enduml
```

## API

The client exports `request(url, options = {})`, `jsonRequest(method, body)`, `requireArray(value, message)` and `requireObject(value, message)`. It also exports `ApiError`, carrying status, payload, timeout and cancellation details. The default request timeout is 15000 milliseconds, and empty response bodies become `null`.

| Browser route | Screen purpose |
|---|---|
| `/` and `/welcome` | Welcome page; `/welcome` redirects |
| `/owners` | Owner list |
| `/owners/new` | Owner creation |
| `/owners/details/:ownerId` | Aggregated owner details |
| `/owners/:ownerId/edit` | Owner update |
| `/owners/:ownerId/new-pet` | Pet creation |
| `/owners/:ownerId/pets/:petId` | Pet update |
| `/owners/:ownerId/pets/:petId/visits` | Visit history and form |
| `/vets` | Veterinarian list |

## Dependencies

The [gateway dependency properties](../spring-petclinic-api-gateway/pom.xml#L17-L25) and [WebJars declarations](../spring-petclinic-api-gateway/pom.xml#L105-L139) pin the browser libraries. Vue is declared at 3.5.17, Vue Router at 4.5.1 and Bootstrap at 5.3.3. The UI depends on gateway HTTP contracts, not Java entity classes directly.

## Setup

Serve the UI through the gateway so its absolute `/api/...` and `/webjars/...` URLs resolve correctly. Chat history uses the `petclinic.chat.messages` localStorage key. This browser history is separate from the server-side chat-memory advisor and does not establish server conversation isolation.

## Examples

Open `/owners`, select an owner, then use that owner's pet and visit screens to follow the clinic workflow. To inspect an API problem, check browser network requests and their `ApiError` details. The helper below shows the existing client contract for posting a JSON body; its implementation is linked above.

```javascript
import { jsonRequest, request } from './api/client.js';

const result = await request('/api/genai/chatclient',
    jsonRequest('POST', 'List the pet owners'));
console.log(result);
```

# 10. Generative AI Service

## Overview

The `org.springframework.samples.petclinic.genai` package starts [GenAIServiceApplication](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/GenAIServiceApplication.java#L25-L32). [PetclinicChatClient](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/PetclinicChatClient.java#L19-L71) combines a system prompt, memory and tool callbacks so the assistant can answer clinic questions and perform supported writes. This is not a read-only search interface.

## Architecture

[AIBeanConfiguration](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/AIBeanConfiguration.java#L16-L29) creates an in-memory simple vector store and a load-balanced WebClient builder. [AIDataProvider](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/AIDataProvider.java#L27-L91) performs owner and pet HTTP operations and veterinarian similarity search. The package-private [PetclinicTools](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/PetclinicTools.java#L27-L81) exposes four model-callable tools rather than HTTP controller routes.

```plantuml
@startuml
start
:ApplicationStartedEvent;
if (classpath vectorstore.json exists?) then (yes)
  :Load saved SimpleVectorStore;
else (no)
  :Fetch vets from vets-service;
  :Read JSON as documents;
  :Add documents and compute embeddings;
  :Save store to a temporary file;
endif
stop
@enduml
```

[VectorStoreController](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/VectorStoreController.java#L36-L109) is a component listening for application startup, despite its controller-like name. The classpath snapshot avoids re-embedding on normal startup, but it can become stale when live veterinarian data changes. Its fallback writes a temporary file with POSIX permissions, which deserves platform testing on Windows.

The `.dto` package defines independent transport records rather than JPA entities. It includes [OwnerDetails](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/dto/OwnerDetails.java#L25-L34), [PetDetails](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/dto/PetDetails.java#L25-L32), [PetRequest](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/dto/PetRequest.java#L27-L34), [PetType](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/dto/PetType.java#L23-L24), [VisitDetails](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/dto/VisitDetails.java#L23-L28), [Vet](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/dto/Vet.java#L25-L30) and [Specialty](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/dto/Specialty.java#L24-L28). These shapes let AI clients deserialize clinic data without importing other services' models.

## API

The HTTP endpoint is `POST /chatclient`, or `/api/genai/chatclient` through the gateway. Its Java signature is `exchange(String query): String`. On an exception it logs the failure and returns an unavailable message without setting a distinct HTTP error status in that method.

| Tool signature | Purpose and result |
|---|---|
| `listOwners(): List<OwnerDetails>` | Fetch current owners through customers service |
| `addOwnerToPetclinic(OwnerRequest): OwnerDetails` | Create an owner through customers service |
| `listVets(Vet vetRequest): List<String>` | Search embedded vet documents; request may be null |
| `addPetToOwner(int ownerId, PetRequest): PetDetails` | Create a pet for an owner |

The data provider uses the first instance returned by `DiscoveryClient.getInstances("customers-service")`. It has no explicit empty-list fallback there. Vet search selects top K of 20, or 50 for a null request, so it is not a complete live veterinarian count API.

The startup component exposes `loadVetDataToVectorStoreOnStartup(ApplicationStartedEvent): void`, which may throw `IOException`. Its helper `convertListToJsonResource(List<Vet>): Resource` returns null after a JSON serialization exception. The chat client's prompt mentions visits, but the four registered tools do not include a visit write or lookup operation.

## Dependencies

The [GenAI POM](../spring-petclinic-genai-service/pom.xml#L23-L81) selects the OpenAI model starter and vector-store support. Azure's starter is commented out, so Azure configuration keys alone do not switch providers. The module also depends on Eureka, Config and reactive gateway infrastructure for its clients and runtime.

## Setup

The [AI YAML](../spring-petclinic-genai-service/src/main/resources/application.yml#L1-L45) sets reactive application type, service name `genai-service` and the default `production` profile. OpenAI uses `OPENAI_API_KEY`, with a `demo` fallback, model `gpt-4o-mini` and temperature 0.7. Azure configuration references `AZURE_OPENAI_KEY`, `AZURE_OPENAI_ENDPOINT` and deployment `gpt-4o` for a build using the Azure starter.

The non-Docker import also permits an optional classpath `creds.yaml`. Keep real keys out of source control and do not paste them into examples or diagnostic logs. The chat-memory advisor sets order 10; that value is advisor ordering, not an enforced ten-message history limit.

## Examples

Send a JSON string body through the gateway to match the browser's chat submission. A working provider key is needed for a real answer. Begin with a read request before trying tools that create owners or pets.

```bash
curl -X POST http://localhost:8080/api/genai/chatclient \
  -H 'Content-Type: application/json' \
  --data '"List the pet owners"'
```

The following provider excerpt shows the actual vet-search limit behavior. It supports a bounded similarity search rather than an exhaustive query. Its source is the linked `AIDataProvider` method.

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

The `org.springframework.samples.petclinic.admin` package contains [SpringBootAdminApplication](../spring-petclinic-admin-server/src/main/java/org/springframework/samples/petclinic/admin/SpringBootAdminApplication.java#L23-L31). It enables Spring Boot Admin and discovery integration to monitor the service fleet. It does not implement clinic CRUD endpoints.

## Architecture

Admin uses discovery to locate applications and the framework's monitoring UI to present them. The monitoring experience depends on effective management settings and network reachability. Its entry point delegates behavior to the framework annotations shown in the application source.

```plantuml
@startuml
actor Operator
component "Admin Server UI" as Admin
component Eureka
component "Discovered applications" as Apps
Operator --> Admin
Admin --> Eureka : discovery
Admin --> Apps : management access
@enduml
```

## API

The startup signature is `main(String[] args): void`. The UI comes from Spring Boot Admin rather than a repository-defined controller contract. Compose publishes its root at port 9090.

## Dependencies

The [POM](../spring-petclinic-admin-server/pom.xml#L18-L63) declares Spring Boot Admin server and UI at 4.0.2. It also includes Config, Eureka client, Caffeine and Jolokia. These are operational dependencies rather than dependencies on domain model modules.

## Setup

The [local YAML](../spring-petclinic-admin-server/src/main/resources/application.yml#L1-L13) sets `admin-server` as the application name and imports Config Server. The Docker profile uses the container hostname for that import. Confirm management endpoint exposure in effective configuration when an application appears unreachable in Admin.

## Examples

Open the Admin root after discovery and applications have started. Use it alongside service logs rather than treating a UI entry as proof that every downstream business operation works. This request checks the published UI address.

```bash
curl -I http://localhost:9090/
```

# 12. Operations and Troubleshooting

## Metrics and Tracing

The [Prometheus configuration](../docker/prometheus/prometheus.yml#L1-L32) scrapes every 15 seconds. It targets gateway, customers, visits and vets at `/actuator/prometheus`, plus Prometheus itself. It does not list GenAI, Admin, discovery or Config Server as separate scrape jobs.

The [Compose topology](../docker-compose.yml#L116-L161) supplies Zipkin, Grafana and Prometheus containers. Zipkin-related dependencies are declared in several application POMs, but the presence of a tracing container does not establish every effective exporter setting. Container targets use service DNS names, so a mixed host-JAR/container workflow needs separate attention to network reachability.

## Failure Diagnosis

Use this table to locate the nearest checked-in evidence when startup or requests fail. Diagnose the infrastructure and effective settings before changing business code. The commands in this guide are workflow instructions, not recorded runtime validation results.

| Symptom | Check and action |
|---|---|
| Config Server cannot serve settings | Check Git access and label in [server YAML](../spring-petclinic-config-server/src/main/resources/application.yml#L1-L11); use the native backend if configured local files are intended |
| Gateway returns unavailable | Inspect downstream logs and Eureka registration; compare route prefixes with [gateway YAML](../spring-petclinic-api-gateway/src/main/resources/application.yml#L20-L45) |
| Owner loads without visit history | Check the visits service; the [aggregation fallback](../spring-petclinic-api-gateway/src/main/java/org/springframework/samples/petclinic/api/boundary/web/ApiGatewayController.java#L54-L82) intentionally returns no visits on failure |
| Local service binds an unexpected port | Inspect remote config; most local application YAML files do not declare their topology port |
| Chat returns unavailable text | Inspect provider credentials, model access and customers-service discovery; the chat handler catches exceptions |
| Vet chat data differs from directory | Check the embedded vector snapshot and [startup loader](../spring-petclinic-genai-service/src/main/java/org/springframework/samples/petclinic/genai/VectorStoreController.java#L49-L90) |
| Windows vector rebuild fails | Check the loader's POSIX temporary-file attribute use; normal snapshot loading bypasses that branch |
| Docker build fails extracting layers | Inspect the shared [Dockerfile](../docker/Dockerfile#L1-L28) and the actual packaged JAR's supported extraction mode |

Several module POMs set image exposure to 8081 even when Compose expects another port. The [visits POM](../spring-petclinic-visits-service/pom.xml#L17-L20) also uses `docker.exposed.port` rather than the parent's `docker.image.exposed.port`. Image metadata, container port publication and Spring's listening port are different settings; compare all three when a container is up but unreachable.

## Operational Safety

The [run helper](../scripts/run_all.sh#L63-L87) checks for built JARs, then kills matching Petclinic processes and tears down Compose resources. The [stop helper](../scripts/stop_all.sh#L10-L15) also uses broad process matching and forced container removal. Review these scripts before using them on a machine with other Petclinic work, and do not treat them as harmless status commands.

Compose sets 512M memory limits for application services and Zipkin, and 256M for Grafana and Prometheus. These are configured limits rather than measured workload requirements. Load testing is needed before applying this demonstration topology to production traffic.

The [Chaos Monkey guide](../scripts/chaos/README.md#L5-L24) describes exception, latency, memory and kill-application attacks. Enable the intended profile explicitly and use these experiments only in an isolated environment. A POST retry in gateway configuration also warrants checking duplicate-write behavior during outage tests.

AI tools can write owner and pet data and can send clinic information to the configured model provider. Chat messages persist in browser localStorage, and the server enables debug logging for chat advisors. Review access control, data retention, secret handling and log exposure before making this demo accessible to real users.

# 13. Testing and Extension

## Test Workflows

The [CI workflow](../.github/workflows/maven-build.yml#L6-L29) runs on pushes and pull requests targeting `main`. It builds on Ubuntu with Java 17 and Maven package. Use the reactor build locally to detect dependency or compilation issues across all modules.

```powershell
.\mvnw.cmd test
.\mvnw.cmd -pl spring-petclinic-customers-service -am test
.\mvnw.cmd -pl spring-petclinic-api-gateway -am test
```

The source tree includes controller tests for pets, visits and vets, and gateway tests for aggregation, fallback, HTML routing and the visits client. The [customers test YAML](../spring-petclinic-customers-service/src/test/resources/application-test.yml#L1-L17) disables Config and Eureka and selects HSQLDB initialization scripts. This reduces infrastructure needs for those tests, but it is not evidence that every module's context test is offline or that tests have passed here.

## Extension Points

Add customer persistence queries in the existing repository interfaces and keep request-to-entity copying in the mapper package. Extend visit batch reads when a gateway view needs data for several pets rather than creating one network call per pet. Keep transport records local to gateway and GenAI to preserve module boundaries.

Add gateway routes in the existing WebFlux route configuration and test prefix stripping and fallback behavior. The [gateway Maven profiles](../spring-petclinic-api-gateway/pom.xml#L166-L229) include SCSS resource compilation and WebJar extraction configuration. Inspect profile activation before expecting a stylesheet edit to regenerate CSS.

Extend AI behavior through annotated tools and the provider boundary rather than assuming the system prompt creates missing operations. Changing the live vet directory does not update an embedded vector snapshot automatically. Validate tool write payloads and conversation isolation before adding broader clinic actions.

## Source and Scope

Source links are relative to the final document in `.opencode/generated_document.md`; line fragments identify the inspected source ranges. Intermediate copies under `.opencode/tmp` retain that final-location link base. PlantUML blocks are textual diagrams and require a compatible renderer for graphical output.

This guide describes the current working-tree code and checked-in configuration, not deleted top-level documentation or remote configuration contents. Java declarations were inspected with Tree-sitter, including records and package-private controllers. The separate package-coverage extractor recognizes public classes and interfaces but omits records and package-private types, so API coverage must also be checked against the controller and DTO sources.
