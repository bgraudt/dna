BIT_TO_BASE = {
    "00": "A",
    "01": "C",
    "10": "G",
    "11": "T",
}

BASE_TO_BIT = {
    base: bits
    for bits, base in BIT_TO_BASE.items()
}

def bits_to_dna(bits: str) -> str:
    if len(bits) % 2 != 0:
        raise ValueError("bits must be even.")

    if any(bit not in '01' for bit in bits):
        raise ValueError("bits must be a binary string.")

    return ''.join(
        BIT_TO_BASE[bits[i:i + 2]]
        for i in range(0, len(bits), 2)
    )

def dna_to_bits(sequence: str) -> str:
    sequence = sequence.upper()
    
    if any(base not in BASE_TO_BIT for base in sequence):
        raise ValueError("sequence must be a DNA string.")

    return ''.join(
        BASE_TO_BIT[base]
        for base in sequence
    )
