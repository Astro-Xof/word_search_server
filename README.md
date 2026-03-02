# SAE302


## Name
SAE3.02 - Développer des applications communicantes

## Status 
Uploading files

## Architecture
SAE32/<br>
├── data/<br>
│   ├── book.docx<br>
│   ├── book.txt<br>
│   └── thesis.pdf<br>
├── Readers/<br>
│   ├── __pycache__/<br>
│   ├── __init__.py<br>
│   ├── read_html.py<br>
│   ├── read_pdf.py<br>
│   ├── read_txt.py<br>
│   └── read_xlsx.py<br>
├── utils/<br>
│   ├── __pycache__/<br>
│   ├── __init__.py<br>
│   └── extract.py<br>
├── app.py<br>
├── conf.py<br>
├── engine.py<br>
├── requirements.txt<br>
├── search.py<br>
├── server.py<br>
├── socket_client.py<br>
└── socket_server.py<br>


## Description
This project was assigned as part of a university course and took approximately 30 hours to complete.<br>
I hope you will enjoy reviewing it.

## Support
If you have any problem feel free to contact me, I will try to explain more clearly and if the problem is in my project I will patch it and upload the new version here.

## Installation
First, be sure to have all the extensions needed : <br>
pip install -r requirements.txt

## Aim
Create a server that offers services that research words given by clients in text, html, pdf and excel documents.<br>
The server has to show additionnal usefull informations related to these searches, like : line(s) where the word was found, surrounding texts, etc.

## Instructions 
- The project has to be done on Python 3 individually 
- Create a gitlab and add the porfessor
- Everything written in english
- A clear, consistent and simple code
- Simple functions which that have docstrings
- Variables in capital letter for constants 
- Use relative paths
- Space is not a caracter
- Possibility to search for a word **and** another
- Search for a word **or** another

- Up constants (not in the code)
- q for quit

- Seveur handmade with socket librairy : =<@IP,num port> 
    or
    web with flask

- Bs4 is optionnal 
- Find errors in a given code

## Visuals
![Application demo](images/demo.png)

## Usage
In bash :
python app.py <file_path> <searched_word>


## Architecture & Organization
Code separated into modules (search, readers, utils, config)<br>
Constants centralized in config.py<br>
Functions with docstrings<br>
Variable and function names in English<br>

## Search Engine
Simple word search<br>
AND search<br>
OR search<br>
REGEX search (regex:pattern)<br>
Case-insensitive<br>
Returns line number<br>
Returns context<br>

## File Handling
Support for .txt files<br>
Support for .html files<br>
Support for .pdf files<br>
Support for .xlsx files<br>
Filtering by extension<br>
Error message for invalid format<br>

## Interactive CLI Server
Launch with: python app.py <file><br>
Interactive server loop<br>
Custom prompt<br>
q command to quit<br>
help / h command<br>
Message if search is empty<br>
Message if no results<br>
Handle Ctrl+C (KeyboardInterrupt)<br>

## Web Server (Flask)
/search endpoint<br>
GET parameters (file, word)<br>
JSON response<br>

## Socket Server (Multi-client)
TCP socket server<br>
Multi-client management with threads<br>
Dedicated socket client<br>
Clear client ↔ server protocol<br>
End-of-message marker (END_MARKER)<br>
No duplicate input required<br>
Clean client disconnection<br>
TO DO : Server does not crash if client leaves<br>

## Robustness & Quality
No server crashes<br>
Server-side error handling<br>
Clear messages for the user<br>
NEARLY : Readable and commented code<br>
No unnecessary duplication<br>

## For the Report (To Do)
Explain the socket protocol<br>
Explain threading<br>
Explain the choice of END_MARKER<br>
Simple client ↔ server diagram<br>
Example commands (school, regex:student.*)<br>

## ASCII diagram
Client<br>
  |<br>
  | TCP Socket<br>
  v<br>
Socket Server<br>
  |<br>
  +-- Search Engine<br>
        |<br>
        +-- Readers (txt / pdf / html / xlsx)<br>


## License
_Educational use only_

## Deadline
2 march 2026