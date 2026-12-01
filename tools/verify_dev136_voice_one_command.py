from pathlib import Path

source = Path("app/src/main/java/in/bhajan/bfpbusinesspro/MainActivity.kt").read_text(encoding="utf-8")
checks = {
    "new one-command voice path exists": "DEV136: one-command voice billing only" in source,
    "Hindi phrase parser is used directly": "val direct = parseVoiceItemPhrase(transcript)" in source,
    "completed phrase commits through billing line saver": "if (commitDraftLine())" in source,
    "old three-stage parser removed": "voiceEntryStage" not in source and "parseVoiceItemPhrases" not in source,
    "saved item alias matching retained": "canonicalVoiceItemName(spokenName, knownNames)" in source,
    "continuous voice listener retained": "continuousRecognizer?.startListening(speechIntent)" in source,
}
for label, ok in checks.items():
    print(f'{"PASS" if ok else "FAIL"}: {label}')
assert all(checks.values())
