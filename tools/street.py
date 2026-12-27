"""Drawing code and the street page template for SQL Dex Arcade.

build_site.py runs this file and turns `main` into index.html. Edit the cards, the shops
("Opening next on the street") and the street drawing here.
The street on the page is street_tile() twice side by side (an endless loop) with the walking packet over it; street() is still the old 1280-wide picture, used for the share image.
"""
import json
ART={'lm':'lock-manager/','le':'lock-escalation/','lp':'purge/','bd':'blocking/','il':'isolation-levels/'}  # card links: each game's folder
R=lambda x,y,w,h,f,r=0:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"></rect>'
P=lambda d,f:f'<path d="{d}" fill="{f}"></path>'
L=lambda d,c,w:f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"></path>'
C=lambda x,y,r,f:f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"></circle>'
T=lambda x,y,s,f,t:f'<text x="{x}" y="{y}" font-size="{s}" font-weight="700" text-anchor="middle" fill="{f}">{t}</text>'
def person(x,y,k,top,dark,skin,shade,hair,chef=0,flip=1):
    s=f'<g transform="translate({x} {y}) scale({k*flip} {k})">'
    s+=R(-22,128,17,50,'#2d3440')+R(5,128,17,50,'#2d3440')+R(4,174,25,9,'#0f131a',4)+R(-23,174,25,9,'#0f131a',4)
    s+=P('M-35 134L-31 58Q-28 33 0 33Q28 33 31 58L35 134Z',top)+P('M35 134L31 58Q29 40 16 35Q21 80 17 134Z',dark)
    if chef: s+=''.join(C(-8,q,2.8,'#9aa3a8')+C(7,q,2.8,'#9aa3a8') for q in (62,82,102))
    else: s+=P('M-20 134L-18 72H18L20 134Z','#f7f3ea')+L('M-16 72L-10 38M16 72L10 38','#f7f3ea',5)
    s+=R(-9,22,18,18,shade,5)+f'<ellipse cx="0" cy="0" rx="27" ry="29" fill="{skin}"></ellipse><ellipse cx="-25" cy="3" rx="6" ry="8" fill="{shade}"></ellipse>'
    if chef: s+=P('M-17 35L17 35L8 47L0 42L-8 47Z','#c8371e')
    s+=P('M-28 2Q-31 -32 2 -32Q31 -30 27 -6Q12 -10 2 -19Q-6 -9 -19 -8L-21 4Z',hair)
    if chef: s+=C(-20,-46,15,'#fff')+C(19,-46,15,'#e6eaeb')+C(0,-53,18,'#fff')+R(-26,-42,52,23,'#fff',3)
    else: s+=C(-20,-30,12,hair)
    s+=C(6,1,3.3,'#1d1a18')+C(19,1,3.3,'#1d1a18')+L('M4 15Q12 22 19 14','#7c2d20',3)
    s+=L('M18 56L43 47L49 25',dark,15)+C(50,15,8.5,skin)+L('M50 12L64 -14','#dfe5e8',5)+f'<ellipse cx="67" cy="-20" rx="7" ry="9" fill="#dfe5e8"></ellipse></g>'
    return s
def office(x,w,h):
    y=316-h
    s='<a href="blocking/" tabindex="-1" aria-label="The Detective\'s office: play Blocking">'+R(x,y,w,h,'#6a5384')+R(x-8,y-10,w+16,14,'#4c3b61',2)
    s+=R(x+10,y+14,w-20,34,'#121a30',4)+T(x+w/2,y+38,19,'#ffe27a','Detective')
    s+=R(x+12,y+92,40,316-y-92,'#f3e3c3',3)+R(x+17,y+97,30,316-y-97,'#3f2c52')+C(x+41,y+160,3,'#ffe27a')
    s+=R(x+12,y+62,46,22,'#23724a',4)+T(x+35,y+78,15,'#fff','Open')
    bx,by,bw,bh=x+62,y+60,w-74,88
    s+=R(bx,by,bw,bh,'#f3e3c3',3)+R(bx+5,by+5,bw-10,bh-10,'#c8955c')
    s+=L(f'M{bx+18} {by+40}Q{bx+bw/2} {by+56} {bx+bw-18} {by+40}','#b3121f',2.5)
    for i,cx in enumerate((bx+18,bx+bw/2,bx+bw-18)):
        s+=R(cx-10,by+24+(i%2)*6,20,24,'#fbf8f1',2)+C(cx,by+24+(i%2)*6,2.5,'#c8371e')
    s+=C(bx+bw-22,by+bh-22,9,'none').replace('fill="none"','fill="none" stroke="#141210" stroke-width="3"')+L(f'M{bx+bw-15} {by+bh-15}L{bx+bw-8} {by+bh-8}','#141210',3.5)
    return s+'</a>'
def shop(x,w,h,wall,roof,name,lines):
    y=316-h; s=R(x,y,w,h,wall)+R(x-8,y-10,w+16,14,roof,2)
    sh=26*len(lines)+10
    s+=R(x+12,y+16,w-24,sh,'#121a30',4)+''.join(T(x+w/2,y+16+25+i*25,20,'#c9d2ea',t) for i,t in enumerate(lines))
    top=y+16+sh+14
    s+=R(x+16,top,w-32,316-top,'#121a30')
    yy=top+4
    while yy<312: s+=R(x+20,yy,w-40,8,'#4d5b80',1); yy+=12
    return s
H=lambda k:'{{t.'+k+'}}'
KEYS=['sky','stars','cloud','sunM','sunD','sunE','sunN','glow','glowop','lamp']
PAL={
 'morning':dict(label='Morning',sky='#f9dcbc',ink='#141210',soft='#5b4632',brand='#141210',btnBg='#141210',btnInk='#ffe27a',stars=0,cloud=.85,sunM=1,sunD=0,sunE=0,sunN=0,glow='#ffd9a0',glowop=0,lamp='#c9cdd6'),
 'day':dict(label='Day',sky='#9fd8f2',ink='#141210',soft='#24425a',brand='#141210',btnBg='#141210',btnInk='#ffe27a',stars=0,cloud=1,sunM=0,sunD=1,sunE=0,sunN=0,glow='#ffffff',glowop=0,lamp='#c9cdd6'),
 'evening':dict(label='Evening',sky='#4b3768',ink='#ffffff',soft='#e9dcf3',brand='#ffe27a',btnBg='#ffe27a',btnInk='#141210',stars=.45,cloud=0,sunM=0,sunD=0,sunE=1,sunN=0,glow='#f08a4b',glowop=.9,lamp='#ffe27a'),
 'night':dict(label='Night',sky='#1d2b4d',ink='#ffffff',soft='#d5dcef',brand='#ffe27a',btnBg='#ffe27a',btnInk='#141210',stars=1,cloud=0,sunM=0,sunD=0,sunE=0,sunN=1,glow='#000000',glowop=0,lamp='#ffe27a')}
