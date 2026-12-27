#!/usr/bin/env python3
"""Draw the site's scientific figures as SVG.

Each figure is written once here and referenced from a page fragment with a
{{fig:name}} token. Geometry that repeats (membranes, wireframe meshes) is
computed rather than typed out, so the drawings stay accurate if a dimension
changes. Run via build/build.py, or on its own to regenerate figures.html.
"""
import math
import pathlib

OUT = pathlib.Path(__file__).resolve().parent / "figures.html"

INK = "#10262b"
TEAL = "#23726c"
DEEP = "#164e4a"
MUTED = "#5b6c70"
LINE = "#d3dedd"
MINT = "#6fcbb9"
VIOLET = "#6f68a0"
GOLD = "#bc8a52"
CORAL = "#c2533f"

SANS = "font-family:'IBM Plex Sans',system-ui,sans-serif"
SERIF = "font-family:Spectral,Georgia,serif"


def label(x, y, text, size=14, fill=MUTED, weight=400, anchor="middle", font=SANS, spacing=None, cls="fade"):
    sp = ";letter-spacing:%s" % spacing if spacing else ""
    return ('<text class="%s" x="%s" y="%s" text-anchor="%s" style="%s;font-size:%spx;font-weight:%s%s" fill="%s">%s</text>'
            % (cls, x, y, anchor, font, size, weight, sp, fill, text))


def kicker(x, y, text, fill=TEAL, anchor="middle"):
    return label(x, y, text.upper(), size=11, fill=fill, weight=500, anchor=anchor, spacing="0.16em")


