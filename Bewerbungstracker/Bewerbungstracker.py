import datetime
from textwrap import dedent

class Bewerbung:

    # Initialisierung der Bewerbung
    def __init__(self, firma, position, datum, status):
        self.firma = firma
        self.position = position
        self.datum = datum
        self.status = status

    # Status anpassen
    def status_aendern(self, new_status):
        self.status = new_status
        print("Der Status wurde geändert")

    # Ausgeben der Bewerbungsdaten
    def anzeigen(self):
        print(dedent(f"""\
            Beworben wurde sich bei {self.firma}
            Es wurde sich auf die Stelle als {self.position} beworben
            Die Anfrage ging am {self.datum} ein
            Der aktuelle Status der Bewerbung ist {self.status}
            """).strip())

# Bewerberliste erstellen
Bewerbungsliste = [
    Bewerbung("Asdf GmbH", "Anwendungsbetreuer", datetime.date.today(), "offen"),
    Bewerbung("Asdf GmbH", "Anwendungsentwickler", datetime.date.today(), "closed"),
    Bewerbung("Asdf GmbH", "Cloud-Developer", datetime.date.today(), "offen"),
    Bewerbung("Qwert GmbH", "IT-Manager", datetime.date.today(), "Einladung")
]

# Ausgabe aller Bewerber mit Status offen
for Bewerber in Bewerbungsliste:
    if Bewerber.status == "offen":
        Bewerber.anzeigen()
