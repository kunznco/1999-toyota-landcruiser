# Project notes

This file helps people and coding assistants who work on the project. [README.md](README.md) describes the project itself.

## What this edition is

This is a manual for the 1999 US truck only (UZJ100, 2UZ-FE without VVT-i, A343F). It started from the [Land Cruiser 100 manual by Guthrie Alexander](https://github.com/guthriealexander/land-cruiser-100), which describes a 2006 truck. The owner's decision: the page shows 1999 facts and nothing else. It never compares years, and it never shows a 2006 value.

- The system files in `src/page` (`brk.txt`, `eng.txt` and the others), `pn.json`, `proc.json` and `evidence.json` still hold the raw 2006 text. `src/page/only99.txt` turns it into the 1999 page each time the page starts. `src/page/y1999.json` holds the 1999 facts, and `src/page/y1999.txt` shows them. [knowledge/1999-FACTS.md](knowledge/1999-FACTS.md) is the same data as text.
- A value with no 1999 source becomes a blank, `____`, and the step stays. This goes for a torque, a pressure, a clearance, a resistance, an amount, a tool number and a pin. A sentence about a thing that a 1999 does not have goes away.
- The keys of a system in `systems`: `note` is the 1999 fact at the top of the system. `repairs` holds one 1999 fact for a repair, as text. `hold` lists the repairs that wait for the 1999 repair manual: the page names them under "Not in this manual yet". `drop` lists the symptoms and states of another year. `keep` lists the values that a 1999 source gives, so they do not become blanks. `bare` hides the Learn text of the system. `say` replaces a text. `gone` takes the whole system off the page.
- `done` marks a system whose texts were written again from 1999 sources only. `only99.txt` leaves its texts as they are, so never write a value there that no 1999 source gives. The brakes, the engine, the ignition, the driveline, the steering, the climate, the cooling, the fuel, the starting and the exhaust are done. `only99_test.js` still checks each value of a step against `keep`.
- To fill a blank: add the value to `keep`, word for word as in the step, and add the source to `src`. To bring back a repair: check each step with the 1999 repair manual, correct the step, and take its name out of `hold`.
- `only` in `src/page/y1999.json` holds the same lists for the whole page: `keep`, the trouble codes that stay (`codes`), the 1999 torques of a part (`torque`), part names (`names`), close-ups that go away (`views`) and the sections that stay (`extras`).
- The page has no circuits and no pins until a 1999 wiring diagram (EWD353U) is on hand.
- The outer body of the 3D model is a 1999 body in some parts. `src/lc_year.py` holds the switch for the model year, and [knowledge/1999-BODY.md](knowledge/1999-BODY.md) lists each part, its state and its source. A shape that comes from a photo is an estimate, so say this in that file.
- The list `parts` in `src/page/y1999.json` names the parts of the 2006 model that a stock 1999 truck does not have. With the fit `absent`, the page never shows the part. An entry with the fit `differs` names a part with a 1999 note on its card, and the page shows the part. An entry with the fit `option` names a part that only a truck with the option has: the page leaves it out of the whole truck, but the search finds it. Each entry needs a note and a source. Write the note as a plain 1999 fact, with no other year in it.
- `fuses` and `specs` in `src/page/y1999.json` hold the 1999 fuse list and the 1999 owner values (bulbs, fluids, pressures, towing limits), each with the page of the 1999 owner's manual. The page shows them in the 1999 notes and in the search.
- The fuse map (`src/page/fuse.txt`) shows the 1999 blocks, positions and fuses from `fuses`. A number in the map is a 1999 number. `src/page/fuses.json` still holds the 2006 fuses, because the 3D parts and the wires use them. The list `same` in `fuses` links a 2006 number to the 1999 number of the fuse with the same name, the same rating and the same use. The two owner's manuals were compared for it: OM60B63U, pages 345 to 347, and OM60850U, pages 244 to 246. Position 75 has no number in the 2006 manual, so its use comes from the 2006 wiring book. Only these fuses get a link to a part or a wire, and the button to the 3D model shows only when the fuse is in the same block in both years. Never add a pair from the name alone: DIFF is on both lists, but it feeds the rear differential lock on a 1999 and the four-wheel drive on a 2006.
- The search leaves out what the page leaves out. A part with the fit `option` gets the mark "Only with the option".
- `pn` in `src/page/y1999.json` holds the part numbers that Toyota's parts site lists for a 1999 truck. The part card shows only these numbers. A part with no entry says that its number is not on file yet. Add a number only after you see it on the site with the vehicle set to 1999, and look up parts by hand, a few at a time.
- Each fact needs a source. Never write a 1999 value from memory. A torque, a pin, a wire color or a part number counts as 1999 data only when a 1999 source gives it.
- A source is a link to a page that may show it (Toyota, NHTSA, EPA, a parts catalog, a forum thread), or a Toyota book named by its number with no link.
- Toyota TIS is not a source for this repository. Its terms of use do not allow a subscriber to publish its data or to collect it with software. Put nothing from TIS here, and do not sign in to TIS for the owner. [knowledge/1999-TIS.md](knowledge/1999-TIS.md) says how the owner gets the 1999 books and what to look up first.
- Keep the credit to the original project in the page, the README and `LICENSE-CONTENT.md`. The CC BY license needs it.
- This repository is public. Put nothing about one owner or one truck in it: no VIN, license plate, registration, address or purchase record.

## Answer a repair question

For a 1999 truck, use the page or [knowledge/1999-FACTS.md](knowledge/1999-FACTS.md). If they have no value, say so and name the 1999 repair manual (RM661U). The tables in `knowledge` and its search index hold the raw 2006 data. Never give a value from them as a 1999 value.

To look something up in the raw data:

1. Build the search index once, as described in "Build the tables".
2. Search it: `python -X utf8 knowledge/search.py "front brake pads"`. `-k` limits the search to one kind: `repair`, `symptom`, `code`, `circuit`, `part`, `check` or `system`. `-f` prints the full text.
3. Read `knowledge/OPEN-POINTS.md` for values that are not settled.
4. Name the source of each value. If no file gives the value, say so. Never guess a torque, a pin, a wire color or a part number.
5. Give the safety warning of the system before the steps.

Grade A is 2006 US factory evidence. Grade B is earlier or related evidence. Grade C is another market. Grade D is general guidance.

## Rules for changes

- Put no manual pages, manual text or listing photos in this repository. Write each repair step in your own words.
- Do not link to sites that share copies of manuals. Name the article number, the book and the page.
- If you change a repair, also change its source in `src/page/proc.json`.
- If you add a close-up view to `src/page/inspect.txt`, also add its key to `src/page/views.txt`.

## Build the page

```
python -X utf8 src/page/assemble.py
```

The command puts `src/page/shell.html` and the `.txt` file of each system together in `viewer/index.html`. With `test`, it also writes `viewer/_t.html` for the scripts in `src/tests`.

The model on the page has three files. `outside.glb.gz` comes first, so the truck can turn early. The other two follow. To make them again after a model change, put `parts.glb` and `parts2.glb` in `viewer`. The release has both files.

The files `motion.json`, `pieces.json` and `fast_dir.json` in `src/page` hold the removal directions, the loose pieces and the bolt sides. If you change the shape of a part, make them again as described in `src/tools/motion/README.md`.

## Build the tables

You need Node.js and Python. Make the `out` folder first if it is not there.

```
node src/knowledge/dump_page.mjs out/dump.json
python -X utf8 src/knowledge/build_index.py out/dump.json
```

These commands write the tables in `knowledge` and the search index `knowledge/index.db`.

## Build the 3D model

You need Blender, Node.js, Python and a Bash shell. The scripts run on Windows with Git Bash and on macOS. They look for Blender in `C:\Tools\Blender\current` and for Python as `python`. Set `BLENDER` and `PYTHON` if yours are different. On macOS with Blender from Homebrew, put `BLENDER=blender PYTHON=python3` before each command. A full build takes about 10 minutes on a recent Mac with Blender 5.3.

Two checks need files that are not in this repository: the connector check needs the owner's copy of the manual index, and the overlap comparison needs `model/clashes.csv`. The script skips a check when its file is not there, and says so.

1. Run `bash src/tools/realtime.sh 1`. Read `joints.txt` and `overlaps.txt` in `out/tmp/rt-1`, and correct the errors first.
2. Run `bash src/tools/realtime.sh 1 export`. This writes the Blender file, the GLB files and the part list.
3. Build the page and the tables.

Coordinates are in millimeters from the front axle. x goes to the rear, y to the left and z up. The part data is in `src/lc_parts.py`, `src/ids.py` and `src/lc_torque.py`.

## The 1999 service plan

`src/page/service.json` holds the plan, from Toyota's 1999 scheduled maintenance guide. `src/page/service.txt` shows it. An item is due at a stop when the stop is a multiple of its miles: `n` for normal use and `h` for hard use. If an item names a repair, the name must be a repair of that system in the page.

After a change, run `python3 -X utf8 src/knowledge/service_md.py` to make `knowledge/1999-SERVICE.md` again, and run `python3 src/tools/run_tests.py service`.

The plan keeps the reader's miles, use and done marks in one `localStorage` entry, `lc100.service`, in the reader's browser only. The button "Forget my truck" removes it. Keep nothing else about the reader, and send nothing. Do not add more browser storage without the owner's decision.

## The copy on the device

`src/page/sw.js` is the service worker. `assemble.py` writes it to `viewer/sw.js` with the list of files, each with a short hash, so build the page after each change of a file in `viewer`. The worker keeps the page, the model, three.js and the icons in the cache `lc100-copy`. A newer build takes its changed files first and then waits. It takes over when the reader presses "Load it", or when no page of the manual is open. So the page and the model in the copy always come from one build. It answers only for these files, and it holds nothing about the reader. `src/page/offline.txt` starts it on https only. For a test on this computer, run `python3 src/tools/run_tests.py offline`. It opens the page with `?offline` in the address, and the test removes the copy at its end.

`viewer/manifest.webmanifest` and the icons from `src/tools/make_icons.py` let a phone add the manual to its home screen.

## The job sheet

`src/page/sheet.txt` makes the job sheet of the open repair. It reads each step from the step panel, so the sheet and the screen cannot differ. Do not write the steps or the values a second time for the sheet. `python3 src/tools/run_tests.py sheet` checks it.

## Test the page

```
python3 -X utf8 src/page/assemble.py test
python3 src/tools/run_tests.py
```

The second command runs `only99_test.js`, `fuse_test.js`, `y1999_test.js` and `page_test.js` in a Chrome with no window, and takes less than one minute. It prints one line for each test, with pass or fail and the counts. The exit code is 0 only when each test passed. It needs Google Chrome and Python, and nothing to install.

- `only99_test.js` reads each screen, step, code and part card. It fails on a word of another model year, and on a value with no 1999 source.
- To run other tests, give their names: `python3 src/tools/run_tests.py service sheet`. A name is a file `src/tests/<name>_test.js`.
- The command finds a free port. Use `--port` to set the port of your lane.
- The command does not build the page. It stops when `viewer/_t.html` is older than the page or its sources.
- Compare the counts with the last run. A count that goes down means that something is gone from the page.
- To look at a failure by hand, start `python3 src/tools/open_manual.py --test --no-open --port <port>` with the port of your lane, open `/_t.html` and load the test there. Keep the tab in front: a tab in the background does not draw, so the height check fails.

## Put the page on the web

The page is at https://1999-toyota-landcruiser.vercel.app. Vercel serves the `viewer` folder, as `vercel.json` says, with no build step. So build the page first and commit `viewer/index.html`.

Each pull request gets a preview link from Vercel. A merge to `main` puts the page on the web. Do not deploy by hand.

`wrangler.jsonc` and `viewer/_headers` come from the 2006 project, which uses Cloudflare. This edition does not use them.

## Work in several sessions at once

More than one session can work on this repository at the same time. Each session takes one lane. It works in its own worktree and branch, and it opens its own pull request. Two sessions never take the same lane.

| Lane | What it changes | Its files | Test port |
|---|---|---|---|
| Model, outside | The outer body and the parts under the truck | The `src/lc_*.py` files of the body, `knowledge/1999-BODY.md` | 4196 |
| Model, cabin | The dash, the seats, the trim and the controls | The `src/lc_*.py` files of the cabin, `knowledge/1999-BODY.md` | 4195 |
| Part numbers | 1999 part numbers | `pn` in `src/page/y1999.json` | 4194 |
| Fuse map | The 1999 fuse positions on the page | `src/page/fuse.txt`, `src/page/fuses.json`, `fuses` in `src/page/y1999.json` | 4193 |
| Systems and repairs | The facts of each system and repair | `systems`, `glance`, `only`, `open` and `sources` in `src/page/y1999.json` | 4192 |

Rules for all lanes:

- Change only the files of your lane. If you need a change in another lane, say so in your pull request and do not make it.
- `src/lc_mat.py`, `src/lc_year.py`, `src/lc_parts.py` and `src/ids.py` belong to both model lanes. Add lines to them, and do not rearrange them.
- In `src/page/y1999.json`, change only the keys of your lane, and add each `parts` entry at the end of the list. If a merge shows a conflict there, keep both sides. For `edition.checked`, keep the later date.
- Never merge a built file by hand. The built files are `viewer/index.html`, `viewer/sw.js`, `knowledge/1999-FACTS.md` and `knowledge/1999-SERVICE.md`. After you merge `main` into your branch, take either side and build them again.
- Only a model lane runs `src/tools/realtime.sh` and commits `viewer/*.glb.gz`. A build makes all three files new each time, so two model branches always conflict there. The model lane that merges second merges `main`, takes the three files from `main`, runs the full build again and runs the tests again.
- A full build uses the whole processor. Look with `pgrep -il blender` first, and wait if another full build runs. The quick builds of `src/tools/body_only.py` and `src/tools/cabin_only.py` can run at any time.
- Only the lane of the part numbers opens Toyota's parts site. Two sessions on the site at the same time are not "by hand, a few at a time".
- Before you ask for the owner's OK: merge `main`, build the page with `test`, and run `python3 src/tools/run_tests.py` again.
- Use the test port of your lane. Port 4199 is the owner's own copy of the manual.
