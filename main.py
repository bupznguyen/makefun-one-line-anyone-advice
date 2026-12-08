import os

ENTRY = "Keep one small thing from the old life that still works, and build the new day around it at 7 a.m. tomorrow."


def main():
    output = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    if os.path.isdir(output) or not output.endswith(".txt"):
        out_path = os.path.join(output, "entry.txt")
    else:
        out_path = output

    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
