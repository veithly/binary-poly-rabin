import random
import unittest
from binary_poly_rabin import is_irreducible, polynomial_gcd, polynomial_remainder


def product(a, b):
    p = 0
    while b:
        if b & 1:
            p ^= a
        a <<= 1
        b >>= 1
    return p


def division(a,b):
    if not b:
        raise ZeroDivisionError
    for k in range(a.bit_length() - b.bit_length(), -1, -1):
        if (a >> (k + b.bit_length() - 1)) & 1:
            a ^= b << k
    return a


def exhaustive_reference(f):
    degree = f.bit_length() - 1
    return degree >= 1 and all(division(f,g) for g in range(2,1 << (degree//2+1)))


class BinaryPolynomialTest(unittest.TestCase):
    def test_all_through_degree_ten(self):
        for f in range(1 << 11):
            self.assertEqual(is_irreducible(f), exhaustive_reference(f), f)

    def test_division_random_high_bit(self):
        rng=random.Random(1013)
        for _ in range(300):
            a=rng.getrandbits(256)
            b=rng.getrandbits(128) | 1
            self.assertEqual(polynomial_remainder(a,b), division(a,b))

    def test_gcd(self):
        self.assertEqual(polynomial_gcd(0,0),0)
        self.assertEqual(polynomial_gcd(0,0b111),0b111)
        self.assertEqual(polynomial_gcd(product(0b111,0b11),product(0b111,0b1011)),0b111)

    def test_large_square_and_aes_example(self):
        f=0x11b
        self.assertTrue(is_irreducible(f))
        self.assertFalse(is_irreducible(product(f,f)))
        f=(1<<319)|(1<<125)|1
        self.assertFalse(is_irreducible(product(f,f)))

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            is_irreducible(-1)
        with self.assertRaises(TypeError):
            is_irreducible(3.0)
        with self.assertRaises(ZeroDivisionError):
            polynomial_remainder(5,0)


if __name__ == "__main__":
    unittest.main()
