# Spring Petclinic Developer Guide

## Table of Contents

- [1. Project and Quick Start](#1-project-and-quick-start)
- [2. Application Bootstrap Module](#2-application-bootstrap-module): [Overview](#overview), [Architecture](#architecture), [Public API](#public-api), [Dependencies](#dependencies), [Configuration](#configuration), [Usage Examples](#usage-examples)
- [3. Shared Model Module](#3-shared-model-module): [Overview](#overview-1), [Architecture](#architecture-1), [Public API](#public-api-1), [Dependencies](#dependencies-1), [Configuration](#configuration-1), [Usage Examples](#usage-examples-1)
- [4. Owner and Pet Module](#4-owner-and-pet-module): [Overview](#overview-2), [Architecture](#architecture-2), [Public API](#public-api-2), [Dependencies](#dependencies-2), [Configuration](#configuration-2), [Usage Examples](#usage-examples-2)
- [5. Veterinarian Directory Module](#5-veterinarian-directory-module): [Overview](#overview-3), [Architecture](#architecture-3), [Public API](#public-api-3), [Dependencies](#dependencies-3), [Configuration](#configuration-3), [Usage Examples](#usage-examples-3)
- [6. System and Web Module](#6-system-and-web-module): [Overview](#overview-4), [Architecture](#architecture-4), [Public API](#public-api-4), [Dependencies](#dependencies-4), [Configuration](#configuration-4), [Usage Examples](#usage-examples-4)
- [7. Persistence and Configuration](#7-persistence-and-configuration)
- [8. Templates and User Workflows](#8-templates-and-user-workflows)
- [9. Tests and Development](#9-tests-and-development)
- [10. Deployment and Troubleshooting](#10-deployment-and-troubleshooting)

## 1. Project and Quick Start

Spring Petclinic demonstrates a server-rendered clinic application for managing owners, pets and visits, and browsing veterinarians. Its navigation exposes owner search, the veterinarian directory and a deliberate error demonstration ([layout.html:L39-L60](../src/main/resources/templates/fragments/layout.html#L39-L60)).

The project is a Spring MVC monolith with controllers calling Spring Data repositories directly, rather than a separate service implementation. The owner request flow and repository inheritance show this boundary ([OwnerController.java:L48-L86](../src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java#L48-L86), [OwnerRepository.java:L36-L60](../src/main/java/org/springframework/samples/petclinic/owner/OwnerRepository.java#L36-L60)).

| Area | Declared implementation | Source |
|---|---|---|
| Runtime/build | Java 17, Spring Boot 4.1.0, project 4.0.0-SNAPSHOT | [pom.xml:L5-L20](../pom.xml#L5-L20) |
| Web and validation | Spring MVC, Thymeleaf, Jakarta Validation | [pom.xml:L50-L65](../pom.xml#L50-L65) |
| Persistence | Spring Data JPA, H2, MySQL, PostgreSQL | [pom.xml:L50-L53](../pom.xml#L50-L53), [pom.xml:L76-L95](../pom.xml#L76-L95) |
| Cache and operations | Spring Cache, Caffeine, JCache API, Actuator | [pom.xml:L40-L70](../pom.xml#L40-L70), [pom.xml:L81-L85](../pom.xml#L81-L85) |
| Front end | Bootstrap 5.3.8, Font Awesome 4.7.0, SCSS | [pom.xml:L25-L33](../pom.xml#L25-L33), [pom.xml:L351-L367](../pom.xml#L351-L367) |
| Build alternatives | Maven and Gradle wrappers; Gradle Java 17 toolchain | [build.gradle:L1-L25](../build.gradle#L1-L25) |

Use a JDK matching the declared build requirement and allow the wrapper to download its build tool and dependencies. The following commands are usage instructions, not a claim that this checkout has been built successfully ([pom.xml:L185-L203](../pom.xml#L185-L203)).

Run from the repository root on Windows PowerShell:

```powershell
java -version
.\mvnw.cmd spring-boot:run
# Alternative build tool:
.\gradlew.bat bootRun
```

On POSIX shells, the equivalent entry points are `./mvnw spring-boot:run` and `./gradlew bootRun`. Start with the default H2 configuration; the property file selects database scripts without requiring an external database profile ([application.properties:L1-L13](../src/main/resources/application.properties#L1-L13)).

| Repository area | Responsibility |
|---|---|
| `src/main/java` | Bootstrap and the `model`, `owner`, `vet`, `system` packages described below |
| `src/main/resources` | Database scripts, templates, message bundles and static assets |
| `src/main/scss` | Stylesheet sources compiled through the Maven `css` profile |
| `src/test/java` | Unit, MVC, JPA, full-context and external-database tests |
| `src/test/jmeter` | JMeter test plan |
| `src/checkstyle` | NoHTTP Checkstyle configuration |
| `.github/workflows` | Maven, Gradle and Kubernetes CI jobs |
| `k8s` | Application and PostgreSQL manifests |

## 2. Application Bootstrap Module

## Overview

The `org.springframework.samples.petclinic` package owns application startup and native runtime hints. [PetClinicApplication](../src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java#L28-L36) imports [PetClinicRuntimeHints](../src/main/java/org/springframework/samples/petclinic/PetClinicRuntimeHints.java#L25-L36), keeping deployment metadata close to the entry point.

## Architecture

Startup delegates to Spring Boot rather than manually constructing controllers or repositories. The imported hints register database and message resources plus serialization metadata for selected domain types ([PetClinicRuntimeHints.java:L27-L35](../src/main/java/org/springframework/samples/petclinic/PetClinicRuntimeHints.java#L27-L35)).

```plantuml
@startuml
class PetClinicApplication
class PetClinicRuntimeHints
interface RuntimeHintsRegistrar
PetClinicApplication --> PetClinicRuntimeHints : imports hints
PetClinicRuntimeHints ..|> RuntimeHintsRegistrar
PetClinicApplication --> SpringApplication : run
@enduml
```

## Public API

| Signature | Parameters and result | Evidence |
|---|---|---|
| `static void main(String[] args)` | Passes startup arguments to Spring Boot; returns no value | [PetClinicApplication.java:L32-L34](../src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java#L32-L34) |
| `void registerHints(RuntimeHints hints, ClassLoader classLoader)` | Adds resource patterns and Java serialization hints to the supplied registry | [PetClinicRuntimeHints.java:L27-L36](../src/main/java/org/springframework/samples/petclinic/PetClinicRuntimeHints.java#L27-L36) |

## Dependencies

The bootstrap depends on Spring Boot and Spring AOT APIs. The hint registrar also references the shared identity/person types and veterinarian entity to register serialization support ([PetClinicRuntimeHints.java:L19-L35](../src/main/java/org/springframework/samples/petclinic/PetClinicRuntimeHints.java#L19-L35)).

## Configuration

The application imports its hints with `@ImportRuntimeHints`, while the build declares GraalVM native tooling. The hints include `db/*`, `db/*/*`, `messages/*` and `mysql-default-conf`; these are registrations, not proof that every matching resource exists ([PetClinicApplication.java:L28-L30](../src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java#L28-L30), [PetClinicRuntimeHints.java:L29-L35](../src/main/java/org/springframework/samples/petclinic/PetClinicRuntimeHints.java#L29-L35), [pom.xml:L251-L254](../pom.xml#L251-L254)).

## Usage Examples

Use the wrapper command in Chapter 1 for normal startup. The entry point below is the actual delegation in [PetClinicApplication.java:L28-L34](../src/main/java/org/springframework/samples/petclinic/PetClinicApplication.java#L28-L34), shown without its annotations or imports:

```java
public class PetClinicApplication {

    public static void main(String[] args) {
        SpringApplication.run(PetClinicApplication.class, args);
    }
}
```

## 3. Shared Model Module

## Overview

The `org.springframework.samples.petclinic.model` package supplies reusable mapped superclasses rather than standalone business tables. [BaseEntity](../src/main/java/org/springframework/samples/petclinic/model/BaseEntity.java#L32-L49), [NamedEntity](../src/main/java/org/springframework/samples/petclinic/model/NamedEntity.java#L30-L49) and [Person](../src/main/java/org/springframework/samples/petclinic/model/Person.java#L28-L55) centralize identifiers, display names and person names.

## Architecture

Identity uses an `Integer` field generated with the IDENTITY strategy, and a null identifier marks an object as new. The two subclasses add different name shapes so pet/type/specialty records and owner/vet records can share only the fields they need ([BaseEntity.java:L35-L49](../src/main/java/org/springframework/samples/petclinic/model/BaseEntity.java#L35-L49), [NamedEntity.java:L30-L35](../src/main/java/org/springframework/samples/petclinic/model/NamedEntity.java#L30-L35), [Person.java:L28-L39](../src/main/java/org/springframework/samples/petclinic/model/Person.java#L28-L39)).

```plantuml
@startuml
class BaseEntity { Integer id }
class NamedEntity { String name }
class Person { String firstName; String lastName }
BaseEntity <|-- NamedEntity
BaseEntity <|-- Person
NamedEntity <|-- Pet
NamedEntity <|-- PetType
NamedEntity <|-- Specialty
Person <|-- Owner
Person <|-- Vet
BaseEntity <|-- Visit
@enduml
```

## Public API

| Type | Public contract | Evidence |
|---|---|---|
| Identity superclass | `Integer getId()`, `void setId(Integer id)`, `boolean isNew()`; new means null ID | [BaseEntity.java:L39-L49](../src/main/java/org/springframework/samples/petclinic/model/BaseEntity.java#L39-L49) |
| Named superclass | `String getName()`, `void setName(String name)`, `String toString()`; string form substitutes `"<null>"` for null | [NamedEntity.java:L37-L49](../src/main/java/org/springframework/samples/petclinic/model/NamedEntity.java#L37-L49) |
| Person superclass | `String getFirstName()`, `void setFirstName(String firstName)`, `String getLastName()`, `void setLastName(String lastName)` | [Person.java:L41-L55](../src/main/java/org/springframework/samples/petclinic/model/Person.java#L41-L55) |

## Dependencies

These types depend on Jakarta Persistence and Jakarta Validation, not on controllers or repositories. Business entities inherit them, keeping shared fields independent of individual request workflows ([BaseEntity.java:L18-L33](../src/main/java/org/springframework/samples/petclinic/model/BaseEntity.java#L18-L33), [Person.java:L18-L29](../src/main/java/org/springframework/samples/petclinic/model/Person.java#L18-L29)).

## Configuration

Person first and last names must be nonblank and at most 30 characters long. The named superclass requires a nonblank name, while pet-specific maximum length validation lives in the owner package ([Person.java:L31-L39](../src/main/java/org/springframework/samples/petclinic/model/Person.java#L31-L39), [NamedEntity.java:L33-L35](../src/main/java/org/springframework/samples/petclinic/model/NamedEntity.java#L33-L35), [PetValidator.java:L34-L48](../src/main/java/org/springframework/samples/petclinic/owner/PetValidator.java#L34-L48)).

## Usage Examples

Check the new-object contract before writing persistence-dependent logic. The implementation of [BaseEntity.isNew](../src/main/java/org/springframework/samples/petclinic/model/BaseEntity.java#L47-L49) is a null-ID test; setting a name alone does not persist an entity.

```java
class EntityStateExample {
    boolean isUnsaved() {
        NamedEntity entity = new NamedEntity();
        entity.setName("cat");
        return entity.isNew();
    }
}
```

## 4. Owner and Pet Module

## Overview

The `org.springframework.samples.petclinic.owner` package owns owner lookup, owner updates, pet editing and visit booking. [Owner](../src/main/java/org/springframework/samples/petclinic/owner/Owner.java#L48-L70), [Pet](../src/main/java/org/springframework/samples/petclinic/owner/Pet.java#L44-L59), [PetType](../src/main/java/org/springframework/samples/petclinic/owner/PetType.java#L26-L30) and [Visit](../src/main/java/org/springframework/samples/petclinic/owner/Visit.java#L35-L52) model the data used by these workflows.

## Architecture

Controllers are package-private Spring components with constructor-injected repositories, while entities, repository interfaces, the formatter and validator form the public Java surface. The controllers save pet and visit changes through the owner aggregate instead of dedicated pet or visit repositories ([OwnerController.java:L48-L57](../src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java#L48-L57), [PetController.java:L47-L60](../src/main/java/org/springframework/samples/petclinic/owner/PetController.java#L47-L60), [VisitController.java:L97-L111](../src/main/java/org/springframework/samples/petclinic/owner/VisitController.java#L97-L111)).

The owner-to-pets and pet-to-visits associations use eager fetching and cascade all operations. Pet names sort within an owner, and visit dates sort ascending within a pet ([Owner.java:L67-L70](../src/main/java/org/springframework/samples/petclinic/owner/Owner.java#L67-L70), [Pet.java:L56-L59](../src/main/java/org/springframework/samples/petclinic/owner/Pet.java#L56-L59)).

```plantuml
@startuml
actor Browser
participant PetController
participant PetValidator
participant OwnerRepository
database SQL
Browser -> PetController : POST /owners/{ownerId}/pets/new
PetController -> OwnerRepository : findById(ownerId)
PetController -> PetValidator : validate(pet, errors)
PetController -> PetController : check duplicate name and birth date
alt validation errors
  PetController --> Browser : pets/createOrUpdatePetForm
else valid
  PetController -> OwnerRepository : saveAndFlush(owner)
  OwnerRepository -> SQL : persist aggregate
  alt unique_owner_pet_name violation
    PetController --> Browser : form with duplicate name error
  else saved
    PetController --> Browser : redirect to owner details
  end
end
@enduml
```

## Public API

| Interface or helper | Parameters, returns and failure behavior | Source |
|---|---|---|
| `Page<Owner> findByLastNameStartingWith(String lastName, Pageable pageable)` | Prefix search with Spring Data pagination | [OwnerRepository.java:L36-L45](../src/main/java/org/springframework/samples/petclinic/owner/OwnerRepository.java#L36-L45) |
| `Optional<Owner> findById(Integer id)` | Empty result when no owner exists | [OwnerRepository.java:L47-L60](../src/main/java/org/springframework/samples/petclinic/owner/OwnerRepository.java#L47-L60) |
| `List<PetType> findPetTypes()` | Returns types ordered by name; interface also inherits JPA operations | [PetTypeRepository.java:L30-L37](../src/main/java/org/springframework/samples/petclinic/owner/PetTypeRepository.java#L30-L37) |
| `PetTypeFormatter(PetTypeRepository types)` | Injects the type lookup repository | [PetTypeFormatter.java:L36-L43](../src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java#L36-L43) |
| `String print(PetType petType, Locale locale)` | Returns the type name or `"<null>"` | [PetTypeFormatter.java:L45-L49](../src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java#L45-L49) |
| `PetType parse(String text, Locale locale)` | Exact name match; throws `ParseException` if absent | [PetTypeFormatter.java:L51-L60](../src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java#L51-L60) |
| `void validate(Object obj, Errors errors)` | Adds field errors for a pet; `boolean supports(Class<?> clazz)` accepts pet-compatible classes | [PetValidator.java:L38-L67](../src/main/java/org/springframework/samples/petclinic/owner/PetValidator.java#L38-L67) |

| Entity operations | Contract | Source |
|---|---|---|
| Owner contact properties | String getter/setter pairs for address, city and telephone | [Owner.java:L72-L94](../src/main/java/org/springframework/samples/petclinic/owner/Owner.java#L72-L94) |
| `List<Pet> getPets()`, `void addPet(Pet pet)` | Returns the backing list; ignores null, repeated object and repeated persisted ID additions | [Owner.java:L96-L113](../src/main/java/org/springframework/samples/petclinic/owner/Owner.java#L96-L113) |
| `Pet getPet(String name)`, `Pet getPet(Integer id)`, `Pet getPet(String name, boolean ignoreNew)` | Returns a matching pet or null; name match ignores case; the flag can exclude unsaved pets | [Owner.java:L120-L157](../src/main/java/org/springframework/samples/petclinic/owner/Owner.java#L120-L157) |
| `String toString()`, `void addVisit(Integer petId, Visit visit)` | String form includes owner details; visit attachment asserts nonnull identifiers, visit and matching pet | [Owner.java:L159-L186](../src/main/java/org/springframework/samples/petclinic/owner/Owner.java#L159-L186) |
| Pet properties and visits | `LocalDate getBirthDate()/void setBirthDate(LocalDate birthDate)`, `PetType getType()/void setType(PetType type)`, `Collection<Visit> getVisits()`, `void addVisit(Visit visit)` | [Pet.java:L61-L83](../src/main/java/org/springframework/samples/petclinic/owner/Pet.java#L61-L83) |
| Visit constructor and properties | `Visit()` defaults to tomorrow; `LocalDate getDate()/void setDate(LocalDate date)` and `String getDescription()/void setDescription(String description)` | [Visit.java:L50-L68](../src/main/java/org/springframework/samples/petclinic/owner/Visit.java#L50-L68) |

These HTTP routes are MVC form/view interfaces, not a JSON CRUD API. Successful writes redirect to owner details, while field errors normally return the corresponding form view ([OwnerController.java:L77-L87](../src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java#L77-L87), [PetController.java:L107-L137](../src/main/java/org/springframework/samples/petclinic/owner/PetController.java#L107-L137)).

| HTTP route | Input and output | Handler evidence |
|---|---|---|
| GET/POST `/owners/new` | New-owner form; POST binds validated owner fields | [OwnerController.java:L72-L87](../src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java#L72-L87) |
| GET `/owners/find` | Returns `owners/findOwners` | [OwnerController.java:L89-L92](../src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java#L89-L92) |
| GET `/owners` | `lastName` prefix and `page` (default 1); find form, detail redirect or `owners/ownersList` | [OwnerController.java:L94-L145](../src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java#L94-L145) |
| GET/POST `/owners/{ownerId}/edit` | Owner edit form; validated save or ID mismatch handling | [OwnerController.java:L148-L171](../src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java#L148-L171) |
| GET `/owners/{ownerId}` | `ModelAndView` for `owners/ownerDetails`; absent owner throws `IllegalArgumentException` | [OwnerController.java:L178-L185](../src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java#L178-L185) |
| GET/POST `/owners/{ownerId}/pets/new` | Pet form; POST accepts name, birthDate and type | [PetController.java:L48-L49](../src/main/java/org/springframework/samples/petclinic/owner/PetController.java#L48-L49), [PetController.java:L100-L137](../src/main/java/org/springframework/samples/petclinic/owner/PetController.java#L100-L137) |
| GET/POST `/owners/{ownerId}/pets/{petId}/edit` | Pet edit form and aggregate save | [PetController.java:L139-L199](../src/main/java/org/springframework/samples/petclinic/owner/PetController.java#L139-L199) |
| GET/POST `/owners/{ownerId}/pets/{petId}/visits/new` | Visit form and booking with date and description | [VisitController.java:L90-L111](../src/main/java/org/springframework/samples/petclinic/owner/VisitController.java#L90-L111) |

Owner search trims surrounding whitespace and treats an omitted last name as an empty prefix. It uses five records per page, redirects invalid pages to page 1, reports no match on the search form, and redirects directly when exactly one owner matches ([OwnerController.java:L94-L145](../src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java#L94-L145)).

## Dependencies

The package uses the shared model, Spring MVC binding/validation and Spring Data JPA. [PetTypeFormatter](../src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java#L36-L60) converts form type names through [PetTypeRepository](../src/main/java/org/springframework/samples/petclinic/owner/PetTypeRepository.java#L30-L37), while the pet controller installs [PetValidator](../src/main/java/org/springframework/samples/petclinic/owner/PetValidator.java#L32-L67) explicitly ([PetController.java:L94-L98](../src/main/java/org/springframework/samples/petclinic/owner/PetController.java#L94-L98)).

## Configuration

Owners require nonblank address, city and telephone, with maximum address length 255, city length 80 and exactly ten telephone digits. All three controllers block binding of `id` and nested `*.id`, so request forms cannot freely overwrite aggregate identifiers ([Owner.java:L52-L65](../src/main/java/org/springframework/samples/petclinic/owner/Owner.java#L52-L65), [OwnerController.java:L59-L62](../src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java#L59-L62), [PetController.java:L89-L98](../src/main/java/org/springframework/samples/petclinic/owner/PetController.java#L89-L98), [VisitController.java:L51-L54](../src/main/java/org/springframework/samples/petclinic/owner/VisitController.java#L51-L54)).

Pet validation requires a nonblank name of at most 30 characters, a type for new pets and a birth date. The controller additionally rejects future birth dates and duplicate names within an owner, then catches only integrity failures whose message identifies `unique_owner_pet_name`; unrelated integrity failures propagate ([PetValidator.java:L38-L59](../src/main/java/org/springframework/samples/petclinic/owner/PetValidator.java#L38-L59), [PetController.java:L107-L136](../src/main/java/org/springframework/samples/petclinic/owner/PetController.java#L107-L136), [PetController.java:L144-L205](../src/main/java/org/springframework/samples/petclinic/owner/PetController.java#L144-L205)).

Visit descriptions must be nonblank and no longer than 255 characters. The constructor and form minimum date use tomorrow, and the POST handler rejects a nonnull date that is today or earlier; the date field itself has no `@NotNull` annotation, so this is not a blanket guarantee that every missing-date case is rejected ([Visit.java:L39-L52](../src/main/java/org/springframework/samples/petclinic/owner/Visit.java#L39-L52), [VisitController.java:L83-L111](../src/main/java/org/springframework/samples/petclinic/owner/VisitController.java#L83-L111)).

## Usage Examples

Open `/owners/find`, submit a last-name prefix, then use owner details to add or edit a pet. The details template links directly to pet editing and visit booking, so those flows retain the owner context ([ownerDetails.html:L36-L39](../src/main/resources/templates/owners/ownerDetails.html#L36-L39), [ownerDetails.html:L71-L74](../src/main/resources/templates/owners/ownerDetails.html#L71-L74)).

The example below illustrates the in-memory attachment API, not a database write. It uses [Owner.addPet](../src/main/java/org/springframework/samples/petclinic/owner/Owner.java#L100-L113) and [Pet.setBirthDate](../src/main/java/org/springframework/samples/petclinic/owner/Pet.java#L61-L63); a request must also supply a valid type and save the owner to persist a new pet.

```java
class PetAttachmentExample {
    void attach(Owner owner) {
        Pet pet = new Pet();
        pet.setName("Milo");
        pet.setBirthDate(java.time.LocalDate.of(2020, 1, 1));
        owner.addPet(pet);
    }
}
```

## 5. Veterinarian Directory Module

## Overview

The `org.springframework.samples.petclinic.vet` package provides veterinarian listing rather than editing workflows. [Vet](../src/main/java/org/springframework/samples/petclinic/vet/Vet.java#L43-L72), [Specialty](../src/main/java/org/springframework/samples/petclinic/vet/Specialty.java#L28-L32), [Vets](../src/main/java/org/springframework/samples/petclinic/vet/Vets.java#L30-L41) and [VetRepository](../src/main/java/org/springframework/samples/petclinic/vet/VetRepository.java#L38-L56) supply the records, response wrapper and read access.

## Architecture

The package-private [VetController](../src/main/java/org/springframework/samples/petclinic/vet/VetController.java#L36-L79) supports a paginated HTML directory and a response-body list. The entity eagerly fetches its many-to-many specialties through `vet_specialties` and returns them sorted by name ([Vet.java:L47-L64](../src/main/java/org/springframework/samples/petclinic/vet/Vet.java#L47-L64)).

```plantuml
@startuml
class VetController
interface VetRepository
class Vet
class Specialty
class Vets
VetController --> VetRepository
VetController --> Vets : wraps body response
Vets o-- "*" Vet
Vet "*" -- "*" Specialty : vet_specialties
@enduml
```

## Public API

| API | Contract | Evidence |
|---|---|---|
| `Collection<Vet> findAll() throws DataAccessException` | Read-only transaction, cached as `vets` | [VetRepository.java:L44-L46](../src/main/java/org/springframework/samples/petclinic/vet/VetRepository.java#L44-L46) |
| `Page<Vet> findAll(Pageable pageable) throws DataAccessException` | Same read-only/cache annotations, paginated output | [VetRepository.java:L54-L56](../src/main/java/org/springframework/samples/petclinic/vet/VetRepository.java#L54-L56) |
| `List<Specialty> getSpecialties()` | Sorted list; internal set access remains protected | [Vet.java:L52-L64](../src/main/java/org/springframework/samples/petclinic/vet/Vet.java#L52-L64) |
| `int getNrOfSpecialties()`, `void addSpecialty(Specialty specialty)` | Count or extend the specialty set | [Vet.java:L66-L72](../src/main/java/org/springframework/samples/petclinic/vet/Vet.java#L66-L72) |
| `List<Vet> getVetList()` | Lazily initializes and returns the wrapper's list | [Vets.java:L30-L41](../src/main/java/org/springframework/samples/petclinic/vet/Vets.java#L30-L41) |
| GET `/vets.html?page=1` | Five items per page; invalid page redirects to page 1; view `vets/vetList` | [VetController.java:L45-L69](../src/main/java/org/springframework/samples/petclinic/vet/VetController.java#L45-L69) |
| GET `/vets` | Response body of wrapper type, containing the complete repository list | [VetController.java:L72-L79](../src/main/java/org/springframework/samples/petclinic/vet/VetController.java#L72-L79) |

## Dependencies

The directory uses shared person/named superclasses and Spring Data's repository abstraction. Its methods explicitly declare read-only transactions and cache use, making caching a repository concern rather than controller-owned state ([Vet.java:L24-L45](../src/main/java/org/springframework/samples/petclinic/vet/Vet.java#L24-L45), [VetRepository.java:L18-L56](../src/main/java/org/springframework/samples/petclinic/vet/VetRepository.java#L18-L56)).

## Configuration

The repository names the cache `vets`, and the system package enables caching and supplies a JCache customizer for that name. The dependency list includes Caffeine, but the customizer does not specify a size limit, expiry policy or distributed cache ([CacheConfiguration.java:L31-L50](../src/main/java/org/springframework/samples/petclinic/system/CacheConfiguration.java#L31-L50), [pom.xml:L81-L85](../pom.xml#L81-L85)).

## Usage Examples

Browse `/vets.html` for the human-facing list, or request `/vets` with JSON content negotiation for the wrapper response. These paths share repository data but differ in pagination and rendering ([VetController.java:L45-L79](../src/main/java/org/springframework/samples/petclinic/vet/VetController.java#L45-L79)).

```bash
# Replace HOST with the running application's base address.
curl -H 'Accept: application/json' "$HOST/vets"
curl "$HOST/vets.html?page=1"
```

## 6. System and Web Module

## Overview

The `org.springframework.samples.petclinic.system` package groups cross-cutting web behavior. [WebConfiguration](../src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java#L23-L58) manages locale selection, while [CacheConfiguration](../src/main/java/org/springframework/samples/petclinic/system/CacheConfiguration.java#L31-L50), [WelcomeController](../src/main/java/org/springframework/samples/petclinic/system/WelcomeController.java#L22-L28) and [CrashController](../src/main/java/org/springframework/samples/petclinic/system/CrashController.java#L28-L35) handle caching and demonstration routes.

## Architecture

The locale resolver stores the chosen locale in the HTTP session and defaults to English. A locale-change interceptor watches the `lang` request parameter, allowing translated pages without separate locale-specific routes ([WebConfiguration.java:L32-L58](../src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java#L32-L58)).

```plantuml
@startuml
start
:Receive request;
if (lang parameter supplied?) then (yes)
  :LocaleChangeInterceptor updates session locale;
endif
:Resolve session locale, default English;
:Dispatch MVC handler;
:Render view using messages/messages;
stop
@enduml
```

## Public API

| Method or route | Contract | Evidence |
|---|---|---|
| `LocaleResolver localeResolver()` | Creates an English-default session resolver | [WebConfiguration.java:L32-L37](../src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java#L32-L37) |
| `LocaleChangeInterceptor localeChangeInterceptor()` | Creates an interceptor for `lang` | [WebConfiguration.java:L44-L49](../src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java#L44-L49) |
| `void addInterceptors(InterceptorRegistry registry)` | Registers the locale-change interceptor | [WebConfiguration.java:L55-L58](../src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java#L55-L58) |
| `JCacheManagerCustomizer petclinicCacheConfigurationCustomizer()` | Bean method on package-private cache configuration; creates `vets` with statistics enabled | [CacheConfiguration.java:L35-L50](../src/main/java/org/springframework/samples/petclinic/system/CacheConfiguration.java#L35-L50) |
| GET `/` | `String welcome()` returns `welcome` view | [WelcomeController.java:L25-L28](../src/main/java/org/springframework/samples/petclinic/system/WelcomeController.java#L25-L28) |
| GET `/oups` | `String triggerException()` deliberately throws a runtime exception | [CrashController.java:L31-L35](../src/main/java/org/springframework/samples/petclinic/system/CrashController.java#L31-L35) |

## Dependencies

Locale support uses Spring MVC's resolver, interceptor and configuration APIs. Cache support uses Spring Cache and the JCache API; the configuration class explains that provider-specific mechanisms must supply meaningful limits such as size ([WebConfiguration.java:L3-L11](../src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java#L3-L11), [CacheConfiguration.java:L40-L50](../src/main/java/org/springframework/samples/petclinic/system/CacheConfiguration.java#L40-L50)).

## Configuration

Message bundles use the basename `messages/messages`, and Spring logging defaults to INFO. The property file also exposes all Actuator web endpoints with an explicit development/testing warning, so this exposure is not a production-ready default ([application.properties:L15-L26](../src/main/resources/application.properties#L15-L26)).

## Usage Examples

Open `/?lang=de` to switch the session to German, or use `/?lang=es` for Spanish. Visit `/oups` only when checking the demonstration error flow; its exception is intentional rather than evidence of a database failure ([WebConfiguration.java:L39-L58](../src/main/java/org/springframework/samples/petclinic/system/WebConfiguration.java#L39-L58), [CrashController.java:L21-L35](../src/main/java/org/springframework/samples/petclinic/system/CrashController.java#L21-L35)).

## 7. Persistence and Configuration

The base property file selects H2 scripts, disables Hibernate DDL generation and disables Open EntityManager in View. It also applies snake-case physical naming and a batch fetch size of 16, so SQL initialization and entity mappings must stay aligned ([application.properties:L1-L13](../src/main/resources/application.properties#L1-L13)).

| Profile | URL variable and default | Credentials | Evidence |
|---|---|---|---|
| Default H2 | No explicit datasource URL in the base file | No explicit credentials in the base file | [application.properties:L1-L13](../src/main/resources/application.properties#L1-L13) |
| `mysql` | `MYSQL_URL`, default `jdbc:mysql://localhost/petclinic` | `MYSQL_USER` / `MYSQL_PASS`, both default `petclinic` | [application-mysql.properties:L1-L7](../src/main/resources/application-mysql.properties#L1-L7) |
| `postgres` | `POSTGRES_URL`, default `jdbc:postgresql://localhost/petclinic` | `POSTGRES_USER` / `POSTGRES_PASS`, both default `petclinic` | [application-postgres.properties:L1-L7](../src/main/resources/application-postgres.properties#L1-L7) |

For PostgreSQL development, start only its Compose service and activate the matching Spring profile. The image and credentials below come from [docker-compose.yml:L14-L21](../docker-compose.yml#L14-L21); the application override variables above are distinct from container-side settings such as `POSTGRES_PASSWORD`.

```powershell
docker compose up -d postgres
$env:SPRING_PROFILES_ACTIVE = 'postgres'
$env:POSTGRES_USER = 'petclinic'
$env:POSTGRES_PASS = 'petclinic'
.\mvnw.cmd spring-boot:run
```

For MySQL, start the `mysql` Compose service and activate `mysql` instead. Compose declares `mysql:9.7` on port 3306 and `postgres:18.4` on port 5432; these are checked-in image tags, not a guarantee of availability in a particular registry or environment ([docker-compose.yml:L1-L21](../docker-compose.yml#L1-L21)).

The H2 schema drops its tables before recreating them, so its initialization is unsuitable for preserving data across restarts. External profiles force SQL initialization with `spring.sql.init.mode=always`; inspect the selected scripts before connecting this demonstration to a database with valuable data ([schema.sql:L1-L7](../src/main/resources/db/h2/schema.sql#L1-L7), [application-mysql.properties:L6-L7](../src/main/resources/application-mysql.properties#L6-L7), [application-postgres.properties:L6-L7](../src/main/resources/application-postgres.properties#L6-L7)).

```plantuml
@startuml
entity owners
entity pets
entity types
entity visits
entity vets
entity specialties
entity vet_specialties
owners ||--o{ pets : owner_id
types ||--o{ pets : type_id
pets ||--o{ visits : pet_id
vets ||--o{ vet_specialties : vet_id
specialties ||--o{ vet_specialties : specialty_id
note right of pets
  UNIQUE(owner_id, name)
end note
@enduml
```

The diagram summarizes the H2 schema's foreign-key structure rather than nullable-column rules. The `unique_owner_pet_name` constraint protects concurrent writes, complementing the controller's pre-save duplicate check ([schema.sql:L23-L28](../src/main/resources/db/h2/schema.sql#L23-L28), [schema.sql:L46-L65](../src/main/resources/db/h2/schema.sql#L46-L65), [PetController.java:L124-L133](../src/main/java/org/springframework/samples/petclinic/owner/PetController.java#L124-L133)).

## 8. Templates and User Workflows

Thymeleaf composes pages through the shared layout, which includes navigation, Font Awesome, compiled clinic CSS and Bootstrap JavaScript. The owner details page renders owner contact fields, pets and their visits, then links to contextual edit and booking forms ([layout.html:L3-L14](../src/main/resources/templates/fragments/layout.html#L3-L14), [layout.html:L39-L84](../src/main/resources/templates/fragments/layout.html#L39-L84), [ownerDetails.html:L17-L74](../src/main/resources/templates/owners/ownerDetails.html#L17-L74)).

| Workflow step | Entry point | Result |
|---|---|---|
| Find an owner | `/owners/find`, then `/owners?lastName=...` | Search errors, paginated results or a single-owner redirect |
| Create an owner | `/owners/new` | Validated form and owner detail redirect |
| Add a pet | Owner detail link to `/owners/{ownerId}/pets/new` | Name/type/date checks and owner aggregate save |
| Book a visit | Pet link to `/owners/{ownerId}/pets/{petId}/visits/new` | Description/date checks and owner aggregate save |
| Browse veterinarians | `/vets.html` | Paginated read-only directory |

Successful form submissions use redirects and flash messages, which separates the write from the subsequent detail-page request. Owner details displays both success and error attributes, while validation failures remain associated with the form ([OwnerController.java:L77-L86](../src/main/java/org/springframework/samples/petclinic/owner/OwnerController.java#L77-L86), [ownerDetails.html:L9-L15](../src/main/resources/templates/owners/ownerDetails.html#L9-L15)).

Use the Maven `css` profile when regenerating styles from SCSS rather than editing generated CSS alone. It unpacks Bootstrap assets and compiles the stylesheet sources into the static CSS directory ([pom.xml:L323-L367](../pom.xml#L323-L367)).

```powershell
.\mvnw.cmd -Pcss generate-resources
```

## 9. Tests and Development

The test tree covers MVC slices, repository persistence and full application requests rather than a production service layer. Despite its name, [ClinicServiceTests](../src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java#L72-L99) is a JPA test using repository operations, not evidence of a main-source clinic service implementation.

| Test area | What it exercises | Evidence |
|---|---|---|
| MVC controllers | Form rendering, owner search, validation, redirects and pagination | [OwnerControllerTests.java:L106-L235](../src/test/java/org/springframework/samples/petclinic/owner/OwnerControllerTests.java#L106-L235), [VetControllerTests.java:L84-L104](../src/test/java/org/springframework/samples/petclinic/vet/VetControllerTests.java#L84-L104) |
| Formatter and validator | Pet-type printing/parsing and required/length field rules | [PetTypeFormatterTests.java:L55-L71](../src/test/java/org/springframework/samples/petclinic/owner/PetTypeFormatterTests.java#L55-L71), [PetValidatorTests.java:L65-L126](../src/test/java/org/springframework/samples/petclinic/owner/PetValidatorTests.java#L65-L126) |
| JPA | Owner/pet/visit writes, reads and duplicate-name constraint behavior | [ClinicServiceTests.java:L89-L281](../src/test/java/org/springframework/samples/petclinic/service/ClinicServiceTests.java#L89-L281) |
| Concurrent requests | Two simultaneous submissions for the same owner's pet name | [PetClinicConcurrencyTests.java:L40-L80](../src/test/java/org/springframework/samples/petclinic/PetClinicConcurrencyTests.java#L40-L80) |
| MySQL integration | Random-port application, MySQL Testcontainer, service connection | [MySqlIntegrationTests.java:L41-L71](../src/test/java/org/springframework/samples/petclinic/MySqlIntegrationTests.java#L41-L71) |
| PostgreSQL integration | `postgres` profile with Docker Compose and repeated cached reads | [PostgresIntegrationTests.java:L51-L91](../src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java#L51-L91) |

MySQL integration disables itself without Docker and is excluded in native-image and AOT modes. PostgreSQL integration assumes Docker availability and is disabled in native images, so a green run without Docker does not establish external-database coverage ([MySqlIntegrationTests.java:L41-L45](../src/test/java/org/springframework/samples/petclinic/MySqlIntegrationTests.java#L41-L45), [PostgresIntegrationTests.java:L51-L69](../src/test/java/org/springframework/samples/petclinic/PostgresIntegrationTests.java#L51-L69)).

Run the full Maven verification command to match its CI job, or Gradle build to match the alternative CI path. Maven binds Spring Java Format validation and NoHTTP checks to validation, and JaCoCo reporting to prepare-package ([maven-build.yml:L27-L28](../.github/workflows/maven-build.yml#L27-L28), [gradle-build.yml:L29-L30](../.github/workflows/gradle-build.yml#L29-L30), [pom.xml:L205-L249](../pom.xml#L205-L249), [pom.xml:L276-L293](../pom.xml#L276-L293)).

```powershell
.\mvnw.cmd verify
# Alternative complete build:
.\gradlew.bat build
# Focused MVC test:
.\mvnw.cmd '-Dtest=OwnerControllerTests' test
```

## 10. Deployment and Troubleshooting

The Kubernetes application manifest uses a single replica, a NodePort service mapping port 80 to container port 8080, and the external image `dsyer/petclinic`. It activates `postgres`, mounts the `demo-db` binding secret and configures `/livez` and `/readyz` probes; applying it does not build an image from this checkout ([petclinic.yml:L1-L64](../k8s/petclinic.yml#L1-L64)).

The database manifest defines a PostgreSQL service, deployment and binding secret with demonstration credentials. The cluster workflow applies the manifests and waits for both workloads, but the source alone does not establish that this environment can pull the images or resolve the binding ([db.yml:L1-L80](../k8s/db.yml#L1-L80), [deploy-and-test-cluster.yml:L23-L29](../.github/workflows/deploy-and-test-cluster.yml#L23-L29)).

Apply the checked-in examples only to an appropriate test cluster. These commands reproduce the deployment and readiness checks in the workflow:

```bash
kubectl apply -f k8s/
kubectl wait --for=condition=ready pod -l app=demo-db --timeout=180s
kubectl wait --for=condition=ready pod -l app=petclinic --timeout=180s
```

| Symptom | Source-grounded diagnosis and next action |
|---|---|
| Java requirement error | Check the active JVM against declared Java 17 and the enforcer rule ([pom.xml:L185-L203](../pom.xml#L185-L203)) |
| External DB connection fails | Check active profile, URL and application credential variables against the profile file and Compose ports ([application-postgres.properties:L1-L7](../src/main/resources/application-postgres.properties#L1-L7), [docker-compose.yml:L1-L21](../docker-compose.yml#L1-L21)) |
| Owner or pet cannot be loaded | Check identifiers and ownership; model loaders throw `IllegalArgumentException` for missing records ([VisitController.java:L63-L74](../src/main/java/org/springframework/samples/petclinic/owner/VisitController.java#L63-L74)) |
| Pet name already exists | Choose a different name for that owner; pre-save checks and the named database constraint both enforce uniqueness ([PetController.java:L107-L133](../src/main/java/org/springframework/samples/petclinic/owner/PetController.java#L107-L133)) |
| Pet type cannot be parsed | Submit an existing type name; formatter matching is exact and throws on unknown text ([PetTypeFormatter.java:L51-L59](../src/main/java/org/springframework/samples/petclinic/owner/PetTypeFormatter.java#L51-L59)) |
| Visit form rejects date | Choose a date after today; the controller rejects current/past dates ([VisitController.java:L97-L105](../src/main/java/org/springframework/samples/petclinic/owner/VisitController.java#L97-L105)) |
| Deliberate exception at `/oups` | This is the error demonstration, not a health endpoint ([CrashController.java:L31-L35](../src/main/java/org/springframework/samples/petclinic/system/CrashController.java#L31-L35)) |
| Cache growth needs control | Check provider configuration; the JCache helper enables statistics but sets no size bound ([CacheConfiguration.java:L40-L50](../src/main/java/org/springframework/samples/petclinic/system/CacheConfiguration.java#L40-L50)) |

Do not treat the demonstration's management exposure and sample database passwords as production security settings. The base properties explicitly warn about exposing every Actuator endpoint, and Compose uses development credentials including an empty MySQL root password ([application.properties:L18-L21](../src/main/resources/application.properties#L18-L21), [docker-compose.yml:L6-L11](../docker-compose.yml#L6-L11)).

For framework API context, consult the repository-linked [Spring Data query method reference](https://docs.spring.io/spring-data/jpa/docs/current/reference/html/#repositories.query-methods.query-creation). The project license is [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0), as declared in [pom.xml:L315-L319](../pom.xml#L315-L319).