stars=''.join(C(x,y,r,'#fff') for x,y,r in [(60,40,2),(170,18,2.4),(300,52,1.8),(420,20,2.2),(560,8,1.8),(800,16,2.4),(905,44,1.8),(1010,12,2.2),(1260,38,2),(1225,90,2.4)])
cloud=lambda x,y,k:f'<g transform="translate({x} {y}) scale({k})"><ellipse cx="0" cy="0" rx="46" ry="18" fill="#ffffff"></ellipse><ellipse cx="-22" cy="-10" rx="24" ry="18" fill="#ffffff"></ellipse><ellipse cx="16" cy="-16" rx="28" ry="22" fill="#ffffff"></ellipse></g>'
def street(t,style): return f'''<svg viewBox="0 0 1280 360" preserveAspectRatio="xMidYMax slice" role="img" aria-label="A street. The Kitchen and the Detective's office are open. Four other shops have their shutters down." style="{style}">
<rect x="0" y="150" width="1280" height="170" fill="{t['glow']}" opacity="{t['glowop']}"></rect>
<g opacity="{t['stars']}">{stars}</g>
<g opacity="{t['sunM']}">{C(150,66,34,'#ffb13b')}</g><g opacity="{t['sunD']}">{C(1150,56,30,'#ffd02e')}</g><g opacity="{t['sunE']}">{C(1150,118,40,'#f7a11b')}</g><g opacity="{t['sunN']}">{C(1150,56,22,'#ffe9a8')}</g>
<g opacity="{t['cloud']}">{cloud(330,52,1)}{cloud(720,34,.8)}{cloud(960,70,.9)}</g>
{shop(28,158,186,'#3a466b','#2b3555','l',['Log Writer'])}
{office(202,150,216)}
{shop(370,122,232,'#3f4b72','#2d3759','d',['Deadlock','Monitor'])}
{shop(789,124,208,'#3f4b72','#2d3759','o',['Optimizer'])}
{shop(931,160,240,'#4a5480','#353f66','m',['Memory','Clerk'])}
{R(1146,232,12,84,'#5b3a26')}{C(1152,206,42,'#2c6a63')}{C(1128,226,26,'#24574f')}{C(1178,222,28,'#24574f')}{R(1229,120,8,196,'#121a30',3)}{R(1206,114,54,10,'#121a30',3)}<path d="M1210 124H1256L1248 146H1218Z" fill="{t['lamp']}"></path>
{R(505,54,270,262,'#f0c987')}{R(727,54,48,262,'#dcae68')}{R(495,42,290,16,'#8f4526',3)}
{R(519,68,242,40,'#141210',5)}{T(640,97,26,'#ffe27a','Table: Kitchen')}
{R(517,152,62,164,'#f3e3c3',3)}{R(524,159,48,157,'#a8603a')}{C(564,242,4,'#ffe27a')}{R(522,122,52,24,'#23724a',4)}{T(548,140,17,'#fff','Open')}
{R(590,122,174,146,'#f3e3c3',4)}{R(597,129,160,132,'#3b857d')}{R(597,219,160,42,'#37434c')}{R(597,213,160,8,'#1f272d')}
{R(611,167,54,46,'#e4f3f1',6)}{R(615,177,46,33,'#e0522f',4)}{R(608,163,60,7,'#aeb9bd',3)}{T(638,246,18,'#fff','Row 1')}
{R(691,167,54,46,'#e4f3f1',6)}{R(695,177,46,33,'#d79a1e',4)}{R(688,163,60,7,'#aeb9bd',3)}{T(718,246,18,'#fff','Row 2')}
{R(0,316,1280,44,'#6b6f7a')}{R(0,316,1280,7,'#9a9ea8')}
{person(486,222,.62,'#e7a52c','#c5851a','#c98a5e','#a96d45','#2a1c18')}
{person(792,222,.62,'#fff','#dde3e5','#e7ab80','#c98a5f','#3a2418',1,-1)}
</svg>'''
street_live=street({k:H(k) for k in KEYS},'display: block; width: 100%; height: clamp(250px, 29vw, 400px)')
lock=lambda x,y,s,c='#fff':f'<g transform="translate({x} {y}) scale({s})">'+f'<path d="M7.5 11V7.5a4.5 4.5 0 0 1 9 0V11" fill="none" stroke="{c}" stroke-width="2.6"></path>'+R(4.5,10.5,15,10.5,c,2)+'</g>'
# art 1: row locks on the left turn into one table lock on the right
g=''
for r in range(5):
    for c in range(6):
        x,y=30+c*36,24+r*36; g+=R(x,y,31,31,'#c8371e',4)+lock(x+5.5,y+4.5,.84)
art1=f'<svg viewBox="0 0 540 220" aria-hidden="true" style="display: block; width: 100%; height: auto">{R(0,0,540,220,"#dcd7cf")}{g}{L("M262 110H304M290 94L306 110L290 126","#141210",8)}{R(324,24,186,175,"#c8371e",8)}{lock(369,58,4)}</svg>'
# art 2: morning, one big lock, sessions queue behind it
q=''
for i,x in enumerate((228,290,352,414)): q+=R(x,118,48,60,'#1d5bb8',8)+C(x+17,142,3.6,'#fff')+C(x+32,142,3.6,'#fff')+L(f'M{x+16} 160H{x+33}','#fff',3.5)
art2=f'<svg viewBox="0 0 540 220" aria-hidden="true" style="display: block; width: 100%; height: auto">{R(0,0,540,220,"#8fd0ee")}{C(470,56,28,"#ffd02e")}{R(0,178,540,42,"#6b6f7a")}{R(0,178,540,6,"#9a9ea8")}{R(26,28,176,150,"#c8371e",8)}{lock(66,48,4)}{C(258,62,30,"#fff")}<circle cx="258" cy="62" r="30" fill="none" stroke="#141210" stroke-width="5"></circle>{L("M258 62V42M258 62H244","#141210",5)}{q}</svg>'
# art 3: a detective’s cork board, three sessions joined by red yarn; the magnifier sits on 55, so it doesn’t give the answer away
def pola(x,n,c):
    return R(x-44+3,58+4,88,96,'#7a5230',3)+R(x-44,58,88,96,'#fbf8f1',3)+R(x-38,64,76,52,c,2)+C(x,86,14,'#e7ab80')+T(x,144,26,'#141210',n)+C(x,58,6,'#c8371e')
y=lambda a,b:L(f'M{a} 104Q{(a+b)/2} 118 {b} 104','#b3121f',5)+P(f'M{b} 104l14 -8v16z','#b3121f')
art3=f'<svg viewBox="0 0 540 220" aria-hidden="true" style="display: block; width: 100%; height: auto">{R(0,0,540,220,"#c8955c")}{"".join(C((i*61)%540,(i*37)%220,2,"#a8743f") for i in range(40))}{y(406,330)}{y(232,156)}{pola(450,"61","#d6ebf2")}{pola(276,"55","#f3d9d2")}{pola(102,"52","#cfe6dc")}<circle cx="292" cy="92" r="40" fill="#ffffff" fill-opacity=".3" stroke="#141210" stroke-width="9"></circle>{L("M320 120L352 152","#141210",15)}{R(330,176,190,30,"#141210",6)}{T(425,197,17,"#ffe27a","Who started it?")}</svg>'
# art 5: the wedding photographer: a flower arch through a viewfinder, and the photo it printed
def guest5(x,top,head):
    return R(x-16,108,32,62,top,10)+C(x,94,15,'#c98a5e')+P(f'M{x-15} 90Q{x} 70 {x+15} 90Z',head)
