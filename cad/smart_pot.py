"""Smart Plant Pot - parametric CadQuery model.

Units mm. Origin on the pot axis at table level, +Z up, +Y front (plant faces the user),
electronics tower behind the pot at -Y. The external water tank stands on the side set by TANK_SIDE.
Parts: body (pot with reservoir and tower spine), liner (removable soil pot),
tower (electronics box for the 830-point breadboard), cover (back cover with DHT22 cage
and USB-C socket), hood (top cap with the VEML7700 window), hose_clip.
"""
import math
import cadquery as cq

# ---------------- layout
# Side of the water tank seen from the model's +X axis. -1 puts the tank, pump-lead slot and
# hose clip on the user's right when the plant faces them (+Y front); the whole model is
# mirrored, so every feature below is written for the +X case.
TANK_SIDE = -1

# ---------------- print / fit
FIT = 0.3            # sliding fit per side
WALL = 1.6           # tower walls
FLOOR = 2.0

# ---------------- pot body + liner
H = 118.0            # body height (top of the rim bead)
R_BASE = 54.5        # body outer radius at the table (before the chamfer)
R_TAPER_TOP = 59.6   # body outer radius just under the rim bead
R_BEAD = 62.5        # rim bead outer radius
BODY_FLOOR = 1.6
R_IN_TOP = 57.2      # body inner radius at the start of the seat bevel (z = H - 3.6)
BODY_WALL = 1.6      # wall below the rim bead (4 perimeters)
SEAT = 3.6           # 45 deg conical seat for the liner
GROOVES = [24, 44, 64, 84]   # decorative grooves (z)

L_WALL = 1.2
L_BOT = 23.0         # liner bottom (outside) - leaves a ~20 mm reservoir
L_R_BOT = 48.6       # liner outer radius at the bottom
L_GAP = 0.4          # horizontal gap liner cone / body seat
L_FLANGE_T = 0.5     # flange top above the cone end
N_DRAIN = (1, 6, 8)  # drain holes: centre, ring r=20, ring r=36
DRAIN_D = 5.5

# ---------------- electronics
BB_L, BB_W, BB_T = 165.1, 54.6, 10.5     # full-size 830-point breadboard (10-11 mm thick)
BB_T_SLOT = 11.5                          # fits 10-11 mm boards
WIRE_SPACE = 40.0                         # breadboard face -> back cover
ESP_L, ESP_W, ESP_H = 51.0, 25.5, 13.0    # NodeMCU-32S on its headers (above the breadboard face)

# ---------------- tower
T_IN_W = BB_W + 2.0                       # 1 mm per side around the breadboard
T_W = T_IN_W + 2 * WALL
RIB = 2.5                                  # rib/lip protrusion from the side walls
RIB_T = 1.6
COVER_T = 2.4
GROOVE_W = COVER_T + 0.4
LIP_T = 1.6
Y_TF = -69.0                               # tower front face (global y)
Y_BB_BACK = Y_TF - WALL                    # breadboard back face
Y_RIB0 = Y_BB_BACK - BB_T_SLOT             # front of the breadboard ribs
Y_RIB1 = Y_RIB0 - RIB_T
Y_IRIB1 = Y_RIB1 - WIRE_SPACE              # back face of the wire space = front of the inner cover rib
Y_IRIB0 = Y_IRIB1                          # inner cover rib
Y_GROOVE0 = Y_IRIB0 - RIB_T                # cover groove front
Y_GROOVE1 = Y_GROOVE0 - GROOVE_W           # cover groove back
Y_TB = Y_GROOVE1 - LIP_T                   # tower back face
T_D = Y_TF - Y_TB
T_H = FLOOR + BB_L + 1.5
DOVE_H = 100.0                             # rail height
DOVE_ROOT, DOVE_TIP, DOVE_D = 10.0, 14.0, 5.0
SPINE_W = 28.0

# ---------------- hood
HOOD_OVERLAP = 8.0
HOOD_ROOM = 38.0                           # room above the tower for the micro-USB plug and cable bend
HOOD_ROOF = 2.4
HOOD_WALL = 2.0
VEML_L, VEML_W = 25.4, 17.8

# ---------------- cover features
USBC_HOLE = 12.5                           # drill out to the socket's thread if larger
DHT_IN = (17.0, 31.0, 11.0)                # cage inside: width, height, depth


