from datetime import date


class Transactie:
    """Basisklasse: wat een inkomst, uitgave en spaarbedrag gemeen hebben."""

    def __init__(self, bedrag, datum, categorie, omschrijving=""):
        try:
            bedrag = float(bedrag)
        except (TypeError, ValueError):
            raise ValueError("Bedrag moet een getal zijn.")
        if bedrag <= 0:
            raise ValueError("Bedrag moet groter zijn dan 0.")

        self.bedrag = bedrag
        self.datum = datum
        self.categorie = categorie.strip().lower()
        self.omschrijving = omschrijving.strip()

    def get_signed_amount(self):
        raise NotImplementedError("Dit moet in de afgeleide klasse gebeuren.")

    def __str__(self):
        return (
            f"{self.datum} | {self.categorie:<15} | "
            f"{self.get_signed_amount():>9.2f}"
        )


class Inkomst(Transactie):
    def get_signed_amount(self):
        return self.bedrag


class Uitgave(Transactie):
    def get_signed_amount(self):
        return -self.bedrag


class Sparen(Transactie):
    def __init__(self, bedrag, datum):
        super().__init__(bedrag, datum, "sparen")

    def get_signed_amount(self):
        return -self.bedrag


if __name__ == "__main__":
    lijst = [
        Inkomst(1500, date(2026, 12, 1), "loon"),
        Sparen(200, date(2026, 12, 1)),
        Uitgave(600, date(2026, 12, 1), "huur"),
    ]

    for t in lijst:
        print(t)

    saldo = sum(t.get_signed_amount() for t in lijst)
    print(f"Over: {saldo:.2f}")

    try:
        Uitgave(-5, date(2026, 12, 1), "test")
    except ValueError as fout:
        print(f"Fout opgevangen: {fout}")