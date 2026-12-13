from datetime import date
from transacties import Inkomst, Uitgave, Sparen
from opslag import laad_vaste_kosten, bewaar_vaste_kosten
from grafiek import toon_taartdiagram


def vraag_bedrag(vraag):
    """Vraagt een bedrag en blijft vragen tot je een geldig getal typt."""
    while True:
        tekst = input(vraag).replace(",", ".")
        try:
            bedrag = float(tekst)
            if bedrag < 0:
                print("Het bedrag mag niet negatief zijn.")
            else:
                return bedrag
        except ValueError:
            print("Typ een getal, bv. 250 of 12,50.")


def controleer_budget(totaal_kosten, budget):
    """Waarschuwt als je kosten je maandbudget naderen of overschrijden."""
    if budget == 0:
        return  # geen budget ingesteld

    percentage = totaal_kosten / budget * 100
    print(f"\nBudget: je hebt {percentage:.0f}% van je budget gebruikt.")

    if totaal_kosten > budget:
        te_veel = totaal_kosten - budget
        print(f"WAARSCHUWING: je zit {te_veel:.2f} euro boven je budget!")
    elif percentage >= 80:
        print("OPGELET: je zit bijna aan je budget!")
    else:
        print("Je zit ruim binnen je budget.")


vandaag = date.today()
transacties = []
totaal_kosten = 0

print("=== Smart Budget Manager ===")

# 1. Loon, sparen en budget vragen
loon = vraag_bedrag("Hoeveel euro heb je verdiend? ")
sparen = vraag_bedrag("Hoeveel euro wil je sparen? (0 = niets) ")
budget = vraag_bedrag("Maximaal budget voor kosten? (0 = geen budget) ")

if loon > 0:
    transacties.append(Inkomst(loon, vandaag, "loon"))
if sparen > 0:
    transacties.append(Sparen(sparen, vandaag))

# 2. Vaste kosten van vorige keer inlezen
vaste_kosten = laad_vaste_kosten()

if len(vaste_kosten) > 0:
    print("\nJe vaste kosten van vorige keer:")
    for naam, bedrag in vaste_kosten.items():
        print(f"- {naam}: {bedrag:.2f} euro")

    antwoord = input("Wil je deze opnieuw gebruiken? (ja/nee) ")
    if antwoord.lower() == "ja":
        for naam, bedrag in vaste_kosten.items():
            transacties.append(Uitgave(bedrag, vandaag, naam))
            totaal_kosten = totaal_kosten + bedrag
    else:
        vaste_kosten = {}

# 3. Extra kosten vragen tot je op Enter drukt zonder naam
print("\nWelke (andere) kosten heb je? (bv. eten, gsm)")
print("Druk op Enter zonder te typen om te stoppen.")

while True:
    naam = input("Naam van de kost: ")
    if naam == "":
        break
    bedrag = vraag_bedrag("Hoeveel kost " + naam + "? ")
    if bedrag > 0:
        transacties.append(Uitgave(bedrag, vandaag, naam))
        totaal_kosten = totaal_kosten + bedrag

        vast = input("Is dit een vaste kost? (ja/nee) ")
        if vast.lower() == "ja":
            vaste_kosten[naam] = bedrag

# 4. Vaste kosten bewaren voor de volgende keer
bewaar_vaste_kosten(vaste_kosten)

# 5. Overzicht tonen
print("\n===== OVERZICHT =====")
over = 0
for t in transacties:
    print(t)
    over = over + t.get_signed_amount()

print("---------------------")
print(f"Verdiend: {loon:.2f} euro")
print(f"Gespaard: {sparen:.2f} euro")
print(f"Kosten:   {totaal_kosten:.2f} euro")
print(f"Over:     {over:.2f} euro")

if over < 0:
    print(f"OPGELET: je komt {abs(over):.2f} euro tekort!")
else:
    print("Goed bezig, je houdt geld over!")

# 6. Budget controleren
controleer_budget(totaal_kosten, budget)

# 7. Grafiek
antwoord = input("\nWil je een grafiek zien? (ja/nee) ")
if antwoord.lower() == "ja":
    toon_taartdiagram(transacties, over)