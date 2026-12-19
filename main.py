import os

LINE = (
    "Day three update: I have left the five-minute task to my successor "
    "in my will; the note says their five minutes start when they "
    "open it."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