# --------------------------------------------------------------- figure: loop
def fig_loop():
    w, h = 1120, 440
    xs = [150, 420, 690, 960]
    names = ["Design", "Predict", "Simulate", "Optimise"]
    subs = [
        ["Explore therapeutic molecules,", "biological constructs and", "engineering possibilities."],
        ["Investigate candidate", "characteristics and potential", "biological responses."],
        ["Explore complex cellular", "behaviour within virtual", "research environments."],
        ["Refine research decisions through", "computational insights and", "experimental evidence."],
    ]
    y = 112
    s = ['<svg class="diagram" viewBox="0 0 %d %d" role="img" aria-labelledby="loopT loopD" preserveAspectRatio="xMidYMid meet">' % (w, h)]
    s.append('<title id="loopT">One connected approach to biological discovery</title>')
    s.append('<desc id="loopD">Four linked stages — design, predict, simulate and optimise — with experimental evidence feeding back from the final stage to the first.</desc>')
    # spine
    s.append('<path class="draw" d="M %d %d H %d" fill="none" stroke="%s" stroke-width="1.5"/>' % (xs[0], y, xs[-1], TEAL))
    # feedback arc, routed clear of every label
    s.append('<path class="draw" d="M %d %d C %d %d, %d %d, %d %d" fill="none" stroke="%s" stroke-width="1.2" stroke-dasharray="5 6" opacity=".85"/>'
             % (xs[-1], y + 204, xs[-1], y + 282, xs[0], y + 282, xs[0], y + 204, MUTED))
    s.append('<path class="fade" d="M %d %d l 7 -10 l 7 10 z" fill="%s"/>' % (xs[0] - 7, y + 206, MUTED))
    s.append(label(w / 2, y + 308, "Experimental feedback refines every stage", size=13, fill=MUTED))
    for i, (x, name) in enumerate(zip(xs, names)):
        s.append('<circle class="fade" cx="%d" cy="%d" r="46" fill="#fff" stroke="%s" stroke-width="1.5"/>' % (x, y, TEAL))
        s.append('<circle class="fade" cx="%d" cy="%d" r="54" fill="none" stroke="%s" stroke-width="1"/>' % (x, y, LINE))
        # a distinct mark inside each node
        if i == 0:   # design: hexagon
            pts = " ".join("%.1f,%.1f" % (x + 17 * math.cos(math.radians(a)), y + 17 * math.sin(math.radians(a))) for a in range(0, 360, 60))
            s.append('<polygon class="fade" points="%s" fill="none" stroke="%s" stroke-width="1.6"/>' % (pts, DEEP))
        elif i == 1:  # predict: distribution curve
            s.append('<path class="fade" d="M %d %d q 9 -30 18 0 q 9 30 18 0" fill="none" stroke="%s" stroke-width="1.6"/>' % (x - 18, y + 8, DEEP))
        elif i == 2:  # simulate: mesh square
            s.append('<g class="fade" stroke="%s" stroke-width="1.2" fill="none">' % DEEP)
            for k in range(4):
                s.append('<line x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x - 18 + k * 12, y - 18, x - 18 + k * 12, y + 18))
                s.append('<line x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x - 18, y - 18 + k * 12, x + 18, y - 18 + k * 12))
            s.append('</g>')
        else:        # optimise: converging target
            s.append('<circle class="fade" cx="%d" cy="%d" r="17" fill="none" stroke="%s" stroke-width="1.4"/>' % (x, y, DEEP))
            s.append('<circle class="fade" cx="%d" cy="%d" r="7" fill="%s"/>' % (x, y, CORAL))
        s.append(kicker(x, y - 76, "0%d" % (i + 1)))
        s.append(label(x, y + 96, name, size=22, fill=INK, font=SERIF, weight=500))
        for j, line in enumerate(subs[i]):
            s.append(label(x, y + 124 + j * 20, line, size=13.5))
    s.append('</svg>')
    return "".join(s)


# ---------------------------------------------------------------- figure: car
def fig_car():
    w, h = 1120, 520
    cx = 330          # receptor centre line
    mem_y = 300       # effector-cell membrane
    tgt_y = 92        # target-cell membrane
    s = ['<svg class="diagram" viewBox="0 0 %d %d" role="img" aria-labelledby="carT carD" preserveAspectRatio="xMidYMid meet">' % (w, h)]
    s.append('<title id="carT">The architecture of a chimeric antigen receptor</title>')
    s.append('<desc id="carD">A CAR construct shown from the target antigen down through the binding domain, hinge, transmembrane region, co-stimulatory domain and signalling domain inside the engineered cell.</desc>')

    def membrane(y, x0, x1, flip=False):
        out = ['<g class="fade">']
        out.append('<rect x="%d" y="%d" width="%d" height="22" fill="%s" opacity=".10"/>' % (x0, y, x1 - x0, TEAL))
        out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1"/>' % (x0, y, x1, y, LINE))
        out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1"/>' % (x0, y + 22, x1, y + 22, LINE))
        x = x0 + 7
        while x < x1 - 4:
            out.append('<circle cx="%d" cy="%d" r="3.1" fill="#fff" stroke="%s" stroke-width="1"/>' % (x, y + 3, LINE))
            out.append('<circle cx="%d" cy="%d" r="3.1" fill="#fff" stroke="%s" stroke-width="1"/>' % (x, y + 19, LINE))
            x += 13
        out.append('</g>')
        return "".join(out)

    # target cell, above
    s.append(membrane(tgt_y, 60, 600))
    s.append(label(66, tgt_y - 16, "TARGET CELL", size=11, fill=MUTED, weight=500, anchor="start", spacing="0.16em"))
    # antigen: a stalk from the target membrane, with a head the binding domain grips
    s.append('<g class="fade">')
    s.append('<rect x="%d" y="%d" width="13" height="52" rx="6" fill="#fff" stroke="%s" stroke-width="1.5"/>' % (cx - 6, tgt_y + 22, GOLD))
    s.append('<circle cx="%d" cy="%d" r="13" fill="%s" fill-opacity=".18" stroke="%s" stroke-width="1.6"/>' % (cx, tgt_y + 88, GOLD, GOLD))
    s.append('</g>')
    s.append(label(cx + 40, tgt_y + 60, "Antigen", size=14.5, fill=GOLD, anchor="start", weight=500))
    s.append(label(cx + 40, tgt_y + 79, "CD19, BCMA, HER2 and others", size=12.5, fill=MUTED, anchor="start"))

    # effector cell membrane
    s.append(membrane(mem_y, 60, 600))
    s.append(label(66, mem_y + 56, "ENGINEERED T OR NK CELL", size=11, fill=MUTED, weight=500, anchor="start", spacing="0.16em"))

    # scFv: two variable domains cupping the antigen head, joined by a linker
    s.append('<g class="fade">')
    s.append('<ellipse cx="%d" cy="%d" rx="26" ry="21" fill="#fff" stroke="%s" stroke-width="1.6"/>' % (cx - 29, 196, TEAL))
    s.append('<ellipse cx="%d" cy="%d" rx="26" ry="21" fill="#fff" stroke="%s" stroke-width="1.6"/>' % (cx + 29, 196, TEAL))
    s.append('<path d="M %d 213 q 29 18 58 0" fill="none" stroke="%s" stroke-width="1.4" stroke-dasharray="3 4"/>' % (cx - 29, MUTED))
    s.append('</g>')
    s.append('<text class="fade" x="%d" y="201" text-anchor="middle" style="%s;font-size:13px;font-weight:500" fill="%s">V<tspan dy="4" style="font-size:10px">H</tspan></text>' % (cx - 29, SANS, DEEP))
    s.append('<text class="fade" x="%d" y="201" text-anchor="middle" style="%s;font-size:13px;font-weight:500" fill="%s">V<tspan dy="4" style="font-size:10px">L</tspan></text>' % (cx + 29, SANS, DEEP))

    # hinge, from the base of the binding domain to the membrane
    s.append('<rect class="fade" x="%d" y="%d" width="24" height="56" rx="12" fill="#fff" stroke="%s" stroke-width="1.6"/>' % (cx - 12, 232, TEAL))
    # transmembrane, crossing the bilayer
    s.append('<rect class="fade" x="%d" y="%d" width="30" height="46" rx="5" fill="%s" opacity=".92"/>' % (cx - 15, mem_y - 12, TEAL))
    # a stem joining the intracellular domains
    s.append('<line class="fade" x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2"/>' % (cx, mem_y + 34, cx, 448, TEAL))
    # co-stimulatory and signalling domains, inside the cell
    s.append('<rect class="fade" x="%d" y="%d" width="36" height="44" rx="6" fill="#fff" stroke="%s" stroke-width="1.6"/>' % (cx - 18, 360, DEEP))
    s.append('<rect class="fade" x="%d" y="%d" width="36" height="62" rx="6" fill="#fff" stroke="%s" stroke-width="1.6"/>' % (cx - 18, 426, INK))
    for k in range(3):
        s.append('<line class="fade" x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2.2" stroke-linecap="round"/>' % (cx - 9, 442 + k * 15, cx + 9, 442 + k * 15, CORAL))

    # callouts on the right, one line of note each so nothing runs past the edge
    rows = [
        (196, 58, "Binding domain (scFv)", "Recognises the antigen; paired variable regions, one linker."),
        (260, 20, "Hinge", "Sets reach and flexibility. CD8&#945; or IgG4."),
        (mem_y + 11, 282, "Transmembrane", "Anchors the receptor and affects surface stability."),
        (382, 22, "Co-stimulatory domain", "Sustains the response. CD28 or 4-1BB."),
        (457, 22, "Signalling domain", "CD3&#950;, with the ITAM motifs that activate the cell."),
    ]
    lx = 690
    for yy, reach, title, note in rows:
        s.append('<path class="draw" d="M %d %d H %d" fill="none" stroke="%s" stroke-width="1"/>' % (cx + reach, yy, lx - 18, LINE))
        s.append('<circle class="fade" cx="%d" cy="%d" r="3" fill="%s"/>' % (lx - 18, yy, TEAL))
        s.append(label(lx, yy - 2, title, size=17, fill=INK, anchor="start", weight=500, font=SERIF))
        s.append(label(lx, yy + 19, note, size=12.5, fill=MUTED, anchor="start"))
    # leader note, in the clear space on the left
    s.append('<path class="draw" d="M 250 %d H %d" fill="none" stroke="%s" stroke-width="1"/>' % (248, cx - 16, LINE))
    s.append(label(242, 244, "Leader peptide", size=14, fill=INK, anchor="end", weight=500, font=SERIF))
    s.append(label(242, 263, "directs the receptor to the surface,", size=12, fill=MUTED, anchor="end"))
    s.append(label(242, 280, "then is cleaved", size=12, fill=MUTED, anchor="end"))
    s.append('</svg>')
    return "".join(s)


# ---------------------------------------------------------------- figure: eco
def fig_eco():
    w, h = 1120, 540
    cx, cy, cr = 560, 262, 92
    bw, bh = 316, 104
    rows = [44, 210, 376]
    s = ['<svg class="diagram" viewBox="0 0 %d %d" role="img" aria-labelledby="ecoT ecoD" preserveAspectRatio="xMidYMid meet">' % (w, h)]
    s.append('<title id="ecoT">The CamBiologics technology ecosystem</title>')
    s.append('<desc id="ecoD">Six technologies — covering molecular, cellular, genomic and digital cell modelling work — connected through one discovery ecosystem.</desc>')
    left = [
        ("Molecular", GOLD, "PREDICT-mAb", "Computational antibody and protein engineering"),
        ("Cellular", TEAL, "CARchitect", "Intelligent CAR construct engineering"),
        ("Cellular", TEAL, "CellCipher", "Advanced cellular data interpretation"),
    ]
    right = [
        ("Genomic", DEEP, "GenSpy", "Genomic intelligence and rare disease research"),
        ("Digital cell model", TEAL, "NK-cell Digital Twin", "Virtual natural killer cell biology"),
        ("Digital cell model", VIOLET, "T-cell Digital Twin", "Virtual T-cell biology"),
    ]
    # connectors first, so the boxes sit on top of them
    for side, items in (("l", left), ("r", right)):
        for i, _ in enumerate(items):
            by = rows[i] + bh / 2
            if side == "l":
                x0, x1 = 40 + bw, cx - cr
            else:
                x0, x1 = w - 40 - bw, cx + cr
            s.append('<path class="draw" d="M %.0f %.0f C %.0f %.0f, %.0f %.0f, %.0f %.0f" fill="none" stroke="%s" stroke-width="1.1" stroke-dasharray="4 5"/>'
                     % (x0, by, (x0 + x1) / 2, by, (x0 + x1) / 2, cy, x1, cy, LINE if side == "l" else LINE))
    # hub
    s.append('<circle class="fade" cx="%d" cy="%d" r="%d" fill="#fff" stroke="%s" stroke-width="1.6"/>' % (cx, cy, cr, TEAL))
    s.append('<circle class="fade" cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="1"/>' % (cx, cy, cr + 11, LINE))
    s.append('<g class="fade" opacity=".5">%s</g>' % wire_sphere(cx, cy, 52, MINT, TEAL, lats=4, lons=4))
    s.append(label(cx, cy + 124, "One connected ecosystem", size=19, fill=INK, font=SERIF, weight=500))
    s.append(label(cx, cy + 146, "Each technology answers its own question;", size=12.5))
    s.append(label(cx, cy + 164, "together they follow one line of enquiry.", size=12.5))
    for side, items in (("l", left), ("r", right)):
        for i, (kind, colour, name, note) in enumerate(items):
            bx = 40 if side == "l" else w - 40 - bw
            by = rows[i]
            s.append('<rect class="fade" x="%d" y="%d" width="%d" height="%d" rx="6" fill="#fff" stroke="%s" stroke-width="1"/>' % (bx, by, bw, bh, LINE))
            s.append('<rect class="fade" x="%d" y="%d" width="4" height="%d" rx="2" fill="%s"/>' % (bx, by, bh, colour))
            s.append(kicker(bx + 24, by + 30, kind, fill=colour, anchor="start"))
            s.append(label(bx + 24, by + 60, name, size=19, fill=INK, anchor="start", weight=500, font=SERIF))
            s.append(label(bx + 24, by + 84, note, size=12.5, fill=MUTED, anchor="start"))
    s.append('</svg>')
    return "".join(s)


# ----------------------------------------------------------- figure: twinloop
def fig_twinloop():
    w, h = 1120, 370
    steps = [
        ("Model inputs", "Biological parameters and<tspan>published evidence</tspan>"),
        ("Simulation", "Supported scenarios within<tspan>the model's defined scope</tspan>"),
        ("Outputs", "Modelled responses, with<tspan>their uncertainty stated</tspan>"),
        ("Experiments", "Laboratory work focused on<tspan>the questions that matter</tspan>"),
        ("Refinement", "Results returned to the model<tspan>and its assumptions</tspan>"),
    ]
    y = 118
    gap = (w - 200) / (len(steps) - 1)
    s = ['<svg class="diagram" viewBox="0 0 %d %d" role="img" aria-labelledby="tlT tlD" preserveAspectRatio="xMidYMid meet">' % (w, h)]
    s.append('<title id="tlT">How a digital cell twin is used and refined</title>')
    s.append('<desc id="tlD">Model inputs lead to simulation, outputs with stated uncertainty, focused experiments and refinement of the model.</desc>')
    s.append('<path class="draw" d="M 100 %d H %d" fill="none" stroke="%s" stroke-width="1.5"/>' % (y, 100 + gap * (len(steps) - 1), MINT))
    s.append('<path class="draw" d="M %d %d C %d %d, %d %d, %d %d" fill="none" stroke="%s" stroke-width="1.2" stroke-dasharray="5 6"/>'
             % (100 + gap * 4, y + 122, 100 + gap * 4, y + 188, 100, y + 188, 100, y + 122, VIOLET))
    s.append('<path class="fade" d="M 93 %d l 7 -10 l 7 10 z" fill="%s"/>' % (y + 124, VIOLET))
    s.append(label(w / 2, y + 216, "A conceptual workflow. Modelled outputs are interpreted within the model&#8217;s assumptions and validation status.", size=12.5, fill=MUTED))
    for i, (name, note) in enumerate(steps):
        x = 100 + gap * i
        s.append('<circle class="fade" cx="%.0f" cy="%d" r="13" fill="#fff" stroke="%s" stroke-width="2"/>' % (x, y, MINT))
        s.append('<circle class="fade" cx="%.0f" cy="%d" r="4.5" fill="%s"/>' % (x, y, TEAL))
        s.append(kicker(x, y - 34, "step 0%d" % (i + 1)))
        s.append(label(x, y + 48, name, size=19, fill=INK, font=SERIF, weight=500))
        first, _, second = note.partition("<tspan>")
        s.append(label(x, y + 70, first.strip(), size=12.5))
        s.append(label(x, y + 87, second.replace("</tspan>", "").strip(), size=12.5))
    s.append('</svg>')
    return "".join(s)


# ----------------------------------------------------------- figure: twincell
def wire_sphere(cx, cy, r, colour, node_colour, lats=5, lons=5):
    """A wireframe sphere: latitude ellipses, longitude arcs, nodes where they cross."""
    out = ['<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" fill-opacity=".06" stroke="%s" stroke-width="1.4"/>'
           % (cx, cy, r, colour, colour)]
    # longitude: ellipses of varying width, all full height
    for j in range(lons):
        rx = abs(r * math.cos(math.pi * j / lons))
        out.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="none" stroke="%s" stroke-width="1" opacity=".7"/>'
                   % (cx, cy, rx, r, colour))
    # latitude: flattened ellipses stacked down the sphere
    rings = []
    for k in range(1, lats):
        ring_r = r * math.sin(math.pi * k / lats)
        yy = cy - r * math.cos(math.pi * k / lats)
        rings.append((ring_r, yy))
        out.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="none" stroke="%s" stroke-width="1" opacity=".7"/>'
                   % (cx, yy, ring_r, ring_r * 0.28, colour))
    # nodes around each latitude ring
    for ring_r, yy in rings:
        for m in range(8):
            t = 2 * math.pi * m / 8
            out.append('<circle cx="%.1f" cy="%.1f" r="2.1" fill="%s"/>'
                       % (cx + ring_r * math.cos(t), yy + ring_r * 0.28 * math.sin(t), node_colour))
    return "".join(out)