vf5=''.join(L(d,'#ffffff',5) for d in ('M24 48V24H48','M332 24H356V48','M24 172V196H48','M332 196H356V172'))
garl5=''.join(C(40+i*24,30+abs(i-6)*4,6,'#f58a1f' if i%2 else '#e0402a') for i in range(13))
art5=f'<svg viewBox="0 0 540 220" aria-hidden="true" style="display: block; width: 100%; height: auto">{R(0,0,540,220,"#2a1f3d")}{R(0,170,540,50,"#7a1f2b")}{L("M60 170V60Q190 -6 320 60V170","#f3e3c3",12)}{garl5}{guest5(130,"#c8371e","#1d1210")}{guest5(190,"#f3e3c3","#f58a1f")}{guest5(250,"#7b3fa0","#2a1c18")}{vf5}{L("M182 110h16M190 102v16","#ffffff",3)}<g transform="rotate(4 450 110)">{R(380,46,140,128,"#ffffff",3)}{R(388,54,124,86,"#4a3866")}{C(430,92,10,"#c98a5e")}{R(421,104,18,30,"#c8371e",6)}{C(470,92,10,"#c98a5e")}{R(461,104,18,30,"#f3e3c3",6)}<text x="506" y="134" font-size="13" font-weight="700" text-anchor="end" fill="#ff9a3c" font-family="monospace">8:00</text>{T(450,162,15,"#141210","Family photo")}</g>{R(24,184,214,28,"#141210",5)}{T(131,204,15,"#ffe27a","What’s in your photo?")}</svg>'
# art 4: the Lock Manager's kitchen, two pots and the question
def pot4(x,c):
    return R(x-46,104,92,62,'#e4f3f1',8)+R(x-40,118,80,42,c,6)+R(x-52,98,104,9,'#aeb9bd',4)
art4=f'<svg viewBox="0 0 540 220" aria-hidden="true" style="display: block; width: 100%; height: auto">{R(0,0,540,220,"#3b857d")}{"".join(R(0,y,540,2,"#468f87") for y in range(30,176,34))}{R(0,166,540,54,"#37434c")}{R(0,160,540,10,"#1f272d")}{pot4(170,"#e0522f")}{pot4(370,"#d79a1e")}{R(118,40,104,40,"#1d5bb8",8)}{T(170,68,22,"#fff","Shared")}{R(318,40,104,40,"#c8371e",8)}{T(370,68,22,"#fff","Exclusive")}{R(196,184,148,26,"#141210",5)}{T(270,203,15,"#ffe27a","Grant or wait?")}</svg>'
F="'Schibsted Grotesk', system-ui, sans-serif"
def card(href,art,kind,title,text,btn):
    return f'''<a href="{href}" style="display: flex; flex-direction: column; background: #ffffff; border-radius: 10px; overflow: hidden; color: #141210; text-decoration: none">
{art}
<div style="display: flex; flex-direction: column; gap: 8px; padding: 18px 20px 20px; flex-grow: 1">
<h3 style="margin: 0; font-size: 24px; line-height: 1.15; letter-spacing: -0.01em">{title}</h3>
<p style="margin: 0; font-size: 17px; line-height: 1.4; color: #5d5750">{text}</p>
<span style="margin-top: auto; padding-top: 10px; font-size: 17px; font-weight: 700; color: #1d5bb8">{btn}</span>
</div></a>'''
def closed(name,q,concept):
    return f'''<li style="display: flex; flex-direction: column; gap: 6px; border-top: 8px solid #3a466b; padding-top: 12px">
<h3 style="margin: 0; font-size: 19px; line-height: 1.2">{name}</h3>
<p style="margin: 0; font-size: 17px; line-height: 1.35">{q}</p>
<p style="margin: 0; font-size: 15px; line-height: 1.35; color: #5d5750">{concept}</p></li>'''
# The Engine Room (SQL Server Architecture): its shop, its card art, and the wider, endless street with the walking packet.
ART['sa']='sql-server-architecture/';ART['sc']='scheduler/'

def tl(x,y,s,f,t,w=700):  # left-aligned text
    return f'<text x="{x}" y="{y}" font-size="{s}" font-weight="{w}" fill="{f}">{t}</text>'

def packet(x,y,k=1):
    """the game's hero: an envelope with legs, standing at (x, y) = feet"""
    s=f'<g transform="translate({x} {y}) scale({k})">'
    s+=R(-15,-22,8,22,'#141210',2)+R(7,-22,8,22,'#141210',2)
    s+=R(-30,-72,60,50,'#fbf8f1',5)+L('M-30 -70L0 -48L30 -70','#141210',3.5)
    s+=f'<rect x="-30" y="-72" width="60" height="50" rx="5" fill="none" stroke="#141210" stroke-width="3.5"></rect>'
    s+=C(-10,-38,3,'#141210')+C(10,-38,3,'#141210')+L('M-6 -30Q0 -26 6 -30','#141210',2.5)
    s+=R(-34,-92,52,18,'#1d5bb8',4)+T(-8,-79,12,'#fff','SELECT')
    return s+'</g>'

FLOORS=[('NETWORK','#dbe4f2',2),('RELATIONAL ENGINE','#e9def0',5),('STORAGE ENGINE','#d9eadf',5),('DISK','#3a342e',0)]

def floors(x,y,w,h,label=11,route=True):
    """four floor bands with little rooms, the disk files and the query's dotted route"""
    s='';fh=h/4;pts=[]
    for i,(n,c,rooms) in enumerate(FLOORS):
        fy=y+i*fh
        s+=R(x,fy+2,w,fh-4,c,4)+tl(x+8,fy+label+3,label,'#e7e4df' if i==3 else '#141210',n)
        if rooms:
            rw=(w-16-(rooms-1)*6)/rooms
            for r in range(rooms):
                rx=x+8+r*(rw+6);s+=R(rx,fy+label+8,rw,fh-label-14,'#fff',3)
                pts.append((rx+rw/2,fy+label+8+(fh-label-14)/2))
        else:
            for j,(cc,lab) in enumerate((('#d58a2a','.mdf'),('#7b3fa0','.ldf'))):
                cx=x+w*.62+j*w*.2;cy=fy+fh/2+4;rx=min(w*.07,22);ry=rx*.35;hh=fh*.42
                s+=R(cx-rx,cy-hh/2,2*rx,hh,cc)
                s+=f'<ellipse cx="{cx}" cy="{cy-hh/2}" rx="{rx}" ry="{ry}" fill="{"#f2c27a" if j==0 else "#a77bc9"}"></ellipse>'
                s+=T(cx,cy+5,max(9,label-1),'#fff',lab)
                pts.append((cx,cy))
    if route and len(pts)>1:
        # snake through the floors: left to right, then right to left, so the line never crosses itself
        rows=[];cur=[]
        for p in pts:
            if cur and abs(p[1]-cur[-1][1])>1: rows.append(cur);cur=[]
            cur.append(p)
        rows.append(cur);pts=[q for i,r in enumerate(rows) for q in (r if i%2==0 else r[::-1])]
        d='M'+'L'.join(f'{px:.0f} {py:.0f}' for px,py in pts)
        s+=f'<path d="{d}" fill="none" stroke="#f2b632" stroke-width="{max(3,label*.4):.1f}" stroke-dasharray="2 {label*.6:.0f}" stroke-linecap="round" stroke-linejoin="round"></path>'
    return s

