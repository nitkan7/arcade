"""Builds SQL Dex Arcade's generated pages: index.html (the street) and <game>/index.html (the page around each game).

Run from anywhere:  python3 tools/build_site.py
Each game's own game.html is written by hand and never touched here.
To add a game: add its folder with game.html, add it to GAMES below, add its card in street.py, run this.

Testing live without anyone knowing:  python3 tools/build_site.py --test
writes a full copy into test/ (games included), marked TEST, hidden from search engines, and not counted.
Commit only test/ to main to try it at https://nitkan7.github.io/arcade/test/
"""
import json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)  # the repo root
TEST = '--test' in sys.argv
DEST = os.path.join(OUT, 'test') if TEST else OUT  # where the pages are written
# in the test copy: hide from search engines, show a TEST badge, count nothing
HIDE = '<meta name="robots" content="noindex,nofollow">\n' if TEST else ''
BADGE = '<div style="position:fixed;right:10px;bottom:10px;z-index:99;background:#c8371e;color:#fff;font:700 14px/1 system-ui,sans-serif;padding:8px 12px;border-radius:16px">TEST</div>\n' if TEST else ''
LIVE = "false" if TEST else "location.hostname==='nitkan7.github.io'"
if TEST:
    shutil.rmtree(DEST, ignore_errors=True)

ns = {}
exec(open(os.path.join(HERE, 'street.py')).read(), ns)
main, PAL = ns['main'], ns['PAL']

GAMES = [
    # folder, page title, one-line description
    ('lock-manager', 'You are the Lock Manager', 'Grant or wait? 4 rounds, 17 decisions.'),
    ('lock-escalation', 'What is lock escalation?', 'Thousands of small locks turn into one big one.'),
    ('purge', 'Lock escalation in production', 'The nightly purge ran late. You pick the fix.'),
]

# ---------- the street page ----------
body = main[main.index('<x-dc>') + 6: main.index('</x-dc>')]
body = re.sub(r'<helmet>.*?</helmet>', '', body, flags=re.S)

# SVG attributes can't hold var(): move every {{t.x}} attribute of a tag into one style attribute
def fix_tag(m):
    tag = m.group(0)
    found = re.findall(r'\s([\w-]+)="\{\{t\.(\w+)\}\}"', tag)
    if not found:
        return tag
    tag = re.sub(r'\s([\w-]+)="\{\{t\.(\w+)\}\}"', '', tag)
    style = ';'.join(f'{a}:var(--{k})' for a, k in found)
    return tag.replace('<', '<', 1).rstrip('>').rstrip() + f' style="{style}">'
body = re.sub(r'<(?:rect|path|circle|g)\b[^>]*>', fix_tag, body)
body = re.sub(r'\{\{t\.(\w+)\}\}', r'var(--\1)', body)

# the time-of-day switch: plain buttons instead of the mockup's loop
buttons = ''.join(f'<button type="button" class="tod" data-t="{k}" aria-pressed="false">{v}</button>'
                  for k, v in [('auto', 'Now'), ('morning', 'Morning'), ('day', 'Day'), ('evening', 'Evening'), ('night', 'Night')])
body, n = re.subn(r'<div style="[^"]*padding-bottom: 14px[^"]*">\s*<span[^>]*>Time of day:</span>.*?</sc-for>\s*</div>\s*', '', body, flags=re.S)
assert n == 1, 'time of day row not found'
assert '{{' not in body, re.findall(r'.{40}\{\{.{40}', body)

css_vars = '\n'.join(
    f'html[data-time={k}]{{' + ';'.join(f'--{n}:{v}' for n, v in p.items() if n != 'label') + '}'
    for k, p in PAL.items())
labels = json.dumps({k: p['label'] for k, p in PAL.items()})