def organic_cell(cx, cy, r, colour, seed, granules=True):
    """A plausible cell outline: a gently perturbed circle with surface detail."""
    pts = []
    n = 26
    for i in range(n):
        a = 2 * math.pi * i / n
        wob = 1 + 0.045 * math.sin(3 * a + seed) + 0.03 * math.sin(7 * a + seed * 2)
        pts.append((cx + r * wob * math.cos(a), cy + r * wob * math.sin(a)))
    d = "M %.1f %.1f " % pts[0]
    for i in range(n):
        p0 = pts[i]
        p1 = pts[(i + 1) % n]
        mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
        d += "Q %.1f %.1f %.1f %.1f " % (p0[0], p0[1], mx, my)
    d += "Z"
    out = ['<path d="%s" fill="%s" fill-opacity=".10" stroke="%s" stroke-width="1.6"/>' % (d, colour, colour)]
    # nucleus
    out.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s" fill-opacity=".16" stroke="%s" stroke-width="1.1"/>'
               % (cx - r * 0.12, cy + r * 0.05, r * 0.42, r * 0.36, colour, colour))
    if granules:
        for i in range(7):
            a = 2 * math.pi * i / 7 + seed
            gx, gy = cx + r * 0.62 * math.cos(a), cy + r * 0.6 * math.sin(a)
            out.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" fill-opacity=".45"/>' % (gx, gy, 3.4 if i % 2 else 2.4, colour))
    # surface receptors
    for i in range(9):
        a = 2 * math.pi * i / 9 + seed / 2
        x1, y1 = cx + r * 1.0 * math.cos(a), cy + r * 1.0 * math.sin(a)
        x2, y2 = cx + r * 1.14 * math.cos(a), cy + r * 1.14 * math.sin(a)
        out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.5" stroke-linecap="round"/>' % (x1, y1, x2, y2, colour))
        out.append('<circle cx="%.1f" cy="%.1f" r="2.6" fill="%s"/>' % (x2, y2, colour))
    return "".join(out)


