<p align="center">
  <img src="docs/images/hero.png" alt="Smart Plant Pot: reads soil, air and light, sends them to your phone and waters the plant at the tap of a button" width="100%">
</p>

<p align="center">
  <a href="https://khaffash.github.io/smart-plant-pot/"><b>Interactive 3D model</b></a> ·
  <a href="#bill-of-materials">Parts list</a> ·
  <a href="docs/WIRING.md">Wiring</a> ·
  <a href="docs/PRINTING.md">Printing</a> ·
  <a href="docs/ASSEMBLY.md">Assembly</a>
</p>

<p align="center">
  <img alt="ESP32" src="https://img.shields.io/badge/MCU-ESP32-e7352c">
  <img alt="Bluetooth LE" src="https://img.shields.io/badge/link-Bluetooth%20LE-0082fc">
  <img alt="CadQuery" src="https://img.shields.io/badge/CAD-CadQuery%202.x-e0603f">
  <img alt="Printable without supports" src="https://img.shields.io/badge/print-no%20supports-2ea44f">
  <img alt="License" src="https://img.shields.io/badge/license-MIT-blue">
</p>

A smart plant pot you can build yourself. An ESP32 reads soil moisture, air temperature and humidity, and ambient light, and streams the readings to a phone app over Bluetooth. A small pump in a water tank waters the plant when you tap **Water** in the app or press the board's BOOT button. Everything sits in a 3D-printed pot with a self-draining liner and an electronics tower, printed in six parts without supports.

Developed at **Istanbul Okan University, Department of Mechatronics Engineering**.

<table>
  <tr>
    <td width="50%"><img src="docs/images/turntable.gif" alt="Turntable animation of the assembled pot"></td>
    <td width="50%"><img src="docs/images/exploded.gif" alt="Exploded view of the six printed parts"></td>
  </tr>
</table>

## How it works

| Measures | Sensor | Where it sits |
|---|---|---|
| Soil moisture | Resistive fork probe with an LM393 board | in the soil |
| Temperature and humidity | DHT22 | ventilated cage on the back of the tower |
| Ambient light | VEML7700 (a BH1750 also works) | window in the hood, facing the sky |

The ESP32 sends a reading about every 2 seconds over Bluetooth LE. A DRV8833 driver switches the pump, and the firmware always stops it after 10 seconds. The pot's liner drains into a small reservoir, so the roots never stand in water.

<p align="center">
  <img src="docs/images/section.png" alt="Section view of the pot and tower with labelled components" width="100%">
</p>

## Bill of materials

**Electronics**

| Qty | Part | Notes |
|---|---|---|
| 1 | ESP32 dev board, NodeMCU-32S (38-pin) | micro-USB; Wi-Fi and Bluetooth built in |
| 1 | Full-size 830-point breadboard | 165 × 55 mm, 10–11 mm thick. Shares the single 3.3 V pin |
| 1 | DHT22 (AM2302) module | temperature and humidity |
| 1 | VEML7700 light sensor breakout | 25.4 × 17.8 mm board |
| 1 | Resistive soil-moisture probe with LM393 board | analog output |
| 2 | 10 kΩ resistors | voltage divider for the soil signal |
| 1 | DRV8833 motor driver module | drives the pump |
| 1 | Mini submersible pump, 3–6 V DC | about 120 L/h, 7.8 mm outlet, 0.2 A |
| 1 m | Clear PVC hose, 8 mm ID × 10 mm OD | fits the pump outlet directly |
| 1 | 6 V supply for the pump | for example a 4 × AA battery holder |
| 1 | USB-C panel-mount socket, 12 mm | power input |
| 1 | Micro-USB cable to cut, and 2 lever connectors | joins the USB-C socket to the ESP32 |
| 1 | 5 V USB power adapter, 1 A or more | |
| ~20 | Jumper wires, male–male and male–female | long male–female ones for the light sensor and DHT22 |
| 1 | Water container for the tank | any jar or box beside the pot |

**Printed parts:** six parts and an optional fit-test coupon, about 342 g of PLA in total. See [Printing](docs/PRINTING.md).

## Build it

### 1. Print the parts

