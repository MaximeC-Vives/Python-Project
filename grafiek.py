import matplotlib.pyplot as plt


def toon_taartdiagram(transacties, over):
    """Toont een taartdiagram: waar gaat je geld naartoe?"""
    bedragen = {}

    # Tel alle uitgaven en het sparen op per categorie
    for t in transacties:
        if t.get_signed_amount() < 0:
            bedragen[t.categorie] = bedragen.get(t.categorie, 0) + t.bedrag

    # Wat je overhoudt is ook een stukje van de taart
    if over > 0:
        bedragen["over"] = over

    if len(bedragen) == 0:
        print("Er is niets om te tonen in een grafiek.")
        return

    plt.pie(bedragen.values(), labels=bedragen.keys(), autopct="%1.1f%%")
    plt.title("Waar gaat je geld naartoe?")
    plt.show()