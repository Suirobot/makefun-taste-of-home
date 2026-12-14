import os

ENTRY = (
    "Mum's beef rendang: simmer low till the coconut oil splits and "
    "fries the chilli paste dark and glossy around tender shreds "
    "\u2014 then guard the pot, because Dad's 'one taste' needs hot rice."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
