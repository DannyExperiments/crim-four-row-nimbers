# Claims and evidence

| Claim | Status | Evidence |
|---|---|---|
| Exact normal-play Grundy value for every partition with at most four rows, or at most four columns by transposition | Proved (internally reviewed) by finite certificate and universal lifting | [Complete proof](paper/main.pdf) and [1,296-digit lookup](object/nimbers.txt) |
| 4,096 auxiliary representative mex equations | Exact finite verification | [Certificate replay](verification/verify.py), [independent physical deletion replay](verification/physical.py) |
| All digits agree with non-folded recursion on a larger width-bounded downset | Computational corroboration | [35,960-board exact output](receipts/physical.txt) |
| Bound, parity, positive/zero, predecessor, merge and pair-removal identities | Partial Lean formalization for all natural gaps | [Lean development](formalization/Fold.lean) |
| Unbounded-width classification for five or more rows extending beyond four columns | Open in this paper | Original question asks about “few parts” without specifying a cutoff. [Question 2](https://arxiv.org/pdf/2606.16828v1#page=18) |
