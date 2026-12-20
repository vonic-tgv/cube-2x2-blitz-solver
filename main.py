import os, sys

# Stickers are generated geometrically: position and normal in 3D.
# x=right, y=up, z=front. Colour of a solved sticker = its normal.
NORMALS = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
STICKERS = []
for n in NORMALS:
    axis = next(i for i in range(3) if n[i])
    others = [i for i in range(3) if i != axis]
    for a in (-1, 1):
        for b in (-1, 1):
            p = [0, 0, 0]; p[axis] = n[axis]; p[others[0]] = a; p[others[1]] = b
            STICKERS.append((tuple(p), n))
INDEX = {s: i for i, s in enumerate(STICKERS)}
SOLVED = bytes(NORMALS.index(n) for _, n in STICKERS)

def rot(face, v):
    x, y, z = v
    if face == 'U': return (-z, y, x)
    if face == 'R': return (x, z, -y)
    return (y, -x, z)  # F

def in_layer(face, p):
    return p[1] == 1 if face == 'U' else p[0] == 1 if face == 'R' else p[2] == 1

def make_perm(face, power):
    perm = list(range(24))
    for _ in range(power):
        nxt = [0] * 24
        for src, (p, n) in enumerate(STICKERS):
            if in_layer(face, p):
                dest = INDEX[(rot(face, p), rot(face, n))]
            else:
                dest = src
            nxt[dest] = perm[src]
        perm = nxt
    return tuple(perm)

MOVES = [(f, make_perm(f, p)) for f in 'URF' for p in (1, 2, 3)]
MOVE_BY_TOKEN = {}
for f in 'URF':
    MOVE_BY_TOKEN[f] = make_perm(f, 1)
    MOVE_BY_TOKEN[f + '2'] = make_perm(f, 2)
    MOVE_BY_TOKEN[f + "'"] = make_perm(f, 3)

def apply(state, perm):
    return bytes(map(state.__getitem__, perm))

def bfs_table(max_depth):
    table = {SOLVED: 0}
    frontier = [(SOLVED, '')]
    for depth in range(1, max_depth + 1):
        nxt = []
        for state, last in frontier:
            for face, perm in MOVES:
                if face == last:
                    continue
                s = apply(state, perm)
                if s not in table:
                    table[s] = depth
                    nxt.append((s, face))
        frontier = nxt
    return table

def distance(state, table):
    best = table.get(state, 99)
    seen = {state: 0}
    frontier = [(state, '')]
    for depth in range(1, 4):
        nxt = []
        for cur, last in frontier:
            for face, perm in MOVES:
                if face == last:
                    continue
                s = apply(cur, perm)
                if s in seen:
                    continue
                seen[s] = depth
                nxt.append((s, face))
                d = table.get(s)
                if d is not None and depth + d < best:
                    best = depth + d
        frontier = nxt
        if best <= depth:
            break
    return best

def main():
    inp, out = '/input/input.txt', '/output/output.txt'
    if not os.path.exists(inp):
        inp = sys.argv[1] if len(sys.argv) > 1 else 'input.txt'
        out = sys.argv[2] if len(sys.argv) > 2 else 'output.txt'
    lines = [ln.strip() for ln in open(inp) if ln.strip()]
    if not lines:
        return
    t = int(lines[0]); answers = []; pos = 1
    table = bfs_table(4)
    for _ in range(t):
        n = int(lines[pos]); pos += 1
        state = SOLVED
        if n:
            for tok in lines[pos].split():
                state = apply(state, MOVE_BY_TOKEN[tok])
            pos += 1
        answers.append(str(distance(state, table)))
    d = os.path.dirname(out)
    if d:
        os.makedirs(d, exist_ok=True)
    open(out, 'w').write('\n'.join(answers) + '\n')

if __name__ == '__main__':
    main()
