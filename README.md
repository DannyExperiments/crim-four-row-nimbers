# Exact normal-play CRIM nimbers for partitions with at most four rows

[![Repository verification](https://github.com/DannyExperiments/crim-four-row-nimbers/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/crim-four-row-nimbers/actions/workflows/verify.yml)
[![Exact nimber table replay](https://github.com/DannyExperiments/crim-four-row-nimbers/actions/workflows/diagnostics.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/crim-four-row-nimbers/actions/workflows/diagnostics.yml)
[![Partial Lean verification](https://github.com/DannyExperiments/crim-four-row-nimbers/actions/workflows/lean.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/crim-four-row-nimbers/actions/workflows/lean.yml)
[![PDF build](https://github.com/DannyExperiments/crim-four-row-nimbers/actions/workflows/pdf.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/crim-four-row-nimbers/actions/workflows/pdf.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24641853.svg)](https://doi.org/10.5281/zenodo.24641853)

In Column-Row Impartial Merge, each move removes one entire row or column from a partition diagram. Can we read its exact normal-play Grundy value directly, even if its rows have millions of cells?

**For every position with at most four rows, four differences and a 1,296-entry table give the answer.** Count the columns of each height. A count under four stays unchanged; a higher count reduces to four or five according to parity. The four resulting digits name the table entry. This also covers positions of width at most four by transposition. [Paper with printed lookup (PDF)](paper/main.pdf) · [TeX source](paper/main.tex) · [Full proof](proof/PROOF.md) · [Machine-readable lookup](object/nimbers.txt) · [Original Question 2](https://arxiv.org/pdf/2606.16828v1#page=18)

## Explore the proof in 3D

![Three stages of column deletion, showing why the first and last nimbers agree.](figures/guide.gif)

Start at rows (9,8,2,1). Deleting one column of height two changes the value from 3 to 0. Deleting a second changes it back to 3. The theorem explains when that two-column operation preserves a value. Only the single deletions are legal moves. [Illustrated guide](figures/README.md) · [Offline viewer](figures/explore.html)

## Try a position

Run `python3 -IB verification/crim.py 6 5 5 2`. The answer is **5**. The four column counts are 1, 0, 3 and 2, so the digits select row 6 and column 20 using zero-based indexing. With no arguments, the lookup gives 0 for the empty board. [Reproducibility](REPRODUCIBILITY.md)

## Why a finite computation proves an unbounded result

The table uses six possible inputs for each gap. To check all possible moves, the proof uses a second reduction with eight possible inputs per gap. This keeps enough information to make either a one-column decrement or a two-gap merge agree after reduction. Every unbounded board therefore has the same proposed value and the same set of proposed follower values as one of 4,096 representatives. The minimal excluded value was checked at each representative. Induction on board area then proves the exact lookup for arbitrary widths. [Proof](proof/PROOF.md) · [Independent mathematical review](audits/MATHEMATICS.md)

Earlier computations already cover every finite entry in the printed table, and earlier theorems determine losing positions in larger families. The contribution here is the preservation of **all** normal-play values under the finer reduction through four rows. The exact general nimber for positions exceeding both four rows and four columns remains outside this theorem. Internally reviewed, not peer reviewed. [Prior work](audits/PRIORITY.md) · [Verification scope](CLAIMS_EVIDENCE_MATRIX.md) · [AI disclosure](AI_DISCLOSURE.md)