def revolve_profile(pts):
    """Revolve a closed (r, z) polygon about the Z axis."""
    return (cq.Workplane("XZ").polyline(pts).close()
            .revolve(360, (0, 0, 0), (0, 1, 0)))


def box(x0, x1, y0, y1, z0, z1):
    return (cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False)
            .translate((x0, y0, z0)))


def body_outer_r(z):
    """Outer radius of the tapered wall between the base chamfer and the bead flare."""
    z0, z1 = 1.5, H - 11
    return 56.0 + (R_TAPER_TOP - 56.0) * (z - z0) / (z1 - z0)


def body_inner_r(z):
    return body_outer_r(z) - BODY_WALL


# ---------------------------------------------------------------- body
def build_body():
    outer = [(0, 0), (R_BASE, 0), (56.0, 1.5), (R_TAPER_TOP, H - 11), (R_BEAD, H - 8),
             (R_BEAD, H), (0, H)]
    solid = revolve_profile(outer)
    # decorative V grooves
    for zg in GROOVES:
        r = body_outer_r(zg)
        g = revolve_profile([(r - 0.6, zg), (r + 2, zg - 2.6), (r + 2, zg + 2.6)])
        solid = solid.cut(g)
    # tower spine with a dovetail slot
    spine = box(-SPINE_W / 2, SPINE_W / 2, Y_TF, -48, 0, H)
    solid = solid.union(spine)
    # inner cavity: floor, tapered wall, 45 deg seat for the liner
    zf = BODY_FLOOR
    cav = [(0, zf), (body_inner_r(zf), zf), (body_inner_r(H - 11), H - 11), (R_IN_TOP, H - SEAT), (R_IN_TOP + SEAT, H),
           (R_IN_TOP + SEAT, H + 5), (0, H + 5)]
    solid = solid.cut(revolve_profile(cav))
    # dovetail slot, open at top and bottom
    r0, r1 = DOVE_ROOT / 2 + FIT, DOVE_TIP / 2 + FIT
    slot = (cq.Workplane("XY")
            .polyline([(-r0, Y_TF - 0.01), (r0, Y_TF - 0.01), (r1, Y_TF + DOVE_D + FIT), (-r1, Y_TF + DOVE_D + FIT)])
            .close().extrude(H + 2).translate((0, 0, -1)))
    solid = solid.cut(slot)
    return solid


# ---------------------------------------------------------------- liner
def liner_profile():
    zc = H - SEAT - 0.2                     # where the cone starts on the outside
    r_w = R_IN_TOP - L_GAP                  # outer wall radius under the cone (~56.8)
    z_cone_top = H + (R_BEAD - (R_IN_TOP + SEAT - L_GAP))  # cone reaches the bead radius
    z_top = z_cone_top + L_FLANGE_T
    zb = L_BOT
    outer = [(0, zb), (L_R_BOT - 1.0, zb), (L_R_BOT, zb + 1.0), (r_w, zc),
             (R_BEAD, zc + (R_BEAD - r_w)), (R_BEAD, z_top)]
    # inner surface: wall offset by L_WALL measured horizontally
    ri_top = r_w - L_WALL
    ri_bot = L_R_BOT - L_WALL - 0.4
    inner = [(ri_top, z_top), (ri_top, zc), (ri_bot, zb + 2.0), (0, zb + 2.0)]
    return outer + inner, z_top


def build_liner():
    pts, z_top = liner_profile()
    solid = revolve_profile(pts)
    holes = [(0, 0)]
    for i in range(N_DRAIN[1]):
        a = 2 * math.pi * i / N_DRAIN[1]
        holes.append((20 * math.cos(a), 20 * math.sin(a)))
    for i in range(N_DRAIN[2]):
        a = 2 * math.pi * (i + 0.5) / N_DRAIN[2]
        holes.append((36 * math.cos(a), 36 * math.sin(a)))
    cutter = (cq.Workplane("XY").pushPoints(holes).circle(DRAIN_D / 2)
              .extrude(10).translate((0, 0, L_BOT - 2)))
    solid = solid.cut(cutter)
    # notch in the flange for the soil-probe cable, back-left toward the tower
    a = math.radians(250)
    n = (cq.Workplane("XY").box(16, 7, 6).translate((0, 0, 0))
         .rotate((0, 0, 0), (0, 0, 1), math.degrees(a))
         .translate(((R_BEAD - 4) * math.cos(a), (R_BEAD - 4) * math.sin(a), z_top)))
    solid = solid.cut(n)
    return solid, z_top


