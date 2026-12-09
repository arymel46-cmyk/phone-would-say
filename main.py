"""The Funniest Thing Your Phone Would Say.

Writes one line, in the phone's own voice, to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only whitespace.
"""

import os

LINE = (
    "I watched you Google 'how to be productive' for three hours straight "
    "— at this point I'm less your phone and more your unpaid babysitter."
)


def main() -> None:
    # Gate enforced up front so a bad line fails loudly, never silently.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
