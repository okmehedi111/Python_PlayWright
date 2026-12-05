from typing import List

EMPTY_STRING = ''
LIST_SEPARATOR = ','


class CharLiterals:
    """
    Common character literals used for masking or formatting.
    """
    ASTERISK = '*'
    NEWLINE = '\n'
    SPACE = ' '
    TAB = '\t'


def mask_secret(text: str, mask_char: str = CharLiterals.ASTERISK) -> str:
    """
    Masks all characters in the string, replacing them with mask_char,
    leaving spaces unchanged.

    :param text: The string to be masked.
    :param mask_char: The character to use for masking.
    :return: The masked string.
    """
    return ''.join([mask_char if s.strip() else s for s in text])


def parse_list(text: str) -> List[str]:
    """Split a separated string (e.g. from a feature file) into a list of trimmed values."""
    return [item.strip() for item in text.split(LIST_SEPARATOR)]
