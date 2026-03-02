""" Socket search server (multi-client) """

import socket
import threading
import os

from Readers.read_txt import read_txt
from Readers.read_html import read_html
from Readers.read_pdf import read_pdf
from Readers.read_xlsx import read_xlsx
from search import word_in_lines
from conf import (
    SERVER_HOST,
    SERVER_PORT,
    QUIT_COMMAND,
    WELCOME_MSG,
    QUIT_MSG,
    EMPTY_RESEARCH_MSG,
    FORMAT_MSG,
    FILE_NOT_FOUND_MSG,
    SUPPORTED_EXTENSIONS,
    END_MARKER, HELP_MSG,
    OCCURRENCE_MSG
)

READERS = {
    ".txt": read_txt,
    ".html": read_html,
    ".pdf": read_pdf,
    ".xlsx": read_xlsx,
}


def load_file(file_path):
    """Load file content according to its extension."""
    extension = os.path.splitext(file_path)[1].lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise ValueError(FORMAT_MSG)

    return READERS[extension](file_path)


def handle_client(client_socket, address, lines):
    """Handle a single client connection."""
    print(f"[+] Client connected: {address}")
    client_socket.sendall((WELCOME_MSG + "\n" + END_MARKER + "\n").encode())    # Welcome message

    try:
        while True:
            raw = client_socket.recv(1024)

            if not raw:            # Client disconnected
                break

            data = raw.decode().strip()

            if data.lower() == QUIT_COMMAND:            # Quit
                client_socket.sendall((QUIT_MSG + "\n" + END_MARKER + "\n").encode())
                break

            if data.lower() in ("help", "h"):            # Help
                client_socket.sendall(
                    (HELP_MSG + "\n" + END_MARKER + "\n").encode()
                )
                continue

            if data == "":            # Empty research
                client_socket.sendall(
                    (EMPTY_RESEARCH_MSG + "\n" + END_MARKER + "\n").encode()
                )
                continue

            # Search
            results = word_in_lines(data, lines)

            if not results:            # No result
                client_socket.sendall(
                    (OCCURRENCE_MSG + "\n" + END_MARKER + "\n").encode()
                )
                continue

            for result in results:            # Send results
                response = (
                    f"Line {result['line_number']}: "
                    f"{result['context']}\n"
                )
                client_socket.sendall(response.encode())
            client_socket.sendall((END_MARKER + "\n").encode())            # End of response

    except Exception as error:
        client_socket.sendall(
            (f"Error: {error}\n" + END_MARKER + "\n").encode())

    finally:
        client_socket.close()
        print(f"[-] Client disconnected: {address}")


def start_server(file_path):
    """Start socket server."""
    if not os.path.exists(file_path):
        print(FILE_NOT_FOUND_MSG + file_path)
        return

    try:
        lines = load_file(file_path)
    except ValueError as error:
        print(error)
        return

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((SERVER_HOST, SERVER_PORT))
    server_socket.listen()

    print(f"Socket server running on {SERVER_HOST}:{SERVER_PORT}")

    while True:
        client_socket, address = server_socket.accept()
        thread = threading.Thread(
            target=handle_client,
            args=(client_socket, address, lines),
            daemon=True
        )
        thread.start()


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        print("Usage: python socket_server.py <file_path>")
        sys.exit(1)

    start_server(sys.argv[1])
