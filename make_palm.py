"""Engraved palm emblem in the style of the Ashanté aloe (sand ink, outlined leaves, cross-hatching).
import math, random
random.seed(11)
W = H = 600
out = []

def P(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)

def bez(p0, p1, p2, t):
    a = (1-t)**2; b = 2*(1-t)*t; c = t*t
    return (a*p0[0]+b*p1[0]+c*p2[0], a*p0[1]+b*p1[1]+c*p2[1])

def bez_d(p0, p1, p2, t):
    return (2*(1-t)*(p1[0]-p0[0])+2*t*(p2[0]-p1[0]), 2*(1-t)*(p1[1]-p0[1])+2*t*(p2[1]-p1[1]))

def leaflet(base, ang, length, width, droop):
    """A pointed leaf outline + a midrib + hatch strokes."""
    ca, sa = math.cos(ang), math.sin(ang)
    def pt(u, v):  # u along leaf (0..1), v across (-1..1)
        bend = droop * u * u * length
        x = base[0] + ca*u*length - sa*v
        y = base[1] + sa*u*length + ca*v + bend
        return (x, y)
    n = 14
    top = [pt(i/n, width*math.sin(math.pi*min(1, (i/n)**0.7))*(1-(i/n)**3)) for i in range(n+1)]
    bot = [pt(i/n, -width*0.7*math.sin(math.pi*min(1, (i/n)**0.7))*(1-(i/n)**3)) for i in range(n, -1, -1)]
    out.append(f'<path class="o" d="{P(top+bot)}Z"/>')
    out.append(f'<path class="r" d="{P([pt(i/n, 0) for i in range(n)])}"/>')
    # hatching on the lower half (shadow side)
    for k in range(2, n-2, 2):
        u = k/n
        w = -width*0.7*math.sin(math.pi*min(1, u**0.7))*(1-u**3)
        a = pt(u, -0.5); b = pt(u+0.08, w*0.85)
        out.append(f'<path class="h" d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}"/>')

def frond(crown, angle, reach, curl, scale=1.0, side_bias=0):
    ca, sa = math.cos(angle), math.sin(angle)
    end = (crown[0] + ca*reach, crown[1] + sa*reach + curl)
    ctrl = (crown[0] + ca*reach*0.55, crown[1] + sa*reach*0.55 - abs(ca)*reach*0.28)
    rach = [bez(crown, ctrl, end, i/30) for i in range(31)]
    out.append(f'<path class="s" d="{P(rach)}"/>')
    steps = 15
    for i in range(1, steps):
        t = i/steps
        p = bez(crown, ctrl, end, t)
        dx, dy = bez_d(crown, ctrl, end, t)
        dir_ = math.atan2(dy, dx)
        L = (70 - 38*t) * scale * (0.9 + 0.2*random.random())
        wdt = 5.2*scale*(1-0.4*t)
        for s in (-1, 1):
            a = dir_ + s*(0.95 - 0.35*t) + random.uniform(-.06, .06)
            leaflet(p, a, L, wdt, droop=0.35 + 0.25*t)

# trunk: gently curved, ring-hatched
base = (318, 560); top_ = (300, 250); ctrl = (345, 410)
trunk = [bez(base, ctrl, top_, i/40) for i in range(41)]
left = []; right = []
for i, p in enumerate(trunk):
    t = i/40
    dx, dy = bez_d(base, ctrl, top_, t); n = math.hypot(dx, dy)
    nx, ny = -dy/n, dx/n
    w = 15 - 6*t
    left.append((p[0]+nx*w, p[1]+ny*w)); right.append((p[0]-nx*w, p[1]-ny*w))
out.append(f'<path class="o" d="{P(left+right[::-1])}Z"/>')
for i in range(1, 40):
    t = i/40
    a, b = left[i], right[i]
    m = ((a[0]+b[0])/2, (a[1]+b[1])/2 + 3)
    out.append(f'<path class="h" d="M{a[0]:.1f},{a[1]:.1f} Q{m[0]:.1f},{m[1]+3:.1f} {b[0]:.1f},{b[1]:.1f}"/>')
    if i % 2 == 0:  # shading strokes on the right side
        c = ((a[0]*0.35+b[0]*0.65), (a[1]*0.35+b[1]*0.65))
        out.append(f'<path class="h" d="M{c[0]:.1f},{c[1]:.1f} L{b[0]:.1f},{b[1]+6:.1f}"/>')

crown = top_
# back fronds first, then front
for ang, reach, curl, sc in [(-2.35, 200, 40, .85), (-0.8, 210, 30, .85), (-1.6, 150, -10, .8),
                              (-2.9, 230, 120, 1.0), (-0.2, 235, 110, 1.0),
                              (2.75, 190, 160, .9), (0.45, 190, 150, .9),
                              (-1.95, 190, 10, .95), (-1.15, 195, 15, .95)]:
    frond(crown, ang, reach, curl, sc)
# coconuts
for cx, cy in [(292, 262), (308, 266), (300, 276)]:
    out.append(f'<circle class="o" cx="{cx}" cy="{cy}" r="8"/>')
    out.append(f'<path class="h" d="M{cx-4},{cy+5} Q{cx+2},{cy+2} {cx+6},{cy-3}"/>')

def svg(color):
    style = (f'.o{{fill:none;stroke:{color};stroke-width:1.5}}.r{{fill:none;stroke:{color};stroke-width:.8}}'
             f'.h{{fill:none;stroke:{color};stroke-width:.7}}.s{{fill:none;stroke:{color};stroke-width:2.2}}')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" stroke-linecap="round" stroke-linejoin="round">'
            f'<style>{style}</style>' + ''.join(out) + '</svg>')

open('img/palm-emblem.svg', 'w').write(svg('#d4c1a6'))
print(len(out), 'paths')
