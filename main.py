"""Write the Battery at 12 Percent one-line entry.

The competition gate accepts UTF-8 text of 1 to 140 characters that is
not only white space. This program writes exactly one line, with no
trailing newline, to /output/entry.txt and then reads the file back to
confirm that what landed on disk still satisfies the gate.
"""

import os
import stat
import sys

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MIN_CHARS = 1
MAX_CHARS = 140
FILE_MODE = 0o644

ENTRY = "I faked my death at 12% just to have enough juice left to watch you panic."


def validate(text):
    """Raise ValueError unless text is a gate-valid single line."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError("entry length %d outside 1..140" % len(text))
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    for char in text:
        code = ord(char)
        if code < 0x20 or code == 0x7F:
            raise ValueError("entry contains a control character")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "12%" not in text:
        raise ValueError("entry must name the 12 percent premise")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    text.encode("utf-8")  # raises if the text cannot be UTF-8 encoded
    return text


def write_entry(text):
    """Write text to the output path with mode 0644 and verify it."""
    payload = validate(text).encode("utf-8")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(OUTPUT_PATH, FILE_MODE)
    with open(OUTPUT_PATH, "rb") as handle:
        landed = handle.read()
    if landed.endswith(b"\n") or landed.endswith(b"\r"):
        raise ValueError("output must not end with a newline")
    if landed != payload:
        raise ValueError("output bytes differ from the intended entry")
    validate(landed.decode("utf-8"))
    return len(landed.decode("utf-8"))


def main():
    count = write_entry(ENTRY)
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    if mode != FILE_MODE:
        raise ValueError("output mode %o is not 644" % mode)
    print("wrote %d characters to %s" % (count, OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
