# The Collector

Checked with version 0.167. Look at `otelcol --version`, or at the tag of the image. Names of parts change between versions, and there are several distributions with different parts in them.

## Do you need one?

An app can send straight to the provider. Take a Collector when you want to filter personal data in one place, sample whole traces, feed more than one target, or keep the provider's key out of the apps.

## A small one that is right

```yaml
receivers:
  otlp:
    protocols:
      http:
        endpoint: 0.0.0.0:4318   # in a container; the default is localhost
      grpc:
        endpoint: 0.0.0.0:4317

processors:
  memory_limiter:
    check_interval: 1s
    limit_percentage: 80
    spike_limit_percentage: 20

exporters:
  otlp_http:
    endpoint: https://otlp.example.com
    headers:
      authorization: ${env:OTLP_AUTH}
    sending_queue:
      batch: {}

service:
  pipelines:
    traces:
      receivers: [otlp]
      processors: [memory_limiter]
      exporters: [otlp_http]
```

Check it before you start it: `otelcol validate --config=config.yaml`.

## What goes wrong

- **A part that is defined but not listed under `service.pipelines` does nothing,** and nobody tells you.
- **The Collector is not reachable from other containers,** because its receiver listens on `localhost`. With `0.0.0.0` it takes data from everybody who reaches the port, so do not publish it to the internet.
- **`memory_limiter` comes first** in the list of processors. In a container, set `GOMEMLIMIT` to about 80% of the memory as well.
- **The `batch` processor is deprecated** since November 2026 and is to be removed in version 0.177. Put `batch` under `sending_queue` of the exporter, as above, and take the processor out. Having both batches twice.
- **`otlp` and `otlphttp` as exporters** are called `otlp_grpc` and `otlp_http` since 0.144. The old names still work.
- **The queue is in memory.** When the target is down for long, it fills up, then data is dropped, and a restart loses the rest. For data you may not lose, give the queue a file storage.

## Keeping only some traces

- By a share, in the app (`parentbased_traceidratio`): simple and cheap. Rare errors are mostly thrown away.
- By result, in the Collector (`tail_sampling`): keep all with errors, all slow ones, and a share of the rest. It needs memory, because it waits for the end of the trace. **All spans of one trace have to reach the same Collector.** With several of them, put a layer in front that distributes by trace ID.

Count requests and errors from metrics, not from sampled traces. Those numbers are too small.

## Personal data

Filter here as well, even if the apps are careful, because a new library can bring a new attribute. Delete what you know (`http.request.header.authorization`, query strings), then look at what still arrives. A list of allowed attributes is safer than a list of forbidden ones.

## Is it alive?

The Collector reports numbers about itself. Watch three: accepted, refused and failed to send. An alert on "nothing arrived for ten minutes" finds the silent failure.
