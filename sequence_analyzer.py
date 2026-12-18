"""Summarize a plain DNA sequence made of A, C, G and T."""

import argparse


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


def main():
    parser = argparse.ArgumentParser(description="Count DNA bases and calculate GC content.")
    parser.add_argument("sequence", help="A DNA sequence using only A, C, G and T")
    args = parser.parse_args()
    try:
        length, counts, gc_percent = analyze(args.sequence)
    except ValueError as error:
        parser.error(str(error))

    print(f"Length: {length} bases")
    print("  ".join(f"{base}: {count}" for base, count in counts.items()))
    print(f"GC content: {gc_percent:.1f}%")


if __name__ == "__main__":
    main()
