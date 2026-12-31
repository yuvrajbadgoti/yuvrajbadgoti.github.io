import json
from pathlib import Path


def extended_gcd(a, b):
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
    return old_r, old_s, old_t


def integer_cube_root(value):
    low, high = 0, 1 << ((value.bit_length() + 2) // 3)
    while low + 1 < high:
        middle = (low + high) // 2
        if middle**3 <= value:
            low = middle
        else:
            high = middle
    if low**3 != value:
        raise ValueError("Combined ciphertext is not an exact cube")
    return low


def main():
    data = json.loads((Path(__file__).parent / "output.json").read_text())
    exponent_gcd, x, y = extended_gcd(data["e1"], data["e2"])
    if exponent_gcd != 3:
        raise ValueError(f"Expected exponents with gcd 3, got {exponent_gcd}")

    n = data["n"]
    encrypted_cube = (
        pow(data["c1"], x, n) * pow(data["c2"], y, n)
    ) % n
    secret = integer_cube_root(encrypted_cube)
    print(secret.to_bytes((secret.bit_length() + 7) // 8, "big").decode("utf-8"))


if __name__ == "__main__":
    main()
