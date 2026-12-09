#!/usr/bin/env python3
"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Stdlib only, deterministic, no network, no reads outside the repo.
"""

import os

# Playbook lines kept as a list so the text is assembled, not pasted whole.
PLAYBOOK_LINES = [
    "$0 TO $500 IN 72 HOURS",
    "1. H0-12, Upwork: Shopify owners losing sales, slow checkout. Fix: checkout under 2s, $100. Send: 'Hi [Name], I fix your slow checkout for $100, pay on delivery. Start today?'",
    "2. H12-24, Fiverr: founders with no launch page. Build: 1-page site + copy, $100. Send: 'Hi, I build your launch page in 24h for $100, pay on delivery. Send your product link?'",
    "3. H24-36, Contra: local clinics losing bookings. Build: booking form, $100. Send: 'Hi [Name], I add online booking to your site for $100, live tomorrow, pay on delivery.'",
    "4. H36-48, Upwork: Etsy sellers losing repeat buyers. Build: popup + welcome email, $100. Send: 'Hi [Name], I add an email popup that wins back buyers for $100, pay when live.'",
    "5. H48-72, Fiverr: podcasters with no episode page. Build: episode page + notes, $100. Send: 'Hi, I build your episode page in 12h for $100, pay on completion. Send your latest episode?'",
    "Total: 5 x $100 = $500, paid on delivery.",
]

PLAYBOOK = "\n".join(PLAYBOOK_LINES)

MIN_LENGTH = 1
MAX_LENGTH = 1000


def validate_playbook(text):
    """Check the assembled playbook fits the bounty gate.

    Must be 1-1000 characters, valid UTF-8, and not whitespace-only.
    Raises ValueError on any violation.
    """
    if not isinstance(text, str):
        raise ValueError("playbook must be a string")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            f"playbook length {len(text)} outside {MIN_LENGTH}-{MAX_LENGTH}"
        )
    if not text.strip():
        raise ValueError("playbook must not be whitespace-only")
    return text


def main():
    text = validate_playbook(PLAYBOOK)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Read-back verification: the file on disk must match exactly.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise RuntimeError("read-back mismatch: /output/entry.txt differs")
    print(f"Wrote /output/entry.txt ({len(written)} characters)")


if __name__ == "__main__":
    main()
