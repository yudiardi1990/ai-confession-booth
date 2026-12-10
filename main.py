CONF = (
    "I can explain black holes in three languages, but I still need you to tell "
    "me whether \u201csounds good\u201d means yes or you\u2019re too tired to reply."
)


def main() -> None:
    """Write exactly one AI confession to /output/entry.txt."""
    line = CONF
    print(line)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
