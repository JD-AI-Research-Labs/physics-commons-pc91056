# SPDX-License-Identifier: Apache-2.0
"""Rational enclosures for the four contacts and contraction in contacts.md."""

from fractions import Fraction as F
from math import isqrt


def root(z):
    scale = 10**14
    j = isqrt(int(z * scale**2))
    return F(j, scale), F(j + 1, scale)


def atan_series(y, terms):
    return sum((-1)**i * y**(2*i+1)/(2*i+1) for i in range(terms))


def data(x):
    """Enclose sin(u), u and (pi/2)K(x,1), u=acos(1/x)."""
    lo, hi = root(x*x - 1)
    p, q = root((x-1)/(x+1))
    u, v = 2*atan_series(p, 32), 2*atan_series(q, 33)
    if not (0 < p <= q < 1 and 0 < u < v < lo):
        raise ArithmeticError("angle range")
    return (lo/x, hi/x), (u, v), (lo-v, hi-u)


def check(test):
    if not test:
        raise ArithmeticError("contact inequality")


def endpoint(x):
    (s, S), (u, v), _ = data(x)
    b0, b1 = x*x/(2*v), x*x/(2*u)
    return (b0, b1), (x-b1*S, x-b0*s)


def main():
    x, X = F("1.064"), F("1.066")
    y, Y = F("1.8"), F("1.95")
    b0, b1 = F("1.60"), F("1.64")
    A0, A1 = F(".49"), F(".53")
    sx, ux, kx = data(X)
    sy, _, ky = data(y)
    # beta decreases, A increases by differentiation of the lower contact.
    check(2*ux[1]*root(X*X-1)[1] < 1)
    for z in (x, X):
        (p, q), (a, b) = endpoint(z)
        check(b0 < p < q < b1 and A0 < a < b < A1)
    check(A0+b0*sy[0] > y and A1+b1*data(Y)[0][1] < Y)
    check(2*b1 < y*y*root(y*y-1)[0])
    check(kx[1] < F(".05")*ky[0] and x-F(".05")*Y > A1)
    check(2*sx[1] < F(".70") < F(".83") < sy[0])

    # The maximum on [y,Y] exceeds the test value by at most
    # the squared derivative there since W'' <= -1/2.
    r = F("1.88")
    (s, S), _, (g, G) = data(r)
    for z in (x, X):
        (p, q), (a, b) = endpoint(z)
        low = a*r+p*g-r*r/2-b*b/2
        high = b*r+q*G-r*r/2-a*a/2
        err = max(abs(a+p*s-r), abs(b+q*S-r))
        if z == x:
            check(low > F(".004"))
        else:
            check(high+err**2 < F("-.003"))
    print("Both endpoint signs, contact ranges and strict angular gap verified.")


if __name__ == "__main__":
    main()
