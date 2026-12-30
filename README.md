# 1999 Land Cruiser 100: interactive 3D repair manual

A 3D manual for the 1999 US Toyota Land Cruiser 100 (UZJ100). It shows the systems, the repairs and the wiring of the truck, and it says how each one fits a 1999.

![The 3D model of the 1999 truck](docs/truck.webp)

This is the 1999 edition of the [Land Cruiser 100 manual by Guthrie Alexander](https://github.com/guthriealexander/land-cruiser-100), which describes a 2006 truck. The repair steps, the torques and the wiring in this edition still come from that 2006 work. The 3D model shows a stock 1999 truck where a source gives the shape. This edition adds the 1999 layer on top:

- A mark shows how a system or a repair fits a 1999: same on a 1999, differs on a 1999, not on a 1999, or only with an option. With no mark, nobody compared the 2006 data with a 1999 source yet.
- Each mark on a system has a note and its sources.
- [What differs on a 1999](knowledge/1999-DIFFERENCES.md) lists them all, with the facts of a 1999 truck at a glance.
- The 1999 fuse map, the 1999 fuse list and the 1999 owner values (bulbs, fluids, tire pressures, towing limits) come from the 1999 owner's manual, each with its page. The search marks the trouble codes, circuits, wires and parts that a 1999 does not have.
- The [service plan for a 1999](knowledge/1999-SERVICE.md) says what Toyota asks for at each mileage. Type the miles on the truck, and the page shows the next stop and opens each repair.
- The page keeps a copy of itself on the phone or computer after the first visit, about 30 MB. Then the manual opens with no network, and it can be added to the home screen.
- The service plan keeps your miles and your done marks in your browser only. A button removes them.
- Each repair has a job sheet: all its steps, fasteners and precautions on one plain page, with a box to tick at each step. Read it on a phone in the garage, or print it.

| Contents | Amount |
|---|---|
| Parts that you can select | 2,124 |
| Systems | 16 |
| Repairs, step by step in 3D | 85 |
| Electrical circuits | 92 |

> **Warning:** Most values here are 2006 values. Before you work on a truck, compare each step, torque and pin with the Toyota manual for your year and your VIN. Wrong values can cause injury or damage. Airbags, brake pressure, fuel and refrigerant are dangerous.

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
| The page, with the 1999 marks and notes | Done |
| Job sheet for each repair, to read on a phone or to print | Done |
| The manual opens with no network after the first visit | Done |
| Service plan from Toyota's 1999 maintenance guide | Done. See the [service plan](knowledge/1999-SERVICE.md) |
| Facts of a 1999 truck, with sources | Started. See [What differs on a 1999](knowledge/1999-DIFFERENCES.md) |
| Repair steps, torques and part numbers from a 1999 source | Not started. They are 2006 values |
| Wiring from the 1999 wiring book | Not started. It is the 2006 wiring |
| 3D model with the 1999 body, dash, engine and transmission | Started. The body, the center of the dash and the shift gate are estimates of a 1999, and the page leaves out the parts that a 1999 does not have. The engine and the transmission are still the 2006 parts. See [the 1999 body](knowledge/1999-BODY.md) |

## How accurate it is

The 3D model started as the 2006 truck. Its 1999 parts are estimates from Toyota's photos and from the drawings in the owner's manual. Its main body and frame points come from published dimensions, and other shapes come from drawings and photos, so they are estimates. Do not make parts from this model without your own measurements.

A 1999 fact in this project counts only when it has a source. A mark of "not checked" means that nobody compared the 2006 value with a 1999 source yet. It does not mean that the value is wrong, and it does not mean that it is right.

The repair steps name the Toyota article that they come from. This repository contains no manual pages and no links to copied manuals. You can read the Toyota books in the [Toyota Technical Information System](https://techinfo.toyota.com/).

## What is in the folders

| Folder | Contents |
|---|---|
| `viewer` | The finished page and the compressed model |
| `knowledge` | The 1999 differences, and the 2006 repairs, torques, wiring, trouble codes and part numbers as text and tables |
| `model` | The part list and the measured points |
| `src` | The source of the page, the 1999 data in `src/page/y1999.json`, and the Python code that builds the model in Blender |

[CLAUDE.md](CLAUDE.md) explains how to build the page, the tables and the model, and the rules for the 1999 data.

## Help with corrections

If a value is wrong, or you can confirm a value for a 1999 truck, open an issue. Give the value and its source, with the book, the page and the year. Do not upload manual pages, because they are under copyright.

## License and credit

The code has the [MIT license](LICENSE). The model, the pictures and the texts have the [CC BY 4.0 license](LICENSE-CONTENT.md).

The 3D model, the diagrams, the repair texts and the tables are the work of Guthrie Alexander, from [land-cruiser-100](https://github.com/guthriealexander/land-cruiser-100). This edition added the 1999 notes and marks.
