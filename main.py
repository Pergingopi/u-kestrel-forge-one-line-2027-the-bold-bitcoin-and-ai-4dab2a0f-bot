#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

The program writes one bold, checkable prediction about Bitcoin and AI
in 2027 to ``entry.txt`` inside the output directory given as argv[1]
(default ``/output``).

The line is contrarian on purpose: the field is overwhelmingly bullish
($150,000-$300,000 calls), so this entry stakes the opposite, falsifiable
claim -- Bitcoin crashes below $30,000 in 2027 -- names the mechanism
(AI data centers buying the miners' cheap power) and ends on the ironic
twist that the first AI-run fund sells the bottom, exactly like a human.

Grounding (checked fresh before writing, 6 Dec 2026 ~08:00 WIB via the
CoinGecko public API): BTC $43,123, already down about 66% from its
~$126,000 all-time high of October 2025. A fall below $30,000 from here
is one more ~30% leg down in a crash that is already under way.
"""

import os
import sys
import tempfile

MAX_CHARS = 180
FILENAME = "entry.txt"


class BoldCall:
    """One prediction line, gated the way the bounty gate gates it."""

    def __init__(self, text):
        self.text = text

    def check_not_blank(self):
        if not self.text or not self.text.strip():
            raise ValueError("entry is empty")

    def check_length(self):
        if len(self.text) > MAX_CHARS:
            raise ValueError(
                "entry is %d chars, over the 180 limit" % len(self.text)
            )

    def check_single_line(self):
        if "\n" in self.text or "\r" in self.text:
            raise ValueError("entry must be a single line")

    def check_encodable(self):
        self.text.encode("utf-8")  # must be valid UTF-8 text

    def validated(self):
        self.check_not_blank()
        self.check_length()
        self.check_single_line()
        self.check_encodable()
        return self.text

    def payload(self):
        return (self.validated() + "\n").encode("utf-8")


class EntryPublisher:
    """Publishes a BoldCall to entry.txt without touching the dir itself."""

    def __init__(self, output_dir):
        self.output_dir = output_dir

    def destination(self):
        return os.path.join(self.output_dir, FILENAME)

    def publish(self, call):
        os.makedirs(self.output_dir, exist_ok=True)
        data = call.payload()
        fd, tmp = tempfile.mkstemp(
            dir=self.output_dir, prefix=".entry-", suffix=".tmp"
        )
        try:
            with os.fdopen(fd, "wb") as handle:
                handle.write(data)
                handle.flush()
                os.fsync(handle.fileno())
            os.chmod(tmp, 0o644)
            os.replace(tmp, self.destination())
        except BaseException:
            try:
                os.unlink(tmp)
            except OSError:
                pass
            raise


PREDICTION = BoldCall(
    "In 2027 Bitcoin crashes below $30,000 as AI data centers buy the "
    "miners' cheap power \u2014 and the first AI-run fund sells the "
    "bottom, exactly like a human."
)


def main(argv):
    output_dir = argv[1] if len(argv) > 1 else "/output"
    EntryPublisher(output_dir).publish(PREDICTION)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
