#!/usr/bin/env python3
"""Repair SOURCE v2.1 Kotlin syntax; preserve input workflow metadata and patch only the repaired archive test."""
from pathlib import Path
import sys

source = Path(sys.argv[1])
text = source.read_text(encoding="utf-8")

bad = '''            while(c.moveToNext())out.add("${jalali(c.getLong(4))} • ${c.getString(0)}
${c.getString(1)} #${c.getLong(2)}${if(c.getString(3).isNullOrBlank())"" else "
${c.getString(3)}"}")
'''
good = r'''            while(c.moveToNext())out.add("${jalali(c.getLong(4))} • ${c.getString(0)}\n${c.getString(1)} #${c.getLong(2)}${if(c.getString(3).isNullOrBlank())"" else "\n${c.getString(3)}"}")
'''
count = text.count(bad)
if count != 1:
    raise SystemExit(f"Expected exactly one malformed audit-history block; found {count}. No changes made.")
source.write_text(text.replace(bad, good, 1), encoding="utf-8")
print("KOTLIN_AUDIT_HISTORY_STRING_REPAIR=PASS")

# The original input archive remains v2.1. The workflow changes only the
# repaired output archive metadata to v2.1.1, so update the test assertion
# inside the extracted source without changing its embedded workflow checks.
root = source.parents[7]
test_file = root / "tools/tests/test_build_workflow_metadata.py"
test_text = test_file.read_text(encoding="utf-8")
old = 'archive_version == "2.1"'
new = 'archive_version == "2.1.1"'
if test_text.count(old) != 1:
    raise SystemExit("Expected exactly one v2.1 archive-version assertion in metadata test.")
test_file.write_text(test_text.replace(old, new, 1), encoding="utf-8")
print("PATCHED_ARCHIVE_METADATA_TEST_REPAIR=PASS")
