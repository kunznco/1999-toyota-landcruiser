# 1999 Land Cruiser 100: interactive 3D repair manual

A 3D manual for the 1999 US Toyota Land Cruiser 100 (UZJ100). It shows the systems, the repairs, the fuses and the parts of a 1999 truck, and nothing of another model year.

![The 3D model of the 1999 truck](docs/truck.webp)

Each value on the page has a 1999 source. Where no 1999 source is on hand, the step stays and the value is a blank, `____`. Look up each blank in the 1999 repair manual (RM661U).

- [Facts of a 1999 truck](knowledge/1999-FACTS.md) lists every 1999 fact in this project with its source.
- The fuse map, the fuse list and the owner values (bulbs, fluids, tire pressures, towing limits) come from the 1999 owner's manual, each with its page.
- Click a part to see its name and its 1999 part number. A part with no number yet says so.
- The [service plan for a 1999](knowledge/1999-SERVICE.md) says what Toyota asks for at each mileage. Type the miles on the truck, and the page shows the next stop and opens each repair.
- The page keeps a copy of itself on the phone or computer after the first visit, about 30 MB. Then the manual opens with no network, and it can be added to the home screen.
- The service plan keeps your miles and your done marks in your browser only. A button removes them.
- Each repair has a job sheet: all its steps, fasteners and precautions on one plain page, with a box to tick at each step. Read it on a phone in the garage, or print it.

| Contents | Amount |
|---|---|
| Parts that you can select | 1,825 |
| Systems | 13 |
| Repairs, step by step in 3D | 51 |
| Repairs that wait for the 1999 repair manual | 19 |

> **Warning:** Nobody compared the repair steps with the 1999 repair manual yet. Before you work on a truck, read the same job in the Toyota manual for your year and your VIN. Wrong values can cause injury or damage. Airbags, brake pressure, fuel and refrigerant are dangerous.

This is an independent project. It is not connected with Toyota.

## Open the manual

**[Open the 3D manual in your browser](https://1999-toyota-landcruiser.vercel.app)**

There is nothing to download or install. The first load is about 30 MB.

### Open it from the project folder

You need [Python](https://www.python.org/downloads/) and a copy of this project. Click the green **Code** button at the top of this page, click **Download ZIP**, and unzip the file.

**Mac and Linux:** Run `python3 src/tools/open_manual.py` in the project folder.

**Windows:** Double-click `Open manual.cmd` in the project folder. If Python is not found, install it again and select **Add python.exe to PATH**.

The manual opens in your browser. Keep the terminal window open while you use it.

## What is done and what is not

| Part | State |
|---|---|
| The page shows 1999 systems, parts, codes and values only | Done |
| Job sheet for each repair, to read on a phone or to print | Done |
| The manual opens with no network after the first visit | Done |
| Service plan from Toyota's 1999 maintenance guide | Done. See the [service plan](knowledge/1999-SERVICE.md) |
| Facts of a 1999 truck, with sources | Started. See [Facts of a 1999 truck](knowledge/1999-FACTS.md) |
| Part numbers of a 1999 | Started. A few at a time, from Toyota's parts site |
| Torques and other values from the 1999 repair manual | Not started. They are blanks |
| Wiring | Not started. It needs the 1999 wiring diagram (EWD353U), so the page has no wiring tab yet |
| 3D model with the 1999 body, dash, engine and transmission | Started. The body, the center of the dash and the shift gate are estimates of a 1999, and the page leaves out the parts that a 1999 does not have. The case of the transmission does not have the shape of the 1999 4-speed yet. See [the 1999 body](knowledge/1999-BODY.md) |

## How accurate it is

The 3D model started as a 2006 truck. Its 1999 parts are estimates from Toyota's photos and from the drawings in the owner's manual. Its main body and frame points come from published dimensions, and other shapes come from drawings and photos, so they are estimates. Do not make parts from this model without your own measurements.

A 1999 fact in this project counts only when it has a source. The order of the repair steps comes from the project that this one started from, and a step that a 1999 does not have is left out.

This repository contains no manual pages and no links to copied manuals. You can read the Toyota books in the [Toyota Technical Information System](https://techinfo.toyota.com/).

## What is in the folders

| Folder | Contents |
|---|---|
| `viewer` | The finished page and the compressed model |
| `knowledge` | The facts of a 1999 truck in `1999-FACTS.md`, the service plan and the notes on the body. The other tables are raw data from the original project. They describe a 2006 truck, so do not use them for a 1999 |
| `model` | The part list and the measured points |
| `src` | The source of the page, the 1999 data in `src/page/y1999.json`, and the Python code that builds the model in Blender |

[CLAUDE.md](CLAUDE.md) explains how to build the page, the tables and the model, and the rules for the 1999 data.

## Help with corrections

If a value is wrong, or you can confirm a value for a 1999 truck, open an issue. Give the value and its source, with the book, the page and the year. Do not upload manual pages, because they are under copyright.

## License and credit

The code has the [MIT license](LICENSE). The model, the pictures and the texts have the [CC BY 4.0 license](LICENSE-CONTENT.md).

The 3D model, the diagrams, the repair texts and the tables are the work of Guthrie Alexander, from [land-cruiser-100](https://github.com/guthriealexander/land-cruiser-100). That project describes a 2006 truck. This edition rebuilds it as a 1999 truck.
