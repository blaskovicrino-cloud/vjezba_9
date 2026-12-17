fin = open("ulaz.txt","r",encoding="utf-8")
fout = open("izlaz.txt","w",encoding="utf-8")
lista = []
for linija in fin:
    ime, masa, visina = linija.split()
    bmi = float(masa) / (float(visina)**2)
    lista.append((ime,bmi))

lista.sort(key=lambda x: x[1], reverse=True)

for ime,bmi in lista:
    fout.write(f"{ime} {bmi:.2f}\n")

    