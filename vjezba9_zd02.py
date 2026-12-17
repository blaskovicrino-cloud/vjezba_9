f = open("ulaz.txt","r",encoding="utf-8")
text = f.read()

s = ""
for znak in text:
    if text.count(znak) >= 2 and (znak not in s):
        print(znak)
        s += znak
if s == "":
    print("Nema slova koja se ponavljaju 2 il više puta!")

