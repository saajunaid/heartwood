import numpy as np, json, sys
from PIL import Image, ImageDraw, ImageFilter

W, H = 1200, 780
rng = np.random.default_rng(7)

def noise(scale, seed):
    r = np.random.default_rng(seed)
    w, h = max(2, W // scale), max(2, H // scale)
    a = r.normal(0, 1, (h, w)).astype(np.float32)
    im = Image.fromarray(((a - a.min()) / (a.max() - a.min()) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
    return np.asarray(im, np.float32) / 255 - 0.5

def fbm(seed, scales=(160, 60, 20, 6, 2), amps=(1, .6, .4, .25, .15)):
    return sum(a * noise(s, seed + i) for i, (s, a) in enumerate(zip(scales, amps)))

def mask(draw_fn, blur=0):
    m = Image.new("L", (W, H), 0); dr = ImageDraw.Draw(m); dr.fill = True; draw_fn(dr)
    if blur: m = m.filter(ImageFilter.GaussianBlur(blur))
    return np.asarray(m, np.float32)[..., None] / 255

img = np.zeros((H, W, 3), np.float32)
def paint(m, color, tex=None, amp=0):
    global img
    c = np.array(color, np.float32)[None, None, :] * np.ones((H, W, 1), np.float32)
    if tex is not None: c = c + tex[..., None] * amp
    img = img * (1 - m) + c * m

def darken(m, k):
    global img
    img = img * (1 - m * k)

# grass with mowing stripes and patches
g = fbm(1)
stripes = (np.sin(np.arange(W)[None, :] / 22.0) * 0.5 + 0.5) * 6
base = np.array([92, 124, 62], np.float32)
img[:] = base + g[..., None] * np.array([40, 46, 26]) + stripes[..., None] * np.array([1, 1.2, .6])
dry = np.clip(fbm(11, (220, 90, 30), (1, .5, .3)) * 2.2, 0, 1)[..., None]
img = img * (1 - dry * .45) + np.array([150, 140, 92]) * dry * .45

# neighbour lots: hedges and roofs at the edges
paint(mask(lambda d: d.rectangle([0, 0, 95, 610], fill=255), 2), (128, 120, 112), fbm(5), 30)
paint(mask(lambda d: d.rectangle([1110, 40, 1200, 600], fill=255), 2), (150, 92, 70), fbm(6), 30)
paint(mask(lambda d: (d.line([(105, 0), (105, 615)], fill=255, width=4), d.line([(1100, 0), (1100, 615)], fill=255, width=4))), (205, 200, 188))

# sidewalk, curb, street
paint(mask(lambda d: d.rectangle([0, 622, W, 652], fill=255)), (196, 192, 182), fbm(7), 25)
paint(mask(lambda d: d.rectangle([0, 652, W, 664], fill=255)), (150, 150, 146))
paint(mask(lambda d: d.rectangle([0, 664, W, H], fill=255)), (64, 66, 70), fbm(8), 22)
paint(mask(lambda d: [d.rectangle([x, 724, x + 60, 730], fill=255) for x in range(-20, W, 120)]), (214, 196, 110))
for x in range(-40, W, 300):  # tyre wear
    darken(mask(lambda d: d.rectangle([x, 690, x + 260, 700], fill=255), 6), .12)

# driveway + walkway
paint(mask(lambda d: d.polygon([(820, 330), (905, 330), (915, 622), (810, 622)], fill=255), 1), (184, 180, 170), fbm(9), 28)
paint(mask(lambda d: d.rectangle([570, 430, 600, 622], fill=255), 1), (196, 190, 178), fbm(10), 20)

# back patio + pool
paint(mask(lambda d: d.rounded_rectangle([450, 70, 690, 200], 14, fill=255), 1), (198, 188, 168), fbm(12), 20)
paint(mask(lambda d: d.rounded_rectangle([478, 92, 652, 172], 26, fill=255), 1), (62, 160, 196), fbm(13, (40, 10, 3)), 30)
paint(mask(lambda d: d.rounded_rectangle([490, 100, 640, 164], 22, fill=255), 4), (88, 190, 220), fbm(14, (30, 8)), 25)

# house shadow then hip roof
darken(mask(lambda d: d.rectangle([440, 252, 784, 456], fill=255), 9), .55)
L, T, R, B = 420, 230, 760, 430
rx1, rx2, ry = 515, 665, 330
facets = [([(L, T), (R, T), (rx2, ry), (rx1, ry)], 1.12), ([(L, B), (R, B), (rx2, ry), (rx1, ry)], .78),
          ([(L, T), (rx1, ry), (L, B)], .98), ([(R, T), (rx2, ry), (R, B)], .86)]
rt = fbm(15, (12, 4, 2), (.5, .4, .3))
for poly, k in facets:
    paint(mask(lambda d, p=poly: d.polygon(p, fill=255)), tuple(np.array([118, 110, 102]) * k), rt, 34)
paint(mask(lambda d: (d.line([(rx1, ry), (rx2, ry)], fill=255, width=3), d.line([(L, T), (rx1, ry)], fill=255, width=2),
                      d.line([(R, T), (rx2, ry)], fill=255, width=2), d.line([(L, B), (rx1, ry)], fill=255, width=2),
                      d.line([(R, B), (rx2, ry)], fill=255, width=2))), (150, 142, 132))
# garage roof
darken(mask(lambda d: d.rectangle([785, 262, 930, 352], fill=255), 7), .5)
for poly, k in [([(770, 245), (915, 245), (915, 290), (770, 290)], 1.1), ([(770, 290), (915, 290), (915, 335), (770, 335)], .8)]:
    paint(mask(lambda d, p=poly: d.polygon(p, fill=255)), tuple(np.array([118, 110, 102]) * k), rt, 34)
# AC unit + skylight
paint(mask(lambda d: d.rectangle([396, 300, 414, 322], fill=255)), (170, 172, 174))
paint(mask(lambda d: d.rectangle([600, 270, 622, 288], fill=255)), (60, 80, 100))

# hedges along the front of the house
for x in range(430, 760, 26):
    m = mask(lambda d, x=x: d.ellipse([x, 438, x + 26, 462], fill=255), 2)
    darken(mask(lambda d, x=x: d.ellipse([x + 5, 444, x + 31, 468], fill=255), 4), .35)
    paint(m, (52, 86, 44), fbm(16, (6, 2)), 40)

trees = [  # id, x, y, r, species, kind
    (1, 925, 250, 92, 'Live Oak', 'oak'),
    (2, 245, 470, 82, 'Laurel Oak', 'oak'),
    (3, 190, 175, 48, 'Slash Pine', 'pine'),
    (4, 720, 540, 34, 'Sabal Palm', 'palm'),
    (5, 345, 572, 46, 'Southern Magnolia', 'mag'),
    (6, 1030, 520, 62, 'Water Oak', 'oak'),
    (7, 790, 110, 50, 'Red Maple', 'maple'),
]
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
palette = {'oak': (44, 82, 38), 'pine': (52, 88, 70), 'mag': (30, 70, 42), 'maple': (78, 104, 46), 'palm': (98, 132, 58)}
for tid, cx, cy, r, sp, kind in trees:
    sr = np.random.default_rng(tid * 31)
    if kind == 'palm':
        darken(mask(lambda d: [d.line([(cx + 14, cy + 18), (cx + 14 + r * np.cos(a), cy + 18 + r * np.sin(a))], fill=255, width=9) for a in np.linspace(0, 2 * np.pi, 14, endpoint=False)], 5), .5)
        for k, a in enumerate(np.linspace(0, 2 * np.pi, 14, endpoint=False)):
            col = tuple(np.array(palette['palm']) * (1.15 if np.cos(a - 3.9) > 0 else .85))
            paint(mask(lambda d, a=a: d.line([(cx, cy), (cx + r * np.cos(a), cy + r * np.sin(a))], fill=255, width=7), 1), col, fbm(40 + k, (4, 2)), 30)
        paint(mask(lambda d: d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=255)), (120, 110, 70))
        continue
    blobs = [(cx + sr.normal(0, r * .28), cy + sr.normal(0, r * .28), r * sr.uniform(.45, .7)) for _ in range(9)] + [(cx, cy, r * .7)]
    sh = mask(lambda d: [d.ellipse([bx + r * .38 - br, by + r * .48 - br, bx + r * .38 + br, by + r * .48 + br], fill=255) for bx, by, br in blobs], r * .12)
    darken(sh, .55)
    cm = mask(lambda d: [d.ellipse([bx - br, by - br, bx + br, by + br], fill=255) for bx, by, br in blobs], 2.5)
    lx, ly = cx - r * .35, cy - r * .38
    shade = np.clip(1.25 - np.hypot(XX - lx, YY - ly) / (r * 1.55), .45, 1.25)
    tex = fbm(100 + tid, (14, 6, 3, 2) if kind != 'pine' else (5, 2, 1), (.6, .5, .4, .3) if kind != 'pine' else (.6, .5, .4))
    col = np.array(palette[kind], np.float32)[None, None, :] * shade[..., None] + tex[..., None] * (70 if kind != 'mag' else 50)
    img = img * (1 - cm) + col * cm

# grain + slight haze
img += np.random.default_rng(3).normal(0, 4, img.shape)
img = img * .96 + np.array([200, 205, 210]) * .04
out = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
out.save(sys.argv[1], quality=74, optimize=True, progressive=True)
json.dump([{'id': t[0], 'x': t[1], 'y': t[2], 'r': t[3], 'species': t[4]} for t in trees], open(sys.argv[2], 'w'))
print('ok')
