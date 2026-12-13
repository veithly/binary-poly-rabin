"""Exact Rabin irreducibility for coefficient-bit polynomials over GF(2)."""
from operator import index

_SQUARE = tuple(
    sum(1 << (2 * p) for p in range(8) if (b >> p) & 1).to_bytes(2, "little")
    for b in range(256)
)


def _bits(f):
    f = index(f)
    if f < 0:
        raise ValueError("polynomial bit encoding must be nonnegative")
    return f


def _rem(a, b):
    while a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length() - b.bit_length())
    return a


def polynomial_remainder(a, b):
    """Return a modulo nonzero b, with coefficients in GF(2)."""
    a, b = _bits(a), _bits(b)
    if not b:
        raise ZeroDivisionError("zero polynomial modulus")
    return _rem(a, b)


def polynomial_gcd(a, b):
    """Return the monic polynomial gcd (or zero if both inputs are zero)."""
    a, b = _bits(a), _bits(b)
    while b:
        a, b = b, _rem(a, b)
    return a


def _square_rem(a, f):
    raw = a.to_bytes((a.bit_length() + 7) // 8, "little")
    squared = int.from_bytes(b"".join(_SQUARE[x] for x in raw), "little")
    return _rem(squared, f)


def _prime_factors(n):
    d = 2
    while d*d <= n:
        if n % d == 0:
            yield d
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        yield n


def is_irreducible(f):
    """Determine irreducibility exactly; f=0 or f=1 is not irreducible."""
    f = _bits(f)
    n = f.bit_length() - 1
    if n <= 0:
        return False
    x = z = _rem(2, f)
    checkpoints = {n // p for p in _prime_factors(n)}
    for k in range(1, n + 1):
        z = _square_rem(z, f)
        if k in checkpoints and polynomial_gcd(z ^ x, f) != 1:
            return False
    return z == x
