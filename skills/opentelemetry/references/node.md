# Node.js

Checked with the JavaScript SDK 3.2 (experimental packages 0.303, API 1.10). Look at `npm ls @opentelemetry/api @opentelemetry/sdk-node` first. If spans are missing, look there for a second copy of the API too.

## Without code

Enough for most apps, and the least to maintain:

```sh
npm install @opentelemetry/api @opentelemetry/auto-instrumentations-node

# CommonJS
node --require @opentelemetry/auto-instrumentations-node/register app.js

# ES modules
node --experimental-loader=@opentelemetry/instrumentation/hook.mjs \
     --import @opentelemetry/auto-instrumentations-node/register app.js
```

Look at what really runs: the output of TypeScript or a bundler is often CommonJS although the source says `import`. A bundler that packs all libraries into one file hides them from the instrumentation. Leave those libraries external.

A CommonJS app can need the loader as well, when one of its libraries is an ES module that imports the database client.

Everything is set by variables: `OTEL_SERVICE_NAME`, `OTEL_TRACES_EXPORTER`, `OTEL_NODE_DISABLED_INSTRUMENTATIONS=fs,net,dns`.

## With code

Only when an instrumentation needs settings:

```js
// telemetry.mjs, loaded with --import
import { NodeSDK } from "@opentelemetry/sdk-node";
import { getNodeAutoInstrumentations } from "@opentelemetry/auto-instrumentations-node";

const sdk = new NodeSDK({
  instrumentations: [getNodeAutoInstrumentations()],
});
sdk.start();

process.once("SIGTERM", async () => {
  await sdk.shutdown();
  process.exit(0);
});
```

If the app already handles `SIGTERM`, call `sdk.shutdown()` there, after the server has closed, and leave this handler out.

**Watch this with the version without code:** it listens for `SIGTERM` itself, to send the last spans. Node.js then no longer ends the process on that signal by itself. An app without its own handler keeps running until it is killed. Give the app one that closes the server and exits.

## Your own spans

```js
import { trace, SpanStatusCode } from "@opentelemetry/api";
const tracer = trace.getTracer("shop");

await tracer.startActiveSpan("calculate price", async (span) => {
  try {
    return await calculatePrice(order);
  } catch (err) {
    span.setStatus({ code: SpanStatusCode.ERROR });
    logger.error({ err }, "calculating the price failed");
    throw err;
  } finally {
    span.end();
  }
});
```

- Without `span.end()` the span never appears.
- `span.addEvent()` and `span.recordException()` still work, but this interface was deprecated in 2026. Write new events as log records; inside the span they carry its ID.
- Call the API directly. A helper of your own around it hides options and costs time in every call. A shared file that *sets up* the SDK is fine.

## From SDK 2 to 3

Released in October 2026. Version 2 is supported for one year after that. If you only use the version without code, there is nothing to change.

| Before | Now |
|---|---|
| Node.js 18 or 20 | 22.15 or newer |
| `@opentelemetry/sdk-trace-base`, `sdk-trace-node`, `sdk-trace-web` | `@opentelemetry/sdk-trace` |
| `@opentelemetry/api-logs` | part of `@opentelemetry/api` |
| `new SimpleSpanProcessor(exporter)` | `new SimpleSpanProcessor({ exporter })` |
| `spanProcessor`, `metricReader`, `logRecordProcessor` | `spanProcessors`, `metricReaders`, `logRecordProcessors`, each a list |
| Imports from inside a package (`…/build/src/…`) | fail; import from the package itself |

- Raise all `@opentelemetry/*` packages in one step. Stable ones carry 3.x, experimental ones 0.30x. Packages of version 2 do not accept API 1.10, so do not force the installation when npm complains.
- The Prometheus exporter now listens on `localhost` only. In a container, set the host, or the numbers stop.
- Database attributes had new names before that: `db.system` became `db.system.name`, `db.statement` became `db.query.text`. Look for dashboards and alerts that still ask for the old ones. `OTEL_SEMCONV_STABILITY_OPT_IN=database/dup` sends both for a while, where the instrumentation supports it.
