
import requests


def creer_session():
    """
    Crée une session HTTP réutilisable.
    """

    session = requests.Session()

    session.headers.update({
        "User-Agent": "Mozilla/5.0 (compatible; BooksScraper/1.0)"
    })

    return session


def telecharger_page(session, url):
    """
    Télécharge une page Web et retourne son contenu HTML.
    """

    response = session.get(url, timeout=15)

    response.raise_for_status()

    return response.text
