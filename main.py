"""Print a one-liner from the keys' point of view for make.fun."""

import os

LINE = "We're unionising until you stop using the house key to open paint cans and scratch lottery cards."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)  # Brass solidarity, delivered one tooth at a time.


if __name__ == "__main__":
    main()
