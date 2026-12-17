"""Three-word production outage alert."""
import os

LINE = "Friday Deploy Again (the pager just filed for divorce)"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
