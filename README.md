# DNA Sequence Analyzer

A small Python command-line tool that counts A, C, G and T and calculates GC content. It accepts lowercase letters and skips whitespace. No packages to install.

```text
python sequence_analyzer.py ACGTGG
Length: 6 bases
A: 1  C: 1  G: 3  T: 1
GC content: 66.7%
```

The example uses a made-up sequence. Input must contain only A, C, G and T.

## Read a FASTA file

```text
python sequence_analyzer.py --fasta sample.fasta
Length: 6 bases
A: 1  C: 1  G: 3  T: 1
GC content: 66.7%
```

Use one record per file. The first nonblank line starts with `>` and names the record. The script joins the sequence lines below it and runs the same analysis as it does for pasted text. The included sample is made up.

## Run the tests

```sh
python -m unittest -v
```
