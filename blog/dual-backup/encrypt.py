import json
import math
from Crypto.Util.number import bytes_to_long, getPrime

E1 = 196611
E2 = 300009


def generate_modulus(bits=2048):
    half = bits // 2
    while True:
        p = getPrime(half)
        q = getPrime(half)
        if p == q or abs(p - q) <= (1 << (half - 124)):
            continue
        n = p * q
        phi = (p - 1) * (q - 1)
        if n.bit_length() == bits and math.gcd(E1, phi) == 1 and math.gcd(E2, phi) == 1:
            return n, p, q


def main():
    with open("flag.txt", "rb") as f:
        flag = f.read().strip()

    m = bytes_to_long(flag)
    n, p, q = generate_modulus(2048)

    assert 1 < m < min(p, q)
    assert pow(m, 3) < n

    data = {
        "n": n,
        "e1": E1,
        "c1": pow(m, E1, n),
        "e2": E2,
        "c2": pow(m, E2, n),
    }

    with open("output.json", "w") as f:
        json.dump(data, f, indent=2)


if __name__ == "__main__":
    main()
