<p align="center">
  <img src="docs/images/hero.png" alt="Smart Plant Pot: a 3D-printable self-draining pot with an electronics tower for an ESP32 plant monitor" width="100%">
</p>

<p align="center">
  <a href="https://khaffash.github.io/smart-plant-pot/"><b>Interactive 3D model</b></a> ·
  <a href="stl/">Print-ready STLs</a> ·
  <a href="step/smart_plant_pot_assembly.step">STEP assembly</a> ·
  <a href="docs/PRINTING.md">Printing guide</a> ·
  <a href="docs/ASSEMBLY.md">Assembly guide</a>
</p>

<p align="center">
  <img alt="CadQuery" src="https://img.shields.io/badge/CAD-CadQuery%202.x-e0603f">
  <img alt="Python" src="https://img.shields.io/badge/python-3.10%2B-3776ab">
  <img alt="Printable without supports" src="https://img.shields.io/badge/print-no%20supports-2ea44f">
  <img alt="Build volume" src="https://img.shields.io/badge/build%20volume-180%20mm-555">
  <img alt="License" src="https://img.shields.io/badge/license-MIT-blue">
</p>

A fully parametric, 3D-printable plant pot that houses the electronics of an ESP32 plant monitor: soil moisture, temperature and humidity, ambient light, and a pump driver for automatic watering. The whole design is code. One Python file describes every part, and a single command regenerates the print files, the STEP assembly and the web viewer.

<table>
  <tr>
    <td width="50%"><img src="docs/images/turntable.gif" alt="Turntable animation of the assembled pot"></td>
    <td width="50%"><img src="docs/images/exploded.gif" alt="Exploded view animation showing the six printed parts"></td>
  </tr>
  <tr>
    <td align="center"><sub>Assembled, with a stylised succulent</sub></td>
    <td align="center"><sub>Six printed parts, no fasteners</sub></td>
  </tr>
</table>

## Highlights

- **Self-draining pot.** A removable liner with 15 drain holes sits on a 45° seat above a ≈ 0.2 L water reservoir, so the roots never stand in water.
- **Tool-free assembly.** The electronics tower slides onto the pot on a dovetail rail, the back cover slides into grooves, and the hood simply sits on top. No screws, no glue.
- **Serviceable electronics.** Lift the hood off to reach the ESP32's micro-USB port and BOOT button for firmware updates without taking anything apart.
- **Sensors where they belong.** The light sensor sits outside, facing the sky, in a window in the hood roof. The temperature and humidity sensor sits in a ventilated cage on the outside of the back cover, away from the warm electronics.
- **Printable on any small printer.** Every part fits a 180 mm cube and prints without supports. Overhangs are 45° or less, and all bridges are short.
- **Checked in code.** `cad/check.py` verifies part sizes and that no printed part collides with another part or with the electronics.

## Design

<p align="center">
  <img src="docs/images/section.png" alt="Section view of the pot and tower with labelled components" width="100%">
</p>

The pot and the tower are separate prints joined by a dovetail. This keeps every part within a small build volume and lets the soil side and the electronics side be handled separately. The full-size breadboard stands upright in the tower, held against the front wall by printed ribs, so the wiring stays exactly as it was built on the bench. The ESP32 sits at the top end, where its USB port opens into the room under the hood.

Water arrives from an external tank. A small pump in the tank is driven from the tower, its lead enters through a slot in the tank-side wall, and the hose clip on the rim points the outlet down at the soil.

## Specifications

| | |
|---|---|
| Assembled size | 128 × 201 × 209 mm (W × D × H) |
| Pot | Ø125 × 118 mm, ≈ 0.65 L of soil, ≈ 0.2 L drain reservoir |
| Electronics bay | fits a full-size 830-point breadboard (165 × 55 × 10–11 mm) with 40 mm of wiring depth |
| Printed parts | 6 (plus a 44-minute fit-test coupon) |
| Print time and filament | ≈ 21 h and ≈ 342 g of PLA at 0.28 mm layers ([details](docs/PRINTING.md)) |
| Largest part | 169 mm (tower) |
| Fits | 0.3 mm per side for sliding joints, adjustable in one parameter |

### Printed parts

