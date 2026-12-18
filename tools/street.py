"""Drawing code and the street page template for SQL Dex Arcade.

build_site.py runs this file and turns `main` into index.html. Edit the cards, the shops
("Opening next on the street") and the street drawing here.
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
<div style="{W}; padding-top: clamp(28px, 4vw, 52px); padding-bottom: 28px; display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 24px 48px">
<div style="flex: 1 1 320px; max-width: 660px; min-width: 0">
<h1 style="margin: 0; font-size: clamp(36px, 5.2vw, 64px); line-height: 1.02; letter-spacing: -0.02em; text-wrap: balance">Play SQL Server from the inside</h1>
<p style="margin: 16px 0 0; font-size: clamp(18px, 1.6vw, 21px); line-height: 1.4; color: {H('soft')}; max-width: 34em">In each game you become one part of SQL Server and make its decisions. Get one wrong and you’ll see why it matters.</p>
</div>
<div style="flex: 0 1 auto; display: flex; flex-direction: column; gap: 10px">
<a href="{ART['lm']}" style="display: inline-flex; align-items: center; justify-content: center; min-height: 56px; padding: 0 26px; border-radius: 8px; background: {H('btnBg')}; color: {H('btnInk')}; font-size: 19px; font-weight: 700; text-decoration: none">Play the Lock Manager</a>
<span style="font-size: 16px; color: {H('soft')}">4 rounds, 17 decisions: grant or wait?</span>
</div>
</div>
<div style="{W}; padding-bottom: 14px; display: flex; flex-wrap: wrap; align-items: center; gap: 8px">
<span style="font-size: 15px; font-weight: 600; color: {H('soft')}; margin-right: 4px">Time of day:</span>
<sc-for list="{{{{modes}}}}" as="m" hint-placeholder-count="5"><button type="button" onClick="{{{{m.pick}}}}" aria-pressed="{{{{m.on}}}}" style="font-family: inherit; font-size: 15px; font-weight: 600; min-height: 44px; padding: 0 14px; border-radius: 22px; border: 1.5px solid {H('ink')}; background: {{{{m.bg}}}}; color: {{{{m.fg}}}}; cursor: pointer">{{{{m.label}}}}</button></sc-for>
</div>
{street_live}
</div>
<main style="{W}; padding-top: 48px; padding-bottom: 56px; display: flex; flex-direction: column; gap: 56px">
<section id="play">
<h2 style="margin: 0 0 6px; font-size: 30px; line-height: 1.15; letter-spacing: -0.01em">Play a game</h2>
<p style="margin: 0 0 20px; font-size: 18px; line-height: 1.4; color: #5d5750">Become one part of SQL Server and make its decisions.</p>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 340px), 1fr)); gap: 20px">
{card(ART['lm'],art4,'','You are the Lock Manager','Grant or wait? Run the locks of a busy kitchen, where every pot is a row.','Play it')}
{card(ART['bd'],art3,'','Blocking: you’re the Detective','Everyone is stuck. Find the session that started it, then find out why it won’t let go.','Play it')}
{card(ART['il'],art5,'','Isolation levels: the wedding photographer','Guests keep changing their minds. Each camera is an isolation level: see what your SELECT really sees.','Play it')}
</div>
</section>
<section id="watch">
<h2 style="margin: 0 0 6px; font-size: 30px; line-height: 1.15; letter-spacing: -0.01em">Watch how it works</h2>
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
{closed('Scheduler','Who gets the CPU next?','Running, suspended, runnable')}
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
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1280,"height":1680}}}}'>
__JS__
</script>
</body>
</html>
'''