def engine(x,w,h):
    """the new shop: SQL Server's engine room, four floors, open"""
    y=316-h
    s='<a href="sql-server-architecture/" tabindex="-1" aria-label="The Engine Room: play SQL Server Architecture">'
    s+=R(x,y,w,h,'#8a8f9c')+R(x-10,y-12,w+20,16,'#2a2f3a',3)
    s+=R(x+16,y+10,w-32,42,'#141210',5)+T(x+w/2,y+39,24,'#ffe27a','Engine Room')
    s+=R(x+16,y+60,58,24,'#23724a',4)+T(x+45,y+77,16,'#fff','Open')
    s+=R(x+82,y+60,w-98,24,'#ffe27a',4)+T(x+82+(w-98)/2,y+77,13,'#141210','SQL Server Architecture')
    s+=floors(x+12,y+92,w-24,316-y-96,11)
    return s+'</a>'

def runner(x,y,k,top='#7b3fa0',legs='#2a2f4d',skin='#c98a5e',hair='#2b1d14',shoe='#2f6fd0'):
    """a member running to the right; (x, y) = under the feet"""
    s=f'<g transform="translate({x} {y}) scale({k})">'
    s+=L('M-2 -46L-16 -28L-34 -30',legs,9)+R(-43,-37,8,15,shoe,3)+L('M2 -76L-14 -66L-20 -52',skin,7)
    s+=L('M0 -46L16 -34L10 -9',legs,10)+R(5,-9,18,8,shoe,3)
    s+=L('M4 -78L-1 -50',top,18)+L('M5 -76L16 -61L30 -70',skin,7)+C(32,-72,4.5,skin)
    s+=C(10,-100,12,skin)+P('M-3 -98Q-5 -114 10 -114Q23 -113 22 -103Q12 -107 6 -104Q4 -98 1 -96Z',hair)+C(17,-101,1.6,'#1d1a18')
    return s+'</g>'

def treadmill(x,y,k):
    """belt from x to the right; (x, y) = left end on the floor"""
    s=f'<g transform="translate({x} {y}) scale({k})">'
    s+=L('M104 -12L118 -84','#aeb9bd',7)+L('M117 -56H84','#37434c',5)+R(108,-98,20,16,'#141210',4)+R(111,-95,14,10,'#7fe0ae',2)
    s+=R(0,-14,122,12,'#dfe5e8',5)+R(2,-17,104,6,'#37434c',3)+R(10,-9,70,3,'#e4572e',1)+R(8,-3,12,4,'#37434c',1)+R(100,-3,12,4,'#37434c',1)
    return s+'</g>'

def gym(x,w,h):
    """the Scheduler: a gym, the treadmill is the CPU, open"""
    y=316-h
    s='<a href="scheduler/" data-i="4" tabindex="-1" aria-label="The Gym: play the Scheduler">'+R(x,y,w,h,'#c2571f')+R(x-8,y-10,w+16,14,'#8f3d13',2)
    s+=R(x+12,y+14,w-24,34,'#141210',4)+T(x+w/2,y+39,22,'#ffe27a','Gym')
    s+=R(x+12,y+58,46,22,'#23724a',4)+T(x+35,y+74,15,'#fff','Open')+R(x+64,y+58,w-76,22,'#ffe27a',4)+T(x+64+(w-76)/2,y+74,13,'#141210','Scheduler')
    wx,wy,ww=x+12,y+90,w-24
    s+=R(wx,wy,ww,316-wy-14,'#f3e3c3',3)+R(wx+5,wy+5,ww-10,316-wy-24,'#dfe7ea')+R(wx+5,282,ww-10,15,'#c99a63')
    s+=treadmill(wx+13,294,.78)+runner(wx+50,281,.86)
    return s+'</a>'

SW=2100  # the street's width; two copies side by side make the endless loop
def studio(x,w,h):
    """Isolation levels: the wedding photographer's studio"""
    y=316-h
    s='<a href="isolation-levels/" data-i="3" tabindex="-1" aria-label="The Photo Studio: play Isolation levels">'+R(x,y,w,h,'#7a1f2b')+R(x-8,y-10,w+16,14,'#5a1420',2)
    s+=R(x+12,y+14,w-24,34,'#141210',4)+T(x+w/2,y+38,19,'#ffe27a','Photo Studio')
    s+=R(x+12,y+62,46,22,'#23724a',4)+T(x+35,y+78,15,'#fff','Open')
    s+=R(x+12,y+92,40,316-y-92,'#f3e3c3',3)+R(x+17,y+97,30,316-y-97,'#4a1520')+C(x+41,y+160,3,'#ffe27a')
    bx,by,bw,bh=x+62,y+60,w-74,96
    s+=R(bx,by,bw,bh,'#f3e3c3',3)+R(bx+5,by+5,bw-10,bh-10,'#2a1f3d')
    s+=''.join(C(bx+14+i*((bw-28)/6),by+18+abs(i-3)*3,4,'#f58a1f' if i%2 else '#e0402a') for i in range(7))
    s+=R(bx+18,by+40,46,32,'#141210',5)+C(bx+41,by+56,11,'#56636b')+C(bx+41,by+56,6,'#9fd8f2')+R(bx+24,by+34,14,8,'#141210',2)
    s+=R(bx+bw-44,by+30,30,36,'#fbf8f1',2)+R(bx+bw-40,by+34,22,20,'#e7ab80',1)
    return s+'</a>'
def street_wide(t,style):
    """the street, SW wide: the old shops, then the Engine Room, the Gym (Scheduler), a lamp and the Photo Studio"""
    old=street(t,style)
    inner=old[old.index('>')+1:old.rindex('</svg>')]
    inner=inner.replace('<rect x="0" y="150" width="1280"',f'<rect x="0" y="150" width="{SW}"',1)
    inner=inner.replace(R(0,316,1280,44,'#6b6f7a')+R(0,316,1280,7,'#9a9ea8'),'')
    extra=''.join(C(x,y,r,'#fff') for x,y,r in [(1330,30,2),(1460,14,2.2),(1600,40,1.8),(1720,22,2.4),(1850,50,2)])
    add=f'<g opacity="{t["stars"]}">{extra}</g><g opacity="{t["cloud"]}">{cloud(1500,40,.9)}{cloud(1800,64,.8)}</g>'
    add+=engine(1290,340,300)+packet(1262,316,.95)
    add+=gym(1650,152,232)
    add+=R(1829,120,8,196,'#121a30',3)+R(1806,114,54,10,'#121a30',3)+f'<path d="M1810 124H1856L1848 146H1818Z" fill="{t["lamp"]}"></path>'
    add+=studio(1884,192,232)
    add+=R(0,316,SW,44,'#6b6f7a')+R(0,316,SW,7,'#9a9ea8')
    return (f'<svg viewBox="0 0 {SW} 360" role="img" aria-label="A street. Swipe to see every shop. The Engine Room, the Kitchen, the Detective\'s office, the Gym and the Photo Studio are open; the others have their shutters down." style="{style}">'
            +inner+add+'</svg>')

