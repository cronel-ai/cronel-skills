# Spring with Kotlin

Checked on 2026-12-31 with Spring Boot 4.2 and Kotlin 2.4 and 2.5. Look up the Kotlin version in the build file.

## Classes are final

Spring puts a proxy in front of a class, and a proxy needs a class that is open. The plugin `kotlin("plugin.spring")` opens classes with Spring's annotations. Check that the build has it. Your own annotation, or a class that is registered without one, is not covered.

## Entities

- `kotlin("plugin.jpa")` adds the empty constructor that JPA needs. Only from Kotlin 2.3.20 does it also open the entities. On an older version, add `allOpen` for `jakarta.persistence.Entity`, `MappedSuperclass` and `Embeddable`, or lazy fields load at once and send extra queries.
- Do not make an entity a `data class`. Its `equals`, `hashCode` and `toString` use every property in the constructor, so they change when the entity is saved and can load whole collections. A `data class` is right for requests, responses and settings.

## Validation

An annotation on a constructor property can land on the parameter or on the field:

```kotlin
data class NewUser(@NotBlank val name: String)        // before Kotlin 2.4: only the parameter, not checked
data class NewUser(@field:NotBlank val name: String)  // checked with every version
```

From Kotlin 2.4 the first form reaches the field too, unless the build sets `-Xannotation-default-target=first-only`. Send one bad request to see it refused.

JSON needs Jackson's Kotlin module: `tools.jackson.module:jackson-module-kotlin` with Jackson 3. Boot registers it by itself.

## Exceptions and rollback

Kotlin does not make you catch a checked exception, so it is easy to miss that one is thrown.

- By default, `@Transactional` still **commits** on it. Use `rollbackFor`.
- When it passes through a proxy, the caller gets `UndeclaredThrowableException`, unless the function names the type with `@Throws`.

## Coroutines

- **JPA and JDBC: keep `@Transactional` functions ordinary ones, not `suspend`.** Their transactions need the code to stay on one thread, and a coroutine may continue on another. Spring Data has no `suspend` support for JPA. Call the blocking service from a coroutine with `withContext(Dispatchers.IO) { service.save(order) }`, so that the whole transaction is inside that one call.
- **Reactive database access (R2DBC):** `TransactionalOperator.executeAndAwait { ... }`.
- `runCatching` and `catch (e: Exception)` around a suspending call also swallow the cancellation. Catch `CancellationException` first and throw it again.

## Small things

- In a string, `$` starts a template. Write `@Value("\${app.name}")`, or better a class with `@ConfigurationProperties`.
- Inject through the constructor with `val`, not with `lateinit var`.
- MockK is what Spring recommends for mocking Kotlin classes. Use what the project has.
