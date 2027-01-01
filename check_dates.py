#!/usr/bin/env python3
"""Check wiccan-sabbats.ics against U.S. Naval Observatory times (UTC).

Source: https://aa.usno.navy.mil/api/seasons?year=YYYY
"""
import re
import sys
from datetime import datetime, timezone

from generate_sabbats import OUTPUT, TIMEZONE, YEARS

NAMES = ("ostara", "litha", "mabon", "yule")
USNO = {
    2026: ("03-20 14:46", "06-21 08:24", "09-23 00:05", "12-21 20:50"),
    2027: ("03-20 20:25", "06-21 14:11", "09-23 06:02", "12-22 02:42"),
    2028: ("03-20 02:17", "06-20 20:02", "09-22 11:45", "12-21 08:19"),
    2039: ("03-20 18:32", "06-21 11:57", "09-23 03:49", "12-22 00:40"),
    2048: ("03-19 22:34", "06-20 15:54", "09-22 08:00", "12-21 05:02"),
}

text = OUTPUT.read_bytes().decode("utf-8")
found = dict(re.findall(r"UID:([a-z]+-\d{4})@.*?DTSTART;VALUE=DATE:(\d{8})", text, re.S))
errors = []
if len(found) != 8 * len(YEARS):
    errors.append(f"expected {8 * len(YEARS)} events, found {len(found)}")
for year, times in USNO.items():
    if year not in YEARS:
        continue
    for name, time in zip(NAMES, times):
        utc = datetime.strptime(f"{year}-{time}", "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)
        expected = f"{utc.astimezone(TIMEZONE):%Y%m%d}"
        actual = found.get(f"{name}-{year}")
        if actual != expected:
            errors.append(f"{name} {year}: calendar {actual}, Observatory {expected}")
if errors:
    sys.exit("\n".join(errors))
print("Calendar matches the Observatory dates.")
