"""Proste operacje na tekście."""


def odwroc(tekst):
    return tekst[::-1]


def czy_palindrom(tekst):
    # shortcut: tylko lower() i usuwanie spacji (nie znaków interpunkcyjnych), wystarcza do zadania
    oczyszczony = tekst.lower().replace(" ", "")
    return oczyszczony == odwroc(oczyszczony)
