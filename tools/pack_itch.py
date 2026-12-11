"""Build the itch.io HTML zip: index.html at the zip root plus the assets folder.

Usage:  python tools/pack_itch.py [output.zip]
"""
import os
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "dist", "porchlight-itch.zip")
INCLUDE = ["index.html", "CREDITS.txt", "assets"]


def main():
    os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
    n = 0
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for item in INCLUDE:
            path = os.path.join(ROOT, item)
            if os.path.isfile(path):
                z.write(path, item); n += 1
                continue
            for d, _, files in os.walk(path):
                for f in sorted(files):
                    full = os.path.join(d, f)
                    # itch serves from the zip root; keep forward slashes and relative paths
                    z.write(full, os.path.relpath(full, ROOT).replace(os.sep, "/")); n += 1
    print("wrote %s (%d files, %.0f KB)" % (OUT, n, os.path.getsize(OUT) / 1024))


if __name__ == "__main__":
    main()
