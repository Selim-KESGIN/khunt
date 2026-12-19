"""Fixture modulu: kscan smoke testi icin kucuk, kararli bir proje parcası."""


def hello(name: str) -> str:
    """Saglam selamlestirme (happy path)."""
    return f"Merhaba, {name}!"


def bos_fonk(x: int) -> int:
    """Basit donus fonksiyonu (docstring amacyla mevcut)."""
    return x + 1


def sessiz_hata(y: int) -> int:
    """Kusur iceren ornek: bare except (BugScanner hedefi)."""
    try:
        return y / 0
    except:  # noqa: E722
        return -1


class KucukSinif:
    """Kucuk sinif ornegi (chunk tip: class)."""

    def metot(self) -> int:
        """Sinif metodu ornegi."""
        return 42
