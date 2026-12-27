"""Builds SQL Dex Arcade's generated pages: index.html (the street) and <game>/index.html (the page around each game).

Run from anywhere:  python3 tools/build_site.py
Each game's own game.html is written by hand and never touched here.
To add a game: add its folder with game.html, add it to GAMES below, add its card in street.py,
add its art to ART in make_share_images.py and a line to SHARE_ALT below, run make_share_images.py, then run this.

Testing live without anyone knowing:  python3 tools/build_site.py --test
writes a full copy into test/ (games included), marked TEST, hidden from search engines, and not counted.
Commit only test/ to main to try it at https://nitkan7.github.io/arcade/test/
"""
import html, json, os, re, shutil, sys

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
# share cards (what LinkedIn, WhatsApp, Slack and X show for a link) need full addresses
SITE = 'https://nitkan7.github.io/arcade/' + ('test/' if TEST else '')

ns = {}
exec(open(os.path.join(HERE, 'street.py')).read(), ns)
main, PAL = ns['main'], ns['PAL']

GAMES = [
    # folder, page title, one-line description
    ('lock-manager', 'You are the Lock Manager', 'Grant or wait? 4 rounds, 17 decisions.'),
    ('lock-escalation', 'What is lock escalation?', 'Thousands of small locks turn into one big one.'),
    ('purge', 'Lock escalation in production', 'The nightly purge ran late. You pick the fix.'),
    ('blocking', 'Blocking: you’re the Detective', 'Find the head blocker, then find out why it won’t let go. 4 rounds, 11 decisions.'),
    ('isolation-levels', 'Isolation levels: the wedding photographer', 'Each camera is an isolation level. 5 rounds, your own wedding album, and a final quiz.'),
    ('scheduler', 'Scheduler: who gets the CPU next?', 'A gym with one treadmill: follow a query from the queue to the CPU to the bench. 5 chapters, 7 questions.'),
    # a 4th item {'wide': True} gives a game a wide page on laptops, without the 80% zoom
    ('sql-server-architecture', 'SQL Server Architecture: you’re the query', 'Ride one query through every room of SQL Server, over one day: five moments, a power cut and rush hour.', {'wide': True}),
]

# what each share picture shows, for people who can't see it (pictures come from tools/make_share_images.py)
SHARE_ALT = {
    '': 'A street at night. The shops are parts of SQL Server; the Kitchen and the Detective’s office are open.',
    'lock-manager': 'A kitchen with two pots, one marked Shared and one Exclusive, and the question “Grant or wait?”',
    'lock-escalation': 'Thirty small red row locks turning into one big table lock.',
    'purge': 'One big red lock, a clock, and four blue sessions queued behind the lock.',
    'blocking': 'A cork board with sessions 52, 55 and 61 joined by red yarn, a magnifying glass, and the question “Who started it?”',
    'sql-server-architecture': 'SQL Server’s engine room as four coloured floors (network, relational engine, storage engine, disk) with a dotted route through the rooms, and a little envelope with a SELECT tag.',
    'isolation-levels': 'A wedding arch seen through a camera viewfinder, three guests, a printed family photo, and the question “What’s in your photo?”',
    'scheduler': 'A gym: one member running on the treadmill (RUNNING), two in the queue (RUNNABLE), one on the bench (SUSPENDED), and the question “Who gets the CPU next?”',
}

def share_tags(folder, title, line):
    """Open Graph and X tags for one page; the picture tags only if its share.png exists."""
    path = f'{folder}/' if folder else ''
    a = lambda v: html.escape(v, quote=True)
    tags = [f'<meta property="og:type" content="website">',
            f'<meta property="og:site_name" content="SQL Dex Arcade">',
            f'<meta property="og:title" content="{a(title)}">',
            f'<meta property="og:description" content="{a(line)}">',
            f'<meta property="og:url" content="{SITE}{path}">']
    if os.path.exists(os.path.join(OUT, path, 'share.png')):
        tags += [f'<meta property="og:image" content="{SITE}{path}share.png">',
                 '<meta property="og:image:width" content="1200">',
                 '<meta property="og:image:height" content="630">',
                 f'<meta property="og:image:alt" content="{a(SHARE_ALT.get(folder, title))}">',
                 '<meta name="twitter:card" content="summary_large_image">']
    else:
        print(f'warning: {path or "the street"} has no share.png: run tools/make_share_images.py')
        tags.append('<meta name="twitter:card" content="summary">')
    return '\n'.join(tags) + '\n'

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
{share_tags('', 'SQL Dex Arcade: play SQL Server from the inside', 'Games and simulations for SQL Server. Become one part of SQL Server and make its decisions.')}<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap">
<script>
// pick the street's look from the reader's clock before the page paints
(function(){{var h=new Date().getHours();document.documentElement.dataset.time=h>=5&&h<10?'morning':h>=10&&h<17?'day':h>=17&&h<20?'evening':'night'}})();
</script>
<style>
{css_vars}
/* laptops and bigger: show everything at 80%, like the browser's own zoom (the street's height uses vw, which zoom doesn't scale, so it gets its own size) */
@media (min-width:1024px){{html{{zoom:.8}}svg[aria-label^="A street"]{{height:clamp(250px,35vw,500px)!important}}}}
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
if TEST and os.path.exists(os.path.join(OUT, 'share.png')):
    shutil.copy(os.path.join(OUT, 'share.png'), f'{DEST}/share.png')

# ---------- each game: game.html (the piece itself) + index.html (a page around it) ----------
for folder, title, line, *more in GAMES:
    wide = bool(more and more[0].get('wide'))
    ZOOM = '' if wide else '@media (min-width:1024px){html{zoom:.8}}'
    WIDTH = 1500 if wide else 900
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
{share_tags(folder, title, line)}<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#e7e4df,#171513);--panel:light-dark(#fff,#24211e);--ink:light-dark(#141210,#f3efe9);--soft:light-dark(#5d5750,#b3aba1)}}
/* laptops and bigger: show everything at 80%, like the browser's own zoom */
{ZOOM}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.4 "Schibsted Grotesk",system-ui,sans-serif}}
.bar{{background:#1d2b4d;color:#fff}}
.in{{max-width:{WIDTH}px;margin:0 auto;padding:0 16px}}
.bar .in{{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:4px 16px;min-height:52px}}
@media (max-width:560px){{.bar span{{display:none}}}}
.bar a{{color:#ffe27a;font-weight:700;text-decoration:none;padding:12px 0}}
.bar span{{color:#d5dcef;font-size:15px}}
/* start the game at the screen's height under the bar, but no taller than 1.5x the screen's width, so tall phones don't stretch the scene; it grows from there if it needs more */
iframe{{display:block;width:100%;height:calc(100vh - 60px);height:min(calc(100dvh - 60px),150vw);min-height:520px;border:0;margin:8px 0 0}}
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
        if os.path.exists(os.path.join(OUT, folder, 'share.png')):
            shutil.copy(os.path.join(OUT, folder, 'share.png'), f'{DEST}/{folder}/share.png')
    open(f'{DEST}/{folder}/index.html', 'w').write(page)

print(('test copy in test/: ' if TEST else 'built: ') + 'index.html and', ', '.join(f'{g[0]}/index.html' for g in GAMES))