index = f'''<!DOCTYPE html>
<html lang="en" data-time="night">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>SQL Dex Arcade: games and simulations for SQL Server</title>
<meta name="description" content="Games and simulations about how SQL Server works inside. Be the Lock Manager, watch lock escalation happen, and more.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap">
<script>
// pick the street's look from the reader's clock before the page paints
(function(){{var h=new Date().getHours();document.documentElement.dataset.time=h>=5&&h<10?'morning':h>=10&&h<17?'day':h>=17&&h<20?'evening':'night'}})();
</script>
<style>
{css_vars}
/* laptops and bigger: show everything at 80%, like the browser's own zoom (the street's height uses vw, which zoom doesn't scale, so it gets its own size) */
@media (min-width:1024px){{html{{zoom:.8}}.walk svg{{height:clamp(250px,35vw,500px)}}}}
/* the street: full width on big screens; on narrower ones it keeps its size and you swipe along it */
.street{{position:relative}}
.walk svg{{display:block;width:100%;height:clamp(250px,29vw,400px)}}
.walk a,.shop{{cursor:pointer}}
.go,.hint{{display:none}}
@media (max-width:1023px){{
.walk{{overflow-x:auto;overscroll-behavior-x:contain;scrollbar-width:none}}.walk::-webkit-scrollbar{{display:none}}
.walk svg{{width:996px;height:280px}}
.go{{display:grid;place-items:center;position:absolute;top:168px;width:44px;height:44px;border-radius:22px;border:0;background:rgba(20,18,16,.62);color:#fff;font:700 28px/1 system-ui,sans-serif;cursor:pointer;transition:opacity .3s}}
#goL{{left:8px}}#goR{{right:8px}}.go.off{{opacity:0;pointer-events:none}}
.hint{{display:block;position:absolute;left:50%;top:10px;transform:translateX(-50%);white-space:nowrap;background:rgba(20,18,16,.72);color:#fff;font-size:15px;font-weight:600;padding:6px 14px;border-radius:16px;transition:opacity .5s}}
.hint.off{{opacity:0}}
}}
.toast{{position:absolute;left:50%;bottom:56px;transform:translateX(-50%);white-space:nowrap;background:#141210;color:#ffe27a;font-size:15px;font-weight:700;padding:8px 16px;border-radius:18px;opacity:0;pointer-events:none;transition:opacity .3s}}
.toast.on{{opacity:1}}
@media (prefers-reduced-motion:reduce){{.go,.hint,.toast{{transition:none}}}}
body{{margin:0}}
a:focus-visible,button:focus-visible{{outline:3px solid #1d5bb8;outline-offset:3px}}
a[href]:hover h3{{text-decoration:underline}}
</style>
</head>
<body>
{body}
<script>
(function(){{
// the street follows the reader's clock; look again every 10 minutes
function now(){{var h=new Date().getHours();return h>=5&&h<10?'morning':h>=10&&h<17?'day':h>=17&&h<20?'evening':'night'}}
setInterval(function(){{document.documentElement.dataset.time=now()}},600000);
// the street: start at the Kitchen, swipe or tap the arrows to walk along it, tap a closed shop to hear when it opens
var walk=document.getElementById('walk'),L=document.getElementById('goL'),R=document.getElementById('goR'),hint=document.getElementById('hint'),toast=document.getElementById('toast'),svg=walk.querySelector('svg'),moved=false,tt=0;
function centre(){{walk.scrollLeft=svg.clientWidth*640/1280-walk.clientWidth/2;edges()}}
function edges(){{var max=walk.scrollWidth-walk.clientWidth;L.classList.toggle('off',walk.scrollLeft<4);R.classList.toggle('off',walk.scrollLeft>max-4)}}
var still=matchMedia('(prefers-reduced-motion: reduce)').matches;
function step(d){{walk.scrollBy({{left:d*walk.clientWidth*.7,behavior:still?'auto':'smooth'}})}}
L.addEventListener('click',function(){{step(-1)}});R.addEventListener('click',function(){{step(1)}});
var first=true;walk.addEventListener('scroll',function(){{edges();if(first){{first=false;return}}if(!moved){{moved=true;hint.classList.add('off')}}}},{{passive:true}});
[].forEach.call(document.querySelectorAll('.shop'),function(g){{g.addEventListener('click',function(){{toast.textContent=g.dataset.name+': opening soon';toast.classList.add('on');clearTimeout(tt);tt=setTimeout(function(){{toast.classList.remove('on')}},1800)}})}});
var lastW=innerWidth;addEventListener('resize',function(){{if(innerWidth!==lastW){{lastW=innerWidth;centre()}}}});
centre();
// count visits on the live site only
if({LIVE}){{var i=new Image();i.src='https://hits.sh/nitkan7.github.io/arcade.svg';}}
}})();
</script>
</body>
</html>
'''
index = index.replace('<head>\n', '<head>\n' + HIDE, 1).replace('<body>\n', '<body>\n' + BADGE, 1)
os.makedirs(DEST, exist_ok=True)
open(f'{DEST}/index.html', 'w').write(index)

