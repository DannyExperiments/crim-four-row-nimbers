# Reproduce the lookup

All commands run from the repository root with Python 3 and its standard library.

    python3 -IB verification/crim.py 6 5 5 2
    python3 -B -m verification.verify
    python3 -IB verification/physical.py
    python3 -IB verification/paper_table.py

The first is an individual query. The second verifies mex on every one of the 4,096 auxiliary signatures by literal physical deletion. The third independently computes true Grundy values on the entire height-four, width-28 downset and separately checks the representative equations by conjugating for column moves. The fourth compares every printed LaTeX table digit to the checked text table. [Signature receipt](receipts/signatures.txt) · [Unfolded replay](receipts/physical.txt)

With pinned Lean installed, change to formalization/ and run `lean -DwarningAsError=true Fold.lean`. The scope is ten scalar lemmas on arbitrary natural gap multiplicities. [Formal scope](formalization/SCOPE.md) · [Axiom report](receipts/lean-axioms.txt) · [Manuscript build](paper/BUILD.md)
