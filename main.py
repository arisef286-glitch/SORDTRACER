"""SORDTRACER core lookup logic.

Parses and validates international phone numbers completely offline using the
``phonenumbers`` library (a Python port of Google's libphonenumber).
"""

from __future__ import annotations

import sys

import phonenumbers
from phonenumbers import carrier, geocoder, timezone

# Keys are printed in this order by the CLI and displayed by the GUI.
FIELDS = (
    "Valid",
    "Possible",
    "Region",
    "Carrier",
    "Country Code",
    "National Number",
    "Timezones",
)


def analyze_number(raw_number: str) -> dict[str, str]:
    """Return offline metadata for an international phone number.

    Raises ``phonenumbers.NumberParseException`` if the input cannot be parsed.
    """
    number = phonenumbers.parse(raw_number.strip(), None)

    zones = timezone.time_zones_for_number(number)
    valid_zones = [zone for zone in zones if zone and zone != "Etc/Unknown"]

    return {
        "Valid": str(phonenumbers.is_valid_number(number)),
        "Possible": str(phonenumbers.is_possible_number(number)),
        "Region": geocoder.description_for_number(number, "en") or "N/A",
        "Carrier": carrier.name_for_number(number, "en") or "N/A",
        "Country Code": f"+{number.country_code}",
        "National Number": str(number.national_number),
        "Timezones": ", ".join(valid_zones) if valid_zones else "N/A",
    }


def main() -> int:
    """Command-line entry point."""
    raw_number = input("Enter phone number with country code: ").strip()
    try:
        info = analyze_number(raw_number)
    except phonenumbers.NumberParseException as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    for key, value in info.items():
        print(f"{key}: {value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
