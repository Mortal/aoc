from aoc import lines

p1 = 0
for line in lines:
    for d in range(1, len(line) + 1):
        v = {}
        for i, ch in enumerate(line):
            if ch == "?":
                continue
            ex = v.setdefault(i % d, ch)
            if ex != ch:
                break
        else:
            # print(d, line)
            p1 += d
            break
print(p1)

line = "".join(lines)
# print(line)
for d in range(1, len(line) + 1):
    v = {}
    for i, ch in enumerate(line):
        if ch == "?":
            continue
        ex = v.setdefault(i % d, ch)
        if ex != ch:
            break
    else:
        print(d)
        break
