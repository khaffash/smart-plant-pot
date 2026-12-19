# Printing guide

All files are in [`stl/`](../stl/). They are already oriented for printing and centred on the bed, so import them as they are. Don't rotate or scale them.

## Settings

| Setting | Value |
|---|---|
| Material | PLA. PETG is better for the pot body and liner if you have it |
| Nozzle | 0.4 mm |
| Layer height | 0.28 mm (0.2 mm for a finer finish, about 30 % slower) |
| Walls | 3, and **4 for the pot body**, because it holds the drained water |
| Infill | 15 % |
| Supports | **None.** Every part is designed to print without them |
| Brim | 5 mm on the tower, because it is tall and narrow. Optional elsewhere |

## Parts and estimates

| File | Orientation | Time | Filament |
|---|---|---|---|
| `0_fit_test_coupon.stl` | flat | 44 min | 10 g |
| `1_pot_body.stl` | upright | 7 h 17 min | 129 g |
| `2_liner.stl` | upright | 4 h 32 min | 77 g |
| `3_tower.stl` | upright | 5 h 21 min | 75 g |
| `4_back_cover.stl` | flat, sensor cage up | 1 h 29 min | 24 g |
| `5_hood.stl` | upside down, roof on the bed | 2 h 25 min | 35 g |
| `6_hose_clip.stl` | upside down | 9 min | 2 g |
| **Total, parts 1–6** | | **≈ 21 h** | **≈ 342 g** |

These are PrusaSlicer 2.7 estimates with the settings above at Ender-3-class speeds (50 mm/s walls, 1000 mm/s² acceleration). At 0.2 mm layers the total is about 28 h. All seven files were sliced without any stability warnings.

## Print order

1. **Fit-test coupon.** It holds a slice of every sliding joint and takes under an hour. Check that:
   - the tower slice's dovetail rail slides into the pot-spine slice by hand, without wobble;
   - the back-cover slice slides into the grooves of the tower slice;
   - your USB-C panel socket fits the 12.5 mm hole;
   - the VEML7700 board drops into the window of the hood-roof slice, sits flush, and its pins pass through.
2. **Parts 1 to 6**, in any order. The pot body is the longest print, so an overnight slot suits it.

## If something doesn't fit

- **Slightly tight:** sand or file the joint. If the rail is tight only at the very bottom, scrape off the first-layer flare (elephant's foot).
- **Too tight or too loose:** change `FIT` in [`cad/smart_pot.py`](../cad/smart_pot.py) (default 0.3 mm per side) and run `python cad/export.py`. Reprint the coupon to confirm.
- **USB-C socket larger than 12.5 mm:** drill the hole out, or change `USBC_HOLE` and reprint the back cover. It takes about 1.5 hours.

## Watertightness

FDM prints can weep through the layer lines. Before adding the electronics, put about 2 cm of water in the empty pot body and leave it on a paper towel for an hour. If it weeps, print with 4 walls at a slightly higher temperature, or coat the inside of the floor with clear varnish or epoxy.
