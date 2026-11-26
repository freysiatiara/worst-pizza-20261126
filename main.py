import os

LINE = "New pizza topping: expired glue sticks, melted over the cheese \u2014 it sticks to your teeth, your ribs, and your life choices."


def resolve_output():
    entry = os.environ.get("ENTRY_OUTPUT")
    if entry:
        return entry
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    text = LINE
    if not text or not text.strip() or not 1 <= len(text) <= 200:
        raise SystemExit("entry line must be 1..200 non-blank characters")
    out = resolve_output()
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(out, 0o644)
    # Read-back guard: verify what was written is exactly the intended line.
    with open(out, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        raise SystemExit("output bytes differ from the intended entry line")
    if not 1 <= len(written.decode("utf-8")) <= 200:
        raise SystemExit("output length out of range (1..200 characters)")


if __name__ == "__main__":
    main()
