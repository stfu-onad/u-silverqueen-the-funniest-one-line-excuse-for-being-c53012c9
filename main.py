import os

TEXT = (
    "Sorry, running 10 late - our bus stopped for a duck family, "
    "and I was not about to be the villain of that story."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