# ---------- each game: game.html (the piece itself) + index.html (a page around it) ----------
for folder, title, line in GAMES:
    game = os.path.join(OUT, folder, 'game.html')
    if not os.path.exists(game):
        raise SystemExit(f'{folder}/game.html is missing')
    if 'frameElement' not in open(game).read():
        print(f'warning: {folder}/game.html does not resize its frame: paste tools/embed-snippet.html before </body>')
    issue = ('https://github.com/nitkan7/arcade/issues/new?title=' + title.replace(' ', '%20').replace('?', '%3F') +
             '%3A%20&body=Which%20step%20or%20round%3A%0A%0AWhat%20was%20wrong%20or%20confusing%3A%0A')
    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · SQL Dex Arcade</title>
<meta name="description" content="{line}">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#e7e4df,#171513);--panel:light-dark(#fff,#24211e);--ink:light-dark(#141210,#f3efe9);--soft:light-dark(#5d5750,#b3aba1)}}
/* laptops and bigger: show everything at 80%, like the browser's own zoom */
@media (min-width:1024px){{html{{zoom:.8}}}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.4 "Schibsted Grotesk",system-ui,sans-serif}}
.bar{{background:#1d2b4d;color:#fff}}
.in{{max-width:900px;margin:0 auto;padding:0 16px}}
.bar .in{{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:4px 16px;min-height:52px}}
@media (max-width:560px){{.bar span{{display:none}}}}
.bar a{{color:#ffe27a;font-weight:700;text-decoration:none;padding:12px 0}}
.bar span{{color:#d5dcef;font-size:15px}}
/* start the game at the screen's height under the bar, like when it's opened on its own; it grows from there if it needs more */
iframe{{display:block;width:100%;height:calc(100vh - 60px);height:calc(100dvh - 60px);min-height:520px;border:0;margin:8px 0 0}}
.fb{{display:flex;flex-wrap:wrap;align-items:center;gap:10px 14px;padding:16px 0 28px;border-top:1px solid color-mix(in srgb,var(--ink) 15%,transparent);margin-top:8px}}
.fb button{{font:600 16px/1 inherit;font-family:inherit;min-height:44px;padding:0 16px;border-radius:22px;border:1.5px solid var(--ink);background:none;color:var(--ink);cursor:pointer}}
.fb button:disabled{{opacity:.45;cursor:default}}
.fb a{{color:light-dark(#1d5bb8,#7fb0ff);font-weight:600}}
#thanks{{font-weight:600}}
a:focus-visible,button:focus-visible{{outline:3px solid #1d5bb8;outline-offset:3px}}
</style>
</head>
<body>
<div class="bar"><div class="in"><a href="../">← SQL Dex Arcade</a><span>Games and simulations for SQL Server</span></div></div>
<div class="in">
<iframe src="game.html" title="{title}"></iframe>
<div class="fb">
<span>Was this fun?</span>
<button type="button" data-v="up" aria-label="Yes, it was fun">👍 Yes</button>
<button type="button" data-v="down" aria-label="Not really">👎 Not really</button>
<span id="thanks" aria-live="polite"></span>
<a href="{issue}" target="_blank" rel="noopener">Something wrong or confusing? Tell me on GitHub</a>
</div>
</div>
<script>
(function(){{
var live={LIVE},base='https://hits.sh/nitkan7.github.io/arcade/{folder}',key='arcade-vote-{folder}';
function count(name){{if(live){{var i=new Image();i.src=base+name+'.svg';}}}}
count('');
var btns=[].slice.call(document.querySelectorAll('.fb button')),done=false;
try{{done=!!localStorage.getItem(key)}}catch(e){{}}
function thank(){{btns.forEach(function(b){{b.disabled=true}});document.getElementById('thanks').textContent='Thanks!'}}
if(done)thank();
btns.forEach(function(b){{b.addEventListener('click',function(){{count('/'+b.dataset.v);try{{localStorage.setItem(key,b.dataset.v)}}catch(e){{}}thank()}})}});
}})();
</script>
</body>
</html>
'''
    page = page.replace('<head>\n', '<head>\n' + HIDE, 1).replace('<body>\n', '<body>\n' + BADGE, 1)
    if TEST:
        os.makedirs(f'{DEST}/{folder}', exist_ok=True)
        shutil.copy(game, f'{DEST}/{folder}/game.html')
    open(f'{DEST}/{folder}/index.html', 'w').write(page)

print(('test copy in test/: ' if TEST else 'built: ') + 'index.html and', ', '.join(f'{f}/index.html' for f, _, _ in GAMES))
