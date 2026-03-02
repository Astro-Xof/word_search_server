""" configuration constants """

FILE_ENCODING = "utf-8"
READ_MODE = "r"
DATA_ONLY = True
CONTEXT_WINDOW = 30
NOT_FOUND_INDEX = -1
EMPTY_STRING = ""
SUPPORTED_EXTENSIONS = (".txt", ".html", ".pdf", ".xlsx")
DATA_PATH = "data"
SERVER_HOST = "127.0.0.1"
SERVER_PORT = 8080
AND_OPERATOR = " and "
OR_OPERATOR = " or "
SEARCH_MODE_AND = "AND"
SEARCH_MODE_OR = "OR"
SEARCH_MODE_SINGLE = "SINGLE"
QUIT_COMMAND = "q"
END_MARKER = "<END>"

WELCOME_MSG = "Server started. Type your search request 'h' for help or 'q' to quit."
QUIT_MSG = "Server stopped by user."
EMPTY_RESEARCH_MSG = "Empty research, please try again."
HELP_MSG = (
    "Search syntax:\n"
    "Type a word to search for it\n"
    "Use 'and' / 'or' to combine words\n"
    "Use 'regex:<pattern>' for regex search\n"
    "Available commands:\n"
    "  - help / h : display this help message\n"
    "  - q        : quit the program\n"
)

PARAMETERS_MSG = "error: Missing parameters"
FILE_NOT_FOUND_MSG = "Error: file not found -> "
OCCURRENCE_MSG = "No occurrence found."
FORMAT_MSG = (
    "Unsupported file format, please use .txt, .html, .pdf or .xlsx"
)

LINE_START = 1
KEY_LINE = "line_number"
KEY_CONTEXT = "context"
PROMPT = "Search > "
USAGE_MSG = "Usage: python app.py <file_path>"

APP_HOST = "127.0.0.1"
APP_PORT = 5000
REGEX_PREFIX = "regex:"
