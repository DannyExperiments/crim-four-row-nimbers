"""Render a legal CRIM move alongside a separate parity reduction."""
import argparse
from functools import lru_cache
import json
from math import sin,cos,pi
from pathlib import Path
ROOT=Path(__file__).resolve().parent
ORIGINAL=(9,8,2,1)

def erase_column(rows,j):
    assert 1<=j<=rows[0]
    return tuple(k for length in rows if (k:=length-int(length>=j))>0)

@lru_cache(None)
def sg(rows):
    opts=set()
    for j in range(len(rows)):
        opts.add(sg(rows[:j]+rows[j+1:]))
    for j in range(1,1+(rows[0] if rows else 0)):
        opts.add(sg(erase_column(rows,j)))
    value=0
    while value in opts:value+=1
    return value

def gaps(rows):
    a=rows+(0,)*(5-len(rows))
    return [a[i]-a[i+1] for i in range(4)]
def record(board,title,desc,mark,mode):
    g=gaps(board); a,b,c,d=[i if i<4 else 4+i%2 for i in g]
    return dict(rows=list(board),title=title,description=desc,mark=list(mark),mode=mode,
                nimber=sg(board),gap=g,lookup=[6*a+b,6*c+d])
def scenes():
    one=erase_column(ORIGINAL,8);two=erase_column(one,7)
    assert one==(8,7,2,1) and two==(7,6,2,1)
    assert gaps(ORIGINAL)==[1,6,1,1] and gaps(two)==[1,4,1,1]
    assert [sg(q) for q in (ORIGINAL,one,two)]==[3,0,3]
    return [
        record(ORIGINAL,"Six columns share height two",["Each square is one cell.","Amber columns all have two cells."],range(3,9),"Original board"),
        record(ORIGINAL,"Choose a single legal move",["Delete column 8, shown in amber.","The remaining columns close the gap."],[8],"Legal move"),
        record(one,"The one-column child has value zero",["Now five columns have height two.","This child is a losing position."],[],"After one column"),
        record(ORIGINAL,"Return to the original board",["For table lookup, erase two equal-height","columns when at least six are present."],[7,8],"Value reduction"),
        record(two,"The reduced board has value three",["Both endpoints use the same lookup entry.","This is a value identity across two deletions."],[],"After two columns")]
def board_label(rows):return "("+", ".join(map(str,rows))+")"
def board_draw(d,rows,mark,cx,cy,cell,angle,faceheight=8):
    n=rows[0]; m=len(rows)
    def project(x,y,z):
        x-=n/2;y-=m/2
        return cx+cell*(x*cos(angle)-y*sin(angle)),cy+cell*.60*(x*sin(angle)+y*cos(angle))-z
    cells=sorted(((j,i) for i,w in enumerate(rows) for j in range(w)),
                 key=lambda p:p[0]*sin(angle)+p[1]*cos(angle))
    for j,i in cells:
        p=[(j+.035,i+.035),(j+.965,i+.035),(j+.965,i+.965),(j+.035,i+.965)]
        up=[project(x,y,faceheight) for x,y in p];floor=[project(x,y,0) for x,y in p]
        top,s1,s2=("#dca754","#ac762c","#bb893d") if j+1 in mark else ("#5b9a8c","#31665f","#418071")
        d.polygon([up[1],up[2],floor[2],floor[1]],fill=s1)
        d.polygon([up[2],up[3],floor[3],floor[2]],fill=s2)
        d.polygon(up,fill=top)
def render(step,phase,font):
    from PIL import Image,ImageDraw,ImageFont
    s=scenes()[step];im=Image.new("RGB",(960,505),"#fbf8ee");d=ImageDraw.Draw(im)
    def txt(x,y,label,size,col="#213f46"):
        d.text((x,y),label,font=ImageFont.truetype(font,size),fill=col)
    txt(35,15,"CRIM: deleting columns and reading the nimber",33)
    txt(36,67,s["title"],24,"#147568")
    d.rounded_rectangle((26,111,470,353),14,fill="#eff0e5")
    board_draw(d,s["rows"],s["mark"],249,232,43,.39+.13*sin(phase))
    txt(493,125,s["mode"],22,"#986821")
    txt(493,177,"Rows  "+board_label(s["rows"]),26)
    txt(493,226,"Nimber  "+str(s["nimber"]),26,"#147568")
    for j,line in enumerate(s["description"]):txt(493,283+j*32,line,18)
    txt(34,378,"Column counts by height:  "+", ".join(map(str,s['gap'])),20)
    a,b=s["lookup"];txt(34,419,f"Folded table lookup: row {a}, column {b} (zero-based).",18,"#496163")
    for k in range(5):d.rounded_rectangle((35+37*k,465,64+37*k,471),2,fill="#16776a" if k==step else "#c3d5c9")
    return im
def print_figure(font):
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new("RGB",(1500,640),"white");d=ImageDraw.Draw(im); ink='#1b3239'
    def txt(x,y,t,k,color=ink):d.text((x,y),t,font=ImageFont.truetype(font,k),fill=color)
    txt(52,26,'A legal option and a value-preserving reduction',46)
    cases=[(ORIGINAL,[7,8],"Original","Six columns of height two"),(erase_column(ORIGINAL,8),[],"Delete one column","A legal option"),(erase_column(erase_column(ORIGINAL,8),7),[],"Delete two columns","Two deletions, same value")]
    for i,(board,mark,title,detail) in enumerate(cases):
        base=45+490*i
        if i:d.line([(base-16,122),(base-16,564)],fill="#cbd6ca",width=2)
        txt(base,130,title,31);txt(base,181,detail,23,"#446163")
        board_draw(d,board,mark,base+213,342,44,.39)
        txt(base,463,"Rows  "+board_label(board),26)
        txt(base,520,"Nimber  "+str(sg(board)),30,"#147568")
    txt(48,591,"Amber marks the two height-two columns erased between the first and last diagrams.",23)
    return im
def main():
    from PIL import Image
    p=argparse.ArgumentParser();p.add_argument('--font',required=True);args=p.parse_args()
    s=scenes(); frames=[render(i//14,2*pi*i/70,args.font) for i in range(70)]
    frames[0].save(ROOT/"guide.gif",save_all=True,append_images=frames[1:],duration=200,loop=0,optimize=True)
    print_figure(args.font).save(ROOT/"column-reduction.png",optimize=True)
    (ROOT/"explore.html").write_text((ROOT/"viewer-template.html").read_text().replace("/*DATA*/null",json.dumps(s)))
if __name__=="__main__":main()
