# Spring Boot 4

Checked on 2026-12-31. Newest: Spring Boot 4.2, Java 27; the newest Java with long support is 25. Boot 4 needs Java 17 or later. The last public release of Boot 3.5 was in June 2026. Look at spring.io/projects/spring-boot for today's state.

Do not mix an upgrade with another task. Order: newest 3.5 first and remove everything deprecated, then 4.0, then the later versions. Read the migration guide in the project's wiki for each step.

## What code from memory gets wrong

| Boot 3 | Boot 4 |
|---|---|
| `spring-boot-starter-web` | `spring-boot-starter-webmvc`; the old name is deprecated |
| Only `flyway-core` on the classpath | `spring-boot-starter-flyway`. With the plain jar alone the migrations no longer run. The same for Liquibase. |
| `spring-boot-starter-test` covers all | Each technology has its own, such as `spring-boot-starter-webmvc-test` or `spring-boot-starter-security-test` |
| `@MockBean`, `@SpyBean` | `@MockitoBean`, `@MockitoSpyBean`, as fields of the test class, not in a `@Configuration` |
| `@SpringBootTest` brings `MockMvc` | Add `@AutoConfigureMockMvc`, or `@AutoConfigureRestTestClient` for `RestTestClient` |
| `com.fasterxml.jackson.databind.ObjectMapper` | Jackson 3: `tools.jackson.databind.json.JsonMapper`. The annotations stay in `com.fasterxml.jackson.annotation`. |
| `RestTemplate` | `RestClient`. Boot's support for `RestTemplate` is deprecated from 4.2. |
| Spring Retry as an extra library | `@Retryable` and `@ConcurrencyLimit` are in Spring Framework 7; turn them on with `@EnableResilientMethods` |
| `spring-boot-starter-aop` | `spring-boot-starter-aspectj` |
| `spring-boot-starter-batch` | Now keeps its records in memory. To keep them in the database: `spring-boot-starter-batch-jdbc`. |
| `spring-boot-starter-amqp` for RabbitMQ | From 4.2 that name is AMQP 1.0. RabbitMQ as before: `spring-boot-starter-rabbitmq`. |
| Testcontainers 1: `org.testcontainers:postgresql` | Testcontainers 2: `org.testcontainers:testcontainers-postgresql`, class in `org.testcontainers.postgresql`; no JUnit 4 |
| Undertow | Not supported. Tomcat or Jetty. |

If the imports of a test annotation do not resolve, the package has moved. Look for the class in the test starter of that technology instead of guessing.

**Settings that were renamed are ignored without an error,** for example `spring.data.mongodb.uri` (now `spring.mongodb.uri`) and `spring.session.redis.*` (now `spring.session.data.redis.*`). During the upgrade add `spring-boot-properties-migrator` at runtime scope: it lists them at the start. Take it out again afterwards.

Behind a proxy that sends `X-Forwarded-Prefix`: from 4.2 the header is ignored until you set `server.request.header.forwarded.use-prefix=true`. Check a redirect.

An own `ObjectMapper` bean from Boot 3 no longer shapes the web layer's JSON. Compare a real response before and after the upgrade, with dates and null fields in it.

## Tests

- `@DataJpaTest` keeps a Testcontainers database that is set up with `@ServiceConnection`. For another real database add `@AutoConfigureTestDatabase(replace = Replace.NONE)`, or an embedded one takes its place when it is on the classpath.
- `@SpringBootTest` with a real port runs the server in other threads. `@Transactional` on the test does not roll back what the server saved.
- `@ComponentScan` on the main class makes slice tests load everything. Put it in a separate configuration class.
- Each different set of mocks or properties starts a new context. A few shared base classes keep the test run fast.

## Virtual threads

- Need Java 21. On 21 to 23, `synchronized` around a blocking call holds on to the real thread; from Java 24 this is solved.
- They are daemon threads. An application with only scheduled work can end at once; set `spring.main.keep-alive=true`.
- Do not pool them.
- Do not keep large objects in a `ThreadLocal`: there is now one per task. Scoped values are final from Java 25.

## Health

Liveness and readiness probes are on by default from Boot 4. Do not put the database into liveness: when it is down, every instance restarts and nothing gets better.
