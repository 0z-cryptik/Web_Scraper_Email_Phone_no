import re

email_pattern = r"""(
[a-zA-Z-0-9._%+!~-]+ #username
@
[a-zA-Z0-9.-]+ #domain name
\.[a-zA-Z]{2,} #dot something
)"""

email_regex = re.compile(email_pattern, re.VERBOSE)


def email_matches(text: str) -> list:
    matches = []

    for group in email_regex.findall(text):
        matches.append(group)

    return matches
