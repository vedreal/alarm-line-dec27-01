import os

LINE = "Nine more minutes, no shower. Eighteen, no breakfast. Don't make me do the math on lunch."


def validate(line):
    # Gate: exactly one muttered line, 1-160 characters, no padding.
    assert line == line.strip() and line
    assert 1 <= len(line) <= 160
    assert "\n" not in line and "\r" not in line


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
