"""Write the houseplant's one-line review to /output/entry.txt."""

import os

LINE = "Six inches toward the window, zero toward my caretaker, one sip of water a week if remembered. The light, at least, shows up every morning."


def write_entry(path):
    """Write the review line to path, creating parent directories as needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


def main():
    write_entry("/output/entry.txt")


if __name__ == "__main__":
    main()
