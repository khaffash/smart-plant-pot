"""Design checks for the Smart Plant Pot model.

    python cad/check.py

Fails (exit code 1) if a part is larger than the 180 mm print cube, if any two printed
parts intersect, or if an electronics reference block collides with a printed part.
"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import smart_pot as sp  # noqa: E402

MAX_SIZE = 180.0        # mm, every part must fit this cube
TOLERANCE = 0.001       # cm3, overlaps below this are numerical noise


def main():
    parts, z_lt = sp.build_all()
    ref = sp.build_reference()
    errors = []

    print("Part sizes (mm)")
    for name, shape in parts.items():
        bb = shape.val().BoundingBox()
        ok = max(bb.xlen, bb.ylen, bb.zlen) <= MAX_SIZE and shape.val().isValid()
        print(f"  {name:10s} {bb.xlen:6.1f} x {bb.ylen:6.1f} x {bb.zlen:6.1f}  "
              f"{shape.val().Volume() / 1000:5.1f} cm3  {'ok' if ok else 'FAIL'}")
        if not ok:
            errors.append(f"{name} is invalid or larger than {MAX_SIZE} mm")

    print("Printed parts against each other")
    for a, b in itertools.combinations(parts, 2):
        v = parts[a].intersect(parts[b]).val().Volume() / 1000
        if v > TOLERANCE:
            errors.append(f"{a} overlaps {b} by {v:.3f} cm3")

    print("Electronics against printed parts")
    for (a, pa), (b, pb) in itertools.product(ref.items(), parts.items()):
        if a == "wires":
            continue
        v = pa.intersect(pb).val().Volume() / 1000
        if v > TOLERANCE:
            errors.append(f"{a} collides with {b} by {v:.3f} cm3")

    if errors:
        print("\n".join("FAIL: " + e for e in errors))
        sys.exit(1)
    print(f"All checks passed. Tower {sp.T_W:.1f} x {sp.T_D:.1f} x {sp.T_H:.1f} mm, liner top at {z_lt:.1f} mm.")


if __name__ == "__main__":
    main()
