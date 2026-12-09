f = open("txt/187.txt", "r")
counter = 0
for l in f:
    if len (l.split()) - len(set(l.split())) == 1:
        counter += 1
print(counter)
# Ответ: 326
