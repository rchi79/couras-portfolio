# How Couras came together

[Overview](../README.md) · [TradeCo walkthrough](tradeco.md) · [Test evidence](../evidence/preview.md)

## Before the current build

In December 2025 my NYU Tandon Management of Technology capstone team designed [Vera](../projects/vera.md), an AI travel companion. That work influenced OmbudsmanSI. During 2026, I worked on speech, machine learning, supply chains and model evaluation at NYU. I was also developing the idea of operating a trading business with AI agents.

Three internal tools addressed different parts of the problem. Phoebe gives me one conversation. MentorSI helps turn experience into guidance. OmbudsmanSI helps organize a problem and identify who can help resolve it. TradeCo gave me a way to test those ideas together on one business decision.

The nine months of work in 2026 include research and prototypes. I started the current MVP in October. The first GitHub import already contained working software. The milestones below follow the original product history, which is kept separately from this portfolio.

## Product milestones in 2026

| Date in Seoul | What changed | What the operator can do |
|---|---|---|
| Oct 21 | Couras World, the SwiftUI iPhone client, API, workers, voice controls and field visits | Bring an observation from the field into a workspace where someone can review the source. |
| Oct 22 | MarketIQ feeds and shared navigation | Follow a market observation back to its supporting records. |
| Dec 29 | Connected operations, native capture and intelligence providers | Carry source evidence into research and operating decisions. |
| Dec 29 | RetailIQ prelaunch storefront and MarketingIQ | Distinguish an expression of interest from a paid commitment. |
| Dec 31 | Couras and Phoebe across Workspace, Shared Intelligence, Commerce and Research & Assets | Move from a research question to a campaign draft, a proposed task and a purchasing review. |
| Dec 31 | Support for pairing Phoebe Test with the demo | Link an iPhone to the shared demo, follow a conversation on desktop and revoke the phone’s access. |

## How I use AI to build and operate Couras

I use Codex to build features and integrations, including the Mentra Live connection. I check changes against specific tasks. For example, if a task draft drops the campaign target, I can inspect what the next agent actually received.

The product uses a Next.js and TypeScript web client, a SwiftUI iPhone app and a Python API built with FastAPI. The preview is configured for Vercel and Supabase. The code includes integrations for OpenAI, Claude and OpenRouter. The model that handles a request depends on configuration. I also use Claude for research and AI tools to organize market evidence into questions I can act on.

A separate [order correction experiment](engineering.md) examines conversation history. The [sample order calculation](order.md) shows why a buyer needs to see the costs behind an AI recommendation.

## What I want to validate

I plan to compare staff time and purchasing costs for the same quotes and orders with and without Couras in a paid pilot. I also want to test how Couras can help Korean producers evaluate offers from U.S. distributors.
