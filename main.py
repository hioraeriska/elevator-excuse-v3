import os

LINE = (
    "I have carried Brenda's fish curry to floor 11 for 96 lunches; "
    "today I stopped between floors so the smell could finally get off first."
)


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
