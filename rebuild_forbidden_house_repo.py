#!/usr/bin/env python3
"""
Rebuild the Forbidden House repo from a single dump file.
Usage:
  python rebuild_forbidden_house_repo.py forbidden-house-repo-dump.txt ./ForbiddenHouseApp
"""
import sys, os, io

MARK = "==== "

def main(dump_file, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    with io.open(dump_file, "r", encoding="utf-8") as f:
        content = f.read()

    blocks = [b for b in content.split("\n\n") if b.strip().startswith(MARK)]
    for block in blocks:
        # First line like: "==== path/to/file ===="
        first_line_end = block.find("\n")
        header = block[:first_line_end].strip()
        body = block[first_line_end+1:]
        path = header.replace(MARK, "").replace(" ====", "").strip()

        # Ensure directories, write file
        full_path = os.path.join(out_dir, path)
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        with io.open(full_path, "w", encoding="utf-8") as w:
            w.write(body)

        print("Wrote", path)

    print("\n✅ Done. Next:")
    print(f"  cd {out_dir}")
    print("  npm i")
    print("  npx expo install expo-barcode-scanner")
    print("  npm start")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python rebuild_forbidden_house_repo.py <dump.txt> <output_dir>")
        sys.exit(1)
    main(sys.argv[1], sys.argv[2])
