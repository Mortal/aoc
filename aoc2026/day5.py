from typing import Callable

from aoc import inp

funs: list[Callable[[int], int]] = []

for button in inp.replace("[", "").replace("]", "").split():
    if button.startswith('*'):
        n = int(button[1:])
        funs.append(lambda x, n=n: x * n)
    elif button.startswith('/'):
        n = int(button[1:])
        funs.append(lambda x, n=n: x // n)
    elif '->' in button:
        a, b = map(int, button.split("->"))
        funs.append(lambda x, a=a, b=b: int(str(x).replace(str(a), str(b))))
    elif button == "oct":
        funs.append(lambda x: int(oct(x)[2:]))
    elif button == "bksp":
        funs.append(lambda x: x // 10)
    else:
        n = int(button)
        funs.append(lambda x, n=n: x * 10 + n)

nums = [0]
nums += [f(x) for f in funs for x in sorted(set(nums))]
# print(nums)
nums += [f(x) for f in funs for x in sorted(set(nums))]
# print(nums)
nums += [f(x) for f in funs for x in sorted(set(nums))]
# print(nums)
print(sum(set(nums)))
xs = set(nums)
r = 3
while True:
    ys = {x for f in funs for x in map(f, sorted(set(xs))) if x < 10000 and x not in xs}
    if not ys:
        break
    r += 1
    xs |= ys
print(r)
print(sum(xs))
