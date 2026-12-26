"""Whole-plane coefficients by exact polynomial integration (pi removed)."""

from sympy import symbols, diff, Poly, factorial2, factor, expand, Rational as Q
import sys

X, y, A, B = symbols("X y A B")
f = y**3 - 3 * y
g = y**5 - 10 * y**3 + 15 * y
psi = -(A * f + B * X * g)


def d(p, z, n=1):
    """Differentiate a polynomial times exp(-(X^2+y^2)/2)."""
    for _ in range(n):
        p = expand(diff(p, z) - z * p)
    return p


def M(p):
    return p - 2 * d(p, y, 2) + d(p, y, 4)


def moment(j, n):
    return 0 if j % 2 else factorial2(j - 1) / n ** (j // 2)


def integral(p, n):
    # n factors of the envelope, normalized by pi
    m = Poly(p, X, y)
    return factor(
        Q(2, n) * sum(c * moment(i, n) * moment(j, n) for (i, j), c in m.terms())
    )


u = d(psi, y)
v = -d(psi, X)
v1 = -d(A * (y**2 - 1) + B * X * (y**4 - 6 * y**2 + 3), X)
v2 = d(A * y + B * X * f, X)
assert expand(d(u, X) + d(v, y)) == 0
assert expand(d(v1, y) - v) == expand(d(v2, y) - v1) == 0
assert expand(d(M(v2), y, 2) - M(v)) == 0


def verify(t):
    for a, b in zip(
        t,
        [
            105 * (1112 * A**2 + 24849 * B**2) / 512,
            105 * (1112 * A**2 + 74547 * B**2) / 1024,
            3 * (472 * A**2 + 14595 * B**2) / 256,
            Q(17920, 243) * A**2 * B,
        ],
        strict=True,
    ):
        if expand(a - b) != 0:
            raise ValueError("incorrect coefficient")


def run():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    w = d(u, y)
    uxx = d(u, X, 2)
    t = [
        integral(u * M(u), 2),
        -integral(uxx * M(u), 2),
        -integral(v * M(v2), 2),
        -integral((u * d(u, X) + v * d(u, y)) * M(u), 3),
    ]
    verify(t)
    print("N,D,W,G divided by pi")
    for a in t:
        print(a)
    assert t[3] == -integral((w * d(w, X) + d(v, y) * d(w, y)) * d(w, y), 3)
    assert t[2] == integral(v1 * M(v1), 2)
    assert t[1] == integral(d(u, X) * M(d(u, X)), 2)
    print("PASS vorticity and primitive identities")
    n0, d0, h0, g0 = [v.subs({A: 8, B: 1}) for v in t]
    print("A=8 B=1", n0, d0, h0, g0)
    assert min(4 * g0 - d0, 4 * g0 - h0) > 0
    print("4G-D,4G-W:", 4 * g0 - d0, 4 * g0 - h0)
    for bad in [
        t[:3] + [-t[3]],
        t[:2] + [-t[2]] + t[3:],
        [t[0], t[1] / 2] + t[2:],
        t[:-1],
    ]:
        try:
            verify(bad)
        except ValueError:
            continue
        sys.exit("accepted a wrong tuple")
    print("wrong certificates rejected: 4")


if __name__ == "__main__":
    run()
