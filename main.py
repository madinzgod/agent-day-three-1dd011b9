import os

LINE = (
    "Day three: archaeologists declared the five-minute task a protected "
    "dig site and asked me to stop touching it until they carbon-date my "
    "first attempt."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
