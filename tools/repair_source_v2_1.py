#!/usr/bin/env python3
"""Repair SOURCE v2.1 Kotlin syntax and align v2.1.1 metadata checks."""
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

root = source.parents[7]
test_file = root / "tools/tests/test_build_workflow_metadata.py"
embedded_workflow = root / ".github/workflows/build-apk.yml"
test_text = test_file.read_text(encoding="utf-8")
workflow_text = embedded_workflow.read_text(encoding="utf-8")

old_test = 'archive_version == "2.1"'
new_test = 'archive_version == "2.1.1"'
old_check = 'test "$source_archive_version" = "2.1"'
new_check = 'test "$source_archive_version" = "2.1.1"'

if test_text.count(old_test) != 1:
    raise SystemExit("Expected exactly one v2.1 archive-version assertion in metadata test.")
if workflow_text.count(old_check) != 1:
    raise SystemExit("Expected exactly one v2.1 archive-version check in embedded workflow.")

test_file.write_text(test_text.replace(old_test, new_test, 1), encoding="utf-8")
embedded_workflow.write_text(workflow_text.replace(old_check, new_check, 1), encoding="utf-8")
print("SOURCE_V2_1_1_METADATA_TEST_REPAIR=PASS")
