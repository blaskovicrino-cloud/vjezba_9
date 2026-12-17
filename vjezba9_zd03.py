fin = open("ulaz.txt","r",encoding="utf-8")
fout = open("izlaz.txt","w",encoding = "utf-8")

i = 1
for line in fin:
    fout.write(str(i) + "." + line)
    i += 1
