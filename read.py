#with open("ulaz.txt","r", encoding = "utf-8") as f:
f = open("ulaz.txt","r", encoding = "utf-8")
print(f.read())
for linija in f:
    print(linija)