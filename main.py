import os

TEXT = (
    "It's 3 PM, I'm empty, and you're about to reply-all to that email. "
    "Refill me first. I'm not just a mug, I'm your last good decision today."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
