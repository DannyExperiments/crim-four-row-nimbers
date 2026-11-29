# Partial Lean verification

The development uses Lean 4.30.0 and its standard library. It proves the nonnegative scalar fold identities needed to transport the values of column and row moves under the auxiliary representative. The manuscript establishes the interpretation of these moves and the finite verifier checks the table.

    lean -DwarningAsError=true Fold.lean

[Full scope](SCOPE.md) · [Recorded axiom dependencies](../receipts/lean-axioms.txt)
