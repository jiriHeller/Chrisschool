import json
H=15
class L:
    def __init__(s,w): s.w=w; s.g=[['.']*w for _ in range(H)]
    def put(s,x,y,c):
        if 0<=x<s.w and 0<=y<H: s.g[y][x]=c
    def ground(s,x0,x1,top=13):
        for x in range(x0,x1):
            for y in range(H):
                s.g[y][x]='#' if y>=top else ('.' if s.g[y][x]=='#' else s.g[y][x])
    def gap(s,x0,x1):
        for x in range(x0,x1):
            for y in range(13,H): s.g[y][x]='.'
    def col(s,x,top,bot=15,c='#'):
        for y in range(top,bot): s.put(x,y,c)
    def plat(s,x0,x1,y,c='='):
        for x in range(x0,x1): s.put(x,y,c)
    def row(s,x0,x1,y,c='c'):
        for x in range(x0,x1): s.put(x,y,c)
    def arc(s,x0,n,y,h=3):
        for i in range(n):
            t=i/(n-1) if n>1 else .5; s.put(x0+i,y-round(4*h*t*(1-t)),'c')
    def stairs(s,x0,n,top=13,up=True):
        for i in range(n):
            hh=i+1 if up else n-i
            for y in range(top-hh,top): s.put(x0+i,y,'#')
    def chimney(s,xl,xr,top):
        s.col(xl,top-1,13); s.col(xr,top,11); s.plat(xl+1,xr,top,'=')
        for y in range(top+2,11,2): s.row(xl+1,xr,y,'c')
        s.put((xl+xr)//2,top-1,'G')
    def out(s): return [''.join(r) for r in s.g]

# ===== 1. Louka – učí: běh, skok, houba, klouzání pláštěm
a=L(210); a.ground(0,210)
a.put(3,12,'P')
a.row(8,12,11); a.put(15,9,'?'); a.put(16,9,'B'); a.put(17,9,'?')
a.put(22,12,'e'); a.stairs(27,3); a.arc(30,6,9,3); a.gap(31,35)
a.put(38,12,'M'); a.plat(40,46,6); a.row(40,46,5); a.put(44,5,'G')      # houba nahoru k mrkvím a kleci
a.put(50,12,'e'); a.put(55,12,'s'); a.put(58,9,'?'); a.put(59,9,'?')
a.gap(63,70); a.plat(62,64,10); a.arc(63,7,9,3); a.put(70,12,'K')      # dlouhá díra – klouzání
a.stairs(74,4); a.gap(78,86); a.row(79,86,7)                            # skok ze schodů a plachtění
a.put(90,12,'e'); a.put(94,12,'^'); a.put(95,12,'^'); a.plat(93,97,9); a.row(93,97,8)
a.put(100,12,'M'); a.plat(102,107,4); a.put(105,3,'G'); a.row(102,105,3)
a.put(108,12,'s'); a.put(112,12,'e'); a.put(116,12,'K')
a.gap(120,126); a.put(121,8,'H'); a.row(121,126,6)                     # pohyblivá plošina
a.put(130,12,'e'); a.put(133,12,'e'); a.put(136,9,'?'); a.put(137,9,'B'); a.put(138,9,'?')
a.stairs(142,5); a.gap(147,154); a.arc(147,8,7,3)
a.put(158,12,'a'); a.put(160,7,'a'); a.plat(164,170,9); a.row(164,170,8)
a.put(172,12,'s'); a.put(176,12,'M'); a.plat(178,182,5); a.put(180,4,'G')
a.row(184,190,11); a.put(195,12,'F')

# ===== 2. Les – odraz od zdi, padající plošiny, včely
b=L(230); b.ground(0,230)
b.put(3,12,'P'); b.row(7,11,11); b.put(14,12,'e')
b.gap(19,24); b.put(19,9,'C'); b.put(20,9,'C'); b.put(22,9,'C'); b.put(23,9,'C'); b.row(19,24,8)
b.put(28,9,'?'); b.put(29,9,'?'); b.put(33,7,'a'); b.put(37,12,'e')
# komín pro odraz od zdi
b.chimney(42,46,4)
b.put(50,12,'K'); b.gap(54,62); b.put(55,9,'H'); b.put(59,7,'a'); b.row(55,61,7)
b.put(66,12,'s'); b.put(69,12,'e'); b.put(72,12,'M'); b.plat(74,80,5); b.row(74,80,4)
b.gap(82,90); b.put(82,10,'C'); b.put(83,10,'C'); b.put(85,8,'C'); b.put(86,8,'C'); b.put(88,10,'C'); b.put(89,10,'C'); b.row(82,90,7)
b.put(94,12,'K'); b.chimney(98,102,5)
b.put(106,12,'e'); b.put(109,8,'a'); b.put(112,12,'^'); b.put(113,12,'^'); b.put(114,12,'^'); b.plat(111,116,9); b.row(111,116,8)
b.gap(120,130); b.put(121,10,'V'); b.put(126,8,'H'); b.row(122,130,5)
b.put(134,12,'K'); b.put(138,12,'s'); b.put(141,12,'e'); b.put(144,7,'a'); b.put(147,9,'?'); b.put(148,9,'?'); b.put(149,9,'?')
b.stairs(153,5); b.gap(158,166); b.arc(158,9,7,3); b.put(170,12,'e'); b.put(173,12,'e')
b.put(177,12,'M'); b.plat(179,184,4); b.put(182,3,'G'); b.row(179,182,3)
b.gap(187,195); b.put(187,10,'C'); b.put(188,10,'C'); b.put(191,9,'C'); b.put(192,9,'C'); b.row(187,195,7)
b.put(198,6,'a'); b.put(202,12,'s'); b.row(205,212,11); b.put(216,12,'F')

# ===== 3. Jeskyně – všechno dohromady, víc bodáků a včel
c=L(250); c.ground(0,250)
for x in range(250): c.put(x,0,'#')
c.put(3,12,'P'); c.row(6,10,11); c.put(12,12,'e'); c.put(16,12,'^'); c.put(17,12,'^'); c.plat(15,19,9); c.row(15,19,8)
c.gap(22,28); c.put(22,9,'C'); c.put(23,9,'C'); c.put(26,9,'C'); c.put(27,9,'C'); c.row(22,28,8)
c.put(31,12,'e'); c.put(34,7,'a'); c.put(37,12,'s'); c.put(40,9,'?'); c.put(41,9,'?')
c.chimney(45,49,4)
c.put(52,12,'K'); c.gap(56,66); c.put(57,9,'H'); c.put(62,7,'V'); c.row(57,66,6); c.put(60,4,'a')
c.put(69,12,'e'); c.put(72,12,'e'); c.put(75,12,'^'); c.put(76,12,'^'); c.put(77,12,'^'); c.put(74,12,'M'); c.plat(78,83,6); c.row(78,83,5)
c.put(86,12,'s'); c.put(89,8,'a'); c.put(92,12,'K')
c.gap(96,108); c.put(96,10,'C'); c.put(97,10,'C'); c.put(100,8,'C'); c.put(101,8,'C'); c.put(104,6,'C'); c.put(105,6,'C'); c.row(96,108,5); c.put(102,3,'G')
c.put(111,12,'e'); c.put(114,12,'e'); c.put(117,7,'a'); c.put(120,9,'?'); c.put(121,9,'?'); c.put(122,9,'?')
c.chimney(126,130,4); c.put(128,3,'c')
c.put(134,12,'K'); c.gap(138,150); c.put(139,10,'V'); c.put(144,8,'H'); c.put(148,6,'a'); c.row(140,150,5)
c.put(153,12,'s'); c.put(156,12,'^'); c.put(157,12,'^'); c.put(158,12,'^'); c.put(159,12,'^'); c.plat(155,161,9); c.row(155,161,8)
c.put(164,12,'e'); c.put(167,12,'e'); c.put(170,7,'a'); c.put(174,12,'K')
c.put(178,12,'M'); c.plat(180,186,4); c.put(184,3,'G'); c.row(180,184,3)
c.gap(188,200); c.arc(188,6,8,3); c.put(194,9,'C'); c.put(195,9,'C'); c.row(196,200,7)
c.put(204,12,'e'); c.put(207,8,'a'); c.put(210,12,'s'); c.put(213,12,'e'); c.stairs(217,5); c.arc(222,8,7,3); c.gap(222,229)
c.row(232,240,11); c.put(244,12,'F')

LV=[{"n":"Louka","th":"meadow","map":a.out()},{"n":"Les","th":"forest","map":b.out()},{"n":"Jeskyně","th":"cave","map":c.out()}]
open('/tmp/g/levels2.json','w').write(json.dumps(LV))
for l in LV:
    m=''.join(l['map']); print(l['n'],len(l['map'][0]),'c',m.count('c'),'G',m.count('G'),'K',m.count('K'))
    print('\n'.join(r[:120] for r in l['map'])); print()
