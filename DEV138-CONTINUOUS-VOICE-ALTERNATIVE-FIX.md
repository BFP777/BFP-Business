# DEV138 — Continuous Voice Transcript Alternative Selection

Base: DEV137 (version 5.70.0 / versionCode 581).

Changes:
- When Android SpeechRecognizer returns multiple transcript alternatives, select the first complete phrase that parses into a non-empty item name, positive quantity, and non-negative rate.
- Preserve the existing quantity-first command format: “एक सूट दो सौ रुपये”.
- Preserve continuous listening: after each completed utterance, the recognizer restarts automatically; it stops only when the user presses STOP (or a required permission/error prevents continuation).
- Preserve English/Roman canonical item labels and the existing billing line commit path.
- Version: 5.70.1 (versionCode 582).

Validation:
- Source regression checks verify alternative selection, separate quantity/rate fields, English item aliases, and automatic listening restart.
- Android Gradle build and live speech-recognition testing on the target phone are still required; source checks are not a substitute for device testing.