# ---------------------------------------------------------------- tower
def build_tower():
    x0, x1 = -T_W / 2, T_W / 2
    xi0, xi1 = -T_IN_W / 2, T_IN_W / 2
    outer = box(x0, x1, Y_TB, Y_TF, 0, T_H).edges("|Z").fillet(4.0)
    inner = box(xi0, xi1, Y_TB - 1, Y_TF - WALL, FLOOR, T_H + 1)
    t = outer.cut(inner)
    # breadboard ribs (hold the board's long edges against the front wall)
    for s in (-1, 1):
        xa, xb = (xi0, xi0 + RIB) if s < 0 else (xi1 - RIB, xi1)
        t = t.union(box(xa, xb, Y_RIB1, Y_RIB0, FLOOR, T_H))
        # inner cover rib and outer lip (cover slides between them)
        t = t.union(box(xa, xb, Y_GROOVE0, Y_IRIB0, FLOOR, T_H))
        t = t.union(box(xa, xb, Y_TB, Y_GROOVE1, FLOOR, T_H))
    # dovetail rail on the front face
    r0, r1 = DOVE_ROOT / 2, DOVE_TIP / 2
    rail = (cq.Workplane("XY")
            .polyline([(-r0, Y_TF - 0.5), (r0, Y_TF - 0.5), (r1, Y_TF + DOVE_D), (-r1, Y_TF + DOVE_D)])
            .close().extrude(DOVE_H))
    t = t.union(rail)
    # probe-cable notch at the top of the -X wall, inside the wire space
    yc = (Y_RIB1 + Y_IRIB1) / 2
    t = t.cut(box(x0 - 1, xi0 + 0.01, yc - 4, yc + 4, T_H - 22, T_H + 1))
    # pump lead / supply cable slot low in the +X wall (tank side)
    slot = (cq.Workplane("YZ").center(yc, 17).slot2D(18, 9, angle=90).extrude(WALL + 2)
            .translate((xi1 - 1, 0, 0)))
    t = t.cut(slot)
    # two drain holes in the floor, back corners
    for xs in (xi0 + 5, xi1 - 5):
        t = t.cut(cq.Workplane("XY").center(xs, Y_GROOVE0 + 4).circle(1.5).extrude(10).translate((0, 0, -1)))
    return t


def build_cover():
    """Back cover, modelled in place (its outer face toward -Y)."""
    w = T_IN_W - 2 * FIT
    y_out, y_in = Y_GROOVE1 + 0.2, Y_GROOVE1 + 0.2 + COVER_T
    z0, z1 = FLOOR, T_H
    c = box(-w / 2, w / 2, y_out, y_in, z0, z1)
    # finger slot at the top (hidden under the hood)
    c = c.cut(box(-7, 7, y_out - 1, y_in + 1, z1 - 7, z1 - 3))
    # DHT22 cage on the outer face, low on the -X side
    cw, ch, cd = DHT_IN
    cx, cz0 = -12.0, 14.0
    wt = 1.6
    cage = box(cx - cw / 2 - wt, cx + cw / 2 + wt, y_out - cd, y_out, cz0 - wt, cz0 + ch)
    cage = cage.cut(box(cx - cw / 2, cx + cw / 2, y_out - cd - 1, y_out + 0.01, cz0, cz0 + ch + 1))
    # retaining lips on the outer edges, 1.5 mm, with a 45 deg underside
    for s in (-1, 1):
        xe = cx + s * cw / 2
        y0 = y_out - cd                      # outer (open) face of the cage
        lip = (cq.Workplane("XY").polyline([(xe, y0), (xe - s * 1.5, y0), (xe, y0 + 1.5)])
               .close().extrude(ch).translate((0, 0, cz0)))
        cage = cage.union(lip)
    # vent slots in the cage side walls
    for s in (-1, 1):
        xw = cx + s * (cw / 2 + wt / 2)
        for k in range(4):
            cage = cage.cut(box(xw - 2, xw + 2, y_out - cd + 3, y_out - 2.0, cz0 + 4 + k * 6.5, cz0 + 7 + k * 6.5))
    c = c.union(cage)
    # slot for the DHT22 jumpers into the tower, just above the cage
    c = c.cut(box(cx - 5.5, cx + 5.5, y_out - 1, y_in + 1, cz0 + ch + 12, cz0 + ch + 16))
    # USB-C panel socket hole, low on the +X side
    c = c.cut(cq.Workplane("XZ").center(14.0, 30.0).circle(USBC_HOLE / 2).extrude(-10).translate((0, y_out - 2, 0)))
    return c