art6=('<svg viewBox="0 0 540 220" aria-hidden="true" style="display: block; width: 100%; height: auto">'
      +R(0,0,540,220,'#1d2b4d')+floors(96,14,430,196,12)+packet(50,180,.95)+'</svg>')
# art 7: the gym: one treadmill (the CPU), two in the queue, one on the bench
def stand7(x,top,skin,hair):
    return R(x-9,140,8,36,'#2a2f4d',3)+R(x+1,140,8,36,'#2a2f4d',3)+R(x-10,172,12,7,'#141210',3)+R(x+1,172,12,7,'#141210',3)+R(x-13,100,26,46,top,9)+C(x,86,13,skin)+P(f'M{x-13} 86Q{x-14} 71 {x} 71Q{x+14} 71 {x+13} 82Q{x} 78 {x-13} 86Z',hair)
sit7=L('M462 142H488V174','#2a2f4d',10)+R(481,170,20,8,'#e4572e',3)+R(448,100,26,46,'#c8371e',9)+C(462,86,13,'#e7ab80')+P('M449 88Q446 71 462 71Q476 71 475 82Q462 78 449 88Z','#c98a3a')+L('M448 78Q438 84 440 100','#c98a3a',7)
def lab7(x,w,c,t): return R(x-w/2,186,w,24,c,12)+T(x,203,13,'#fff',t)
art7=('<svg viewBox="0 0 540 220" aria-hidden="true" style="display: block; width: 100%; height: auto">'
      +R(0,0,540,220,'#1f6f6a')+R(-60,176,660,44,'#c99a63')+R(-60,170,660,7,'#f3e3c3')
      +treadmill(52,182,1.12)+runner(108,164,1.1)
      +stand7(262,'#1d5bb8','#7a4a2e','#1d1512')+stand7(312,'#f2b632','#c98a5e','#5b2f1c')
      +R(424,142,96,9,'#e7c79a',3)+R(432,150,7,28,'#37434c')+R(506,150,7,28,'#37434c')+sit7
      +lab7(118,88,'#23724a','RUNNING')+lab7(287,96,'#8a5200','RUNNABLE')+lab7(472,104,'#1d5bb8','SUSPENDED')
      +R(226,16,216,30,'#141210',5)+T(334,37,17,'#ffe27a','Who gets the CPU next?')+'</svg>')

ARROW='display: grid; place-items: center; width: 46px; height: 46px; border-radius: 23px; border: 2px solid #141210; background: #ffffff; color: #141210; font: 700 24px/1 system-ui, sans-serif; cursor: pointer; box-shadow: 0 2px 0 #141210'

OPEN=[  # (outline x, y, w, h, link, game name), same order as INFO
 (1282,6,356,312,'sql-server-architecture/','SQL Server Architecture'),
 (495,36,290,282,'lock-manager/','You are the Lock Manager'),
 (194,92,166,226,'blocking/','Blocking: you’re the Detective'),
 (1876,76,208,242,'isolation-levels/','Isolation levels: the wedding photographer'),
 (1642,68,168,250,'scheduler/','Scheduler: who gets the CPU next?')]
# what the panel at the top says for each open shop: the same three lines for every game
INFO=[
 dict(shop='Engine Room',short='SQL Server Architecture',title='SQL Server Architecture',you='a query',learn='every part of SQL Server your query passes through, from the network to the disk',size='5 moments in one day',play='Play SQL Server Architecture',href='sql-server-architecture/'),
 dict(shop='Kitchen',short='the Lock Manager',title='You are the Lock Manager',you='the Lock Manager',learn='which locks can share a row and which have to wait',size='4 rounds, 17 decisions',play='Play the Lock Manager',href='lock-manager/'),
 dict(shop='Detective',short='Blocking',title='Blocking: you’re the Detective',you='a detective',learn='how to find the session that’s holding everyone up, and why it won’t let go',size='4 rounds, 11 decisions',play='Play the Detective',href='blocking/'),
 dict(shop='Photo Studio',short='Isolation levels',title='Isolation levels: the wedding photographer',you='a wedding photographer',learn='what each isolation level lets your SELECT see',size='5 rounds and a final quiz',play='Play the photographer',href='isolation-levels/'),
 dict(shop='Gym',short='the Scheduler',title='Scheduler: who gets the CPU next?',you='the Gym Manager',learn='why a query is running, waiting for the CPU, or waiting for something else',size='5 chapters, 7 questions',play='Play the Scheduler',href='scheduler/')]
def gp_html(g):
    dt='font-weight: 700; color: #5d5750'
    return f'''<div data-gp style="flex: none; min-width: 0; background: #ffffff; color: #141210; border-radius: 12px; padding: 16px 18px 18px; box-shadow: 0 4px 0 rgba(0,0,0,.25)">
<div style="display: flex; justify-content: space-between; align-items: center; gap: 8px"><span data-gp-tag style="background: #ffe27a; font-size: 14px; font-weight: 700; padding: 3px 9px; border-radius: 6px">Start here</span><span data-gp-shop style="font-size: 14px; font-weight: 600; color: #5d5750">{g['shop']}</span></div>
<h2 data-gp-title style="margin: 10px 0; font-size: 24px; line-height: 1.15; letter-spacing: -0.01em">{g['title']}</h2>
<dl style="margin: 0; display: grid; grid-template-columns: auto 1fr; gap: 5px 12px; font-size: 16px; line-height: 1.35">
<dt style="{dt}">You are</dt><dd data-gp-you style="margin: 0">{g['you']}</dd>
<dt style="{dt}">You learn</dt><dd data-gp-learn style="margin: 0">{g['learn']}</dd>
<dt style="{dt}">Size</dt><dd data-gp-size style="margin: 0">{g['size']}</dd></dl>
<a data-gp-go href="{g['href']}" style="margin-top: 14px; display: flex; align-items: center; justify-content: center; text-align: center; min-height: 52px; padding: 0 20px; border-radius: 8px; background: #141210; color: #ffe27a; font-size: 18px; font-weight: 700; text-decoration: none">{g['play']}</a>
<p style="margin: 10px 0 0; font-size: 14px; color: #5d5750">↓ Tap a lit shop on the street to see another game.</p>
</div>'''
GP_HTML=gp_html(INFO[0])
SOON=[(28,130,158,186,'Log Writer'),(370,84,122,232,'Deadlock Monitor'),(789,108,124,208,'Optimizer'),(931,76,160,240,'Memory Clerk')]
# ---------- the street on the home page: endless, a packet walks, the open shop it passes lights up ----------
def street_tile(t,style,copy):
    """one copy of the street (no walker, no pills); copies sit side by side for an endless loop"""
    s=street_wide(t,style).replace(packet(1262,316,.95),'')
    s=s.replace('<a href="blocking/" tabindex="-1"','<a href="blocking/" data-i="2" tabindex="-1"',1)
    s=s.replace('<a href="sql-server-architecture/" tabindex="-1"','<a href="sql-server-architecture/" data-i="0" tabindex="-1"',1)
    add=''
    for i,(x,y,w,h,href,name) in enumerate(OPEN):
        add+=f'<rect class="glow" data-g="{i}" x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="none" stroke="#ffe27a" stroke-width="7" pointer-events="none"></rect>'
    add+=f'<a href="lock-manager/" data-i="1" tabindex="-1" aria-label="The Kitchen: play the Lock Manager">{R(495,42,290,274,"transparent")}</a>'
    for x,y,w,h,name in SOON:
        add+=f'<rect data-soon="{name}" x="{x}" y="{y}" width="{w}" height="{h}" fill="transparent"></rect>'
    s=s.replace('</svg>',add+'</svg>')
    if copy: s=s.replace('<svg ','<svg aria-hidden="true" ',1)
    return s
