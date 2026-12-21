"""Summarize a DNA sequence made of A, C, G and T."""

import argparse
from pathlib import Path


def analyze(sequence):
    sequence = "".join(sequence.split()).upper()
    if not sequence:
        raise ValueError("Enter at least one DNA base.")
    invalid = set(sequence) - set("ACGT")
    if invalid:
        raise ValueError("Use only A, C, G and T.")
    counts = {base: sequence.count(base) for base in "ACGT"}
    gc_percent = 100 * (counts["G"] + counts["C"]) / len(sequence)
    return len(sequence), counts, gc_percent


def read_fasta(path):
    """Read one FASTA record and join its sequence lines."""
    lines = []
    header_seen = False

    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith(">"):
            if header_seen:
                raise ValueError("Use a FASTA file with one sequence.")
            header_seen = True
        elif not header_seen:
            raise ValueError("A FASTA file must start with a > header.")
        else:
            lines.append(line)

    if not header_seen:
        raise ValueError("A FASTA file must start with a > header.")
    return "".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Count DNA bases and calculate GC content.")
    parser.add_argument("sequence", nargs="?", help="A DNA sequence using only A, C, G and T")
    parser.add_argument("--fasta", metavar="FILE", help="A FASTA file with one DNA sequence")
    args = parser.parse_args()
    if (args.sequence is None) == (args.fasta is None):
        parser.error("Provide either a DNA sequence or --fasta FILE.")

    try:
        sequence = read_fasta(args.fasta) if args.fasta else args.sequence
        length, counts, gc_percent = analyze(sequence)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    print(f"Length: {length} bases")
    print("  ".join(f"{base}: {count}" for base, count in counts.items()))
    print(f"GC content: {gc_percent:.1f}%")


if __name__ == "__main__":
    main()
