<p align="center">
  <img src="docs/images/hero.jpg" alt="Smart Plant Pot, Istanbul Okan University. Photos of the project: a potted plant wired to the ESP32 circuit, the board up close, the circuit with its pump, the phone app, the 3D print layout and a succulent in a red pot" width="100%">
</p>

<p align="center">
  <a href="https://khaffash.github.io/smart-plant-pot/"><b>3D circuit</b></a> ·
  <a href="https://khaffash.github.io/smart-plant-pot/enclosure.html"><b>3D enclosure</b></a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#bill-of-materials">Parts list</a> ·
  <a href="docs/WIRING.md">Wiring</a> ·
  <a href="#the-firmware-and-app">Firmware and app</a> ·
  <a href="#build-it">Build it</a>
</p>

<p align="center">
  <img alt="ESP32" src="https://img.shields.io/badge/MCU-ESP32-e7352c">
  <img alt="Bluetooth LE" src="https://img.shields.io/badge/link-Bluetooth%20LE-0082fc">
  <img alt="Android and iOS app" src="https://img.shields.io/badge/app-Android%20%7C%20iOS-3ddc84">
  <img alt="CadQuery" src="https://img.shields.io/badge/CAD-CadQuery%202.x-e0603f">
  <img alt="Printable without supports" src="https://img.shields.io/badge/print-no%20supports-2ea44f">
  <img alt="License" src="https://img.shields.io/badge/license-MIT-blue">
</p>

A smart plant pot you can build yourself. Three sensors measure soil moisture, air temperature and humidity, and light. An ESP32 streams the readings to a phone app over Bluetooth, and a small pump waters the plant when you tap **Water** in the app or press the board's BOOT button. The circuit lives in a 3D-printed pot with a self-draining liner and a tower for the electronics.

Developed at **Istanbul Okan University, Department of Mechatronics Engineering**.

<table>
  <tr>
    <td colspan="2"><a href="https://khaffash.github.io/smart-plant-pot/"><img src="docs/images/circuit.gif" alt="3D model of the circuit: ESP32, three sensors, pump driver, pump and power wiring on a breadboard" width="100%"></a></td>
  </tr>
  <tr>
    <td width="50%"><a href="https://khaffash.github.io/smart-plant-pot/enclosure.html"><img src="docs/images/turntable.gif" alt="Turntable animation of the assembled pot" width="100%"></a></td>
    <td width="50%"><a href="https://khaffash.github.io/smart-plant-pot/enclosure.html"><img src="docs/images/exploded.gif" alt="Exploded view of the six printed parts" width="100%"></a></td>
  </tr>
</table>

<p align="center"><sub>Click the circuit or the pot to open the interactive 3D models.</sub></p>

## How it works

```mermaid
flowchart TB
    soil["Soil moisture<br/>probe + LM393"] -->|GPIO34| esp
    dht["Air temperature and<br/>humidity · DHT22"] -->|GPIO4| esp
    light["Light<br/>VEML7700"] -->|"I²C"| esp
    esp{{"ESP32<br/>firmware"}} <-->|Bluetooth LE| app["Phone app<br/>live readings · Water button"]
    esp -->|GPIO26| drv["DRV8833<br/>pump driver"] --> pump["Pump in the<br/>water tank"] -->|hose| pot["Plant in the<br/>3D-printed pot"]
    classDef core fill:#e0603f,stroke:#e0603f,color:#ffffff
    class esp core
```

| Part | What it does |
|---|---|
| **Sensors** | A resistive probe measures soil moisture, a DHT22 the air temperature and humidity, and a VEML7700 the light level. |
| **ESP32** | Reads the sensors and sends the readings over Bluetooth LE about every 2 seconds. |
| **Phone app** | Shows the readings live. **Water** runs the pump and **Stop** ends it early. |
| **Watering** | A DRV8833 driver switches a 3–6 V pump in a water tank beside the pot. The firmware always stops it after 10 seconds. |
| **Enclosure** | Six printed parts. The liner drains into a reservoir so the roots never stand in water, and a tower holds the breadboard. |

## The circuit

<p align="center"><img src="docs/images/wiring.png" alt="Wiring diagram of the ESP32, sensors, voltage divider, pump driver and power input" width="100%"></p>