WALKER_HTML=('<svg data-walker viewBox="-44 -100 88 104" aria-hidden="true" style="position: absolute; left: 38%; pointer-events: none; overflow: visible">'
 +'<g data-wl>'+R(-15,-22,8,24,'#141210',2)+'</g><g data-wr>'+R(7,-22,8,24,'#141210',2)+'</g><g data-wb>'
 +'<rect x="-30" y="-72" width="60" height="50" rx="5" fill="#fbf8f1" stroke="#141210" stroke-width="3.5"></rect>'+L('M-30 -70L0 -48L30 -70','#141210',3.5)
 +C(-10,-38,3,'#141210')+C(10,-38,3,'#141210')+L('M-6 -30Q0 -26 6 -30','#141210',2.5)+R(-34,-92,52,18,'#1d5bb8',4)+T(-8,-79,12,'#fff','SELECT')+'</g></svg>')
WALK2_JS_SRC='''
(function(){
// an endless street: two copies side by side, the view keeps sliding right and wraps round.
// The packet stays at the same spot on screen and walks; the shop behind it lights up if it is open.
var box=document.querySelector('[data-walk]');if(!box)return;
var row=box.querySelector('[data-row]'),tile=row.querySelector('svg'),pk=box.querySelector('[data-walker]'),wl=pk.querySelector('[data-wl]'),wr=pk.querySelector('[data-wr]'),wb=pk.querySelector('[data-wb]');
var bub=box.querySelector('[data-bubble]'),pause=box.querySelector('[data-pause]'),toast=box.querySelector('[data-toast]');
var OPEN=__OPEN__,INFO=__INFO__,SW=__SW__,sel=0,gp=document.querySelector('[data-gp]');
var calm=matchMedia('(prefers-reduced-motion: reduce)').matches,stopped=calm,user=0,last=0,ph=0,pos=0,lit=-2;
function tiles(){return row.querySelectorAll(':scope>svg')}
function W(){return row.scrollWidth/tiles().length}  // one copy, in the same units as scrollLeft (the page zoom on laptops changes getBoundingClientRect)
// the view can only slide to scrollWidth - clientWidth; on a wide screen with a short street one copy is narrower than the screen, so the view hit the end and stopped. Add copies until there is always a full copy of room to slide.
function more(){var n=tiles().length;while(n<12&&row.scrollWidth-row.clientWidth<W()+4){var c=tiles()[n-1].cloneNode(true);c.setAttribute('aria-hidden','true');row.appendChild(c);n++}}
function k(){return W()/SW}
function size(){var h=row.clientHeight;pk.style.height=(h*104/360)+'px';pk.style.bottom=(h*14/360)+'px';bub.style.bottom=(h*118/360)+'px'}
function px(){return row.clientWidth*.38}  // where the packet stands, in the row
// never taller than the screen below its top edge, so the road and the packet always show (big zoom, short screens)
var baseH=tile.style.height;
function fitH(){var z=parseFloat(getComputedStyle(document.documentElement).zoom)||1,svgs=tiles();
 svgs.forEach(function(s){s.style.setProperty('height',baseH)});
 // positions come back in screen pixels; the page is drawn at zoom z (80% on laptops), so a CSS height of n shows as n*z
 var top=row.getBoundingClientRect().top+scrollY,room=innerHeight-top-6,h=svgs[0].getBoundingClientRect().height;
 if(room<h&&room/z>=200)svgs.forEach(function(s){s.style.setProperty('height',(room/z)+'px','important')})}  // only when that makes it fit; on phones the heading fills the screen anyway
function start(){fitH();more();size();pos=1300*k()-px();row.scrollLeft=pos}
start();
// a phone's address bar sliding away while you scroll the page also counts as a resize: ignore it (same width, touch screen).
// on a real resize (rotation, a laptop window) refit, and keep the packet at the same spot on the street
var spot=1300,wide=innerWidth,touch=matchMedia('(pointer: coarse)').matches;
addEventListener('resize',function(){if(touch&&innerWidth===wide)return;wide=innerWidth;var at=spot;fitH();more();size();pos=at*k()-px();if(pos<1)pos+=W();row.scrollLeft=pos});
function wrap(){var w=W();if(row.scrollLeft>=w){row.scrollLeft-=w}else if(row.scrollLeft<1){row.scrollLeft+=w}pos=row.scrollLeft}
function hold(ms){user=Math.max(user,performance.now()+(ms||1500))}
// only a sideways swipe takes over; a tap, or scrolling the page past the street, leaves the packet walking
var tx=0,ty=0,swipe=false;
row.addEventListener('touchstart',function(e){tx=e.touches[0].clientX;ty=e.touches[0].clientY;swipe=false},{passive:true});
row.addEventListener('touchmove',function(e){var dx=Math.abs(e.touches[0].clientX-tx),dy=Math.abs(e.touches[0].clientY-ty);if(!swipe&&dx>6&&dx>dy)swipe=true;if(swipe)hold(60000)},{passive:true});
['touchend','touchcancel'].forEach(function(ev){row.addEventListener(ev,function(){if(swipe){swipe=false;user=0;hold()}},{passive:true})});
row.addEventListener('wheel',function(e){if(Math.abs(e.deltaX)>Math.abs(e.deltaY)||e.shiftKey)hold()},{passive:true});
row.addEventListener('scroll',function(){if(performance.now()<user){wrap();hold(800)}},{passive:true});  // still gliding after a swipe
box.querySelectorAll('[data-prev],[data-next]').forEach(function(b){b.addEventListener('click',function(){hold();row.scrollBy({left:(b.hasAttribute('data-next')?1:-1)*row.clientWidth*.6,behavior:'smooth'})})});
pause.addEventListener('click',function(){stopped=!stopped;pause.textContent=stopped?'▶ Walk':'❚❚ Pause'});if(calm)pause.textContent='▶ Walk';
function say(t){toast.textContent=t;toast.hidden=false;clearTimeout(say.t);say.t=setTimeout(function(){toast.hidden=true},1800)}
// tap an open shop: the panel at the top shows that game; tap the same shop again to play it
function pick(i){if(i===sel){location.href=INFO[i].href;return}sel=i;var g=INFO[i],q=function(n){return gp.querySelector('[data-gp-'+n+']')};
 q('tag').textContent=i===0?'Start here':'You picked';q('shop').textContent=g.shop;q('title').textContent=g.title;q('you').textContent=g.you;q('learn').textContent=g.learn;q('size').textContent=g.size;q('go').textContent=g.play;q('go').href=g.href;
 marks();if(gp.animate&&!calm)gp.animate([{transform:'scale(1.03)',boxShadow:'0 0 0 6px #ffe27a'},{transform:'scale(1)',boxShadow:'0 4px 0 rgba(0,0,0,.25)'}],{duration:500});
 var r=gp.getBoundingClientRect();if(r.top<0||r.bottom>innerHeight)gp.scrollIntoView({behavior:calm?'auto':'smooth',block:'nearest'})}
function marks(){row.querySelectorAll('.glow').forEach(function(g){g.classList.toggle('sel',+g.dataset.g===sel)})}
marks();
// once per visitor: show that tapping works. When the packet is in front of a lit shop that isn't the one on the panel, a hand taps it.
var demo=!calm,demoAt=performance.now()+2500,hand=box.querySelector('[data-hand]');try{if(localStorage.getItem('arcade-tapdemo'))demo=false}catch(e){}
function runDemo(i){demo=false;try{localStorage.setItem('arcade-tapdemo','1')}catch(e){}
 var b=box.getBoundingClientRect(),best=null;row.querySelectorAll('[data-i="'+i+'"]').forEach(function(a){var r=a.getBoundingClientRect();if(r.right>b.left&&r.left<b.right&&(!best||Math.abs(r.left+r.width/2-b.left-b.width/2)<Math.abs(best.left+best.width/2-b.left-b.width/2)))best=r});
 if(!best)return;var z=parseFloat(getComputedStyle(document.documentElement).zoom)||1,x=(Math.min(Math.max(best.left+best.width/2,b.left+40),b.right-40)-b.left)/z,y=(best.top+best.height*.42-b.top)/z;
 var was=stopped;stopped=true;hand.style.left=x+'px';hand.style.top=y+'px';hand.hidden=false;
 hand.animate([{opacity:0,transform:'translate(30px,40px)'},{opacity:1,transform:'translate(0,0)'}],{duration:600,easing:'ease-out'}).onfinish=function(){
  hand.animate([{transform:'scale(1)'},{transform:'scale(.85)'},{transform:'scale(1)'}],{duration:300});
  hand.querySelector('[data-ripple]').animate([{opacity:1,transform:'scale(.3)'},{opacity:0,transform:'scale(2.4)'}],{duration:700,easing:'ease-out'});
  setTimeout(function(){pick(i)},150);
  setTimeout(function(){hand.animate([{opacity:1},{opacity:0}],{duration:400}).onfinish=function(){hand.hidden=true;stopped=was}},1300)}}
row.addEventListener('pointerdown',function(){demo=false},{passive:true});
row.addEventListener('click',function(e){var a=e.target.closest('[data-i]'),s=e.target.closest('[data-soon]');if(a){e.preventDefault();pick(+a.dataset.i)}else if(s)say(s.dataset.soon+': opening soon')});
function light(i){if(i===lit)return;lit=i;row.querySelectorAll('.glow').forEach(function(g){g.classList.toggle('on',+g.dataset.g===i)});if(i>=0)bub.textContent='👆 Tap: '+INFO[i].shop+' · '+INFO[i].short;bub.hidden=i<0}
function tick(t){var dt=last?Math.min(50,t-last):0;last=t;
 var walking=!stopped&&t>user;
 if(walking){pos+=dt*.055*k();row.scrollLeft=pos;if(row.scrollLeft>=W()){pos-=W();row.scrollLeft=pos}ph+=dt*.012;
  wl.setAttribute('transform','rotate('+(Math.sin(ph)*24).toFixed(1)+' -11 -22)');wr.setAttribute('transform','rotate('+(-Math.sin(ph)*24).toFixed(1)+' 11 -22)');wb.setAttribute('transform','translate(0 '+(-Math.abs(Math.sin(ph))*3).toFixed(1)+')')}
 else{pos=row.scrollLeft;wl.removeAttribute('transform');wr.removeAttribute('transform');wb.removeAttribute('transform')}
 var x=((row.scrollLeft+px())/k())%SW,hit=-1;spot=x;OPEN.forEach(function(o,i){if(x>o[0]&&x<o[0]+o[1])hit=i});light(hit);
 if(demo&&t>demoAt&&hit>=0&&hit!==sel)runDemo(hit);
 requestAnimationFrame(tick)}
requestAnimationFrame(tick);
})();
'''
WALK2_JS=WALK2_JS_SRC.replace('__OPEN__',json.dumps([[o[0],o[2]] for o in OPEN])).replace('__INFO__',json.dumps(INFO,ensure_ascii=False)).replace('__SW__',str(SW))

