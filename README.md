# binary-poly-rabin

Dependency-free Python arithmetic and exact irreducibility tests for polynomials over GF(2). Integers encode coefficients: bit k is the coefficient of x^k.

```python
from binary_poly_rabin import is_irreducible, polynomial_remainder

assert is_irreducible(0b111)  # x² + x + 1
assert not is_irreducible(0b101)  # (x + 1)²
assert polynomial_remainder(0b1000, 0b111) == 1
```

For a polynomial of degree n, the Rabin test requires x^(2^n) = x modulo the polynomial and gcd(x^(2^(n/p)) - x, f) = 1 for each prime divisor p of n. Squaring is computed without carries using a byte lookup table; subtraction is XOR. Degree-one polynomials are included; constants are not irreducible. This is exact math software, not a constant-time cryptography implementation.

Test with `python3 -m unittest -v`.
