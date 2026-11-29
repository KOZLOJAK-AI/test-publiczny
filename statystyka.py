"""Statystyka - projekt testowy agentów."""


def srednia(liczby):
    if not liczby:
        raise ValueError("Lista nie może być pusta")
    return sum(liczby) / len(liczby)
