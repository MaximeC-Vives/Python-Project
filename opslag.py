import json

BESTAND = "vaste_kosten.json"


def laad_vaste_kosten():
    """Leest de vaste kosten uit het JSON-bestand en geeft een dictionary terug."""
    try:
        with open(BESTAND, "r") as bestand:
            return json.load(bestand)
    except FileNotFoundError:
        # Eerste keer dat je het programma start: nog geen bestand
        return {}
    except json.JSONDecodeError:
        print("Het bestand met vaste kosten is beschadigd. We beginnen opnieuw.")
        return {}


def bewaar_vaste_kosten(vaste_kosten):
    """Schrijft de dictionary met vaste kosten naar het JSON-bestand."""
    with open(BESTAND, "w") as bestand:
        json.dump(vaste_kosten, bestand, indent=4)