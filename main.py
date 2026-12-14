import os

LINE = (
    "Rosa's chicken adobo tastes like home because she lets 80ml of vinegar "
    "boil untouched for 2 minutes, so garlic and soy turn glossy over "
    "mahogany chicken and plain rice feels chosen, not served."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
