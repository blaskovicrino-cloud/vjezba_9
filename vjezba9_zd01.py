f = open("ulaz.txt","r",encoding="utf-8")
text = f.read()

rezultat = []
for znak in text:
    if znak.isalpha():
        rezultat.append(znak)
rj = "".join(rezultat)
print(rj)

f = open("izlaz.txt","w",encoding="utf-8")
f.write(rj)