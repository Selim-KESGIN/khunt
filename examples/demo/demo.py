"""Ornek proje — kscan'in bulmasi icin kasitli kusurlar icerir.

- Mutable default argument
- Bare except
- eval() kullanimi
- Olussen import ve kullanilmayan degisken
"""

import os  # kullanilmiyor (olussen import)


def topla(a, b=[]):          # mutable default
    b.append(a)
    return b


def okuyucu(veri):
    try:
        return eval(veri)    # guvensiz eval
    except Exception:        # bare-ish except (genis yakalama)
        return None


def hesapla(x):
    sonuc = x * 2            # kullanilmayan atama
    return x + 1