def build_hood():
    """Hood, modelled in place on top of the tower."""
    ix0, ix1 = -T_W / 2 - FIT, T_W / 2 + FIT
    iy0, iy1 = Y_TB - FIT, Y_TF + FIT
    z0 = T_H - HOOD_OVERLAP
    zr = T_H + HOOD_ROOM
    h = (box(ix0 - HOOD_WALL, ix1 + HOOD_WALL, iy0 - HOOD_WALL, iy1 + HOOD_WALL, z0, zr + HOOD_ROOF)
         .edges("|Z").fillet(5.0).faces(">Z").edges().chamfer(1.2))
    # sleeve over the tower top
    h = h.cut(box(ix0, ix1, iy0, iy1, z0 - 1, T_H))
    # room above the tower, leaving a 2.2 mm ledge that rests on the tower walls
    d = WALL + 0.2
    h = h.cut(box(ix0 + d, ix1 - d, iy0 + d, iy1 - d, T_H - 1, zr))
    # ledge 1.2 mm thick at its inner edge, then 45 deg out to the wall (prints roof-down without supports)
    zl = T_H + 1.2
    ch = (cq.Workplane("XY").workplane(offset=zl).center((ix0 + ix1) / 2, (iy0 + iy1) / 2)
          .rect(ix1 - ix0 - 2 * d, iy1 - iy0 - 2 * d).workplane(offset=d).rect(ix1 - ix0, iy1 - iy0).loft())
    h = h.cut(ch)
    h = h.cut(box(ix0, ix1, iy0, iy1, zl + d - 0.01, zr))
    # VEML7700 window in the roof (open to the sky): the board sits flush on a 45 deg seat on three sides,
    # its header pins pass down through the opening on the back (-Y) side. No bridges when printed roof-down.
    yc = (iy0 + iy1) / 2
    ztop = zr + HOOD_ROOF
    LIP = 1.1                                # 45 deg seat: the board edge rests 0.8 mm above the roof underside
    wx0, wx1 = -VEML_L / 2 - 0.3, VEML_L / 2 + 0.3
    wy0, wy1 = yc - VEML_W / 2 - 0.3, yc + VEML_W / 2 + 0.3
    h = h.cut(box(wx0, wx1, wy0, wy1, zr + LIP - 0.01, ztop + 1))
    seat = (cq.Workplane("XY").workplane(offset=zr - 0.01)
            .center((wx0 + wx1) / 2, (wy0 + wy1 - LIP) / 2).rect(wx1 - wx0 - 2 * LIP, wy1 - wy0 - LIP)
            .workplane(offset=LIP).center(0, LIP / 2).rect(wx1 - wx0, wy1 - wy0).loft())
    h = h.cut(seat)
    # finger notch to lift the sensor out
    h = h.cut(box(-4, 4, yc + VEML_W / 2 - 1, yc + VEML_W / 2 + 3, zr + LIP, ztop + 1))
    # vents on both sides
    for x in (ix0 - HOOD_WALL - 1, ix1 - 1):
        for k in range(5):
            yv = iy0 + 10 + k * 9.5
            h = h.cut(box(x, x + HOOD_WALL + 2, yv, yv + 3, T_H + 6, T_H + 30))
    # notch over the probe-cable entry on the -X side
    yp = (Y_RIB1 + Y_IRIB1) / 2
    h = h.cut(box(ix0 - HOOD_WALL - 1, ix0 + 0.01, yp - 4, yp + 4, z0 - 1, z0 + 6))
    return h