def fig_twincell():
    w, h = 1120, 420
    s = ['<svg class="diagram" viewBox="0 0 %d %d" role="img" aria-labelledby="tcT tcD" preserveAspectRatio="xMidYMid meet">' % (w, h)]
    s.append('<title id="tcT">Immune cells and their computational twins</title>')
    s.append('<desc id="tcD">A natural killer cell and a T cell, each shown beside the computational model that represents selected aspects of its behaviour.</desc>')
    s.append('<line class="fade" x1="560" y1="60" x2="560" y2="360" stroke="%s" stroke-width="1"/>' % LINE)
    panels = [
        (120, "NK-cell", TEAL, MINT, 1.1),
        (680, "T-cell", VIOLET, VIOLET, 2.4),
    ]
    for x0, name, colour, mesh, seed in panels:
        s.append(kicker(x0, 76, name + " digital twin", fill=colour, anchor="start"))
        s.append('<g class="fade">%s</g>' % organic_cell(x0 + 90, 220, 72, colour, seed))
        s.append('<g class="fade">%s</g>' % wire_sphere(x0 + 310, 220, 72, mesh, colour))
        s.append('<path class="draw" d="M %d 220 H %d" fill="none" stroke="%s" stroke-width="1.2" stroke-dasharray="4 5"/>' % (x0 + 182, x0 + 222, MUTED))
        s.append('<path class="fade" d="M %d 220 l -9 -6 l 0 12 z" fill="%s"/>' % (x0 + 224, MUTED))
        s.append(label(x0 + 90, 340, "Biological cell", size=15, fill=INK, font=SERIF, weight=500))
        s.append(label(x0 + 90, 361, "Mechanisms and behaviour", size=12.5))
        s.append(label(x0 + 310, 340, "Computational twin", size=15, fill=INK, font=SERIF, weight=500))
        s.append(label(x0 + 310, 361, "Selected mechanisms, modelled", size=12.5))
    s.append('</svg>')
    return "".join(s)


