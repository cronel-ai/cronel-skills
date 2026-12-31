---
name: java-spring
description: Writes and reviews Spring Boot code in Java with attention to transactions that do not start, hidden lazy queries, missing validation and wrong security defaults. Use it when you build, fix or upgrade a Spring application, or when data is half saved or a page runs hundreds of queries.
license: MIT
metadata:
  version: "1.0"
---

# Java with Spring

Most Spring annotations work through a proxy or by automatic configuration. When a condition is not met, nothing happens and nobody tells you.

1. **Read the versions first,** in the build file: Java, Spring Boot, and the starters in use. Boot 4 renamed starters, moved test annotations and changed the JSON library. Code from memory often fits Boot 3. **If the project is on Boot 4, read `references/boot-4.md` before you write an import, a dependency or a test.**
2. **Check that each `@Transactional` really applies.**
   - A call from another method of the same class skips the proxy: no transaction. Move the method to another bean. The same goes for `@Async`, `@Cacheable` and `@Retryable`.
   - A checked exception commits. Use `rollbackFor`, or throw an unchecked one.
   - Catching an exception from an inner transactional method does not save the outer one. By default it fails at commit with `UnexpectedRollbackException`.
   - Do not call another service over the network inside a transaction. It holds a connection for as long as that service takes.
3. **Send messages and mails after the commit,** with `@TransactionalEventListener`. It does not run when there is no transaction. A write inside it needs `REQUIRES_NEW`. A crash in between loses the event; if that matters, store it in a table in the same transaction.
4. **Count the queries.** Turn on SQL logging, call the endpoint with several rows, and count. `spring.jpa.open-in-view` is on by default, so lazy loading works quietly while the response is written. Fetch what the response needs, and return a DTO, not the entity. See `references/data.md`.
5. **Validate at the edge.** `@Valid` on the body and on nested objects. Without a validation starter on the classpath the annotations do nothing. Constraints on plain parameters raise another exception than those on a body, so handle both `MethodArgumentNotValidException` and `HandlerMethodValidationException`.
6. **Your own `SecurityFilterChain` replaces the defaults,** those for the actuator too. End the rules with `anyRequest().authenticated()` or `denyAll()`. `@PreAuthorize` does nothing without `@EnableMethodSecurity`. Turn CSRF off only when no browser sends cookies to this API.
7. **Virtual threads remove the limit your thread pool gave.** With `spring.threads.virtual.enabled=true` the pool settings no longer count, and the database pool becomes the next bottleneck. Limit calls to scarce resources yourself.
8. **Pick the smallest test that can fail.** `@WebMvcTest` for the web layer, `@DataJpaTest` for queries, on the same kind of database as in production. `@DataJpaTest` rolls back and may never flush, so call `flush()` and `clear()` before you check constraints or loading.

Done when a test shows the rollback, the query count does not grow with the rows, and one request without rights is refused.
