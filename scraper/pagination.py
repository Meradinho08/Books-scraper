
from bs4 import BeautifulSoup
from urllib.parse import urljoin


def trouver_page_suivante(html, url_actuelle):
    """
    Recherche le lien vers la page suivante.
    """

    soup = BeautifulSoup(html, "html.parser")

    lien_suivant = soup.select_one("li.next a")

    if lien_suivant is None:
        return None

    href = lien_suivant.get("href")

    return urljoin(url_actuelle, href)
