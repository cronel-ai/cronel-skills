# JPA: loading, paging and transactions

Checked on 2026-12-31 with Spring Boot 4.2 and Hibernate 7.4. Look up the project's Hibernate version with `./mvnw dependency:tree` or `./gradlew dependencies`.

## N+1 queries

One query for the list, then one more per row for a lazy field. `EAGER` does not fix it: with a query written in JPQL it still loads row by row, and it now does so everywhere.

Choose per use case:

- **Read only, for a response:** a projection (a record or an interface) that selects just the columns.
- **You need the entities:** `@EntityGraph(attributePaths = "items")` on the repository method, or `join fetch`.
- **Two collections:** do not fetch both in one query, the rows multiply. Fetch one, and load the other with a second query or batch fetching.

Keep it from coming back: a test that counts statements with Hibernate's `Statistics` (`hibernate.generate_statistics=true`) for 1 row and for 10 rows. Both counts should be the same.

## Paging with a collection

Before Hibernate 7.4, `join fetch` of a collection together with a `Pageable` read **all** rows and cut the page in memory, with only a warning in the log. From 7.4 the limit goes into a subquery on databases that allow it. On any version you can turn the silent case into an error:

```
spring.jpa.properties.hibernate.query.fail_on_pagination_over_collection_fetch=true
```

On older versions: page over the ids first, then fetch the entities for these ids.

## Open session in view

`spring.jpa.open-in-view=false` makes hidden lazy loading fail with `LazyInitializationException`. That is the better default for a new API. In an existing application it can break pages that work today, so treat it as its own change and test each endpoint.

## Transactions

- `readOnly = true` is a hint. It saves work in Hibernate, but it is not a guard against writes on every database.
- `REQUIRES_NEW` takes a second connection while the first is held. When all threads do this at once, the pool runs dry and everything waits. The pool needs more connections than threads that do it.
- `@Retryable` and `@Transactional` on one method: the retry is outside, so each try has its own transaction. Do not retry on every exception. When the reply to a commit was lost, the data may already be saved.
- Private and final methods are not intercepted by class proxies.

## Saving

- A changed entity is saved at commit without calling `save`. Changing one "only for the response" changes the database.
- `@Modifying` queries go past the entities already loaded. Use `clearAutomatically = true`, or reload.
- `equals` and `hashCode` on a generated id change after saving. Do not put unsaved entities in a `HashSet`.
- Two people editing the same row: add `@Version`. Without it the last one wins and nobody is told.
- Let Flyway or Liquibase own the schema. `ddl-auto=update` does not belong in production; use `validate`.
