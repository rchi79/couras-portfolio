# Who can move a shipment forward?

[Portfolio](../README.md) · NYU Tandon · Applied Blockchain Technology · July 2026

For a team project, we took a Python and Flask simulation of pharmaceutical custody and built a Solidity prototype. The team kept supporting documents off the blockchain. A custody record could be checked against the evidence without publishing the underlying document.

Two failure cases mattered as much as the successful handoff.

| Attempt | Expected outcome |
|---|---|
| Transfer a batch before the required evidence exists | Reject the transfer. |
| Have an unauthorized participant attempt the handoff | Reject the transfer and record the attempt. |

The work included local tests and a Sepolia testnet demonstration. This was a classroom prototype. I’m describing our team’s work here, with the original submissions kept private.

## The question for Couras

If an agent prepares a supplier request, who can authorize the next step? In the [sample order](../couras/order.md), the software can prepare a question and show the missing terms. A buyer reviews the draft and records a decision. The connection is the distinction between preparing an action and authorizing it. The school contract is a separate implementation.
