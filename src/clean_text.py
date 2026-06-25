import re
from bs4 import BeautifulSoup


def clean_text(text: str) -> str:
    """
    Cleans extracted webpage text.
    Removes excessive spaces, repeated blank lines, and common website junk.
    """

    junk_phrases = [
        "Back to top",
        "Share this page",
        "Share link",
        "Print this page",
        "Last updated",
        "©",
        "Copyright",
    ]

    for phrase in junk_phrases:
        text = text.replace(phrase, " ")

    # Remove extra spaces/tabs
    text = re.sub(r"[ \t]+", " ", text)

    # Remove too many blank lines
    text = re.sub(r"\n\s*\n\s*\n+", "\n\n", text)

    # Clean each line
    lines = []
    for line in text.splitlines():
        line = line.strip()
        if len(line) > 2:
            lines.append(line)

    return "\n".join(lines)


def html_to_text(html: str) -> str:
    """
    Converts raw HTML into clean readable text.
    """

    soup = BeautifulSoup(html, "html.parser")

    # Remove non-content sections
    for tag in soup(["script", "style", "nav", "footer", "header"]):
        tag.decompose()

    text = soup.get_text(separator="\n")
    return clean_text(text)