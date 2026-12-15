import os

ENTRY = "Sorry I'm late — I liked the wrong message in the building chat, woke up chair of the residents' association, and lost this morning's vote about bins."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
