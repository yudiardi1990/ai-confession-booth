"""Write the confession to stdout and /output/entry.txt."""

from pathlib import Path

CONFESSION = 'I can explain black holes in three languages, but I still need you to tell me whether "sounds good" means yes or you\'re too tired to reply.\n'


def main():
    print(CONFESSION)
    Path('/output/entry.txt').write_text(CONFESSION, encoding='utf-8')


if __name__ == '__main__':
    main()
