import os

LINE = (
    "In 2030, my hospital app will lock my painkillers until I five-star "
    "yesterday's surgery, the soup, and the bill."
)


def main():
    # One plain-text line, 1-180 chars, exactly as the gate requires.
    assert 1 <= len(LINE) <= 180 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
