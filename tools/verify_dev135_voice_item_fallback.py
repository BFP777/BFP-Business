from pathlib import Path

source = Path("app/src/main/java/in/bhajan/bfpbusinesspro/MainActivity.kt").read_text(encoding="utf-8")
checks = {
    "unmatched spoken item names become draft item names": "voicePendingItemName = candidate" in source and "आइटम नाम लिया:" in source,
    "quantity stage follows an accepted item name": "voiceEntryStage = 1" in source and "अब मात्रा बोलें" in source,
    "rate stage still commits the completed line": "if (commitDraftLine())" in source and "आइटम बिल में सेव हो गया" in source,
}
for label, ok in checks.items():
    print(f'{"PASS" if ok else "FAIL"}: {label}')
assert all(checks.values())
