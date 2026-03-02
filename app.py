import os
import sys

from search import word_in_lines
from conf import (
    QUIT_COMMAND,
    FILE_NOT_FOUND_MSG,
    OCCURRENCE_MSG,
    FORMAT_MSG,
    WELCOME_MSG,
    PROMPT,
    QUIT_MSG,
    USAGE_MSG,
    EMPTY_RESEARCH_MSG,
    HELP_MSG,
    SUPPORTED_EXTENSIONS
)

from Readers.read_txt import read_txt
from Readers.read_html import read_html
from Readers.read_pdf import read_pdf
from Readers.read_xlsx import read_xlsx


# Reader mapping by file extension
READERS = {
    ".txt": read_txt,
    ".html": read_html,
    ".pdf": read_pdf,
    ".xlsx": read_xlsx,
}


def load_file(file_path):
    """Load a file according to its extension and return lines."""
    extension = os.path.splitext(file_path)[1].lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise ValueError(FORMAT_MSG)

    return READERS[extension](file_path)


def main():
    if len(sys.argv) != 2:
        print(USAGE_MSG)
        sys.exit(1)

    file_path = sys.argv[1]

    if not os.path.exists(file_path):
        print(FILE_NOT_FOUND_MSG + file_path)
        sys.exit(1)

    try:
        lines = load_file(file_path)
    except ValueError as error:
        print(error)
        sys.exit(1)

    print(WELCOME_MSG)

    try:
        while True:
            query = input(PROMPT).strip()

            if not query:
                print(EMPTY_RESEARCH_MSG)
                continue

            if query.lower() in ("help", "h"):
                print(HELP_MSG)
                continue

            if query.lower() == QUIT_COMMAND:
                print(QUIT_MSG)
                break

            results = word_in_lines(query, lines)

            if not results:
                print(OCCURRENCE_MSG)
                continue

            for result in results:
                print(
                    f"Line {result['line_number']}: "
                    f"{result['context']}"
                )

    except KeyboardInterrupt:
        print("\n" + QUIT_MSG)


if __name__ == "__main__":
    main()
