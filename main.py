#!/usr/bin/env python3
"""Write a one-line excuse for being late to work."""

EXCUSE = (
    "Sorry I'm late \u2014 I didn't snooze my alarm, it resigned; "
    "apparently waking me up was a management decision I wasn't copied on."
)


def validate(text):
    if not text or text != text.strip():
        raise ValueError("excuse must be non-empty with no surrounding space")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError("excuse must be 1-140 characters")


def main():
    validate(EXCUSE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(EXCUSE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
