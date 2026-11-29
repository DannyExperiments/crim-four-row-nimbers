# Auxiliary gap folding in Lean

Lean 4.30.0, with only its standard library, verifies ten public lemmas for every natural gap value. The table digit t(n) fixes values below 4 and otherwise returns 4 + n mod 2. The auxiliary representative u(n) fixes values below 6 and otherwise returns 6 + n mod 2. The proof establishes t(n) ≤ 5, u(n) ≤ 7, preservation of zero, one and positivity, and t(u(n)) = t(n). It proves both the predecessor equality and preservation of legal positive predecessors, the equality t(u(m)+u(n)) = t(m+n) for a merged row gap, and t(n−2) = t(n) when n ≥ 6.

The predecessor equality also holds at zero because subtraction in Lean natural numbers truncates at zero; legal_column_step explicitly requires positive gap and keeps the move legal. The development proves the unbounded scalar identities used in the lifting argument. Representing diagrams and game moves as gap vectors, the printed table and its mex checks, and the final structural induction are separate.

The fresh check ran with the two source files copied to a new temporary directory, warnings treated as errors. Run `lean -DwarningAsError=true Fold.lean` with the pinned toolchain. The axiom report lists only standard Lean axioms. [Source](Fold.lean) · [Fresh kernel output](../receipts/lean-axioms.txt)
