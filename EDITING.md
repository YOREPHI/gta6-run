# How to change this guide (for Claude, or anyone)

The owner plays the game with the guide and sends a list of notes. Each note starts with the step's id in brackets, so there is no need to read the big files.

## Steps
1. `git clone https://github.com/YOREPHI/gta6-run` and work in that folder. It is the newest version.
2. For every note: `python3 tools/guide.py show ID`, then change it with `text`, `set`, `add` or `move`. Run the tool without words for its help.
3. What the owner saw in the game counts more than a website. Look something up only when a note is unclear or when it would change other steps. If a note and good sources disagree, say so.
4. ALWAYS sweep the whole guide for the same kind of mistake, not only the step in the note: `tools/guide.py find WORDS`, then check every hit against good sources and fix them in the same update. Say how many others you found.
5. `python3 tools/guide.py check`, then `bump`.
6. Publish: upload only the changed files at github.com/YOREPHI/gta6-run/upload/main. `bump` always changes route.json, version.json and sync.js, so those three go up every time. One upload holds at most about 3.8 MB in total through the browser tool. The site follows after one or two minutes.
7. Never change an id: the owner's ticks hang on them.

## Long jobs
The owner's PC has `Documents/GTA 6 The Ultimate Guide` with `Route tools.zip`: the line drawer (`reroad.py`) and the route optimiser. Normal fixes do not need it, the app draws missing lines itself. Put new versions of files there instead of sending downloads.

## Files
- items.json: texts of missions, quests, events. Fields: t title, how steps, av what can go wrong, bt best time, bc best choice, rw reward, wh where, op opens when, due last mission before it is gone (place in order.json), cl what closes it, need what to bring, src sources.
- pins.json: single spots on the map. n name, d how to get it, l drive, x and y place.
- route.json: seq = the stops of every drive in order, `@...` to `@back` is a boat or plane trip. gear = vehicles and diving gear per drive. road = drawn line; where a piece is missing the app finds the road itself. stops = places of the items, af = needs this first. win = drives in which a step may show.
- order.json: missions in order. Drive N is the free time before mission N, counted from 0.
- events.json: random events. extras.json: stashes, safes, meteorites. learn.json: How to play.
- app.js: the page. roads.bin: road map for the line. tiles and tiles2: the two map pictures.

## Rules of the owner
- Nothing before its trigger, nothing for two people while the other one is away, nothing that gives cars or watches before they can be kept (money is fine).
- Say before the drive which vehicle is needed and where one stands. For dives name only boats and docks with diving gear.
- Nothing may be left after the credits. Every single thing has its own stop before Abe's door (drive 118, `fin` in route.json, shows all that is still open). Only things that cannot exist earlier wait: Brian's 1922 with Jason's old car, and the 100% page.
- Never bundle things that lie in different places into one list entry. Each gets its own pin: `gn` = unique guns with a gold icon (all 130 are covered), `eg` = sights.
- Plain short words, no clutter, no made-up challenges.
