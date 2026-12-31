key = b"r3d_h3rr1ng"

ciphertext = bytes([
    0xcc, 0x15, 0x60, 0x51, 0x00, 0x10, 0x0f, 0x5c,
    0x5e, 0x10, 0xe2, 0x90, 0x20, 0xb6, 0x34, 0xed,
    0x70, 0x47, 0xee, 0x97, 0x2c, 0xa5, 0x02, 0x07,
    0xbc, 0xc2, 0xa0, 0xb6, 0xfd,
])

# Initialize the permutation.
state = list(range(256))

# Key-scheduling step.
j = 0
for i in range(256):
    j = (j + state[i] + key[i % len(key)]) & 0xff
    state[i], state[j] = state[j], state[i]

# Generate the keystream and XOR it with the ciphertext.
i = 0
j = 0
plaintext = bytearray()

for byte in ciphertext:
    i = (i + 1) & 0xff
    j = (j + state[i]) & 0xff
    state[i], state[j] = state[j], state[i]

    stream_byte = state[(state[i] + state[j]) & 0xff]
    plaintext.append(byte ^ stream_byte)

print(plaintext.decode())
