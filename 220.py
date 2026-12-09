f = open("txt/220.txt", "r")
counter = 0
for l in f:
    el, a, b = l.split(), False, False
    el = [int(x) for x in el]
    # print(el)
    # print(max(el))
    if not((max(el) + min(el)) % 3):
        a = True
    f = sorted(el)
    if f[1] - f[0] == f[3] - f[2]:
        b = True
    if a and b:
        counter += 1
print(counter)
