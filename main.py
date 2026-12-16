import os, sys
from collections import Counter, defaultdict, deque
entry = os.listdir('/input')[0]
sys.stdout = open('/output/' + entry[:-3] + '.out', 'w')
text = open('/input/' + entry).read()
for block in text.split(' ')[1:]:
        lines = block.split('\n')
        stride = len(lines[1]) + 1
        cells = '\n'.join(lines[1:-1]) + '#' * stride
        distance = [-1] * len(cells)
        origin = cells.index('E')
        distance[origin] = 0
        pending = deque([origin])
        while pending:
            current = pending.popleft()
            for neighbor in (current + 1, current - 1, current + stride, current - stride):
                if cells[neighbor] > '#' and distance[neighbor] == -1:
                    distance[neighbor] = distance[current] + 1
                    pending.append(neighbor)
        print(distance[cells.index('S')])
