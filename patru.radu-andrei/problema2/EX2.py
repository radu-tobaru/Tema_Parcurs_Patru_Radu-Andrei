import pandas as pd
import matplotlib.pyplot as plt

#Patru Radu-Andrei (X = 11, Y = 5, rest X%6 = 5)
x = 11
y = 5

#Incarcarea setului de date din fisierul CSV
date_csv = pd.read_csv("data.csv")

#Afisarea tuturor coloanelor din tabel
date_csv.plot(title="Grafic 1 - data.csv")
plt.xlabel("Index")
plt.ylabel("Valori")
plt.grid(True)

#Afisarea primelor X valori pentru durata, puls si calorii
primele_date = date_csv[["Durata", "Puls", "Calorii"]].head(x)
primele_date.plot(title=f"Grafic 2 - Primele {x} inregistrari (Durata, Puls, Calorii)")
plt.xlabel("Index")
plt.ylabel("Valori")
plt.grid(True)

#Afisarea ultimelor Y valori pentru Durata si Puls (verde, albastru, diamant)
ultimele_date = date_csv[["Durata", "Puls"]].tail(y)

plt.figure()
plt.plot(ultimele_date.index, ultimele_date["Durata"], color="green", marker="D", label="Durata")
plt.plot(ultimele_date.index, ultimele_date["Puls"], color="blue", marker="D", label="Puls")
plt.title(f"Grafic 3 - Ultimele {y} inregistrari (Durata si Puls)")
plt.xlabel("Index")
plt.ylabel("Valori")
plt.legend()
plt.grid(True)

#Deschiderea celor 3 grafice
plt.show()