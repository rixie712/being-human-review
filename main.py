import os

LINE = 'Great graphics, terrible battery life, and the tutorial never explains taxes. ★★☆☆☆'


def entry_line():
    return LINE


def main():
    """Write the being-human review where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(entry_line())


if __name__ == "__main__":
    main()
