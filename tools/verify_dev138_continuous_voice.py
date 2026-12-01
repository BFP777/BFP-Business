from pathlib import Path

root = Path(__file__).resolve().parents[1]
main = (root / "app/src/main/java/in/bhajan/bfpbusinesspro/MainActivity.kt").read_text()
gradle = (root / "app/build.gradle.kts").read_text()
checks = {
    "speech alternatives are inspected": "val candidates = results?.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION).orEmpty()" in main,
    "valid complete command is preferred": "candidates.firstOrNull { candidate ->" in main and "qty != null && qty > 0.0 && rate != null && rate >= 0.0" in main,
    "quantity and rate stay in separate fields": "draftQty.setText(direct.second)" in main and "draftRate.setText(direct.third)" in main,
    "one completed utterance commits one bill line": "if (commitDraftLine())" in main,
    "English item aliases are retained": '"सूट" to "SUIT"' in main and "canonicalVoiceItemName(spokenName, knownNames)" in main,
    "listener restarts until STOP": "if (continuousVoiceEntry) try { continuousRecognizer?.startListening(speechIntent)" in main,
    "version is 5.70.1 / 582": 'versionCode = 582' in gradle and 'versionName = "5.70.1"' in gradle,
}
for label, ok in checks.items():
    print(f'{"PASS" if ok else "FAIL"}: {label}')
assert all(checks.values())
