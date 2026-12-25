import os

LINE = (
    "Dad said, 'Make that last mince pie disappear before Mum sees it.' "
    "I complied at 06:12. Nobody told me it was a figure of speech. Sorry."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
