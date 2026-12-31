import hashlib

P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
A = 0
B = 7
GX = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
GY = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141

QX = 0x8cfe9e3af5a9240ab99cf1e70b3b98bd60f5779b197609c8e9a76f849852d48a
QY = 0xa1a071c8eec357f01e10fdc5340548a16dad417f34e88b5e31ca37020e84a179

M1 = "pay alice 100"
M2 = "pay bob 250"
Z1 = 0x4fd0e8ada694a40660c8e8249f444a9e5af14427254b579f419793d6b35f8e18
Z2 = 0xb2b00f02d0d2ec0e866d6aef0bea84148a1b8dea74fbfdc3f626197f31ae33ce

R = 0x8f941f670877c55ba468c2374bf940debe608c645b4b5a37474bf3df19a1ceb9
S1 = 0xadb3410f2101ad107c8aae95842af15441718f8240f6e656db9773712ae0dd80
S2 = 0x2f0e78f67e4ca726eec726d970f1cc53fceac95fcbe85cf7665f27c2d6e3097c

ENCRYPTED_FLAG = bytes.fromhex(
    "9793a523800b3ab644b25da7bc8c7286d2ea5f58c61389f6c168f9b8f951d740"
)


def decrypt_flag(secret):
    key = hashlib.sha256(str(secret).encode()).digest()
    raw = bytes(b ^ key[i % len(key)] for i, b in enumerate(ENCRYPTED_FLAG))
    try:
        flag = raw.decode()
    except UnicodeDecodeError:
        return None
    if flag.startswith("g1ft{") and flag.endswith("}"):
        return flag
    return None


if __name__ == "__main__":
    secret = int(input("> "))
    print(decrypt_flag(secret))