| File | Part | Size (mm) | Time | Filament |
|---|---|---|---|---|
| [`0_fit_test_coupon.stl`](stl/0_fit_test_coupon.stl) | Slices of every sliding fit | 125 × 106 × 13 | 44 min | 10 g |
| [`1_pot_body.stl`](stl/1_pot_body.stl) | Pot with reservoir and dovetail spine | 125 × 132 × 118 | 7 h 17 min | 129 g |
| [`2_liner.stl`](stl/2_liner.stl) | Removable liner with drain holes | 125 × 125 × 98 | 4 h 32 min | 77 g |
| [`3_tower.stl`](stl/3_tower.stl) | Electronics tower | 60 × 66 × 169 | 5 h 21 min | 75 g |
| [`4_back_cover.stl`](stl/4_back_cover.stl) | Back cover with sensor cage and USB-C socket | 56 × 167 × 13 | 1 h 29 min | 24 g |
| [`5_hood.stl`](stl/5_hood.stl) | Hood with the light-sensor window | 64 × 65 × 48 | 2 h 25 min | 35 g |
| [`6_hose_clip.stl`](stl/6_hose_clip.stl) | Hose clip for the rim | 26 × 14 × 13 | 9 min | 2 g |

Click any STL to inspect it in GitHub's 3D viewer. Times are PrusaSlicer 2.7 estimates at Ender-3-class speeds. Faster printers need less time.

### Hardware it is designed around

| Component | Where it goes |
|---|---|
| ESP32 development board (38-pin, e.g. NodeMCU-32S) | top of the breadboard, USB under the hood |
| 830-point breadboard | upright in the tower |
| DHT22 temperature and humidity module | ventilated cage on the back cover |
| VEML7700 ambient light sensor (25.4 × 17.8 mm breakout) | window in the hood roof |
| Resistive soil-moisture probe with comparator board | in the soil; cable through the liner and tower notches |
| DRV8833 motor driver and a small DC pump | driver on the breadboard, pump in an external tank |
| USB-C panel-mount socket (12 mm) | back cover, power input |

## Getting started

### Print it

Download the files in [`stl/`](stl/). They are already turned to their print orientation. Print the fit-test coupon first, then the six parts. Settings, print order and fit checks are in the [printing guide](docs/PRINTING.md), and the [assembly guide](docs/ASSEMBLY.md) covers the rest.

### Modify it

The model is plain Python built on [CadQuery](https://github.com/CadQuery/cadquery).

```bash
git clone https://github.com/khaffash/smart-plant-pot.git
cd smart-plant-pot
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python cad/check.py     # size and collision checks
python cad/export.py    # regenerates stl/, step/ and docs/models/
```

All dimensions live at the top of [`cad/smart_pot.py`](cad/smart_pot.py). The ones you are most likely to change:

| Parameter | Default | What it does |
|---|---|---|
| `TANK_SIDE` | `-1` | Mirrors the model so the hose clip and pump slot face your water tank |
| `FIT` | `0.3` mm | Clearance per side for every sliding joint. Raise it if the coupon is tight |
| `BB_L`, `BB_W`, `BB_T` | 165.1, 54.6, 10.5 mm | Breadboard size. The tower is built around it |
| `WIRE_SPACE` | 40 mm | Depth between the breadboard face and the back cover |
| `HOOD_ROOM` | 38 mm | Space above the tower for the USB plug and its cable bend |
| `USBC_HOLE` | 12.5 mm | Hole for the USB-C panel socket |
| `DHT_IN`, `VEML_L`, `VEML_W` | | Sensor pocket sizes |
| `H`, `R_BEAD`, `R_BASE` | 118, 62.5, 54.5 mm | Pot height and radii |

To preview the web viewer locally, run `python -m http.server -d docs` and open <http://localhost:8000>.

## Repository layout

```
cad/            parametric model (smart_pot.py), export and check scripts
stl/            print-ready parts and the fit-test coupon
step/           STEP assembly for Fusion 360, FreeCAD, Onshape and others
docs/           interactive web viewer (GitHub Pages), images and guides
```

## About

The enclosure was designed for an ESP32-based plant monitor built as a team project. This repository contains the mechanical design: the CAD model, print files, documentation and the web viewer.

Designed by [@khaffash](https://github.com/khaffash). Released under the [MIT License](LICENSE).
