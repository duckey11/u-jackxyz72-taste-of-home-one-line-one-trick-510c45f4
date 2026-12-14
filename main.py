import os

ENTRY = (
    "Nina's pea soup tastes like home: she blends half at minute 20, "
    "leaving the rest chunky, mint-bright; the trick was never texture, "
    "it was her feeding the child and adult in us."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
