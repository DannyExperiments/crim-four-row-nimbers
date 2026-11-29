# Two columns, two different uses of deletion

On the board (9,8,2,1), six columns have height two. Removing column 8 is a legal move to (8,7,2,1). The nimber changes from 3 to 0. Removing column 7 as well leads to (7,6,2,1), whose nimber returns to 3. Only the first and last boards are identified by the two-column reduction theorem. Two players alternate on the actual path of legal moves.

The coordinatewise gap counts of the endpoint boards are (1,6,1,1) and (1,4,1,1). Both fold to (1,4,1,1), so they have the same printed table index, zero-based row 10 and column 7. The one-move child folds to (1,5,1,1), at row 11 and column 7.

The guide's arithmetic is checked by independently evaluating mex on actual legal row and column deletions below these three diagrams. Open `explore.html` locally to rotate the diagram or move between steps. The still `column-reduction.png` puts the option and reduction side by side. To rebuild the illustrations, run `python3 make_guide.py --font PATH_TO_FONT.ttf` with Pillow installed.
