"""Export every output of the Smart Plant Pot model.

    python cad/export.py              # writes stl/, step/ and docs/models/

Outputs
  stl/        print-ready STLs, each part turned to its print orientation and centred on the bed,
              plus a small fit-test coupon (print it first)
  step/       STEP assembly with every part in place and grey reference blocks for the electronics
  docs/models in-place STLs and a manifest for the web viewer
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import cadquery as cq  # noqa: E402
import smart_pot as sp  # noqa: E402

PRINT_NAMES = {
    "body": "1_pot_body",
    "liner": "2_liner",
    "tower": "3_tower",
    "cover": "4_back_cover",
    "hood": "5_hood",
    "hose_clip": "6_hose_clip",
}

# print orientation of each part (no supports needed in these orientations)
ORIENT = {
    "body": lambda s: s,                                          # upright
    "liner": lambda s: s,                                         # upright
    "tower": lambda s: s,                                         # upright
    "cover": lambda s: s.rotate((0, 0, 0), (1, 0, 0), -90),       # inner face down, sensor cage up
    "hood": lambda s: s.rotate((0, 0, 0), (1, 0, 0), 180),        # roof down
    "hose_clip": lambda s: s.rotate((0, 0, 0), (1, 0, 0), 180),
}

COLOURS = {
    "body": (0.85, 0.28, 0.17), "liner": (0.23, 0.25, 0.29), "tower": (0.85, 0.28, 0.17),
    "cover": (0.76, 0.24, 0.13), "hood": (0.91, 0.89, 0.84), "hose_clip": (0.91, 0.89, 0.84),
}


def write_stl(shape, path):
    cq.exporters.export(shape, path, tolerance=0.03, angularTolerance=0.08)


def on_bed(shape):
    bb = shape.val().BoundingBox()
    return shape.translate((-(bb.xmin + bb.xmax) / 2, -(bb.ymin + bb.ymax) / 2, -bb.zmin))


def export_viewer(parts, ref, z_lt, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    manifest = {}
    for name, shape in list(parts.items()) + [("ref_" + k, v) for k, v in ref.items()]:
        write_stl(shape, os.path.join(out_dir, name + ".stl"))
        manifest[name] = {"file": name + ".stl"}
    yc = (sp.Y_TB + sp.Y_TF) / 2
    top = sp.T_H + sp.HOOD_ROOM + sp.HOOD_ROOF
    ywire = (sp.Y_RIB1 + sp.Y_IRIB1) / 2
    labels = [
        ["Light sensor (VEML7700), outside, facing up", [0, yc, top]],
        ["Hood: lift off for the micro-USB port and BOOT", [sp.T_W / 2 + 2, yc + 15, top - 18]],
        ["Electronics tower (breadboard inside)", [sp.T_W / 2, sp.Y_TF - 15, 95]],
        ["Temperature/humidity sensor (DHT22) cage", [-12, sp.Y_TB - 11, 32]],
        ["USB-C power socket", [14, sp.Y_TB, 30]],
        ["Pump lead and supply cable slot", [sp.T_W / 2, ywire, 17]],
        ["Soil-probe cable notch", [-sp.T_W / 2, ywire, sp.T_H - 12]],
        ["Hose clip (outlet points down)", [55, 0, z_lt + 3]],
        ["Removable liner with drain holes", [-40, 45, z_lt - 10]],
        ["Pot body with water reservoir", [0, 60, 50]],
    ]
    labels = [[t, [p[0] * sp.TANK_SIDE, p[1], p[2]]] for t, p in labels]
    with open(os.path.join(out_dir, "manifest.json"), "w") as f:
        json.dump({"parts": manifest, "labels": labels}, f, indent=1)


def export_print(parts, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    sizes = {}
    for name, turn in ORIENT.items():
        shape = on_bed(turn(parts[name]))
        write_stl(shape, os.path.join(out_dir, PRINT_NAMES[name] + ".stl"))
        bb = shape.val().BoundingBox()
        sizes[PRINT_NAMES[name]] = {
            "size_mm": [round(bb.xlen, 1), round(bb.ylen, 1), round(bb.zlen, 1)],
            "volume_cm3": round(parts[name].val().Volume() / 1000, 1),
        }
    # fit-test coupon: spine slice, tower slice, cover slice with the USB-C hole,
    # hood roof with the light-sensor window
    yc = (sp.Y_TB + sp.Y_TF) / 2
    top = sp.T_H + sp.HOOD_ROOM + sp.HOOD_ROOF
    pieces = [
        parts["body"].intersect(sp.box(-20, 20, sp.Y_TF - 1, -46, 0, 8)),
        parts["tower"].intersect(sp.box(-60, 60, sp.Y_TB - 20, sp.Y_TF + 10, sp.FLOOR, sp.FLOOR + 8)),
        parts["cover"].intersect(sp.box(0, 28, sp.Y_TB - 20, 0, 20, 40)).rotate((0, 0, 0), (1, 0, 0), -90),
        parts["hood"].intersect(sp.box(-18, 18, yc - 15, yc + 15, top - 3.4, top + 1)).rotate((0, 0, 0), (1, 0, 0), 180),
    ]
    offsets = [(-50, 30), (25, 30), (-50, -25), (5, -28)]
    coupon = None
    for piece, (dx, dy) in zip(pieces, offsets):
        piece = on_bed(piece).translate((dx, dy, 0))
        coupon = piece if coupon is None else coupon.union(piece)
    write_stl(coupon, os.path.join(out_dir, "0_fit_test_coupon.stl"))
    bb = coupon.val().BoundingBox()
    sizes["0_fit_test_coupon"] = {"size_mm": [round(bb.xlen, 1), round(bb.ylen, 1), round(bb.zlen, 1)],
                                  "volume_cm3": round(coupon.val().Volume() / 1000, 1)}
    return sizes


def export_step(parts, ref, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    asm = cq.Assembly(name="smart_plant_pot")
    for name, shape in parts.items():
        asm.add(shape, name=name, color=cq.Color(*COLOURS[name]))
    for name, shape in ref.items():
        if name != "wires":
            asm.add(shape, name="ref_" + name, color=cq.Color(0.55, 0.6, 0.7, 0.6))
    asm.save(os.path.join(out_dir, "smart_plant_pot_assembly.step"))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--stl", default=os.path.join(ROOT, "stl"), help="print-ready STL folder")
    ap.add_argument("--step", default=os.path.join(ROOT, "step"), help="STEP folder")
    ap.add_argument("--viewer", default=os.path.join(ROOT, "docs", "models"), help="web viewer model folder")
    args = ap.parse_args()

    parts, z_lt = sp.build_all()
    ref = sp.build_reference()
    export_viewer(parts, ref, z_lt, args.viewer)
    sizes = export_print(parts, args.stl)
    export_step(parts, ref, args.step)
    with open(os.path.join(args.stl, "sizes.json"), "w") as f:
        json.dump(sizes, f, indent=1)
    for name, info in sorted(sizes.items()):
        x, y, z = info["size_mm"]
        print(f"{name:20s} {x:6.1f} x {y:6.1f} x {z:6.1f} mm   {info['volume_cm3']:6.1f} cm3")


if __name__ == "__main__":
    main()
