# Roland Chi · Building Couras

I’m the founder of Couras Labs. I build AI agents to help business owners turn research into decisions and coordinate the people who carry them out. After five years as a vice president in U.S. grocery retail, I wanted to test Couras on a buying decision I know well.

**How many tins of European sardines should TradeCo import into Korea?**

In one demo snapshot, six YouTube videos had **239,672 cumulative views**. The storefront showed **zero paid commitments**. I’d hold the inventory order and test demand first.

[Follow the TradeCo walkthrough](couras/tradeco.md) · [Inspect the test results](evidence/preview.md) · [Trace the build history](couras/build.md)

## One conversation with Phoebe

| I ask Phoebe to… | What I check in Couras |
|---|---|
| Show me the evidence | MarketIQ shows the sources and dates. TradeCo separates video views from signups, unpaid interest and paid demand. |
| Design a test | MarketingIQ drafts a Korean campaign for two recipes. Ten unique waitlist signups in seven days is the proposed goal. |
| Prepare a task | The Chief of Staff carries the recipes, channels and goal into a draft I can review. |
| Revisit the purchase | After a fresh sign-in, I ask SupplyIQ to recall the plan and check the latest demand before recommending a quantity. |

## How I built it

Over nine months in 2026, I worked on machine learning and AI at NYU and explored how agents could help run a trading business. TradeCo gave me a reason to bring three internal tools together. Phoebe handles the conversation, MentorSI provides coaching and OmbudsmanSI helps people find support. **The current MVP began in October 2026.** I use Codex to implement and test changes, then review the work in GitHub.

The December 31 build supports pairing **Phoebe Test on iPhone** with the web workspace so the desktop can follow the conversation. In local testing, **109 backend tests and 31 web tests passed**. A separate seven-message walkthrough used simulated phone input and scripted model replies. After a fresh sign-in, the purchasing assistant received both recipe ideas, the campaign goal and the paid order count.

[Phone and desktop integration](couras/phone.md) · [What happens when a buyer corrects an order?](couras/engineering.md) · [Sample Python calculation](evidence/check.py)

## School and independent projects

| Project | What carried forward |
|---|---|
| [Vera · NYU capstone](projects/vera.md) | The challenge of helping a traveler find trustworthy information across languages informed OmbudsmanSI. |
| [Foreign Whispers and stereo imaging · NYU](projects/speech-vision.md) | Working with speech and images taught me to test what a device actually captured. |
| [Supply chain custody · NYU team project](projects/provenance.md) | Check the evidence and authority behind a handoff. |
| [LLM provenance · NYU Big Data](projects/model-evaluation.md) | Measure how well a result holds up on different examples. |
| [Independent retrieval study](projects/retrieval.md) | Test when the assistant should say it lacks evidence. |

These projects have separate authorship and results. This portfolio includes selected examples and measurements. I keep Couras source code, conversations and academic submissions private.

[Reproduce the calculations](evidence/README.md) · [LinkedIn](https://www.linkedin.com/in/rolandhchi/)
