import re
from bs4 import BeautifulSoup


def clean_text(text: str | None) -> str | None:
    if not text:
        return None

    text = re.sub(r"\s+", " ", text)
    return text.strip()


def get_meta_content(soup: BeautifulSoup, name: str):
    tag = soup.find("meta", attrs={"name": name})
    if tag and "content" in tag.attrs:
        return clean_text(tag["content"])
    return None
