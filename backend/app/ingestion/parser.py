from pypdf import PdfReader
import requests
from bs4 import BeautifulSoup

def parse_text_file(path: str):

    with open(path, "r") as f:
        return f.read()


def parse_pdf(path: str):

    reader = PdfReader(path)

    text = ""

    for page in reader.pages:
        text += page.extract_text() + "\n"

    return text

def parse_webpage(url: str):

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    # remove script and style tags
    for script in soup(["script", "style"]):
        script.extract()

    text = soup.get_text()

    lines = [line.strip() for line in text.splitlines()]

    clean_text = "\n".join(line for line in lines if line)

    return clean_text