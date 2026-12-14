import os

ENTRY = (
    "Mum's beef rendang: simmer low till the coconut oil splits and "
    "fries the chilli paste dark and glossy around tender shreds "
    "\u2014 then guard the pot, because Dad's 'one taste' needs hot rice."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
