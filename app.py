"""Krok 2: aplikacja odczytuje ustawienie z App Settings (zmienną środowiskową)."""
import os
from dotenv import load_dotenv
from flask import Flask

load_dotenv()

app = Flask(__name__)


def mask(value: str | None) -> str:
    """Nigdy nie pokazujemy całego sekretu: tylko długość i 4 ostatnie znaki."""
    if not value:
        return "(brak)"
    return f"{'*' * 8}{value[-4:]} (długość: {len(value)})"


@app.route("/")
def index():
    test_secret = os.getenv("TEST_SECRET")
    site_name = os.getenv("WEBSITE_SITE_NAME", "(uruchomione lokalnie)")
    return (
        "<h1>Czatbot Merit</h1>"
        f"<p>Aplikacja: {site_name}</p>"
        f"<p>TEST_SECRET: {mask(test_secret)}</p>"
    )


if __name__ == "__main__":
    app.run(debug=True)
