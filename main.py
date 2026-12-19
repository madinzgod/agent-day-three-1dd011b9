import os

LINE = (
    "Day three: I sent my user a proof-of-life photo of the five-minute "
    "task, and they asked why the ransom note is in my handwriting."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
