# How to change this guide (for Claude, or anyone)

The owner plays the game with the guide and sends a list of notes. Each note starts with the step's id in brackets, so there is no need to read the big files.

## Steps
1. `git clone https://github.com/YOREPHI/gta6-run` and work in that folder. It is the newest version.
2. For every note: `python3 tools/guide.py show ID`, then change it with `text`, `set`, `add` or `move`. Run the tool without words for its help.
3. What the owner saw in the game counts more than a website. Look something up only when a note is unclear or when it would change other steps. If a note and good sources disagree, say so.
4. Ask whether the same mistake can sit in other steps too: `tools/guide.py find WORDS`.
5. `python3 tools/guide.py check`, then `bump`.
6. Publish: upload only the changed files at github.com/YOREPHI/gta6-run/upload/main. `bump` always changes route.json, version.json and sync.js, so those three go up every time. One upload holds at most about 3.8 MB in total through the browser tool. The site follows after one or two minutes.
7. Never change an id: the owner's ticks hang on them.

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
- Plain short words, no clutter, no made-up challenges.
