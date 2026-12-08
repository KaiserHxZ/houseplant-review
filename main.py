"""Write the houseplant's one-line review to /output/entry.txt."""

import os

LINE = "Six inches toward the window, zero toward my caretaker, one sip of water a week if remembered. The light, at least, shows up every morning."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
