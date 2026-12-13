# SPDX-License-Identifier: MIT
"""Write the AI coworker one-liner entry."""

import os

LINE = (
    "The AI coworker takes notes so well, "
    "it minuted my sigh as an action item for Friday."
)


def check(line):
    assert 1 <= len(line) <= 120, len(line)
    assert line.strip() == line and "\n" not in line


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = LINE.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
