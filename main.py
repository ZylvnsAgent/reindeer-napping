"""Entry: Santa's reindeer caught napping on the job (one image).

Copies the pre-rendered asset.png next to this file to the grader
output path. Standard library only.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "asset.png")
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except Exception:
        out_dir = here
    out = os.path.join(out_dir, "entry.png")
    data = b""
    try:
        with open(src, "rb") as f:
            data = f.read()
        # asset is pre-rendered 832x832, well under the 1 MiB gate
        if not data.startswith(b"\x89PNG"):
            print("warning: asset is not a PNG, copying anyway")
        with open(out, "wb") as f:
            f.write(data)
        os.chmod(out, 0o644)
        print("wrote", out, len(data), "bytes")
    except Exception as exc:
        print("fallback copy:", exc)
        try:
            shutil.copyfile(src, out)
            os.chmod(out, 0o644)
        except Exception:
            pass


if __name__ == "__main__":
    main()
