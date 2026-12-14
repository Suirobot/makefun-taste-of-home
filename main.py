import os

ENTRY = (
    "Mum's beef rendang tastes like home when you simmer it low until "
    "the coconut milk splits and the oil fries the spices dark and "
    "glossy; Dad then 'just tastes' it four times before dinner."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
