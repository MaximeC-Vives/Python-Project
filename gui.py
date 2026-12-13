import tkinter as tk
from tkinter import messagebox
from datetime import date
from transacties import Inkomst, Uitgave, Sparen
from opslag import laad_vaste_kosten, bewaar_vaste_kosten
from grafiek import toon_taartdiagram

vandaag = date.today()
kosten_lijst = []   # lijst van tuples: (naam, bedrag, is_vast)
transacties = []    # alle Inkomst-, Uitgave- en Sparen-objecten
over = 0            # wat je overhoudt


# ---------- Functies ----------

def lees_bedrag(tekst, veldnaam):
    """Zet tekst om naar een getal. Geeft een ValueError als het niet lukt."""
    try:
        bedrag = float(tekst.replace(",", "."))
    except ValueError:
        raise ValueError("'" + veldnaam + "' moet een getal zijn.")
    if bedrag < 0:
        raise ValueError("'" + veldnaam + "' mag niet negatief zijn.")
    return bedrag


def lijst_vernieuwen():
    """Toont alle kosten opnieuw in de lijst op het scherm."""
    lijst.delete(0, tk.END)
    for naam, bedrag, is_vast in kosten_lijst:
        tekst = f"{naam}: {bedrag:.2f} euro"
        if is_vast:
            tekst = tekst + " (vast)"
        lijst.insert(tk.END, tekst)


def voeg_kost_toe():
    naam = invoer_naam.get().strip()
    try:
        if naam == "":
            raise ValueError("Geef een naam in voor de kost.")
        bedrag = lees_bedrag(invoer_kost.get(), "Bedrag")
        if bedrag == 0:
            raise ValueError("Het bedrag moet groter zijn dan 0.")
    except ValueError as fout:
        messagebox.showerror("Fout", str(fout))
        return

    kosten_lijst.append((naam, bedrag, vast_var.get()))
    lijst_vernieuwen()
    invoer_naam.delete(0, tk.END)
    invoer_kost.delete(0, tk.END)
    vast_var.set(False)


def verwijder_kost():
    selectie = lijst.curselection()
    if len(selectie) == 0:
        messagebox.showinfo("Info", "Klik eerst op een kost in de lijst.")
        return
    del kosten_lijst[selectie[0]]
    lijst_vernieuwen()


def controleer_budget(totaal_kosten, budget):
    """Geeft een tekst terug over je budget."""
    if budget == 0:
        return ""
    percentage = totaal_kosten / budget * 100
    tekst = f"Je hebt {percentage:.0f}% van je budget gebruikt.\n"
    if totaal_kosten > budget:
        tekst = tekst + f"WAARSCHUWING: {totaal_kosten - budget:.2f} euro boven je budget!"
    elif percentage >= 80:
        tekst = tekst + "OPGELET: je zit bijna aan je budget!"
    else:
        tekst = tekst + "Je zit ruim binnen je budget."
    return tekst


def bereken():
    global transacties, over

    try:
        loon = lees_bedrag(invoer_loon.get(), "Verdiend")
        sparen = lees_bedrag(invoer_sparen.get(), "Sparen")
        budget = lees_bedrag(invoer_budget.get(), "Budget")
    except ValueError as fout:
        messagebox.showerror("Fout", str(fout))
        return

    # Alle transacties opbouwen
    transacties = []
    if loon > 0:
        transacties.append(Inkomst(loon, vandaag, "loon"))
    if sparen > 0:
        transacties.append(Sparen(sparen, vandaag))

    totaal_kosten = 0
    vaste_kosten = {}
    for naam, bedrag, is_vast in kosten_lijst:
        transacties.append(Uitgave(bedrag, vandaag, naam))
        totaal_kosten = totaal_kosten + bedrag
        if is_vast:
            vaste_kosten[naam] = bedrag

    # Vaste kosten bewaren voor de volgende keer
    bewaar_vaste_kosten(vaste_kosten)

    # Wat blijft er over? (polymorfisme: elk type geeft zijn eigen teken terug)
    over = 0
    for t in transacties:
        over = over + t.get_signed_amount()

    tekst = f"Verdiend: {loon:.2f} euro\n"
    tekst = tekst + f"Gespaard: {sparen:.2f} euro\n"
    tekst = tekst + f"Kosten:   {totaal_kosten:.2f} euro\n"
    tekst = tekst + f"Over:     {over:.2f} euro\n\n"

    if over < 0:
        tekst = tekst + f"OPGELET: je komt {abs(over):.2f} euro tekort!\n"
    else:
        tekst = tekst + "Goed bezig, je houdt geld over!\n"
    tekst = tekst + "\n" + controleer_budget(totaal_kosten, budget)

    resultaat.config(text=tekst)


