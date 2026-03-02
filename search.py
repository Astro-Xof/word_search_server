""" search engine """
import re
from utils.extract import extract_context
from conf import (
    AND_OPERATOR,
    OR_OPERATOR,
    SEARCH_MODE_AND,
    SEARCH_MODE_OR,
    SEARCH_MODE_SINGLE, LINE_START,
    KEY_LINE, 
    KEY_CONTEXT, REGEX_PREFIX
)

def word_in_lines(word, lines):
    """Search for a word and return match information."""
    results = []

    expression = word.lower().strip()

    #REGEX MODE
    if expression.startswith(REGEX_PREFIX):
        pattern = expression[len(REGEX_PREFIX):]

        for line_number, line in enumerate(lines, start=LINE_START):
            if re.search(pattern, line, re.IGNORECASE):
                results.append({
                    KEY_LINE: line_number,
                    KEY_CONTEXT: line.strip()
                })
        return results


    # Detect search mode
    if AND_OPERATOR in expression:
        words = expression.split(AND_OPERATOR)
        search_mode = SEARCH_MODE_AND
    elif OR_OPERATOR in expression:
        words = expression.split(OR_OPERATOR)
        search_mode = SEARCH_MODE_OR
    else:
        words = [expression]
        search_mode = SEARCH_MODE_SINGLE

    for line_number, line in enumerate(lines, start=LINE_START):
        line_lower = line.lower()

        if search_mode == SEARCH_MODE_AND:
            match = all(word in line_lower for word in words)
        elif search_mode == SEARCH_MODE_OR:
            match = any(word in line_lower for word in words)
        else:
            match = words[0] in line_lower

        if match:
            results.append({
                KEY_LINE: line_number,
                KEY_CONTEXT: line.strip()
                })

    return results