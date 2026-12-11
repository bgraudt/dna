import argparse
from pathlib import Path
from dna.container import encode_file, decode_file


def main():
    parser = argparse.ArgumentParser(
        prog="dna",
        description="molecular data storage",
    )

    commands = parser.add_subparsers(
        dest="command",
        required=True,
    )

    encode_parser = commands.add_parser("encode")
    encode_parser.add_argument("input", type=Path)
    encode_parser.add_argument("-o", "--output", type=Path)

    decode_parser = commands.add_parser("decode")
    decode_parser.add_argument("input", type=Path)
    decode_parser.add_argument("-o", "--output", type=Path)

    args = parser.parse_args()

    if args.command == "encode":
        output = args.output or args.input.with_suffix(".dna")
        encode_file(args.input, output)
        print(f"Encoded: {output}")

    elif args.command == "decode":
        output = args.output or args.input.with_suffix(".restored")
        decode_file(args.input, output)
        print(f"Decoded: {output}")


if __name__ == "__main__":
    main()