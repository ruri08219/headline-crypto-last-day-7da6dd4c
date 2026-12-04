#!/usr/bin/env python3
"""Write the make.fun entry: the headline from crypto's last day.

One line only. The program writes the headline to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt) as UTF-8 text, mode 0644.

Revision (v2): sharpened the heirloom detail — "the Wallet Address" became
"His Bitcoin Address": a real, personal, technical term (a bc1q... string),
so the image of framing it for the grandkids lands harder.
"""
import os
import tempfile

ENTRY = "After 17 Years, Local Man's Life Savings Worth $4.12; He Frames His Bitcoin Address 'for the Grandkids'"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(ENTRY)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    print("Wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
