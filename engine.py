""" Search engine launcher """

import os
from Readers.read_txt import read_txt
from Readers.read_html import read_html
from Readers.read_pdf import read_pdf
from Readers.read_xlsx import read_xlsx
from search import word_in_lines
from conf import FORMAT_MSG


def launch(file_path, searched_word):
    """Launch a search in a file."""
    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".txt":
        lines = read_txt(file_path)
    elif extension == ".html":
        lines = read_html(file_path)
    elif extension == ".pdf":
        lines = read_pdf(file_path)
    elif extension == ".xlsx":
        lines = read_xlsx(file_path)
    else:
        raise ValueError(FORMAT_MSG)

    return word_in_lines(searched_word, lines)
