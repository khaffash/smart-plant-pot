# Assembly guide

<p align="center"><img src="images/exploded.gif" alt="Exploded view of the six printed parts" width="480"></p>

No screws or glue are needed. Facing the plant, the water-tank side (hose clip and pump slot) is on the right. Set `TANK_SIDE = 1` in the model to mirror it.

## 1. Pot and tower

1. Water-test the pot body as described in the [printing guide](PRINTING.md#watertightness).
2. Slide the tower down from above so its dovetail rail enters the slot on the back of the pot. Both parts stand on the table.

## 2. Electronics

Wire and test the circuit on the bench first, following the [wiring guide](WIRING.md).

1. Slide the breadboard down into the tower between the edge ribs, with the ESP32 end at the top and the components facing the open back.
2. Pass the pump lead and the pump's power cable through the oval slot low in the tank-side wall (18 × 9 mm).
3. Route the soil-probe cable through the notch at the top of the other side wall. The hood has a matching notch above it.

## 3. Back cover

1. Mount the USB-C panel socket in the round hole, with its nut on the inside.
2. Slide the DHT22 module down into the cage from the top, with the sensor grille facing out. Pass its jumper wires through the slot above the cage.
3. Slide the cover down into the grooves at the back of the tower. The finger slot at the top, hidden under the hood, lets you pull it out again.

## 4. Hood and light sensor

1. Plug female jumper wires onto the VEML7700's header pins.
2. Drop the board into the window on top of the hood, pins down, so the sensor faces up and sits flush with the roof.
3. Lower the hood onto the tower. It rests on the tower's rim.

## 5. Plant

1. Put the liner into the pot. It centres itself on the 45° seat.
2. Cover the drain holes with a little gravel or mesh, then fill with a free-draining mix such as cactus soil.
3. Plant, and fill the soil to about 15 mm below the rim. Push the soil probe in.
4. Feed the probe cable through the notch in the liner flange.

## 6. Watering

1. Push the hose clip onto the rim on the tank side. It grips both the liner flange and the pot's rim bead.
2. Push the end of the pump hose into the clip's ring. It takes tubing up to 10 mm outside diameter, and the outlet points straight down at the soil.

## Maintenance

- **Firmware updates:** lift the hood off. The ESP32's micro-USB port and BOOT button are at the top of the breadboard.
- **Watering:** tap **Water** in the app or press BOOT. The pump stops after 10 seconds, or when you tap **Stop** or press BOOT again.
- **Drained water:** it collects under the liner (about 0.2 L). Lift the liner out now and then and pour it away.
- **Repotting:** the liner lifts out with the plant, leaving the pot and the electronics in place.
