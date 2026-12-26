"""Rational bounds for the first-mode exclusion in Section 10."""

from fractions import Fraction as Q
import sys


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def atan_bounds(t):
    # Positive t < 1; include the alternating-series remainder.
    a = sum((-1) ** j * t ** (2 * j + 1) / (2 * j + 1) for j in range(12))
    return a, a + t**25 / 25


def pi_bounds():
    # Machin's formula
    a, b = atan_bounds(Q(1, 5))
    c, d = atan_bounds(Q(1, 239))
    return 16 * a - 4 * d, 16 * b - 4 * c


def gains():
    p, q = pi_bounds()
    require(Q(314, 100) < p < q < Q(22, 7), "pi")
    lo, hi = Q(3579, 1000), Q(3581, 1000)
    require(lo**2 < Q(1, 4) + 4 * p <= Q(1, 4) + 4 * q < hi**2, "root")
    lam_low, L = (lo - Q(3, 2)) / 2, (hi - Q(3, 2)) / 2
    m, M = lam_low + Q(3, 2), L + Q(3, 2)
    a = 2 * q / (p - Q(1, 2))
    b = (M - 1) / (lo * lam_low) + (1 + L) / (lo * m)
    require(a < Q(12, 5) and b < Q(13, 20), "gains")
    return a, b


def check(X):
    require(0 < X < 1 and 2 - 2 * X - X * X > 0, "domain")
    gains()
    s = X**2 / (2 - 2 * X - X * X)
    p = X * (1 + s)
    r = 2 * s * (p + s) + Q(4, 3) * (p + s) * (p * p + s * s)
    factor = (Q(12, 5) * X * s / 2 + Q(13, 20) * Q(44, 7) * r) / X
    print("amplitude", X, "tail", s, "first", p, "upper ratio", factor)
    require(factor < 1, "no strict contraction")


if __name__ == "__main__":
    a, b = gains()
    print("gain bounds", float(a), float(b))
    check(Q(sys.argv[1] if len(sys.argv) > 1 else "1/4"))