def build_hose_clip(z_liner_top):
    """Rim clip on the +X side: hooks over liner flange + body rim, holds the hose end pointing down."""
    r_in = R_IN_TOP - L_GAP - L_WALL       # liner inner wall radius at the top
    a, b = r_in - 0.5, R_BEAD + 0.5          # slot spans liner wall .. bead
    leg = 2.4
    top = z_liner_top + 3.0
    zb = z_liner_top - 10.0
    w = 14.0
    clip = box(a - leg, b + leg, -w / 2, w / 2, zb, top)
    clip = clip.cut(box(a, b, -w / 2 - 1, w / 2 + 1, zb - 1, z_liner_top + 0.3))
    # outer leg goes down only to the bead bottom
    clip = clip.cut(box(b, b + leg + 1, -w / 2 - 1, w / 2 + 1, zb - 1, z_liner_top - 6))
    # ring for the hose (ID 10.6) on the inside, axis vertical
    rc = a - leg - 5.3 - 1.8 + 1.0
    ring = (cq.Workplane("XY").center(rc, 0).circle(5.3 + 1.8).circle(5.3)
            .extrude(8).translate((0, 0, top - 8)))
    web = box(rc + 4, a - leg + 0.5, -3, 3, top - 8, top)
    clip = clip.union(web).union(ring)
    clip = clip.cut(cq.Workplane("XY").center(rc, 0).circle(5.3).extrude(20).translate((0, 0, top - 15)))
    return clip


# ---------------------------------------------------------------- reference parts (not printed)
def build_reference():
    ref = {}
    y_face = Y_BB_BACK - BB_T
    ref["breadboard"] = box(-BB_W / 2, BB_W / 2, y_face, Y_BB_BACK, FLOOR, FLOOR + BB_L)
    zt = FLOOR + BB_L
    ref["esp32"] = box(-ESP_W / 2, ESP_W / 2, y_face - ESP_H, y_face, zt - 3 - ESP_L, zt - 3)
    ref["usb_plug"] = box(-6, 6, y_face - ESP_H + 1, y_face - ESP_H + 9, zt - 3, zt + 18)
    ref["drv8833"] = box(-9, 9, y_face - 12, y_face, FLOOR + 33, FLOOR + 54)
    ref["wires"] = box(-BB_W / 2, BB_W / 2, Y_IRIB1 + 0.5, y_face, FLOOR, zt)
    ref["lever_5v"] = box(-26, -6, Y_IRIB1 + 1, Y_IRIB1 + 19, FLOOR + 2, FLOOR + 10.5)
    ref["lever_gnd"] = box(4, 24, Y_IRIB1 + 1, Y_IRIB1 + 19, FLOOR + 2, FLOOR + 10.5)
    yo = Y_GROOVE1 + 0.2
    ref["usbc_socket"] = (cq.Workplane("XZ").center(14, 30).circle(USBC_HOLE / 2 - 0.3).extrude(-26)
                          .translate((0, yo, 0)))
    ref["dht22"] = box(-12 - 7.6, -12 + 7.6, yo - 9.3, yo - 1.6, 14.5, 14.5 + 25.1)
    yc = (Y_TB - FIT + Y_TF + FIT) / 2
    ztop = T_H + HOOD_ROOM + HOOD_ROOF
    ref["veml7700"] = box(-VEML_L / 2, VEML_L / 2, yc - VEML_W / 2, yc + VEML_W / 2, ztop - 1.6, ztop)
    if TANK_SIDE < 0:
        ref = {k: v.mirror("YZ") for k, v in ref.items()}
    return ref


def build_all():
    liner, z_lt = build_liner()
    parts = {
        "body": build_body(),
        "liner": liner,
        "tower": build_tower(),
        "cover": build_cover(),
        "hood": build_hood(),
        "hose_clip": build_hose_clip(z_lt),
    }
    if TANK_SIDE < 0:
        parts = {k: v.mirror("YZ") for k, v in parts.items()}
    return parts, z_lt


if __name__ == "__main__":
    parts, z_lt = build_all()
    for k, v in parts.items():
        bb = v.val().BoundingBox()
        print(f"{k:10s} {bb.xlen:6.1f} x {bb.ylen:6.1f} x {bb.zlen:6.1f}  vol {v.val().Volume()/1000:6.1f} cm3  valid {v.val().isValid()}")
    print("tower depth", round(T_D, 1), "height", round(T_H, 1), "liner top", round(z_lt, 1))
