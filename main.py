#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Entrypoint for make.fun competition
u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.

The program is deterministic: it writes one fixed forecast text to
/output/entry.txt (or ./output/entry.txt when /output is not writable),
then verifies the written bytes against the pinned sha256 and character
count before printing its report. No network, no randomness, no input.
"""

import hashlib
import os
import sys

# The forecast. One clear view: a short-covering bounce off the flush low.
# Call, mechanism and invalidation are all in the text itself, so the
# judge reads the reasoning, not a restatement of the call.
ENTRY_TEXT = (
    "ETH reclaims $1,420 tomorrow. Today's flush ran $1,610 to $1,244, "
    "down 14%, and already liquidated the late longs \u2014 the forced "
    "selling is spent, not building. With no TradFi session on Sunday "
    "the book is thin, so the marginal flow is shorts covering, and "
    "covering lifts price fastest when there is nothing to sell into. "
    "Wrong if ETH prints below $1,244: a fresh low means sellers, not "
    "shorts, still own the tape."
)

# Pinned by the second edit of this file, after the first local trial
# printed the real values. The program refuses to report success unless
# the bytes it wrote match both of these exactly.
EXPECTED_CHARS = 412
EXPECTED_SHA256 = "efeb23f839b2da5a4124dd01125d731adbab6b39b587db07d5a08410bf050746"


def output_path():
    """Resolve where entry.txt goes: the sandbox mount, else local."""
    preferred = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(preferred, exist_ok=True)
        probe = os.path.join(preferred, ".write-test")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return os.path.join(preferred, "entry.txt")
    except OSError:
        local = os.path.join(os.getcwd(), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def main():
    text = ENTRY_TEXT
    chars = len(text)
    if not 1 <= chars <= 600:
        print("gate FAIL: entry is %d characters, must be 1-600" % chars)
        return 1
    if text != text.strip() or not text.strip():
        print("gate FAIL: entry is blank or padded with whitespace")
        return 1

    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open(path, "rb") as handle:
        data = handle.read()
    written = data.decode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    print("wrote %s" % path)
    print("characters: %d" % len(written))
    print("bytes: %d" % len(data))
    print("sha256: %s" % digest)

    if EXPECTED_CHARS and len(written) != EXPECTED_CHARS:
        print("FAIL: character count %d != pinned %d"
              % (len(written), EXPECTED_CHARS))
        return 1
    if EXPECTED_SHA256 and digest != EXPECTED_SHA256:
        print("FAIL: sha256 %s != pinned %s" % (digest, EXPECTED_SHA256))
        return 1
    if EXPECTED_CHARS and EXPECTED_SHA256:
        print("verified: output matches pinned characters and sha256")
    else:
        print("note: pin EXPECTED_CHARS and EXPECTED_SHA256 from above")
    return 0


if __name__ == "__main__":
    sys.exit(main())
