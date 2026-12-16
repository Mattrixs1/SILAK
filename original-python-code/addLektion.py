
import os
import sys
import re


print("Credits @Mattrixs1")
print("https://github.com/Mattrixs1")
print()


GRUEN = "\033[92m"
GOLD = "\033[93m"
WEISS = "\033[97m"
RESET = "\033[0m"



BREITE = 48
def zeile(text="", farbe=GRUEN):
    print(f"{GRUEN}║{RESET}{farbe}{text.ljust(BREITE)}{RESET}{GRUEN}║{RESET}")
print()
print(f"{GRUEN}╔{'═' * BREITE}╗{RESET}")
zeile()
zeile("       ███████╗██╗██╗      █████╗ ██╗  ██╗")
zeile("       ██╔════╝██║██║     ██╔══██╗██║ ██╔╝")
zeile("       ███████╗██║██║     ███████║█████╔╝")
zeile("       ╚════██║██║██║     ██╔══██║██╔═██╗")
zeile("       ███████║██║███████╗██║  ██║██║  ██╗")
zeile("       ╚══════╝╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝")
zeile()
zeile("       Sicher Latein Anwenden und Können", GOLD)
zeile("              Vokabeltrainer", WEISS)
zeile()
print(f"{GRUEN}╚{'═' * BREITE}╝{RESET}")
print()
print(f"{GRUEN}✓ SILAK wurde erfolgreich gestartet!{RESET}")
print("  Viel Erfolg beim Lernen!")
print()






# Speicherort der EXE oder Python-Datei
if getattr(sys, "frozen", False):
    BASIS = os.path.dirname(sys.executable)
else:
    BASIS = os.path.dirname(os.path.abspath(__file__))

ORDNER = os.path.join(BASIS, "lektionsdatein")


def add_lektion():
    print("Neue Lektion wird erstellt...")

    # Ordner erstellen, falls er fehlt
    os.makedirs(ORDNER, exist_ok=True)

    nummern = []

    # Vorhandene Lektionen erkennen
    for datei in os.listdir(ORDNER):
        match = re.fullmatch(
            r"lektion_(\d+)\.txt",
            datei,
            re.IGNORECASE
        )

        if match:
            nummern.append(int(match.group(1)))

    # Nächste freie Nummer
    neue_id = max(nummern, default=0) + 1

    dateiname = f"lektion_{neue_id}.txt"
    pfad = os.path.join(ORDNER, dateiname)

    # Neue Datei erstellen
    with open(pfad, "x", encoding="utf-8") as f:
        f.write("deutsch = latein\n")

    print(f"Lektion {neue_id} erfolgreich erstellt!")
    print("Datei:", pfad)


if __name__ == "__main__":
    try:
        add_lektion()
    except Exception as e:
        print("FEHLER:", e)

    input("\nDrücke ENTER zum Beenden...")
