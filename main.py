import os

LINE = (
    "Payday me swore we'd save $500; 24 hours later, after $1,650 rent and an "
    "$89 pharmacy run, I'm a leather folder for a $6.40 transit receipt and two coffee stamps."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
