#!/usr/bin/env python3
"""Repair the malformed multiline audit-history Kotlin string in SOURCE v2.1."""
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
