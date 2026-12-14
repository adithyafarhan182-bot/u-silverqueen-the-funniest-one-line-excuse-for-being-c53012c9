"""Write one short excuse for running late."""

from pathlib import Path


EXCUSE = (
    "Sorry, running late — my neighbor caught me for a 'quick question' "
    "and somehow I now know his blood type and his ex-wife's name."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
