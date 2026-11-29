"""Verify complete mex closure for all symbolic move signatures."""
import itertools
import sys
from pathlib import Path
from collections import Counter
from .crim import digits,evaluate

def board(gaps):
    return tuple(k for i in range(4) if (k:=sum(gaps[i:]))>0)
def legal(rows):
    for i in range(len(rows)):
        yield rows[:i]+rows[i+1:]
    for j in range(1,max(rows,default=0)+1):
        shortened=tuple(n-int(n>=j) for n in rows)
        yield tuple(n for n in shortened if n)
def verify(path):
    t=digits(path)
    hist=Counter()
    for v in itertools.product(range(8),repeat=4):
        rows=board(v)
        options={evaluate(q,t) for q in legal(rows)}
        expected=next(n for n in range(len(options)+1) if n not in options)
        value=evaluate(rows,t)
        if expected!=value:
            raise ValueError(f'{rows}: mex {expected} vs lookup {value}')
        hist[value]+=1
    print('All 4096 move signatures satisfy mex, including the empty board.')
    print('Lifted-signature nimber counts:',dict(sorted(hist.items())))
    print('PASS')

if __name__=='__main__':
    verify(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'object/nimbers.txt')
