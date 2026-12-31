# Ask on the phone, follow on desktop

[Overview](../README.md) · [TradeCo walkthrough](tradeco.md) · [Test evidence](../evidence/preview.md)

The December 31 build supports pairing the Phoebe Test iPhone app with the review workspace. The goal is to talk to Phoebe on the phone while following the relevant record on a larger screen. The local checks used a simulated phone. A physical device and the live deployment still need separate verification.

## Two example questions and the expected behavior

| Ask Phoebe | Check on the desktop |
|---|---|
| “Show TradeCo demand.” | Commerce opens the TradeCo view. Compare unpaid interest and paid commitments. |
| “What does market intelligence say about sardines in Korea?” | Research & Assets opens market intelligence. Check the source dates and coverage. |

The iPhone handles the conversation. Mentra Live glasses can serve as the audio device. A signed-in desktop follows the activity when automatic following is enabled and the user is free to move between views. If someone is editing a record, the interface can offer a switch instead of interrupting their work.

## What a reviewer should know

This is a shared demonstration workspace. Use fictional information. A newly paired phone replaces the previous demo phone. Signing out of the browser ends that browser session. Disconnecting the linked phone is a separate action.

The browser’s glasses indicator reflects the audio output route reported by the phone. It cannot establish which microphone captured speech or whether someone heard the reply. Those checks require physical devices.

## What was checked locally

An automated test exercised pairing, expiration, limits on phone access and disconnection with simulated clients. A separate walkthrough used two simulated phone requests in the middle of a web conversation. The desktop received events for the same replies. The final purchasing question ran after a new browser sign-in.

[See the seven-message sequence and the limits of the test](../evidence/preview.md)
