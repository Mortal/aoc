from aoc import cmat

pos = set(cmat.findall("#"))
count = 0
count2 = 0
for p in pos:
    for q in pos:
        if p.real < q.real and p.imag <= q.imag:
            d = q - p
            r = p + d*1j
            s = r + d
            if r in pos and s in pos:
                if p.imag == q.imag:
                    count += 1
                count2 += 1
print(count)
print(count2)
