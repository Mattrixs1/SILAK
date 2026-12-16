
import random
import time
import os
import sys

def get_basis():
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))

BASIS = get_basis()
ORDNER = os.path.join(BASIS, "lektionsdatein")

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





if not os.path.isdir(ORDNER):
    print("Der Ordner lektionsdatein fehlt!")
    input("ENTER zum Beenden...")
    sys.exit()

lektionen = {}

for datei in os.listdir(ORDNER):
    if datei.lower().endswith(".txt"):
        name = os.path.splitext(datei)[0]
        lektionen[name] = os.path.join(ORDNER, datei)

if not lektionen:
    print("Keine Lektionen gefunden!")
    input("ENTER zum Beenden...")
    sys.exit()

name, datei = random.choice(list(lektionen.items()))
print("Jetzige Lektion:", name)
print()

vocab = []

with open(datei, encoding="utf-8") as f:
    for zeile in f:
        zeile = zeile.strip()

        if not zeile or zeile.lower() == "deutsch = latein":
            continue

        teile = zeile.split(" = ", 1)

        if len(teile) == 2 and all(t.strip() for t in teile):
            vocab.append([t.strip() for t in teile])
        else:
            print("Übersprungen (Format falsch):", zeile)

if not vocab:
    print("Keine Vokabeln in dieser Lektion!")
    input("ENTER zum Beenden...")
    sys.exit()

anzahl = min(5, len(vocab))
vocab = random.sample(vocab, anzahl)

richtig = 0

for v in vocab:
    print(v[1])
    ein = input(": ")

    if ein.strip().lower() == v[0].lower():
        print("Richtig!")
        richtig += 1
        time.sleep(1)
    else:
        print("Übe nochmal, richtig wäre:", v[0])

    print()

print(f"Ergebnis: {richtig}/{anzahl}")
input("ENTER zum Beenden...")
