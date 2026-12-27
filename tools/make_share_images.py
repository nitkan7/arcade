"""Makes the share-card pictures (1200 x 630) that LinkedIn, WhatsApp, Slack and X show when someone posts an arcade link.

Writes share.png at the root (the street) and <game>/share.png for every game in build_site.py's GAMES.
Each picture is the game's card art from street.py, with its title and one-line description underneath.
build_site.py points each page's share tags at these files, so run this after adding a game (or changing its title or art),
then run build_site.py.

Needs Python Playwright and a Chrome:  pip install playwright  (uses /usr/bin/google-chrome if it's there,
otherwise run `playwright install chromium` once). The font is Schibsted Grotesk; install it locally or the picture
falls back to the system font.

Run from anywhere:  python3 tools/make_share_images.py
"""
import ast, html, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)  # the repo root

ns = {}
exec(open(os.path.join(HERE, 'street.py')).read(), ns)

# read GAMES from build_site.py without running it (running it writes the pages)
src = open(os.path.join(HERE, 'build_site.py')).read()
GAMES = next(ast.literal_eval(n.value) for n in ast.parse(src).body
             if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'GAMES')

# which card art goes with which game (the same art as its card on the street page)
ART = {'lock-manager': 'art4', 'lock-escalation': 'art1', 'purge': 'art2', 'blocking': 'art3', 'isolation-levels': 'art5', 'sql-server-architecture': 'art6', 'scheduler': 'art7'}
missing = [g[0] for g in GAMES if g[0] not in ART]
if missing:
    raise SystemExit(f'no card art for {", ".join(missing)}: add it to ART in tools/make_share_images.py')

W, H = 1200, 630

def picture(art_svg, art_h, art_bg, title, line):
    """One share card: the art on top, the title and line on a white band underneath."""
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap">
<style>
*{{box-sizing:border-box}}
html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden}}
body{{font-family:'Schibsted Grotesk',system-ui,sans-serif;background:#fff;color:#141210}}
.art{{height:{art_h}px;background:{art_bg};overflow:hidden}}
.art svg{{display:block;width:{W}px!important;height:{art_h}px!important}}
.txt{{height:{H - art_h}px;padding:0 52px;display:flex;flex-direction:column;justify-content:center;gap:8px;border-top:6px solid #141210}}
.top{{display:flex;justify-content:space-between;align-items:baseline;font-size:22px;font-weight:700}}
.top b{{color:#c8371e}} .top span{{color:#5d5750;font-weight:600}}
h1{{margin:0;font-size:54px;line-height:1.08;letter-spacing:-.015em;white-space:nowrap}}
p{{margin:0;font-size:27px;line-height:1.3;color:#5d5750;white-space:nowrap}}
</style></head><body>
<div class="art">{art_svg}</div>
<div class="txt">
<div class="top"><b>SQL Dex Arcade</b><span>nitkan7.github.io/arcade</span></div>
<h1>{html.escape(title)}</h1>
<p>{html.escape(line)}</p>
</div>
</body></html>'''

# after the font is in: shrink the title and line until each fits on one line
FIT = """async () => {
  await document.fonts.ready;
  for (const el of document.querySelectorAll('h1,p')) {
    let s = parseFloat(getComputedStyle(el).fontSize);
    while (el.scrollWidth > el.clientWidth && s > 16) el.style.fontSize = (s -= 1) + 'px';
  }
}"""

def fit(svg):
    """Card art keeps its own proportions and shows whole (its labels sit at the edges);
    the strips left at the sides get the art's own background colour."""
    bg = re.search(r'<rect x="0" y="0" width="540" height="220" rx="0" fill="([^"]+)"', svg).group(1)
    return re.sub(r'<svg ', '<svg preserveAspectRatio="xMidYMid meet" ', svg, count=1), bg

jobs = [('', ns['street'](ns['PAL']['night'], ''), 360, ns['PAL']['night']['sky'],
         'Play SQL Server from the inside', 'Games and simulations: become one part of SQL Server and make its decisions.')]
for folder, title, line, *_ in GAMES:
    svg, bg = fit(ns[ART[folder]])
    jobs.append((folder, svg, 420, bg, title, line))

from playwright.sync_api import sync_playwright
chrome = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=chrome) if chrome else pw.chromium.launch()
    page = browser.new_page(viewport={'width': W, 'height': H})
    for folder, svg, art_h, bg, title, line in jobs:
        page.set_content(picture(svg, art_h, bg, title, line), wait_until='domcontentloaded')
        page.evaluate(FIT)
        path = os.path.join(OUT, folder, 'share.png')
        page.screenshot(path=path)
        print('wrote', os.path.relpath(path, OUT))
    browser.close()
