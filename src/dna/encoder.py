from dna.mapping import bits_to_dna

def encode_bytes(data: bytes) -> str:
    bits = "".join(
        format(byte, "08b")
        for byte in data
    )
    return bits_to_dna(bits)