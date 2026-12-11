from dna.mapping import dna_to_bits


def decode_bytes(sequence: str) -> bytes:
    bits = dna_to_bits(sequence)

    if len(bits) % 8 != 0:
        raise ValueError(
            "dna sequence doesn't represent whole bytes"
        )

    return bytes(
        int(bits[i:i + 8], 2)
        for i in range(0, len(bits), 8)
    )