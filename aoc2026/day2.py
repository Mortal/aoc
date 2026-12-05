from aoc import inp

ch = "roygbv"
i = 0
for s in inp:
    pos = ch.index(s)
    i += 1 + (pos - i - 1) % len(ch)
    # print(i)
print(i)
m = 0
for j in range(len(ch)):
    inp = ''.join(sorted(inp, key=lambda c: (ch.index(c) + i) % len(ch), reverse=True))
    print(inp[:80])
    i = 0
    for s in inp:
        pos = ch.index(s)
        i += 1 + (pos - i - 1) % len(ch)
        # print(i)
    print(i)
    m = max(m, i)
print(m)
