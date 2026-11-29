"""Read Table 1 from the printable LaTeX and compare its row order and contents."""
import re
from pathlib import Path
root=Path(__file__).resolve().parents[1]
source=(root/'paper/main.tex').read_text()
rows=(root/'object/nimbers.txt').read_text().splitlines()
matches=re.findall(r'^([0-9]+) & \$([0-5]{36})\$ & ([0-9]+) & \$([0-5]{36})\$',source,re.MULTILINE)
assert len(matches)==18
for i,(a,left,b,right) in enumerate(matches):
    assert int(a)==i and int(b)==i+18
    assert left==rows[i] and right==rows[i+18]
print('All 1,296 manuscript digits agree with the machine-readable table.')
