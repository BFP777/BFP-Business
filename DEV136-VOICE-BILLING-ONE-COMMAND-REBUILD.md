# DEV136 – Voice Billing One-Command Rebuild

- Based on DEV135 V8 source.
- Removes the previous catalogue-anchored multi-item parser and the old three-stage item/quantity/rate voice command flow from billing.
- Replaces them with one natural Hindi/English command per bill line.
- Example: “दो सूट दो सौ रुपये” → Item: सूट, Qty: 2, Rate: ₹200, Amount: ₹400.
- A complete phrase is parsed and committed through the existing billing `commitDraftLine()` path.
- Saved item names are preferred when Hindi/English garment aliases match; otherwise the spoken item name is retained.
- Continuous microphone listening remains active; each completed utterance is treated as one item command.
- Version: 5.69.1 (versionCode 580).

Validation notes:
- Source-level checks are included in `tools/verify_dev136_voice_one_command.py`.
- A successful Android/Gradle build and speech-recognition test on the user's phone are still required.
- Android's installed speech recognition provider supplies the transcript; this change rebuilds parsing and billing integration, not the phone's underlying speech-to-text engine.