| Signal | Part | ESP32 pin |
|---|---|---|
| Soil moisture | Resistive probe and LM393 board, through a 10 kΩ / 10 kΩ divider | GPIO34 (analog) |
| Air temperature and humidity | DHT22 | GPIO4 |
| Light | VEML7700, I²C address 0x10 | GPIO21 (SDA), GPIO22 (SCL) |
| Pump on/off | DRV8833 driver, AIN1 | GPIO26 |
| Manual watering | The board's BOOT button | GPIO0 |

The ESP32, the pump driver and the soil divider share one 830-point breadboard, and the sensors connect to it with jumper wires. The ESP32 runs from USB, and the pump has its own 6 V supply that only goes to the driver. Explore every part and wire in the [interactive 3D circuit](https://khaffash.github.io/smart-plant-pot/), and see the [wiring guide](docs/WIRING.md) for the full pin table, the divider and the safety rules.

## The firmware and app

The ESP32 firmware and the phone app are developed in their own repository, [smartpot-esp32](https://github.com/alperenozyuksel/smartpot-esp32). The board shows up over Bluetooth LE as **SmartPot-ESP32**. Watering is manual: tap **Water** in the app or press BOOT, and the firmware stops the pump after 10 seconds or when Bluetooth disconnects. The app runs on Android and iPhone. Flashing and install steps are in [Build it](#build-it).

## The enclosure

<p align="center"><img src="docs/images/section.png" alt="Section view of the pot and tower with labelled components" width="100%"></p>

Six parts that print without supports, in about 21 hours and 342 g of PLA. The tower slides onto the pot on a dovetail, the breadboard slides into the tower, and the hood lifts off to reach the USB port. The light sensor looks up through a window in the hood, and the DHT22 sits in a ventilated cage on the back cover. Turn it around in the [interactive 3D enclosure](https://khaffash.github.io/smart-plant-pot/enclosure.html), and see the [printing](docs/PRINTING.md) and [assembly](docs/ASSEMBLY.md) guides.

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

Steps 1 to 4 build and test the electronics on the bench, and steps 5 and 6 put them in the printed pot. The print takes about 21 hours, so you can start step 5 first and wire while it runs.

### 1. Wire the circuit

Follow the [wiring guide](docs/WIRING.md) and build the circuit on the breadboard. Test it on the bench before anything goes into the pot.

### 2. Flash the firmware

The README of [smartpot-esp32](https://github.com/alperenozyuksel/smartpot-esp32) is the reference for the current version. With [arduino-cli](https://arduino.github.io/arduino-cli/):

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

### 3. Connect the app

- **Android:** install the APK from the firmware repository's [Releases](https://github.com/alperenozyuksel/smartpot-esp32/releases).
- **iPhone:** the firmware repository builds an unsigned IPA that you sign with your own Apple account. Its README explains how.

Turn on Bluetooth, tap **Connect** and pick **SmartPot-ESP32**. Readings appear within a few seconds. Tap **Water** to run the pump and **Stop** to end it early.

### 4. Calibrate the soil sensor

Every probe reads differently, and calibrating is easiest on the bench while the ESP32 is still on a data cable. Note the raw value with the probe in dry air and in a glass of water, then send both over the serial monitor (115200 baud, newline on), dry first:

```text
SOILCAL 3000 1200
```

The values are saved on the ESP32 and survive restarts.

### 5. Print the enclosure

Download [`stl/`](stl/). The files are already oriented. Print the 44-minute fit-test coupon first, then the six parts. Settings and fit checks are in the [printing guide](docs/PRINTING.md).

### 6. Assemble

Slide the tower onto the pot, the breadboard into the tower, the back cover into its grooves, and put the hood on top. No screws or glue are needed. Step-by-step instructions are in the [assembly guide](docs/ASSEMBLY.md).

## Modify the enclosure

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
docs/    wiring, printing and assembly guides, images, and the two 3D viewers
         (index.html is the circuit, enclosure.html the pot)
cad/     parametric enclosure model, export and check scripts
stl/     print-ready parts and the fit-test coupon
step/    STEP assembly
```

## Credits and license

Developed at Istanbul Okan University, Department of Mechatronics Engineering, as a student team project. The ESP32 firmware and the mobile app are maintained in [smartpot-esp32](https://github.com/alperenozyuksel/smartpot-esp32) under that repository's own terms.

The circuit documentation, enclosure design, 3D viewers and scripts in this repository are released under the [MIT License](LICENSE).
