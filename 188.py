f = open("txt/188.txt", "r")
counter = 0
for l in f:
    el = l.split()
    if str(int(el[0]) * int(el[1]))[-1] == '4' or str(int(el[1]) * int(el[2]))[-1] == '4' or str(int(el[0]) * int(el[2]))[-1] == '4':
        counter += 1
print(counter)
# Ответ: 965
