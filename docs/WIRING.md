# Wiring guide

<p align="center"><img src="images/wiring.png" alt="Wiring diagram" width="100%"></p>

The diagram shows the connections, not the physical pin order. Build the circuit on the breadboard and test it on the bench before it goes into the tower.

To see every part and wire at real size, open the [interactive 3D circuit](https://khaffash.github.io/smart-plant-pot/). Hover a part or a wire to see what it does, and click a part to trace its connections.

## Pin table

| Module | Module pin | Connects to |
|---|---|---|
| DHT22 | VCC | ESP32 3V3 |
| | DATA | ESP32 GPIO4 |
| | GND | GND |
| VEML7700 | VIN | ESP32 3V3 |
| | SCL | ESP32 GPIO22 |
| | SDA | ESP32 GPIO21 |
| | GND | GND |
| Soil moisture board (LM393) | VCC | ESP32 5V |
| | AO | R1 (10 kΩ) to GPIO34, with R2 (10 kΩ) from GPIO34 to GND |
| | DO | not connected |
| | GND | GND |
| | P1, P2 | soil probe |
| DRV8833 | AIN1 | ESP32 GPIO26 |
| | AIN2 | GND |
| | nSLEEP | 3V3, only if your module has no pull-up on it |
| | VM | 6 V pump supply + |
| | GND | GND and the 6 V supply − |
| | AOUT1, AOUT2 | pump + and − |
| ESP32 | BOOT button (GPIO0) | built in: press to water, press again to stop |
| | micro-USB | 5 V from the USB-C panel socket |

The ESP32 has a single 3V3 pin, so run it to a breadboard rail and power the DHT22, the VEML7700 and nSLEEP from there.

## Soil sensor divider

The LM393 board runs on 5 V, but the ESP32's ADC pins must stay below 3.3 V. Two equal resistors halve the signal:

$$
V_{\text{GPIO34}} = V_{\text{AO}} \cdot \frac{R_2}{R_1 + R_2}
$$

$$
V_{\text{GPIO34,max}} = 5\ \text{V} \cdot \frac{10\ \text{k}\Omega}{10\ \text{k}\Omega + 10\ \text{k}\Omega} = 2.5\ \text{V}
$$

R2 also pulls GPIO34 to ground, so an unplugged sensor reads low instead of floating.

## Pump

The pump draws about 0.2 A at 6 V, far more than an ESP32 pin can supply, so it runs through the DRV8833. GPIO26 drives AIN1 and AIN2 is tied to ground, so the pump only turns one way. The firmware stops the pump after 10 seconds and when Bluetooth disconnects.

| Pump voltage | Current | Flow |
|---|---|---|
| 3 V | ≈ 130 mA | low and quiet |
| 5 V | ≈ 185 mA | best for motor life |
| 6 V | ≈ 210 mA | full flow, up to 120 L/h |

Never go above 6 V, and never run the pump dry.

## Rules

- **Common ground.** Connect the ESP32, every module and the 6 V supply's negative together.
- **6 V goes only to VM.** Never connect the pump supply to the ESP32 or to the sensors.
- **Disconnect the pump supply** while flashing firmware or changing wires.
- **Sensors that leave the tower** (the VEML7700 in the hood and the DHT22 in its cage) connect with long male–female jumpers, so they can be unplugged when you take the parts apart.
- **Power:** the USB-C panel socket feeds the ESP32 through a cut micro-USB cable and two lever connectors (5 V and GND). To flash firmware, lift the hood, unplug that cable and plug in a data cable.
