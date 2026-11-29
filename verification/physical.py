"""Physical-board reconstruction from the primary CRIM rules and printed lookup alone."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement,product
from pathlib import Path


@lru_cache(None)
def transpose(rows):
    if not rows: return ()
    return tuple(sum(length>j for length in rows) for j in range(rows[0]))

def options(rows):
    for k in range(len(rows)):
        yield rows[:k]+rows[k+1:]
    cols=transpose(rows)
    for k in range(len(cols)):
        if k and cols[k]==cols[k-1]:
            continue
        yield transpose(cols[:k]+cols[k+1:])

def mex(xs):
    k=0; xs=set(xs)
    while k in xs:k+=1
    return k

def from_gaps(g):
    return tuple(sum(g[i:]) for i in range(4) if any(g[i:]))

def gaps(board):
    board=board+(0,)*(5-len(board))
    return tuple(board[i]-board[i+1] for i in range(4))

def fold(x):return x if x<4 else 4+x%2

def check():
    rows=(Path(__file__).resolve().parents[1]/"object/nimbers.txt").read_text().splitlines()
    assert len(rows)==36 and all(len(line)==36 and line.isdigit() for line in rows)
    def value(board):
        a,b,c,d=map(fold,gaps(board))
        return int(rows[6*a+b][6*c+d])
    # Compute the actual nimber (never fold a child) on the entire width-28 downset.
    boards=sorted((tuple(i for i in vals[::-1] if i) for vals in combinations_with_replacement(range(29),4)),key=sum)
    exact={}
    for board in boards:
        v=mex(exact[child] for child in options(board))
        assert v==value(board),board
        exact[board]=v
    num=sum(1 for g in product(range(8),repeat=4) if mex(value(q) for q in options(from_gaps(g)))==value(from_gaps(g)))
    assert num==4096
    print(f'All {len(boards)} physical partitions of height at most 4 and width at most 28 agree by unfolded induction.')
    print(f'{num} representative mex equations checked independently; direct values of all 1,296 table cells match.')
    for k in range(5):
        distr=Counter(value(from_gaps(g)) for g in product(range(6),repeat=4) if len(from_gaps(g))==k)
        print(f'{k} rows: {sum(distr.values())} reduced boards; attained nimbers {sorted(distr)}')
    for g in product(range(6),repeat=4):
        for i,k in enumerate(g):
            if k==5:
                h=list(g);h[i]-=2
                a,b=from_gaps(g),from_gaps(h)
                if exact[a]!=exact[b]:
                    print(f'Deleting two columns of height {i+1} at multiplicity 5 can change the value: {a} -> {b}; nimbers {exact[a]} and {exact[b]}.')
                    return
if __name__=='__main__':check()
