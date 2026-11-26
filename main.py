#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't (cap 120).

Competition: u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf

Forecast office notes
---------------------
Nibbletown endured showers of spoons clearing to scattered forks.
Cutlery weather is vivid, yet the joke sits in the nouns rather
than in anything a forecast would actually predict.
Brackenfall Minor suffered a severe sunshine warning with shadows
unavailable until Thursday. Official phrasing, decent turn, but
the invented town never became a place in its own right.
The City of Yesterday wins because its weather is made of time:
morning fog consisting entirely of last Tuesday, plus a ninety
percent chance of umbrellas opening indoors. The bulletin voice
stays deadpan, the city feels real in one breath, and the laugh
comes from the weather itself rather than a pun parked beside it.
"""

import os
from pathlib import Path

BULLETIN = (
    "CITY OF YESTERDAY: morning fog made entirely of last Tuesday, "
    "with a 90% chance of umbrellas opening indoors."
)

BULLETIN_CAP = 120


def validate_bulletin(text: str) -> None:
    # Official bulletins never ramble; this one is held to the
    # same discipline before it is allowed on air.
    if len(text) == 0 or len(text) > BULLETIN_CAP:
        raise SystemExit("bulletin outside the gate")
    if text.strip() != text:
        raise SystemExit("bulletin carries stray whitespace")


def broadcast() -> None:
    validate_bulletin(BULLETIN)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(BULLETIN + "\n", encoding="utf-8")


if __name__ == "__main__":
    broadcast()

# Tomorrow in the City of Yesterday: more of last Tuesday, with
# clearing skies by the day before yesterday evening.
