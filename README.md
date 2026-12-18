# SQL Dex Arcade

Games and simulations for SQL Server, by Nithish. Play them at https://nitkan7.github.io/arcade/

The long stories behind them are on the blog: https://nitkan7.github.io

## What's where

| Path | What it is | Edited by hand? |
|---|---|---|
| `index.html` | The street page | No, built by `tools/build_site.py` |
| `<game>/index.html` | The page around a game: back link, 👍/👎, "Something wrong?" link | No, built by `tools/build_site.py` |
| `<game>/game.html` | The game itself | Yes |
| `tools/street.py` | The street drawing, the cards and the "Opening next" shops | Yes |
| `tools/build_site.py` | Builds the pages above; the list of games is at the top | Yes |
| `tools/embed-snippet.html` | Lets a game follow the blog's light/dark switch and resize its frame | Copy into new games |

Games now: `lock-manager`, `lock-escalation`, `purge`.

## Adding a game

1. Make `<game>/game.html` and paste `tools/embed-snippet.html` just before `</body>`.
2. Add the game to `GAMES` in `tools/build_site.py`.
3. Add its card in `tools/street.py`, and take its shop out of "Opening next" if it was there.
4. Run `python3 tools/build_site.py` and open `index.html` in a browser.

## Embedding a game in a blog post

```html
<iframe src="/arcade/lock-manager/game.html" title="You are the Lock Manager" style="width:100%;height:700px;border:0"></iframe>
```

The game grows the frame to fit, and follows the blog's light/dark switch.

## Counting

Visits and 👍/👎 are counted with [hits.sh](https://hits.sh), only on `nitkan7.github.io`. To see a count, open the image address with `/` in place of `.svg`, for example https://hits.sh/nitkan7.github.io/arcade/lock-manager/ or https://hits.sh/nitkan7.github.io/arcade/lock-manager/up/

Found something wrong? Open an issue.

Not affiliated with Microsoft. SQL Server is a trademark of Microsoft.
