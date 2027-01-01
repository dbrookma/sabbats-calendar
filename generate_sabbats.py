#!/usr/bin/env python3
"""Write wiccan-sabbats.ics: the eight sabbats for every year in YEARS."""
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import astronomy

YEARS = range(2025, 2051)
TIMEZONE = ZoneInfo("America/New_York")  # solar sabbats use the local date here
REVISED = "20270101T000000Z"  # update when the calendar's contents change
OUTPUT = Path(__file__).with_name("wiccan-sabbats.ics")


def local_date(moment):
    utc = datetime(2000, 1, 1, 12, tzinfo=timezone.utc) + timedelta(days=moment.ut)
    return utc.astimezone(TIMEZONE).date()


def sabbats(year):
    sun = astronomy.Seasons(year)
    return [
        (date(year, 2, 1), "Imbolc"),
        (local_date(sun.mar_equinox), "Ostara (Spring Equinox)"),
        (date(year, 5, 1), "Beltane"),
        (local_date(sun.jun_solstice), "Litha (Summer Solstice)"),
        (date(year, 8, 1), "Lughnasadh"),
        (local_date(sun.sep_equinox), "Mabon (Autumn Equinox)"),
        (date(year, 10, 31), "Samhain"),
        (local_date(sun.dec_solstice), "Yule (Winter Solstice)"),
    ]


def build():
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Wiccan Sabbats Calendar//EN",
        "NAME:Sabbats",
        "X-WR-CALNAME:Sabbats",
        "REFRESH-INTERVAL;VALUE=DURATION:P1W",
        "X-PUBLISHED-TTL:P1W",
    ]
    for year in YEARS:
        for day, title in sabbats(year):
            lines += [
                "BEGIN:VEVENT",
                f"UID:{title.split()[0].lower()}-{year}@wiccan-sabbats",
                f"DTSTAMP:{REVISED}",
                f"DTSTART;VALUE=DATE:{day:%Y%m%d}",
                f"SUMMARY:{title}",
                "TRANSP:TRANSPARENT",
                "END:VEVENT",
            ]
    lines.append("END:VCALENDAR")
    return "\r\n".join(lines) + "\r\n"


if __name__ == "__main__":
    OUTPUT.write_bytes(build().encode("utf-8"))
    print(f"Wrote {OUTPUT.name}: {YEARS[0]}-{YEARS[-1]}")
