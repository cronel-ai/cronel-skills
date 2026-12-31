| Claim | Source | Version | Checked |
|---|---|---|---|
| Newest Java, long support for 25 | https://openjdk.org/projects/jdk/, https://www.oracle.com/java/technologies/java-se-support-roadmap.html | 27, 25 | 2026-12-31 |
| Newest Boot releases; last 3.5 release 2026-06-25 | https://github.com/spring-projects/spring-boot/releases | 4.2.1, 3.5.16 | 2026-12-31 |
| Boot needs Java 17 or later | https://docs.spring.io/spring-boot/system-requirements.html | 4.2 | 2026-12-31 |
| Starters, test starters, Flyway, Jackson 3, `@MockitoBean`, `@AutoConfigureMockMvc`, Undertow, Spring Retry, probes on by default | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide | 4.0 | 2026-12-31 |
| `RestTemplate` support deprecated | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes | 4.2 | 2026-12-31 |
| Calls inside the same class skip the proxy | https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html | 7.0 | 2026-12-31 |
| Checked exceptions commit by default | https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/rolling-back.html | 7.0 | 2026-12-31 |
| `UnexpectedRollbackException`; `REQUIRES_NEW` and the pool | https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/tx-propagation.html | 7.0 | 2026-12-31 |
| Transactional events: after commit, not without a transaction, writes need a new one | https://docs.spring.io/spring-framework/reference/data-access/transaction/event.html | 7.0 | 2026-12-31 |
| Private and final methods are not advised | https://docs.spring.io/spring-framework/reference/core/aop/proxying.html | 7.0 | 2026-12-31 |
| `@Retryable`, `@ConcurrencyLimit`, `@EnableResilientMethods`; retry is outside the transaction; lost commit reply | https://docs.spring.io/spring-framework/reference/core/resilience.html | 7.0 | 2026-12-31 |
| Open session in view is on by default | https://docs.spring.io/spring-boot/reference/data/sql.html | 4.2 | 2026-12-31 |
| Paging with a collection fetch; the setting that makes it fail | https://docs.hibernate.org/orm/current/userguide/html_single/ | 7.4 | 2026-12-31 |
| `readOnly` is a hint | https://docs.spring.io/spring-data/jpa/reference/jpa/transactions.html | 4.x | 2026-12-31 |
| `@Modifying` leaves loaded entities stale; `clearAutomatically` | https://docs.spring.io/spring-data/jpa/reference/jpa/query-methods.html | 4.x | 2026-12-31 |
| The two validation exceptions | https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller/ann-validation.html | 7.0 | 2026-12-31 |
| Validation needs an implementation on the classpath | https://docs.spring.io/spring-boot/reference/io/validation.html | 4.2 | 2026-12-31 |
| An own `SecurityFilterChain` replaces the defaults, actuator included | https://docs.spring.io/spring-boot/reference/web/spring-security.html | 4.2 | 2026-12-31 |
| `denyAll` as the last rule | https://docs.spring.io/spring-security/reference/servlet/authorization/authorize-http-requests.html | 7.x | 2026-12-31 |
| Virtual threads: pool settings, daemon threads, keep-alive | https://docs.spring.io/spring-boot/reference/features/spring-application.html | 4.2 | 2026-12-31 |
| `synchronized` no longer holds the thread from Java 24 | https://openjdk.org/jeps/491 | 24 | 2026-12-31 |
| Do not pool virtual threads; limit with a semaphore; `ThreadLocal` | https://openjdk.org/jeps/444 | 21 | 2026-12-31 |
| Scoped values are final | https://openjdk.org/jeps/506 | 25 | 2026-12-31 |
| Test slices, rollback with a real port, `@ComponentScan`, `@ServiceConnection` | https://docs.spring.io/spring-boot/reference/testing/spring-boot-applications.html | 4.2 | 2026-12-31 |
| When the test database is replaced | https://docs.spring.io/spring-boot/api/java/org/springframework/boot/jdbc/test/autoconfigure/AutoConfigureTestDatabase.Replace.html | 4.2 | 2026-12-31 |
| Liveness must not depend on other systems | https://docs.spring.io/spring-boot/reference/actuator/endpoints.html | 4.2 | 2026-12-31 |
| Renamed settings and the migrator, batch, `aspectj` starter | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide, https://docs.spring.io/spring-boot/appendix/application-properties/index.html | 4.0 | 2026-12-31 |
| `spring-boot-starter-rabbitmq`, `X-Forwarded-Prefix` | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes | 4.2 | 2026-12-31 |
| Testcontainers 2: names, packages, JUnit 4 | https://github.com/testcontainers/testcontainers-java/releases/tag/2.0.0 | 2.0.0 | 2026-12-31 |
| Kotlin: final classes, checked exceptions and `@Throws`, `\$` in `@Value`, constructor injection | https://docs.spring.io/spring-framework/reference/languages/kotlin/spring-projects-in.html | 7.0 | 2026-12-31 |
| Kotlin: Spring plugin | https://kotlinlang.org/docs/all-open-plugin.html | 2.5 | 2026-12-31 |
| Kotlin: the JPA plugin opens entities from 2.3.20, and what happens without it | https://kotlinlang.org/docs/whatsnew2320.html | 2.3.20 | 2026-12-31 |
| Kotlin: a data class builds `equals`, `hashCode` and `toString` from the constructor (that this suits entities badly is our conclusion) | https://kotlinlang.org/docs/data-classes.html | 2.5 | 2026-12-31 |
| Kotlin: where an annotation lands, and the flag for the old rule | https://kotlinlang.org/docs/annotations.html, https://kotlinlang.org/docs/compatibility-guide-24.html | 2.4 | 2026-12-31 |
| Kotlin: Jackson module registered by Boot, MockK recommended | https://docs.spring.io/spring-boot/reference/features/kotlin.html | 4.2 | 2026-12-31 |
| Kotlin: transactions in coroutines through `TransactionalOperator` | https://docs.spring.io/spring-framework/reference/languages/kotlin/coroutines.html | 7.0 | 2026-12-31 |
| Kotlin: imperative transactions need the same thread; no coroutine support for JPA (a maintainer's answer) | https://github.com/spring-projects/spring-data-jpa/issues/3598 | current | 2026-12-31 |
| Kotlin: `runCatching` catches the cancellation too | https://github.com/Kotlin/kotlinx.coroutines/issues/1814 | open | 2026-12-31 |
