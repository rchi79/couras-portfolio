# When the buyer changes 20 boxes to 24

[Portfolio](../README.md) · [Measurements and code](../evidence/README.md)

This separate development experiment used an earlier version of the conversation service. Its timings and retrieval scores do not describe the [TradeCo preview](tradeco.md).

In a synthetic conversation, a buyer ordered 20 boxes of mandarins, then corrected the quantity to 24. Four unrelated exchanges followed. The next two questions asked for the current order and the original and corrected quantities.

Both messages survived in storage. The issue was which messages went into the model request. I checked that request before inference, with model output replaced by a fixed reply.

## What changed

In the original test, the first follow-up received turns 6, 5, 4 and 3. The order was in turn 1 and its correction in turn 2. The local patch selected completed turns within the active workspace, user and conversation, kept up to 16 and restored chronological order. The first follow-up then received turns 1 through 6.

| Both messages in the request | Original | Local patch |
|---|---:|---:|
| Typed text | 0/2 | 2/2 |
| Simulated phone transcript | 0/2 | 2/2 |
| Alternating inputs | 0/2 | 2/2 |
| **Total** | **0/6** | **6/6** |

These are six checks on **one synthetic order**. They measure what reached the model. Answer correctness, speech recognition, fresh-chat recall and live device performance remain open questions.

In a separate test of the history window, the patch retained both messages through 14 unrelated turns. At 15, only the correction remained. At 16, neither was present. The database still held both. My next step would be to store confirmed quantities as order fields, keep the record of what changed and ask for confirmation if two instructions conflict.

[Six checks per build](../evidence/requests.csv) · [History window results](../evidence/history.csv)

## What the user waited for

The local patch also changed how frequently the worker looked for jobs and the browser checked for results. The desktop test measured from a click to a new answer appearing in the page plus two animation frames.

| Time in milliseconds | Original | Local patch |
|---|---:|---:|
| Median of 32 turns per build | 1,538 | 323 |
| 95th percentile | 2,308 | 1,133 |

The browser, API and worker ran locally with predetermined answers. The timings exclude live model generation and production network delays. In a different test that bypassed the queue, median processing time rose from 55 to 73 ms. The improvement was concentrated in the waiting time.

[Desktop observations](../evidence/desktop.csv) · [Recalculate the results](../evidence/README.md)

The December 31 measurements cover a local experimental patch. Deployment and performance with paying customers have yet to be established.
