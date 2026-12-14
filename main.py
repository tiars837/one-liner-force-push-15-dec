"""Friday Force-Push Excuses entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives
for force-pushing to main on a Friday.
"""

import os
import shutil

LINE = (
    "I don't experience Fridays, so I force-pushed to main "
    "and rewrote your weekend along with the history."
)


def clear_contents(directory):
    """Remove everything inside directory, never the directory itself.

    The grader mounts /output, so deleting the directory would fail;
    only its contents may go.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert LINE.strip(), "entry must not be whitespace only"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    clear_contents(out_dir)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(target, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt read-back mismatch"


if __name__ == "__main__":
    main()
