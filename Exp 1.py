import time
import random

def inter_search(a, x):
    l = 0
    h = len(a) - 1
    c = 0

    while l <= h and a[l] <= x <= a[h]:
        c += 1

        if l == h:
            if a[l] == x:
                return l, c
            return -1, c

        p = l + int((x - a[l]) * (h - l) / (a[h] - a[l]))

        if a[p] == x:
            return p, c
        elif a[p] < x:
            l = p + 1
        else:
            h = p - 1

    return -1, c

def bin_search(a, x):
    l = 0
    h = len(a) - 1
    c = 0

    while l <= h:
        c += 1
        m = (l + h) // 2

        if a[m] == x:
            return m, c
        elif a[m] < x:
            l = m + 1
        else:
            h = m - 1

    return -1, c

def check():
    s = [1000, 5000, 10000, 50000, 100000]

    print(f"{'Size':>10} {'IS(ms)':>10} {'BS(ms)':>10} {'IS cmp':>10} {'BS cmp':>10}")
    print('-' * 55)

    for n in s:
        a = sorted(random.sample(range(n * 10), n))
        x = a[random.randint(0, n - 1)]

        t1 = time.perf_counter()
        for _ in range(100):
            i1, c1 = inter_search(a, x)
        t1 = (time.perf_counter() - t1) / 100 * 1000

        t2 = time.perf_counter()
        for _ in range(100):
            i2, c2 = bin_search(a, x)
        t2 = (time.perf_counter() - t2) / 100 * 1000

        print(f"{n:>10} {t1:>10.4f} {t2:>10.4f} {c1:>10} {c2:>10}")

a = [2, 5, 10, 15, 23, 35, 48, 60, 75, 90, 105, 120]
x = 35

i, c = inter_search(a, x)

print("Array:", a)
print("Search:", x)
print("Index:", i, "Comparisons:", c)
print()

check()