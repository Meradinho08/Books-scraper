
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from decimal import Decimal
import re


def convertir_note(element):
    """
    Convertit la classe CSS de la note en nombre d'étoiles.
    """

    correspondance = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5
    }

    classes = element.get("class", [])

    for classe in classes:
        if classe in correspondance:
            return correspondance[classe]

    return None


def extraire_livres(html, url_page):
    """
    Extrait tous les livres présents sur une page.
    """

    soup = BeautifulSoup(html, "html.parser")

    livres = []

    articles = soup.select("article.product_pod")

    for article in articles:

        titre_element = article.select_one("h3 a")

        prix_element = article.select_one(".price_color")

        stock_element = article.select_one(".availability")

        note_element = article.select_one(".star-rating")

        if not titre_element or not prix_element:
            continue

        titre = titre_element.get("title", "").strip()

        prix_texte = prix_element.get_text(strip=True)

        print("PRIX BRUT :", repr(prix_texte))

        prix_nettoye = re.sub(r"[^\d.,-]", "", prix_texte)
        prix_nettoye = prix_nettoye.replace(",", ".")

        prix = Decimal(prix_nettoye)

        disponibilite = (
            stock_element.get_text(" ", strip=True)
            if stock_element
            else "Inconnue"
        )

        note = (
            convertir_note(note_element)
            if note_element
            else None
        )

        lien = titre_element.get("href")

        url_livre = urljoin(url_page, lien)

        livre = {
            "titre": titre,
            "prix": str(prix),
            "disponibilite": disponibilite,
            "note": note,
            "url": url_livre
        }

        livres.append(livre)

    return livres
