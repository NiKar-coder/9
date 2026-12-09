f = open("txt/190.txt", "r")
counter = 0
for l in f:
    c, el, a, b = 0, l.split(), False, False
    for i in el:
        if not(int(i) % 2):
            c += 1
    if len (el) > len(set(el)):
        a = True
    if c == 3:
        b = True
    if a and not b or b and not a:
        counter += 1
print(counter)
# Ответ: 1852
