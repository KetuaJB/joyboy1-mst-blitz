from glob import glob
from operator import itemgetter

path = glob('/input/*')[0]
numbers = map(int, open(path, 'rb').read().split())
n = next(numbers)
m = next(numbers)
total = 0
need = n - 1
if m >= need and need:
    edges = sorted(zip(numbers, numbers, numbers), key=itemgetter(2))
    parent = list(range(n))
    size = [1] * n
    for u, v, w in edges:
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            need -= 1
            if not need:
                break
answer = total if not need else -1
open('/output/' + path[7:-2] + 'out', 'w').write(str(answer) + '\n')
