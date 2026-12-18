"""AI-val készített külön ellenőrző eszköz a beszélgetésekben megadott válaszokhoz."""
def szoroz(a,b):
    if len(a[0]) != len(b):
        return None
    return [[sum(x*y for x,y in zip(sor,oszlop)) for oszlop in zip(*b)] for sor in a]

A=[[1,2,3],[4,5,6],[7,8,9]]
B=[[1,1,0],[0,1,1],[1,0,1]]
C=[[1,2,1,2],[4,1,-1,-4]]
D=[[0,3],[1,-1],[2,1],[5,2]]
for jel,bal,jobb,valasz in [
    ('a',[[1,2],[4,5],[7,8]],B,None),
    ('b',A,B,[[4,3,5],[10,9,11],[16,15,17]]),
    ('c',B,A,[[5,7,9],[11,13,15],[8,10,12]]),
    ('d',C,D,[[14,6],[-21,2]]),
    ('e',D,C,[[12,3,-3,-12],[-3,1,2,6],[6,5,1,0],[13,12,3,2]])]:
    eredmeny=szoroz(bal,jobb)
    print(jel,eredmeny if eredmeny is not None else 'nem szorozható',eredmeny==valasz)
    assert eredmeny==valasz
helyes=szoroz([[1,2,1],[2,1,3]],[[1,2],[3,1],[2,3]])
elso=[[9,11],[7,14]]
print('ChatGPT – eltérő helyek (sor, oszlop, első válasz, helyes):')
for i,sor in enumerate(helyes):
    for j,x in enumerate(sor):
        if elso[i][j]!=x: print(i+1,j+1,elso[i][j],x)
