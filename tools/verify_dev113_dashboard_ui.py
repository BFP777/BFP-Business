from pathlib import Path
root = Path(__file__).resolve().parents[1]
main = (root / "app/src/main/java/in/bhajan/bfpbusinesspro/MainActivity.kt").read_text()
gradle = (root / "app/build.gradle.kts").read_text()
checks = {
    "dashboard cards": all(x in main for x in ["TOTAL SALES", "TOTAL PURCHASE", "CASH BALANCE", "OUTSTANDING"]),
    "receivable/payable color cards": "DEBTORS  •  RECEIVABLE" in main and "CREDITORS  •  PAYABLE" in main,
    "quick action destinations": all(x in main for x in ["NEW SALE", "PAYMENT IN", "PAYMENT OUT", "EXPENSE", "BANK"]),
    "quick shortcuts": all(x in main for x in ["PARTIES", "STOCK / ITEMS", "DAY BOOK", "REPORTS"]),
    "navy BFP brand header": 'setBackgroundColor(0xFF071F55.toInt())' in main and 'BFP Business Pro' in main,
    "version 5.69.0 / 579": 'versionCode = 579' in gradle and 'versionName = "5.69.0"' in gradle,
}

# DEV135 V8: sale editor follows Item Name -> Quantity/Unit -> Rate/Tax.
billing_editor_start = main.find('draftName.hint = "Item Name"')
billing_editor_end = main.find('val itemListHeader', billing_editor_start)
billing_editor = main[billing_editor_start:billing_editor_end] if billing_editor_start >= 0 and billing_editor_end > billing_editor_start else ''
checks["billing editor uses approved vertical item layout"] = (
    'entryBox.addView(draftName' in billing_editor
    and 'quantityUnitRow' in billing_editor
    and 'rateTaxRow' in billing_editor
    and 'sale_item_count_summary' in billing_editor
    and 'Item Code' in billing_editor
    and 'HSN' in billing_editor
)

for label, ok in checks.items(): print(f"{'PASS' if ok else 'FAIL'}: {label}")
assert all(checks.values())
