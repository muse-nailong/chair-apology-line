import os

ENTRY = "Forgive me, brave sitter; I held your weight, your secrets, and three summers of barbecue—until my legs filed for divorce."

def main() -> None:
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