Download [`stl/`](stl/). The files are already oriented. Print the 44-minute fit-test coupon first, then the six parts, about 21 hours in total. Settings and fit checks are in the [printing guide](docs/PRINTING.md).

### 2. Wire the electronics

<p align="center"><img src="docs/images/wiring.png" alt="Wiring diagram" width="100%"></p>

The pin table, the soil divider and safety notes are in the [wiring guide](docs/WIRING.md). Build and test the circuit on the bench before it goes into the tower.

### 3. Flash the firmware

The firmware and the app live in a separate repository: [smartpot-esp32](https://github.com/alperenozyuksel/smartpot-esp32). Its README is the reference for the current version. With [arduino-cli](https://arduino.github.io/arduino-cli/):

```bash
arduino-cli config init
arduino-cli config add board_manager.additional_urls https://espressif.github.io/arduino-esp32/package_esp32_index.json
arduino-cli core update-index
arduino-cli core install esp32:esp32@4.0.0
arduino-cli lib install "Adafruit BusIO@1.17.4" "Adafruit VEML7700 Library@2.1.6" "Adafruit Unified Sensor@1.1.15" \
  "DHT sensor library@1.4.7" "BH1750@1.3.0" "NimBLE-Arduino@2.6.0"

git clone https://github.com/alperenozyuksel/smartpot-esp32
cd smartpot-esp32
arduino-cli compile --upload --port <your-port> --fqbn esp32:esp32:nodemcu-32s \
  --build-property build.partitions=min_spiffs --build-property upload.maximum_size=1966080 \
  firmware/smartpot_ble
```

Disconnect the pump supply while flashing. The serial monitor runs at 115200 baud.

### 4. Assemble

Slide the tower onto the pot, the breadboard into the tower, the back cover into its grooves, and put the hood on top. No screws or glue are needed. Step-by-step instructions are in the [assembly guide](docs/ASSEMBLY.md).

### 5. Connect the app

- **Android:** install the APK from the firmware repository's [Releases](https://github.com/alperenozyuksel/smartpot-esp32/releases).
- **iPhone:** the firmware repository builds an unsigned IPA that you sign with your own Apple account. Its README explains how.

Turn on Bluetooth, tap **Connect** and pick **SmartPot-ESP32**. Readings appear within a few seconds. Tap **Water** to run the pump and **Stop** to end it early.

### 6. Calibrate the soil sensor

Every probe reads differently. Note the raw value with the probe in dry air and in a glass of water, then send both over the serial monitor (115200 baud, newline on), dry first:

```text
SOILCAL 3000 1200
```

The values are saved on the ESP32 and survive restarts.

## Modify the design

The enclosure is plain Python built on [CadQuery](https://github.com/CadQuery/cadquery). Every dimension is a named parameter at the top of [`cad/smart_pot.py`](cad/smart_pot.py).

```bash
pip install -r requirements.txt
python cad/check.py     # part sizes and collision checks
python cad/export.py    # regenerates stl/, step/ and docs/models/
```

| Parameter | Default | What it does |
|---|---|---|
| `TANK_SIDE` | `-1` | Puts the hose clip and pump slot on your tank's side |
| `FIT` | 0.3 mm | Clearance per side for the sliding joints |
| `BB_L`, `BB_W`, `BB_T` | 165.1, 54.6, 10.5 mm | Breadboard size; the tower is built around it |
| `WIRE_SPACE` | 40 mm | Depth for wiring between the breadboard and the back cover |
| `USBC_HOLE` | 12.5 mm | Hole for the USB-C panel socket |
| `H`, `R_BEAD` | 118, 62.5 mm | Pot height and rim radius |

The STEP file in [`step/`](step/) opens in Fusion 360, FreeCAD, Onshape and other CAD tools.

## Repository layout

```
cad/     parametric enclosure model, export and check scripts
stl/     print-ready parts and the fit-test coupon
step/    STEP assembly
docs/    wiring, printing and assembly guides, images, and the 3D web viewer
```

## Credits and license

Developed at Istanbul Okan University, Department of Mechatronics Engineering, as a student team project. The ESP32 firmware and the mobile app are maintained in [smartpot-esp32](https://github.com/alperenozyuksel/smartpot-esp32) under that repository's own terms.

The enclosure design, documentation and scripts in this repository are released under the [MIT License](LICENSE).
