# Data and sample code

[Portfolio](../README.md) · [Order breakdown](../couras/order.md) · [Engineering notes](../couras/engineering.md)

For the current product, start with the [TradeCo web preview checks](preview.md). The older purchasing and conversation examples below have a different scope.

The buyer-price calculation is a standalone illustration. The order history, timing and search tables contain observations from separate local experiments. These files contain selected numeric observations and synthetic test labels. The original product code, prompts, customer communications and course datasets are outside this repository.

## Recalculate locally

Run this command from the repository root with Python 3.9 or later. It uses only the standard library and reads the CSV files alongside the script.

```sh
python3 evidence/check.py
```

The [script](check.py) sums the archived preview test counts, recalculates the contribution and minimum price for both scenarios and summarizes the archived observations. It makes no network requests. Repeating the application experiment itself would require the private builds.

| File | What to check |
|---|---|
| [Preview test counts](test-results.csv) | Selected backend tests and web unit tests for the December 31 integration build. |
| [Order requests](requests.csv) | Turn 1 placed the order and turn 2 corrected it. A hit requires both numbers in the history of the same request. |
| [Conversation length](history.csv) | The first row for each build where the correction drops out shows the limit of this short synthetic test. The storage column checks whether both messages still existed. |
| [Desktop timings](desktop.csv) | Two rounds, two conversations per round and eight text turns per conversation in each build. Median and nearest-rank 95th percentile use all 32 observations. |
| [Queue bypass](processing.csv) | A separate test measured 90 processing samples per build without normal queue waits. |
| [Search study](retrieval.csv) | Totals from a separate, offline document selection experiment. [Read the study](../projects/retrieval.md). |

In the request and history files, 1 means present and 0 means absent. The desktop test used fixed replies. The stored timings describe one local environment.
