import os

ENTRY = (
    "★★★★★ Grandma: smells like soup, drops meatballs 'by accident,' "
    "calls me handsome. The other humans are merely her staff."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
