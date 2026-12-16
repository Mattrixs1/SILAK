
import tkinter as tk
from tkinter import filedialog, messagebox
import os
import subprocess

# --------------------------------
# SILAK – DESKTOP VERKNÜPFUNG
# --------------------------------

def pfad_auswaehlen():
    pfad = filedialog.askopenfilename(
        title="Datei oder Programm auswählen"
    )

    if not pfad:
        pfad = filedialog.askdirectory(
            title="Ordner auswählen"
        )

    if pfad:
        eingabe.delete(0, tk.END)
        eingabe.insert(0, pfad)


def erstellen():
    ziel = eingabe.get().strip().strip('"')

    if not os.path.exists(ziel):
        messagebox.showerror(
            "Fehler",
            "Der ausgewählte Pfad existiert nicht!"
        )
        return

    # Pfad zur ICO-Datei
    ico_pfad = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "SILAK.ico"
    )

    if not os.path.isfile(ico_pfad):
        messagebox.showerror(
            "Fehler",
            "SILAK.ico wurde nicht gefunden!\n\n"
            "Lege die ICO-Datei neben die Python-Datei."
        )
        return

    # Umgebungsvariablen
    umgebung = os.environ.copy()
    umgebung["SILAK_TARGET"] = os.path.abspath(ziel)
    umgebung["SILAK_ICON"] = ico_pfad

    # PowerShell-Skript
    script = r"""
$ziel = $env:SILAK_TARGET
$ico = $env:SILAK_ICON
$desktop = [Environment]::GetFolderPath('Desktop')

if (-not (Test-Path -LiteralPath $ziel)) {
    throw "Ziel existiert nicht."
}

if (-not (Test-Path -LiteralPath $ico)) {
    throw "ICO-Datei nicht gefunden."
}

$verknuepfung = Join-Path $desktop "SILAK.lnk"

$shell = New-Object -ComObject WScript.Shell
$link = $shell.CreateShortcut($verknuepfung)

$link.TargetPath = $ziel

if (Test-Path -LiteralPath $ziel -PathType Container) {
    $link.WorkingDirectory = $ziel
} else {
    $link.WorkingDirectory = Split-Path -LiteralPath $ziel -Parent
}

$link.IconLocation = "$ico,0"

$link.Save()

Write-Output "OK"
"""

    try:
        ergebnis = subprocess.run(
            [
                "powershell.exe",
                "-NoProfile",
                "-NonInteractive",
                "-Command",
                script
            ],
            env=umgebung,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            creationflags=subprocess.CREATE_NO_WINDOW
        )

        if ergebnis.returncode != 0:
            raise Exception(
                ergebnis.stderr or ergebnis.stdout
            )

        messagebox.showinfo(
            "SILAK",
            "Desktopverknüpfung erfolgreich erstellt!\n\n"
            "Name: SILAK\n"
            "Symbol: SILAK.ico"
        )

    except Exception as fehler:
        messagebox.showerror(
            "Fehler",
            str(fehler)
        )


# --------------------------------
# BENUTZEROBERFLÄCHE
# --------------------------------

root = tk.Tk()
root.title("SILAK – Verknüpfungs-Manager")
root.geometry("500x280")
root.resizable(False, False)
root.configure(bg="#151515")

# Überschrift
tk.Label(
    root,
    text="SILAK",
    font=("Arial", 30, "bold"),
    fg="#00ff80",
    bg="#151515"
).pack(pady=25)

tk.Label(
    root,
    text="Wähle einen beliebigen Zielpfad:",
    font=("Arial", 10),
    fg="white",
    bg="#151515"
).pack()

# Pfadeingabe
eingabe = tk.Entry(
    root,
    width=55,
    bg="#252525",
    fg="white",
    insertbackground="white",
    relief="flat"
)
eingabe.pack(pady=12, ipady=5)

# Auswahlbutton
tk.Button(
    root,
    text="DATEI / ORDNER AUSWÄHLEN",
    command=pfad_auswaehlen,
    bg="#333333",
    fg="white",
    activebackground="#444444",
    activeforeground="white",
    relief="flat",
    width=30,
    height=2
).pack(pady=5)

# Erstellenbutton
tk.Button(
    root,
    text="VERKNÜPFUNG ERSTELLEN",
    command=erstellen,
    bg="#00cc66",
    fg="black",
    activebackground="#00ff80",
    font=("Arial", 11, "bold"),
    relief="flat",
    width=30,
    height=2
).pack(pady=18)

root.mainloop()
