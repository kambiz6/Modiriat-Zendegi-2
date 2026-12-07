#!/usr/bin/env python3
"""Validate the SOURCE-39 patch result before creating the corrected v2.2.1 archive."""
from pathlib import Path
import sys

source = Path(sys.argv[1])
text = source.read_text(encoding="utf-8")
malformed = '''            while(c.moveToNext())out.add("${jalali(c.getLong(4))} • ${c.getString(0)}
${c.getString(1)} #${c.getLong(2)}'''
if malformed in text:
    raise SystemExit("Malformed Kotlin audit-history string remains; refusing to package.")
root = source.parents[7]
metadata = (root / "SOURCE_VERSION.txt").read_text(encoding="utf-8")
required = {
    "SOURCE_ID=SOURCE-39-TEST",
    "BASE_SOURCE=SOURCE-38-TEST",
    "APP_VERSION_NAME=1.6.6",
    "APP_VERSION_CODE=89",
    "DATABASE_VERSION=19",
    "SOURCE_ARCHIVE_VERSION=2.2",
}
missing = sorted(item for item in required if item not in metadata.splitlines())
if missing:
    raise SystemExit("SOURCE-39 metadata mismatch: " + ", ".join(missing))
print("SOURCE39_PATCH_VALIDATION=PASS")
