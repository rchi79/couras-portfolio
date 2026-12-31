# What the TradeCo checks establish

[Overview](../README.md) · [TradeCo walkthrough](../couras/tradeco.md) · [Phone integration](../couras/phone.md)

**December 31, 2026 · Integration build 1cc9fade · Local tests**

| Check | Result | Scope |
|---|---:|---|
| Selected backend tests | 109 passed | Eight test files covering operations, commerce, market intelligence, recall, staff workflows and phone access |
| Web unit tests | 31 passed | Navigation, connections, location, map behavior and available actions |
| Walkthrough destinations | 7 of 7 | Seven messages in one scenario with a simulated phone and fixed model replies |

The walkthrough was an additional check. Its seven messages are part of a single conversation. [See the test counts by area](test-results.csv).

## From one device to another

The test started with a fresh local database and a sample product. It signed into the demo through a test client, paired a simulated phone and alternated between the two interfaces. The phone requests used voice-channel transcripts.

| Input, summarized | Client | Destination observed |
|---|---|---|
| Ask for the TradeCo update | Web | Chief of Staff with TradeCo selected |
| Inspect Korean market signals | Phone | Market intelligence |
| Compare views with actual demand | Phone | TradeCo in Commerce |
| Draft a two-recipe campaign | Web | MarketingIQ |
| Prepare a task for review | Web | Team & training in Shared Intelligence |
| Remember the test goal | Web | TradeCo in Commerce |
| After signing out and back in, ask about the plan and the purchase | New web session | SupplyIQ |

The campaign draft was available for review. Preparing a task left the assigned task list unchanged. Both recipe ideas, the proposed target and the zero paid quantity appeared in the input for the purchasing question. Disconnecting the phone cleared its connected status.

A separate Chromium check passed the seven events from the API exercise through the web application’s navigation functions. It used a local substitute for the Next.js router. All seven resolved to the expected tools.

## Limits

The tests used SQLite, simulated devices and scripted model output. They checked the application’s behavior and the context supplied to the model. They did not establish live response quality, the currently deployed version, physical microphone selection, audible playback or performance over a real network.

The earlier [order correction measurements](../couras/engineering.md) came from a separate experiment. Commercial demand still requires a customer trial.
