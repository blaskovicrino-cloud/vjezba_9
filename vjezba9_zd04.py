f = open("ulaz.txt","r",encoding="utf-8")
f2 = open("izlaz.txt","w",encoding="utf-8")

for linija in f:
    a, op, b = linija.split()
    a, b = float(a), float(b)
    if op == "+":
        r = a+b
    elif op == "-":
        r = a-b
    elif op == "*":
        r = a*b
    elif op == "/":
        r = a/b
    f2.write(str(r) + "\n")