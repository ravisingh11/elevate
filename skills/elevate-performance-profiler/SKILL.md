---
name: elevate-performance-profiler
description: "Measure a slow user journey, request, query, or background task; isolate its bottleneck; and verify an optimization under comparable conditions. Use for performance profiling, latency regressions, bundle costs, and before/after measurements."
---

# Performance Profiler

Turn a report such as “search feels slow” into a defined workload, measured bottleneck, and comparable result. Optimize the user's outcome rather than an unrelated score. A static code suspicion is a hypothesis until measurements support it.

## Define a comparable workload

Identify the affected operation, revision, environment, input/data size, concurrency, device or runtime, cache state, and metric. Use a meaningful budget supplied by the project or propose one explicitly. Separate cold start from warm requests, loading from interaction latency, and lab measurements from field data.

Inspect the existing benchmark, profiler, tracing, or browser tooling and the commands it runs. Use available permitted tools and synthetic or sanitized data. If execution is unavailable, analyze supplied profiles and propose the decisive measurement; do not label the resulting recommendation a measured improvement. Installing tools, generating production load, and changing live infrastructure are separate actions when outside the task.

## Baseline and isolate

1. Record the measurement setup and raw baseline samples. Use repeated observations appropriate to the workload, including errors and timeouts. Warm-up runs may be excluded only deliberately and consistently.
2. Locate where time or resources go: network waterfall, main-thread work, rendering, payload/bundle transfer, CPU, memory, database work, locks, queue delay, or an upstream dependency. Select the narrowest useful profiler.
3. Separate waiting from work and correlation from causation. A slow page with a large bundle does not establish that bundle size is the dominant delay. Trace the critical path or test a bounded hypothesis.
4. Change one causal factor or a coherent minimal set when repair is in scope. Preserve behavior, authorization, privacy, output quality and supported data sizes. Caching private responses publicly or skipping validation is not a valid performance improvement.

Read [measurement guidance](references/measurement.md) for cohorts, aggregates, and result interpretation. Read [worked examples](references/worked-examples.md) when a flattering number conflicts with the user outcome.

## Verify the improvement

Repeat the same workload against the changed revision under matching conditions. Alternate or pair baseline/candidate runs where environmental drift matters. Compare raw samples, sample counts, error rate, and the chosen metric; disclose instrumentation overhead and changed conditions.

Report variability, not just the best run. Use medians for an appropriate repeated lab comparison; report tail percentiles only with enough observations to make them meaningful and state the method and sample size. A small lab sample cannot establish a production tail-latency improvement or a Core Web Vitals field pass.

Run the relevant behavior checks and inspect tradeoffs: memory, freshness, output quality, write amplification, cost, and slower paths. If a change improves the metric but fails correctness or reliability, report that regression and do not recommend shipping it as a successful optimization. An inconclusive result is useful evidence; do not keep tuning until a single lucky run looks good.

## Deliver

Return the workload and setup, baseline/candidate revisions, bottleneck evidence, scoped change, before/after samples and aggregates, correctness results, tradeoffs, and reproduction instructions. Distinguish measured, inferred, and untested conclusions. Retain redacted traces and query shapes rather than customer records, tokens, or unrestricted production dumps.
