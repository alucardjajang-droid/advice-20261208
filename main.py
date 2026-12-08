"""Write one line of advice for someone starting over to entry.txt.

Stdlib only. The output directory resolves from MAKEFUN_OUTPUT_DIR,
then /output, then the directory holding this script.

The sealed gate wants UTF-8 text of 1 to 120 characters in entry.txt;
this line is 107 characters, one sentence.
"""

import os
import shutil
import sys


TEXT = "Do one small thing today without announcing it, so your new life has a heartbeat before it has an audience."


def resolve_output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main():
    if not TEXT.strip() or len(TEXT) > 120:
        raise SystemExit("advice line must be 1 to 120 characters")
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    try:
        shutil.move(tmp_path, out_path)
    except shutil.SameFileError:
        os.remove(tmp_path)
    if os.path.getsize(out_path) == 0:
        raise SystemExit("entry.txt is empty")
    return 0


if __name__ == "__main__":
    sys.exit(main())
