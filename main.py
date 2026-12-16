import os
import sys
from collections import Counter, defaultdict, deque
n = os.listdir('/input')[0]
sys.stdout = open('/output/' + n[:-3] + '.out', 'w')
for p in open('/input/' + n).read().split(' ')[1:]:
        r = p.split('\n')
        w = len(r[1]) + 1
        g = '\n'.join(r[1:-1]) + '#' * w
        dist = [-1] * len(g)
        start = g.index('E')
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in (node + 1, node - 1, node + w, node - w):
                if g[nxt] > '#' and dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[g.index('S')])
