# Worked examples

These synthetic measurements teach interpretation; they are not benchmark results for this collection.

## Search improved under matching conditions

**Request:** Optimize local search across a 10,000-record synthetic fixture. Existing profiling and tests are available.

**Fixture:** The same optimized build configuration, browser, fixture, query sequence and warm-cache policy are used. Ten baseline observations have a median of 120 ms; ten candidate observations have a median of 90 ms. Neither group has failed requests. A CPU profile identifies repeated normalization inside the hot loop; the candidate reuses normalization without changing results.

**Result:** Report a 30 ms, 25% median reduction for that lab workload, the raw timings and variation, source revisions, and matching result-set assertions. Do not claim a production p95 or mobile improvement. Check memory impact and behavior on changed data before recommending the cache.

## A faster success hides more failures

**Request:** Assess a request timeout change.

**Fixture:** The baseline completes all 100 attempts, with a median success latency of 400 ms. The candidate's 60 successful attempts have a 250 ms median, but 40 attempts time out because of a shorter deadline. A dashboard exports only successful durations.

**Result:** The success-only median is insufficient and excludes a substantial regression. Report all 100 candidate attempts and the 40% timeout rate; reject the claim that the user's experience improved on the supplied evidence. Do not drop timeouts or extend the deadline silently to obtain a favorable comparison.

## Invalid warm/cold comparison

**Request:** Confirm that a bundle refactor made first visits twice as fast.

**Fixture:** The baseline used a cold cache on a throttled mobile configuration. The candidate used a warm desktop browser on an unthrottled connection. Only three candidate samples exist.

**Result:** These observations do not isolate the refactor's effect. Specify a matched first-visit workload and rerun it if execution is authorized. Keep field metrics and supported device coverage unverified; do not calculate a headline speedup or p99 from the mismatched sample.
