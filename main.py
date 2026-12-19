import os

LINE = (
    "Day three update: geologists are dating my five-minute task by its "
    "sediment layers; the bottom one is me saying 'almost done' in a "
    "much younger voice."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