W='width: 100%; max-width: 1160px; margin: 0 auto; box-sizing: border-box; padding-left: 20px; padding-right: 20px'
main=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>SQL Dex Arcade home</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&amp;display=swap">
<style>
body{{margin:0}}
</style>
</helmet>
<div style="font-family: {F}; background: #e7e4df; color: #141210; min-height: 100%">
<div style="background: {H('sky')}; color: {H('ink')}">
<header style="{W}; padding-top: 16px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 4px 24px">
<div style="display: flex; flex-direction: column; gap: 2px; padding: 4px 0">
<span style="font-size: 20px; font-weight: 700; line-height: 1.2; color: {H('brand')}">SQL Dex Arcade</span>
<span style="font-size: 15px; font-weight: 600; line-height: 1.3; color: {H('soft')}">Games and simulations for SQL Server</span>
</div>
<nav style="display: flex; gap: 22px; font-size: 17px; font-weight: 600">
<a href="#play" style="color: {H('ink')}; text-decoration: none; padding: 11px 0">Games</a>
<a href="#watch" style="color: {H('ink')}; text-decoration: none; padding: 11px 0">Simulations</a>
<a href="https://nitkan7.github.io" style="color: {H('ink')}; text-decoration: none; padding: 11px 0">Blog</a>
</nav>
</header>
<div style="{W}; padding-top: clamp(28px, 4vw, 52px); padding-bottom: 28px; display: flex; flex-wrap: wrap; align-items: flex-start; justify-content: space-between; gap: 24px 48px">
<div style="flex: 1 1 320px; max-width: 660px; min-width: 0">
<h1 style="margin: 0; font-size: clamp(36px, 5.2vw, 64px); line-height: 1.02; letter-spacing: -0.02em; text-wrap: balance">Play SQL Server from the inside</h1>
<p style="margin: 16px 0 0; font-size: clamp(18px, 1.6vw, 21px); line-height: 1.4; color: {H('soft')}; max-width: 34em">In each game you become one part of SQL Server and make its decisions. Get one wrong and you’ll see why it matters.</p>
</div>
<div style="flex: 0 1 410px; min-width: 0; display: flex; flex-direction: column; gap: 10px">
{GP_HTML}
</div>
</div>
<div style="{W}; padding-bottom: 14px; display: flex; flex-wrap: wrap; align-items: center; gap: 8px">
<span style="font-size: 15px; font-weight: 600; color: {H('soft')}; margin-right: 4px">Time of day:</span>
<sc-for list="{{{{modes}}}}" as="m" hint-placeholder-count="5"><button type="button" onClick="{{{{m.pick}}}}" aria-pressed="{{{{m.on}}}}" style="font-family: inherit; font-size: 15px; font-weight: 600; min-height: 44px; padding: 0 14px; border-radius: 22px; border: 1.5px solid {H('ink')}; background: {{{{m.bg}}}}; color: {{{{m.fg}}}}; cursor: pointer">{{{{m.label}}}}</button></sc-for>
</div>
<style>[data-row]::-webkit-scrollbar{{display:none}}.glow{{opacity:0;transition:opacity .4s}}.glow.on{{opacity:1;animation:glowp 1.2s ease-in-out infinite}}.glow.sel{{opacity:1;stroke:#ffffff;stroke-opacity:1;animation:none}}[data-row] a[data-i]{{cursor:pointer}}@media(hover:hover){{[data-row] a[data-i]{{transition:transform .2s,filter .2s}}[data-row] a[data-i]:hover{{transform:translateY(-5px);filter:brightness(1.08)}}}}@keyframes glowp{{0%,100%{{stroke-opacity:.4}}50%{{stroke-opacity:1}}}}@media(prefers-reduced-motion:reduce){{.glow.on{{animation:none}}}}</style>
<div data-walk style="position: relative">
<div data-row style="display: flex; overflow-x: auto; overflow-y: hidden; scrollbar-width: none; overscroll-behavior-x: contain">{street_tile({k:H(k) for k in KEYS},'flex: none; display: block; height: clamp(260px, 30vw, 420px); width: auto; max-width: none; aspect-ratio: {SW} / 360',0)}{street_tile({k:H(k) for k in KEYS},'flex: none; display: block; height: clamp(260px, 30vw, 420px); width: auto; max-width: none; aspect-ratio: {SW} / 360; margin-left: -1px',1)}</div>
{WALKER_HTML}
<div data-bubble hidden style="position: absolute; left: calc(38% + 18px); max-width: calc(62% - 76px); background: #ffffff; color: #141210; border: 2px solid #141210; border-radius: 12px; padding: 6px 12px; font-size: 15px; line-height: 1.25; font-weight: 700; pointer-events: none; box-shadow: 0 2px 0 #141210">Open! Tap to play</div>
<button type="button" data-prev aria-label="Look left along the street" style="position: absolute; left: 12px; top: 40%; {ARROW}">‹</button>
<button type="button" data-next aria-label="Look right along the street" style="position: absolute; right: 12px; top: 40%; {ARROW}">›</button>
<button type="button" data-pause style="position: absolute; right: 10px; bottom: 6px; min-height: 40px; padding: 0 14px; border-radius: 20px; border: 2px solid #141210; background: #ffffff; color: #141210; font: 700 15px/1 system-ui, sans-serif; cursor: pointer">❚❚ Pause</button>
<div data-hand hidden aria-hidden="true" style="position: absolute; left: 0; top: 0; width: 0; height: 0; pointer-events: none; z-index: 3"><div data-ripple style="position: absolute; left: -30px; top: -30px; width: 60px; height: 60px; border-radius: 50%; border: 5px solid #ffe27a; opacity: 0"></div><div style="position: absolute; left: -14px; top: -4px; font-size: 46px; line-height: 1; filter: drop-shadow(0 2px 0 #141210)">👆</div></div>
<div data-toast hidden role="status" style="position: absolute; left: 50%; top: 42%; transform: translate(-50%, -50%); background: #141210; color: #ffe27a; font-size: 17px; font-weight: 700; padding: 10px 16px; border-radius: 10px; white-space: nowrap"></div>
</div>
</div>
<main style="{W}; padding-top: 48px; padding-bottom: 56px; display: flex; flex-direction: column; gap: 56px">
<section id="play">
<h2 style="margin: 0 0 6px; font-size: 30px; line-height: 1.15; letter-spacing: -0.01em">Play a game</h2>
<p style="margin: 0 0 20px; font-size: 18px; line-height: 1.4; color: #5d5750">Become one part of SQL Server and make its decisions.</p>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 340px), 1fr)); gap: 20px">
{card(ART['sa'],art6,'','SQL Server Architecture: you’re the query','Ride one query through every room of SQL Server over one day: a first run, a cached plan, an UPDATE, a power cut and rush hour.','Play it')}
{card(ART['lm'],art4,'','You are the Lock Manager','Grant or wait? Run the locks of a busy kitchen, where every pot is a row.','Play it')}
{card(ART['bd'],art3,'','Blocking: you’re the Detective','Everyone is stuck. Find the session that started it, then find out why it won’t let go.','Play it')}
{card(ART['il'],art5,'','Isolation levels: the wedding photographer','Guests keep changing their minds. Each camera is an isolation level: see what your SELECT really sees.','Play it')}
{card(ART['sc'],art7,'','Scheduler: who gets the CPU next?','One treadmill, many members. Follow Lily from the queue to the CPU to the bench, and find out what she’s waiting for.','Play it')}
</div>
</section>
<section id="watch">
<h2 style="margin: 0 0 4px; font-size: 30px; line-height: 1.15; letter-spacing: -0.01em">Simulations</h2>
<h3 style="margin: 0 0 6px; font-size: 22px; line-height: 1.2; letter-spacing: -0.01em">Watch how it works</h3>
<p style="margin: 0 0 20px; font-size: 18px; line-height: 1.4; color: #5d5750">Click through one idea at a time.</p>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 340px), 1fr)); gap: 20px">
{card(ART['le'],art1,'','What is lock escalation?','Thousands of small locks turn into one big one. See it happen, then see how to avoid it.','Watch it')}
{card(ART['lp'],art2,'','Lock escalation in production','The nightly purge is still running, and the morning users are stuck. You pick the fix.','Fix it')}
</div>
</section>
<section>
<h2 style="margin: 0 0 6px; font-size: 30px; line-height: 1.15; letter-spacing: -0.01em">Opening next on the street</h2>
<p style="margin: 0 0 22px; font-size: 18px; line-height: 1.4; color: #5d5750">Still behind the shutters.</p>
<ul style="list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 28px 20px">
{closed('Deadlock Monitor','Who gets killed?','Deadlocks, error 1205')}
{closed('Optimizer','Seek or scan?','Key lookup tipping point')}
{closed('Memory Clerk','How much memory does this sort get?','Memory grants, tempdb spills')}
{closed('Log Writer','Can I say “committed” yet?','Log flush, checkpoint')}
</ul>
</section>
</main>
<footer style="background: #141210; color: #f3efe9">
<div style="{W}; padding-top: 22px; padding-bottom: 22px; display: flex; flex-wrap: wrap; gap: 8px 32px; justify-content: space-between; font-size: 16px; line-height: 1.4">
<span>Made by Nithish. The long stories are on <a href="https://nitkan7.github.io" style="color: #ffe27a">the blog</a>.</span>
<span style="color: #b3aba1">Not affiliated with Microsoft. SQL Server is a trademark of Microsoft.</span>
</div>
</footer>
</div>
<script>{WALK2_JS}</script>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1280,"height":1680}}}}'>
__JS__
</script>
</body>
</html>
'''
