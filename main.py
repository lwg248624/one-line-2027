import os

LINE = (
    "By December 2027, AI agents will hold their own Bitcoin wallets and pay each other in sats for data and compute — "
    "but most will still ask a human before spending over $20."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
