"""Exact normal-play CRIM nimber for zero to four rows, of unbounded length."""
from pathlib import Path
import sys

def digits(path):
    lines=path.read_text().splitlines()
    if len(lines)!=36 or any(len(line)!=36 or set(line)-set('012345678') for line in lines):
        raise ValueError('The table must be 36 lines of 36 values.')
    return ''.join(lines)

def fold(x):
    return x if x<4 else 4+(x%2)

def evaluate(rows,table):
    if len(rows)>4 or any(x<1 for x in rows) or any(a<b for a,b in zip(rows,rows[1:])):
        raise ValueError('Give up to four positive row lengths in nonincreasing order.')
    padded=tuple(rows)+(0,)*(5-len(rows))
    index=0
    for i in range(4):
        index=6*index+fold(padded[i]-padded[i+1])
    return int(table[index])

if __name__=='__main__':
    path=Path(__file__).resolve().parents[1]/'object/nimbers.txt'
    try:
        print(evaluate([int(s) for s in sys.argv[1:]],digits(path)))
    except ValueError as e:
        raise SystemExit(str(e))
