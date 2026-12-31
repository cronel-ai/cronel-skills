---
name: opentelemetry
description: Adds OpenTelemetry to an app so that traces arrive whole, carry the standard names and hold no personal data. Use it when you set up tracing or the Collector, when spans are missing or a trace breaks between two services, or when you upgrade the OpenTelemetry packages.
license: MIT
metadata:
  version: "1.0"
---

# OpenTelemetry

Nothing fails when the setup is wrong. The app runs, and the traces are missing or in pieces. So look at what arrives.

1. **Look at the installed versions first.** Names of packages, classes and options change between major versions, and examples on the web are often for an older one. For Node.js, read `references/node.md` before you write the setup.
2. **Start with the ready-made instrumentation** for the language. It covers HTTP, database and queue clients. Add spans of your own only for steps of the business, such as "calculate price".
3. **Load it before everything else.** What was imported earlier stays without spans. Start it from the command line, not from a line in the middle of the app.
4. **See one span on your own screen before you send anything anywhere:**
   ```sh
   OTEL_SERVICE_NAME=shop-api OTEL_TRACES_EXPORTER=console <start command>
   ```
   Without a name, the service is called `unknown_service`.
5. **Mind the address.** The general variable gets the path added, the special one is used as it stands:
   ```sh
   OTEL_EXPORTER_OTLP_ENDPOINT=http://collector:4318                   # /v1/traces is added
   OTEL_EXPORTER_OTLP_TRACES_ENDPOINT=http://collector:4318/v1/traces  # write it in full
   ```
   Port 4318 speaks HTTP, 4317 gRPC. Protocol and port have to fit.
6. **Use the standard names:** `http.request.method`, `http.route`, `db.system.name`, `deployment.environment.name`. Do not invent `httpMethod`. In span names and metric labels write `/orders/{id}`, never the real number; each new value becomes a series of its own and costs money.
7. **Keep people out of it.** Look at real spans for tokens, email addresses, query parameters and SQL with values. Switch off the attribute where it is made, and filter again in the Collector.
8. **Do not lose the end.** Spans wait in memory for some seconds. Shut the SDK down when the process ends, also in short scripts and functions.
9. **Decide how much to keep.** By default everything is recorded. Decide at the start of a trace and let the other services follow (`parentbased_traceidratio`), otherwise traces have holes.
10. Before you write or change a Collector configuration, read `references/collector.md`.

What to log and when to wake somebody: `logs-and-metrics` skill.

**Stop and ask** before data goes to an outside service for the first time: which one, what is in it, what it costs per month.

Done when one real request shows up as a single trace through all services, an error in it can be found, the last spans before a restart arrive, and no personal data was in what you looked at.
