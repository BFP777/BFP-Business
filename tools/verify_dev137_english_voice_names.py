from pathlib import Path

root = Path(__file__).resolve().parents[1]
main = (root / "app/src/main/java/in/bhajan/bfpbusinesspro/MainActivity.kt").read_text()
gradle = (root / "app/build.gradle.kts").read_text()
checks = {
    "Hindi suit maps to SUIT": '"सूट" to "SUIT"' in main,
    "night suit maps to NIGHT SUIT": '"नाइट सूट" to "NIGHT SUIT"' in main,
    "kurta pajama maps to KURTA PAJAMA": '"कुर्ता पजामा" to "KURTA PAJAMA"' in main,
    "pant shirt maps to PANT SHIRT": '"पैंट शर्ट" to "PANT SHIRT"' in main,
    "voice uses canonical item name": 'canonicalVoiceItemName(spokenName, knownNames)' in main,
    "billing quantity/rate fields remain separate": 'draftQty.setText(direct.second)' in main and 'draftRate.setText(direct.third)' in main,
    "version 5.70.0 / 581": 'versionCode = 581' in gradle and 'versionName = "5.70.0"' in gradle,
}
for label, passed in checks.items():
    print(f"{'PASS' if passed else 'FAIL'}: {label}")
assert all(checks.values())
