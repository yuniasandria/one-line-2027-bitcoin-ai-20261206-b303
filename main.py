"""One Line, 2027: The Bold Bitcoin and AI Call (make.fun).

Writes a single bold, checkable 2027 prediction about Bitcoin and AI
to entry.txt. Pure standard library, no network, no randomness, no
clock: the output is byte-identical on every run.
"""

import os

LINE = (
    "On 15 April 2027, an AI tax agent files the first $100M "
    "Bitcoin tax return \u2014 and Bitcoin breaks $300,000 the same week."
)

assert 1 <= len(LINE) <= 180, "line must be 1-180 characters"
assert LINE.strip() == LINE and LINE.strip(), "line must not be whitespace"


def _targets():
    seen = []
    for candidate in (
        os.environ.get("MAKEFUN_OUTPUT_DIR"),
        os.environ.get("ENTRY_OUT"),
        "/output",
        os.getcwd(),
        "/tmp",
    ):
        if candidate and candidate not in seen:
            seen.append(candidate)
    return seen


def main():
    data = LINE.encode("utf-8")
    written = []
    for directory in _targets():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "wb") as handle:
                handle.write(data)
            # Read back and verify: a short or torn write must not count.
            with open(path, "rb") as handle:
                if handle.read() != data:
                    continue
            written.append(path)
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt anywhere")
    print(LINE)


if __name__ == "__main__":
    main()
