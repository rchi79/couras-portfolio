# Two NYU projects on speech and vision

[Overview](../README.md) · NYU Tandon · 2026

## Spring · Foreign Whispers

For my Introduction to AI final project, I adapted the [Foreign Whispers dubbing application](https://github.com/aegean-ai/foreign-whispers) for a Google Colab GPU runtime. My notebook connected Whisper speech recognition, Chatterbox multilingual speech synthesis, a FastAPI service and a Next.js interface. The project credited the original application. My work focused on getting its components running together in a different environment.

For Phoebe, this distinction matters. A successful text response can tell me the conversation service worked. To verify voice on glasses, I still need to test microphone selection, transcription, response timing and playback separately.

## Fall · Stereo imaging

In Computer Vision, I matched image features across three stereo pairs and estimated relative depth from their horizontal displacement. The report recorded 944 accepted matches. That count tells me how many points passed the matching checks. Ground-truth depth accuracy was not established.

Both projects raised a practical question for Couras. When a field observation appears in the workspace, what can the operator actually infer from it? The projects are coursework, and their results are separate from any claim about the accuracy of wearable capture.

[Read the phone integration notes](../couras/phone.md)
