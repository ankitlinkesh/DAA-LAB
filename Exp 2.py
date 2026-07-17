import random

def naive(t, p):
    n = len(t)
    m = len(p)
    ans = []
    c = 0

    for i in range(n - m + 1):
        j = 0
        while j < m:
            c += 1
            if t[i + j] != p[j]:
                break
            j += 1

        if j == m:
            ans.append(i)

    return ans, c

def lps(p):
    m = len(p)
    l = [0] * m
    k = 0
    i = 1

    while i < m:
        if p[i] == p[k]:
            k += 1
            l[i] = k
            i += 1
        elif k != 0:
            k = l[k - 1]
        else:
            l[i] = 0
            i += 1

    return l

def kmp(t, p):
    n = len(t)
    m = len(p)
    l = lps(p)
    ans = []
    c = 0

    i = j = 0

    while i < n:
        c += 1

        if t[i] == p[j]:
            i += 1
            j += 1

            if j == m:
                ans.append(i - j)
                j = l[j - 1]
        else:
            if j != 0:
                j = l[j - 1]
            else:
                i += 1

    return ans, c

def rk(t, p, q=101):
    n = len(t)
    m = len(p)
    d = 256
    h = pow(d, m - 1, q)
    ph = 0
    th = 0
    ans = []
    c = 0

    for i in range(m):
        ph = (d * ph + ord(p[i])) % q
        th = (d * th + ord(t[i])) % q

    for s in range(n - m + 1):
        if ph == th:
            ok = True
            for k in range(m):
                c += 1
                if t[s + k] != p[k]:
                    ok = False
                    break

            if ok:
                ans.append(s)

        if s < n - m:
            th = (d * (th - ord(t[s]) * h) + ord(t[s + m])) % q
            if th < 0:
                th += q

    return ans, c

t = "AABAACAADAABAABA"
p = "AABA"

print("Text   :", t)
print("Pattern:", p)

a1, c1 = naive(t, p)
a2, c2 = kmp(t, p)
a3, c3 = rk(t, p)

print("Naive =", a1, "Comparisons =", c1)
print("KMP   =", a2, "Comparisons =", c2)
print("RK    =", a3, "Comparisons =", c3)

t2 = ''.join(random.choices('ABCD', k=10000))
pat = ['AB', 'ABCD', 'ABCDAB', 'ABCDABCD']

print()
print(f"{'Pattern':>12} {'Naive':>10} {'KMP':>10} {'RK':>10}")
print('-' * 45)

for p in pat:
    _, c1 = naive(t2, p)
    _, c2 = kmp(t2, p)
    _, c3 = rk(t2, p)
    print(f"{p:>12} {c1:>10} {c2:>10} {c3:>10}")