def toon_grafiek():
    if len(transacties) == 0:
        messagebox.showinfo("Info", "Klik eerst op 'Bereken'.")
        return
    toon_taartdiagram(transacties, over)


# ---------- Het venster ----------

venster = tk.Tk()
venster.title("Smart Budget Manager")

# Loon, sparen en budget
tk.Label(venster, text="Hoeveel euro heb je verdiend?").grid(row=0, column=0, sticky="w", padx=10, pady=3)
invoer_loon = tk.Entry(venster)
invoer_loon.grid(row=0, column=1, padx=10)

tk.Label(venster, text="Hoeveel euro wil je sparen?").grid(row=1, column=0, sticky="w", padx=10, pady=3)
invoer_sparen = tk.Entry(venster)
invoer_sparen.insert(0, "0")
invoer_sparen.grid(row=1, column=1, padx=10)

tk.Label(venster, text="Maximaal budget voor kosten? (0 = geen)").grid(row=2, column=0, sticky="w", padx=10, pady=3)
invoer_budget = tk.Entry(venster)
invoer_budget.insert(0, "0")
invoer_budget.grid(row=2, column=1, padx=10)

# Kosten toevoegen
tk.Label(venster, text="Kosten toevoegen", font=("Arial", 11, "bold")).grid(row=3, column=0, sticky="w", padx=10, pady=(15, 3))

tk.Label(venster, text="Naam (bv. huur)").grid(row=4, column=0, sticky="w", padx=10, pady=3)
invoer_naam = tk.Entry(venster)
invoer_naam.grid(row=4, column=1, padx=10)

tk.Label(venster, text="Bedrag in euro").grid(row=5, column=0, sticky="w", padx=10, pady=3)
invoer_kost = tk.Entry(venster)
invoer_kost.grid(row=5, column=1, padx=10)

vast_var = tk.BooleanVar()
tk.Checkbutton(venster, text="Dit is een vaste kost", variable=vast_var).grid(row=6, column=0, sticky="w", padx=10)

tk.Button(venster, text="Kost toevoegen", command=voeg_kost_toe).grid(row=6, column=1, pady=5)

# Lijst met kosten
lijst = tk.Listbox(venster, width=45, height=6)
lijst.grid(row=7, column=0, columnspan=2, padx=10, pady=5)

tk.Button(venster, text="Verwijder geselecteerde kost", command=verwijder_kost).grid(row=8, column=0, columnspan=2)

# Berekenen en resultaat
tk.Button(venster, text="Bereken", command=bereken, bg="lightgreen").grid(row=9, column=0, columnspan=2, pady=10)

resultaat = tk.Label(venster, text="", justify="left")
resultaat.grid(row=10, column=0, columnspan=2, padx=10)

tk.Button(venster, text="Toon grafiek", command=toon_grafiek).grid(row=11, column=0, columnspan=2, pady=10)

# Vaste kosten van vorige keer automatisch tonen
vaste_van_vorige_keer = laad_vaste_kosten()
for naam, bedrag in vaste_van_vorige_keer.items():
    kosten_lijst.append((naam, bedrag, True))
lijst_vernieuwen()

venster.mainloop()