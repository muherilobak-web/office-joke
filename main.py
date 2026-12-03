# One-Line Office Joke Laugh-Off -- revision entry.
# Writes a single one-line office joke to entry.txt in the output directory.
# Deterministic: no randomness, clock, network, or external file reads.

import os
import sys

JOKE = (
    "I mark myself in a meeting so often that my calendar invites me to a "
    "meeting with myself to discuss my availability for meetings."
)


def main() -> int:
    output_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)
    os.chmod(entry_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
