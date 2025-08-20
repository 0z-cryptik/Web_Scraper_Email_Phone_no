import re

phone_no_pattern = r"""(
    ^                       # start of string
    \+?\d{1,4}              # optional '+' followed by 1–4 digits (country code or local prefix)
    [\s-]?                  # optional space or dash
    \(?0?\)?                # optional '(0)' or just '0'
    [\s-]?                  # optional space or dash
    \d{3,4}                 # 3–4 digits (area code)
    [\s-]?                  # optional space or dash
    \d{3}                   # 3 digits (middle block)
    [\s-]?                  # optional space or dash
    \d{3,4}                 # 3–4 digits (last block)
    $                       # end of string)
"""
phone_no_regex = re.compile(phone_no_pattern)


def phone_no_matches(text: str) -> list:
    matches = []

    for group in phone_no_regex.findall(text):
        matches.append(group)

    return matches
