import os

NOTE = (
    "Morning, love — toothpaste on your chin, coffee on the stove, "
    "you snored like a tiny tractor. Still my favourite sound. x"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE)


if __name__ == "__main__":
    main()
