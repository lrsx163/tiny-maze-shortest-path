import os
import sys
from collections import Counter, defaultdict, deque
e = os.listdir('/input')[0]
sys.stdout = open('/output/' + e[:-3] + '.out', 'w')
t = open('/input/' + e).read()
for b in t.split(' ')[1:]:
        l = b.split('\n')
        s = len(l[1]) + 1
        g = '\n'.join(l[1:-1]) + '#' * s
        dist = [-1] * len(g)
        start = g.index('E')
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in (node + 1, node - 1, node + s, node - s):
                if g[nxt] > '#' and dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[g.index('S')])
