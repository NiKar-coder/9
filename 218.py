f = open("txt/218.txt", "r")
counter = 0
for l in f:
    el, a, b = l.split(), False, False
    el = [int(x) for x in el]
    # print(el)
    # print(max(el))
    if (el[0] != max(el) and el[0] != min(el)) and (el[-1] != max(el) and el[-1] != min(el)):
        a = True
    if sorted(el)[2] - sorted(el)[1] != 0:
        if not((max(el) - min(el)) % (sorted(el)[2] - sorted(el)[1])):
            b = True
    if a and b:
        counter += 1
print(counter)
# Ответ: 276
'''
f = open("9-218.csv")
k = 0 
for x in f: 
    h = (list(map(int, x.split(';'))))
    w=[max(h),min(h)]
    if h[0]not in w and h[-1] not in w:
        h = sorted(h)
        if h[2]!=h[1]:
            if (h[-1]-h[0])%(h[2]-h[1]) == 0:
                k += 1 
print(k)
'''
