import tkinter as tk
from tkinter import ttk
import pandas as pd
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk

#Patru Radu-Andrei (X = 11, Y = 5, rest X%6 = 5)
x = 11
y = 5

#Incarcarea setului de date din fisierul CSV
date_csv = pd.read_csv("data.csv")


def actualizeaza_grafic(optiune):
    axa.clear()

    #Afisarea tuturor coloanelor din tabel
    if optiune == "toate":
        date_csv.plot(ax=axa, title="Grafic 1 - data.csv")
        eticheta_status.config(text="Grafic 1: toate valorile din data.csv")

    #Afisarea primelor X valori pentru Durata, Puls si Calorii
    elif optiune == "primele":
        primele_date = date_csv[["Durata", "Puls", "Calorii"]].head(x)
        primele_date.plot(ax=axa, title=f"Grafic 2 - Primele {x} inregistrari (Durata, Puls, Calorii)")
        eticheta_status.config(text=f"Grafic 2: primele {x} inregistrari")

    #Afisarea ultimelor Y valori pentru Durata si Puls (verde, albastru, diamant)
    elif optiune == "ultimele":
        ultimele_date = date_csv[["Durata", "Puls"]].tail(y)
        axa.plot(ultimele_date.index, ultimele_date["Durata"], color="green", marker="D", label="Durata")
        axa.plot(ultimele_date.index, ultimele_date["Puls"], color="blue", marker="D", label="Puls")
        axa.set_title(f"Grafic 3 - Ultimele {y} inregistrari (Durata si Puls)")
        axa.legend()
        eticheta_status.config(text=f"Grafic 3: ultimele {y} inregistrari")

    axa.set_xlabel("Index")
    axa.set_ylabel("Valori")
    axa.grid(True)
    panza.draw()


if __name__ == "__main__":
    fereastra = tk.Tk()
    fereastra.title("Tema 1 - Grafice data.csv")
    fereastra.geometry("950x620")

    #Meniu lateral stanga cu butoane pentru cele 3 grafice
    meniu_stanga = ttk.LabelFrame(fereastra, text="Alege graficul", padding=10)
    meniu_stanga.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)

    ttk.Button(meniu_stanga, text="Grafic 1 - Toate", command=lambda: actualizeaza_grafic("toate")).pack(fill=tk.X, pady=5)
    ttk.Button(meniu_stanga, text=f"Grafic 2 - Primele {x}", command=lambda: actualizeaza_grafic("primele")).pack(fill=tk.X, pady=5)
    ttk.Button(meniu_stanga, text=f"Grafic 3 - Ultimele {y}", command=lambda: actualizeaza_grafic("ultimele")).pack(fill=tk.X, pady=5)

    #Zona dreapta pentru grafic, bara de unelte si status
    zona_grafic = ttk.Frame(fereastra, padding=10)
    zona_grafic.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

    figura = Figure(figsize=(7.5, 5), dpi=100)
    axa = figura.add_subplot(111)

    panza = FigureCanvasTkAgg(figura, master=zona_grafic)
    panza.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)

    bara = NavigationToolbar2Tk(panza, zona_grafic)
    bara.update()

    eticheta_status = ttk.Label(zona_grafic, text="")
    eticheta_status.pack(side=tk.BOTTOM, anchor=tk.W, pady=(5, 0))

    #Afisarea initiala a primului grafic
    actualizeaza_grafic("toate")
    fereastra.mainloop()