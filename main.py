import os

LINE = "I did ring — you negotiated with me in your sleep, won, and promoted snooze to head of household."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
