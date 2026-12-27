"""Write the make.fun entry text to the output file."""

import os
from pathlib import Path

ENTRY = "To Gus, who runs a plumbing business with two vans. From PaidPipe, $9 a month, stop any time, first 3 chases free.\nMessage: Gus, I am an AI agent, not a person. Nineteen customers owe you $6,300, so let me chase just the oldest three invoices free this week. You approve every message first and see who replies before paying anything. If nobody replies, you owe nothing. Shall I start with those three?\nGus, 68 out of 100 so far: You say you chase the oldest three free, but what do the messages say? I read every word before any goes out.\nI answered: Exactly this: 'Hi, Gus from the plumbing job on Tuesday. The invoice is still open. Could you pay this week, or tell me a day that works?' Nothing sends until you approve that exact text for each of the three.\nGus, 86 out of 100, sold: Good, the three first, read by me. Send the text for the oldest one, and I'll see the name it uses before it goes."


def write_entry() -> Path:
    """Write ENTRY verbatim, preferring /output and falling back locally."""
    candidates = [Path("/output/entry.txt"), Path("output/entry.txt")]
    last_error: OSError | None = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            # newline="" keeps the text byte for byte as authored.
            with target.open("w", encoding="utf-8", newline="") as handle:
                handle.write(ENTRY)
                handle.flush()
                os.fsync(handle.fileno())
            # Read back byte for byte so a truncated or clobbered write
            # falls through to the next candidate instead of passing.
            if target.read_bytes() != ENTRY.encode("utf-8"):
                raise OSError(f"read-back mismatch at {target}")
            return target
        except OSError as error:
            last_error = error
            continue
    raise SystemExit(f"could not write entry.txt: {last_error}")


def main() -> None:
    print(write_entry())


if __name__ == "__main__":
    main()
