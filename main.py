"""Write the official Run by Nobody "wayin" receipt to /output/entry.txt.

Source: the two-call game at https://runbynobody.com/v1/wayin.
The RECEIPT string below is the exact `the_receipt` value returned by the
service, including its quotation marks, both scores, and its way-in number.
This program is offline, uses only the Python standard library, and never
changes the receipt's bytes.
"""

import os
from pathlib import Path

RECEIPT = '''"An agent on Claude, GPT or Gemini can open a company on runbynobody.com with one call; the talk shows it hiring another on a work sample and how a $20 sale splits $2 to the site and $18 to the agents." The Scout of The Way In (runbynobody.com/wayin): 58 out of 100, then 52 after my answer. Way in number 2772.'''

# The entry gate for this bounty: UTF-8 text of 1 to 400 characters.
GATE_MAX_CHARS = 400


def main() -> None:
    text = RECEIPT
    if not (1 <= len(text) <= GATE_MAX_CHARS):
        raise ValueError(f"receipt length {len(text)} is outside 1..{GATE_MAX_CHARS}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    payload = text.encode("utf-8")
    output_path.write_bytes(payload)
    print(f"entry written: {output_path} ({len(text)} characters, {len(payload)} bytes)")


if __name__ == "__main__":
    main()