# ------------------------------------------------------------- figure: tracks
def fig_tracks():
    w, h = 1120, 390
    s = ['<svg class="diagram" viewBox="0 0 %d %d" role="img" aria-labelledby="trT trD" preserveAspectRatio="xMidYMid meet">' % (w, h)]
    s.append('<title id="trT">Two routes through early discovery</title>')
    s.append('<desc id="trD">Repeated design and test cycles compared with a route that places computational investigation before focused experiments.</desc>')
    # upper track: repeated cycles
    s.append(kicker(70, 34, "Repeated cycles", fill=MUTED, anchor="start"))
    y1 = 118
    s.append('<path class="draw" d="M 70 %d H 1050" fill="none" stroke="%s" stroke-width="1.2"/>' % (y1, LINE))
    for i in range(4):
        x = 150 + i * 240
        s.append('<circle class="fade" cx="%d" cy="%d" r="11" fill="#fff" stroke="%s" stroke-width="1.4"/>' % (x, y1, MUTED))
        s.append('<path class="fade" d="M %d %d a 46 34 0 1 1 86 0" fill="none" stroke="%s" stroke-width="1.2" stroke-dasharray="4 5"/>' % (x + 11, y1, MUTED))
        s.append(label(x + 54, y1 - 56, "design &#8594; test &#8594; learn", size=12.5))
    s.append(label(70, y1 + 36, "Each question is answered at the bench, and every answer starts the cycle again.", size=13.5, anchor="start"))
    # lower track
    y2 = 254
    s.append(kicker(70, 196, "Prediction-led", fill=TEAL, anchor="start"))
    s.append('<path class="draw" d="M 70 %d H 1050" fill="none" stroke="%s" stroke-width="1.6"/>' % (y2, TEAL))
    marks = [(150, "Design"), (420, "Computational investigation"), (730, "Focused experiments"), (1000, "Feedback")]
    for x, name in marks:
        s.append('<circle class="fade" cx="%d" cy="%d" r="11" fill="#fff" stroke="%s" stroke-width="1.8"/>' % (x, y2, TEAL))
        s.append('<circle class="fade" cx="%d" cy="%d" r="4" fill="%s"/>' % (x, y2, TEAL))
        s.append(label(x, y2 - 26, name, size=14.5, fill=INK, weight=500))
    s.append('<path class="draw" d="M 1000 %d C 1000 %d, 150 %d, 150 %d" fill="none" stroke="%s" stroke-width="1.2" stroke-dasharray="5 6"/>' % (y2 + 20, y2 + 76, y2 + 76, y2 + 20, TEAL))
    s.append('<path class="fade" d="M 143 %d l 7 -10 l 7 10 z" fill="%s"/>' % (y2 + 22, TEAL))
    s.append(label(575, y2 + 108, "Evidence from the bench returns to the model", size=12.5))
    s.append('</svg>')
    return "".join(s)


FIGURES = {
    "loop": fig_loop,
    "car": fig_car,
    "eco": fig_eco,
    "twinloop": fig_twinloop,
    "twincell": fig_twincell,
    "tracks": fig_tracks,
}


def render():
    return {name: fn() for name, fn in FIGURES.items()}


if __name__ == "__main__":
    parts = render()
    OUT.write_text("\n\n".join("<!--#%s-->\n%s" % (k, v) for k, v in parts.items()), encoding="utf-8")
    for k, v in parts.items():
        print("%-10s %6d bytes" % (k, len(v)))
