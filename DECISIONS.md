## 2026-11-29 Dzielenie przez zero
- Wybór: podziel(a, 0) zgłasza ValueError z komunikatem po polsku.
- Dlaczego: cichy wynik (np. 0) ukrywałby błąd użytkownika; inne opcje: zwracać 0, None albo float('inf').
- Kto: właściciel. Da się cofnąć: tak (zmiana w kalkulator.py i testach)
