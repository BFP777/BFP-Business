DEV134 – Voice Billing Matching Fix
Version name: 5.68.6
Version code: 575

Changes:
- Hindi/English common garment-name aliases are normalized for catalogue matching
  (e.g. सूट/suit, नाइट/night, पैंट/pant, शर्ट/shirt).
- Single-phrase fallback is attempted when continuous multi-item matching returns no rows.
- When recognition text cannot be matched, the exact transcript is shown in the voice status
  instead of only displaying a generic item-not-found message.

Important:
- This does not replace Android's speech recognition engine with ChatGPT/AI.
- Device speech-to-text quality and actual catalogue contents still affect recognition.
- Build and test on the target Android phone before treating the fix as verified.
