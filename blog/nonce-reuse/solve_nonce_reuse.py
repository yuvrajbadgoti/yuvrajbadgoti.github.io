import question_01_nonce_reuse as challenge


def inverse(value, modulus):
    old_r, r = value % modulus, modulus
    old_s, s = 1, 0
    while r:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
    if old_r != 1:
        raise ValueError("value has no modular inverse")
    return old_s % modulus


def point_add(left, right):
    if left is None:
        return right
    if right is None:
        return left

    x1, y1 = left
    x2, y2 = right
    p = challenge.P
    if x1 == x2 and (y1 + y2) % p == 0:
        return None

    if left == right:
        slope = (3 * x1 * x1 * inverse(2 * y1, p)) % p
    else:
        slope = ((y2 - y1) * inverse(x2 - x1, p)) % p

    x3 = (slope * slope - x1 - x2) % p
    y3 = (slope * (x1 - x3) - y1) % p
    return x3, y3


def point_multiply(scalar):
    point = (challenge.GX, challenge.GY)
    result = None
    while scalar:
        if scalar & 1:
            result = point_add(result, point)
        point = point_add(point, point)
        scalar >>= 1
    return result


def recover_key():
    n = challenge.N
    z_difference = challenge.Z1 - challenge.Z2

    # Equal r values allow either the same nonce or its negation.
    for nonce_sign in (1, -1):
        denominator = challenge.S1 - nonce_sign * challenge.S2
        nonce = (
            z_difference * inverse(denominator, n)
        ) % n
        private_key = (
            (challenge.S1 * nonce - challenge.Z1)
            * inverse(challenge.R, n)
        ) % n

        public_key = point_multiply(private_key)
        expected_public_key = (challenge.QX, challenge.QY)
        if public_key != expected_public_key:
            continue

        second_nonce = (nonce_sign * nonce) % n
        if (
            challenge.S1
            != inverse(nonce, n)
            * (challenge.Z1 + challenge.R * private_key)
            % n
        ):
            continue
        if (
            challenge.S2
            != inverse(second_nonce, n)
            * (challenge.Z2 + challenge.R * private_key)
            % n
        ):
            continue
        if point_multiply(nonce)[0] % n != challenge.R:
            continue

        return nonce, private_key

    raise ValueError("no recovered key matches the supplied public key")


def main():
    nonce, private_key = recover_key()
    flag = challenge.decrypt_flag(private_key)
    if flag is None:
        raise ValueError("key recovered, but the challenge ciphertext did not validate")

    print("Nonce:       0x{:x}".format(nonce))
    print("Private key: 0x{:x}".format(private_key))
    print("Flag:        {}".format(flag))


if __name__ == "__main__":
    main()
