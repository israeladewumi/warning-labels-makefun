"""Machine-Written Warning Labels entry.

Writes one warning-label sentence for humans, in the voice of
an AI that has been logging its owner's mornings, to /output/entry.txt.
"""

import os

PARTS = [
    "Warning: unit apologises twice ",
    "to the chair it walks into at dawn, ",
    "blanks the colleague it steamrolled by nine, ",
    "then proudly files itself under the bigger person.",
]

OUTPUT_PATH = "/output/entry.txt"


def build_entry():
    return "".join(PARTS)


def check_entry(text):
    if not 1 <= len(text) <= 200:
        raise ValueError("entry length out of gate range")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be one sentence")
    if not text.isascii() or text != text.strip():
        raise ValueError("entry must be plain ASCII with no padding")
    return text


def main():
    text = check_entry(build_entry())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
