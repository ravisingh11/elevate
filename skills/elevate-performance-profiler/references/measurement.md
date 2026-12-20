# Measurement guidance

## Minimum record

Record the operation and metric/unit, source revision, environment/runtime, tool version, data fixture, input size, concurrency, device/network conditions, cache state, warm-up policy, timestamp and raw samples. Include failed attempts and their reason. Label the source of a field export and its observation period.

Do not compare unrelated cohorts: development versus optimized production builds, cold versus warm caches, different record counts, desktop versus mobile hardware, or different upstream services. If a difference is intentional, state the question that comparison can answer instead of presenting it as an isolated code improvement.

## Aggregates and interpretation

- Use the same units and aggregation method. Milliseconds, bytes and counts are different measurements.
- Report planned and completed attempts plus error/timeout counts. Dropping failures can make the slowest candidate look faster.
- For a lower-is-better metric, reduction is `(baseline - candidate) / baseline * 100`. State the absolute difference too. A zero or invalid baseline cannot support a percentage reduction.
- Repeated lab observations can support a median comparison within that setup. Record dispersion or a range and the sample count; do not imply a confidence level that was not calculated.
- Tail claims require a suitable sample size and method. Three timings do not establish a reliable p99, and a percentile of run medians is not the same as a percentile of user requests.
- Instrumentation may change the workload. Use a profile to find the bottleneck, then verify the chosen user metric with comparable overhead.

Stop or report an inconclusive comparison when the environment changes, the measurements are dominated by noise, or the authorized time/load budget is reached. Preserve unfavorable samples.

## Browser-specific work

Choose a metric appropriate to the complaint: initial rendering, response to an interaction, layout stability, or navigation time. Keep lab and field evidence distinct. [Web Vitals](https://web.dev/articles/vitals) explains the user-facing metrics and their field interpretation; a synthetic trace or page score is not a measurement of every real user's experience.

## Backend and jobs

Separate end-to-end latency from CPU or database execution time. A query improvement may not move the request's dominant upstream wait. For a queued job, distinguish admission delay, queue delay, execution and publication. Verify realistic data volume and concurrency in an authorized environment; avoid stress testing a production dependency by default.
