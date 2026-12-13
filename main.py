"""One line spoken by the fridge light at 3 a.m."""

import os

LINE = (
    "3 a.m.: he ate the last slice of your birthday cheesecake "
    "'to check it hadn't gone bad,' and at breakfast he'll blame the cat "
    "— who is lactose-intolerant."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
