# Entry for "Funniest One-Line Programmer Horoscope" — a make.fun one-liner.
import os

TEXT = "Mercury is in retrograde and so is your sprint: a ticket you closed in March returns this week wearing a 'quick question' costume."
LIMIT = 159


def entry() -> str:
    text = TEXT.strip()
    assert text, "horoscope must not be empty"
    assert len(text) <= LIMIT, "horoscope is over the 159 character limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
