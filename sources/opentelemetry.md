Current on 2026-12-31: JavaScript SDK 3.2.0 (experimental packages 0.303.0, API 1.10.0), Collector 0.167, semantic conventions 1.46.

One line is our conclusion, not a quotation: that an app without its own `SIGTERM` handler no longer ends when the ready-made start file is loaded. It follows from two sources: the start file adds a listener for `SIGTERM`, and Node.js drops its default exit as soon as there is a listener.

| Claim | Source | Version | Checked |
|---|---|---|---|
| Changes in SDK 3, support for version 2 | https://opentelemetry.io/blog/2026/otel-js-sdk-3-0/, https://github.com/open-telemetry/opentelemetry-js/blob/main/doc/3.x/migration-guide.md | 3.0 | 2026-12-31 |
| How to load it with CommonJS and ES modules | https://github.com/open-telemetry/opentelemetry-js/blob/main/doc/esm-support.md | 3.x | 2026-12-31 |
| Bundled libraries are not instrumented | https://github.com/open-telemetry/opentelemetry-js/blob/main/experimental/packages/opentelemetry-instrumentation/README.md | 0.303 | 2026-12-31 |
| Start without code, variables to switch parts off | https://github.com/open-telemetry/opentelemetry-js-contrib/blob/main/packages/auto-instrumentations-node/README.md | 0.85 | 2026-12-31 |
| The start file listens for `SIGTERM` | https://github.com/open-telemetry/opentelemetry-js-contrib/blob/main/packages/auto-instrumentations-node/src/register.ts | 0.85 | 2026-12-31 |
| A listener removes the default exit | https://nodejs.org/api/process.html#signal-events | current | 2026-12-31 |
| Default sampler, waiting time before sending, `console` exporter | https://opentelemetry.io/docs/specs/otel/configuration/sdk-environment-variables/ | current | 2026-12-31 |
| `unknown_service` | https://opentelemetry.io/docs/specs/semconv/resource/service/ | 1.46 | 2026-12-31 |
| Path is added to the general address only; ports | https://opentelemetry.io/docs/specs/otel/protocol/exporter/ | current | 2026-12-31 |
| Names for HTTP and databases, `database/dup` | https://opentelemetry.io/docs/specs/semconv/http/http-spans/, https://opentelemetry.io/docs/specs/semconv/non-normative/db-migration/ | 1.46 | 2026-12-31 |
| `deployment.environment.name` | https://opentelemetry.io/docs/specs/semconv/resource/deployment-environment/ | 1.46 | 2026-12-31 |
| Span events are deprecated as an interface | https://opentelemetry.io/blog/2026/deprecating-span-events/ | | 2026-12-31 |
| No wrapper of your own around the interface | https://opentelemetry.io/blog/2026/dont-wrap-opentelemetry/ | | 2026-12-31 |
| `batch` processor deprecated, dates, exporter batching | https://opentelemetry.io/blog/2026/collector-batching-migration/ | planned for 0.171 and 0.177 | 2026-12-31 |
| Queue, `batch: {}`, warning when both are used | https://github.com/open-telemetry/opentelemetry-collector/blob/main/exporter/exporterhelper/README.md | 0.167 | 2026-12-31 |
| `memory_limiter` first, `GOMEMLIMIT` at 80% | https://github.com/open-telemetry/opentelemetry-collector/blob/main/processor/memorylimiterprocessor/README.md | 0.167 | 2026-12-31 |
| Receivers listen on `localhost`, unused parts, `validate` | https://opentelemetry.io/docs/collector/configuration/ | 0.167 | 2026-12-31 |
| `otlp_http` and `otlp_grpc` | https://github.com/open-telemetry/opentelemetry-collector/blob/main/CHANGELOG.md | 0.144 | 2026-12-31 |
| Tail sampling needs all spans of a trace in one place | https://github.com/open-telemetry/opentelemetry-collector-contrib/blob/main/processor/tailsamplingprocessor/README.md | 0.167 | 2026-12-31 |
| Accepted, refused, failed to send | https://opentelemetry.io/docs/collector/internal-telemetry/ | 0.167 | 2026-12-31 |
