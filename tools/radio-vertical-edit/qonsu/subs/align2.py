import json, re, difflib, numpy as np
W16='/tmp/claude-0/s/567811861160/scratchpad/w16'
def words(fn, lo=0, hi=1e9):
    return [(w[0], w[1], w[2].strip()) for s in json.load(open(f'{W16}/{fn}')) for w in s['w'] if lo <= w[0] < hi]
ws = sorted(words('trC.json', 0, 78.5) + words('trB.json', 78.5, 102.5) + words('trC.json', 102.5))
def n(s): return re.sub(r'[^\wəğıöüşç]', '', s.lower().replace('i̇','i'))
wn = [n(w[2]) for w in ws]
lines = [l.split('|', 1) for l in open('gemini_full.txt', encoding='utf-8').read().strip().split('\n')]
G = []  # (line idx, token)
for li, (spk, text) in enumerate(lines):
    for t in text.split(): G.append((li, t))
gn = [n(t) for _, t in G]
A, B = len(gn), len(wn)
S = np.zeros((A, B), np.float32)
for i in range(A):
    for j in range(B):
        S[i, j] = difflib.SequenceMatcher(None, gn[i], wn[j]).ratio() if gn[i] and wn[j] else 0
gap = -0.35
D = np.zeros((A+1, B+1), np.float32); P = np.zeros((A+1, B+1), np.int8)
D[1:, 0] = gap*np.arange(1, A+1); D[0, 1:] = gap*np.arange(1, B+1)
for i in range(1, A+1):
    for j in range(1, B+1):
        m = D[i-1, j-1]+(S[i-1, j-1]*2-0.7)
        u = D[i-1, j]+gap; l = D[i, j-1]+gap
        if m >= u and m >= l: D[i, j] = m; P[i, j] = 0
        elif u >= l: D[i, j] = u; P[i, j] = 1
        else: D[i, j] = l; P[i, j] = 2
i, j = A, B; pairs = {}
while i > 0 and j > 0:
    if P[i, j] == 0:
        if S[i-1, j-1] >= 0.45: pairs[i-1] = j-1
        i -= 1; j -= 1
    elif P[i, j] == 1: i -= 1
    else: j -= 1
times = [ws[pairs[k]][0] if k in pairs else None for k in range(A)]
ends = [ws[pairs[k]][1] if k in pairs else None for k in range(A)]
out = []
for li, (spk, text) in enumerate(lines):
    idx = [k for k in range(A) if G[k][0] == li]
    tt = [times[k] for k in idx]
    known = [(q, t) for q, t in enumerate(tt) if t is not None]
    for q in range(len(tt)):
        if tt[q] is None and known:
            prev = [x for x in known if x[0] < q]; nxt = [x for x in known if x[0] > q]
            if prev and nxt: a, b = prev[-1], nxt[0]; tt[q] = a[1]+(b[1]-a[1])*(q-a[0])/(b[0]-a[0])
            elif prev: tt[q] = prev[-1][1]+0.28*(q-prev[-1][0])
            else: tt[q] = nxt[0][1]-0.28*(nxt[0][0]-q)
    if not known:
        base = (out[-1]['end'] if out and out[-1]['end'] is not None else 0)+0.1
        tt = [base+0.28*q for q in range(len(tt))]
    ee = [ends[k] for k in idx if ends[k] is not None]
    end = max(ee) if ee else (tt[-1]+0.4 if tt[-1] is not None else None)
    cov = len(known)/len(idx)
    out.append(dict(spk=spk, text=text, words=[(G[k][1], round(t, 2)) for k, t in zip(idx, tt)], end=round(end, 2) if end else None, cov=round(cov, 2)))
    print(f"{tt[0]:7.2f}-{end:7.2f} {spk} cov={cov:.2f} {text[:55]}")
json.dump(out, open('aligned.json', 'w'), ensure_ascii=False, indent=0)
