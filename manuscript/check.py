"""Exact checks for the recurrence and the interval in the example."""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import comb, factorial as fac


def overlaps(p):
    def agrees(j):
        left = p[:j]
        ranks = dict(zip(sorted(left), range(j)))
        return tuple(ranks[x] for x in left) == tuple(x for x in p if x < j)
    return tuple(j for j in range(len(p) + 1) if agrees(j))


def weight(X, n, j):
    return sum(comb(n-j, j-m)**2 * fac(n-2*j+m)
               for m in set(X) | {j} if n-2*j+m >= 0)


def counts(X, seed, N):
    h = max(X)
    a = {h: seed}
    assert weight(X, h, h) == 1
    for n in range(h+1, N+1):
        a[n] = seed * weight(X, n, h) - sum(
            a[j] * weight(X, n, j) for j in range(h+1, n))
        assert 0 <= a[n] <= fac(n)
    return a


def check_laws(dist):
    # Each common pattern moves mass from the smaller overlaps to the full set.
    for n in range(2, 9):
        law = Counter({(0, 1): fac(n)})
        for j in range(2, n):
            for Y, multiplicity in dist[j].items():
                mass = multiplicity * weight(Y, n, j)
                law[Y] += mass
                law[Y[:-1]] -= mass
        assert +law == Counter({Y[:-1]: v for Y, v in dist[n].items()})
        assert min(law.values()) >= 0
        # Both monotone permutations have every overlap.
        assert dist[n][tuple(range(n+1))] >= 2
    print("The distribution from common patterns agrees through size 8.")


def main():
    dist = {n: Counter(overlaps(p) for p in permutations(range(n)))
            for n in range(1, 9)}
    for h in dist:
        for mask in range(1 << max(h-2, 0)):
            X = tuple(sorted({0, 1, h} | {i for i in range(2, h)
                                          if mask & (1 << (i-2))}))
            a = counts(X, dist[h][X], 8)
            for n in range(h+1, 9):
                assert a[n] == dist[n][X + (n,)]
    print("All overlap sets agree for sizes 1 through 8.")
    check_laws(dist)
    N = 14
    a = counts((0, 1), 1, N)
    upper = 1 - sum(Fraction(a[j], fac(j)**2) for j in range(2, N+1))
    lower = upper - Fraction(N+2, (N+1)*fac(N+1))
    assert Fraction(42721861991,10**11) < lower <= upper < Fraction(42721861993,10**11)
    print("Counts for X = {0,1}, n = 1 through 8:", [a[n] for n in dist])
    print("Lower bound:", lower)
    print("Upper bound:", upper)
    print("Outward bounds in units of 10^(-11):",
          lower * 10**11 // 1, -(-upper * 10**11 // 1))


if __name__ == "__main__":
    main()

