"""Render the README animation from the exact construction coordinates."""

from itertools import pairwise
import json
from math import cos, pi, sin
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE.parent / "verification" / "geometry.json").read_text())
WIDTH, HEIGHT = 600, 310
COLORS = ["#f2f4ed", "#cfdbd2", "#90a39c", "#f6fff9", "#16473f",
          "#258777", "#d68a32", "#586dd0", "#253d50"]
PALETTE = Image.new("P", (1, 1))
PALETTE.putpalette([int(color[start:start+2],16) for color in COLORS for start in (1,3,5)])


def image_at(step, tilt):
    scene = Image.new("RGB", (WIDTH, HEIGHT), COLORS[0])
    paint = ImageDraw.Draw(scene)
    scale = 74
    yaw = -.18 + .19*sin(2*pi*tilt)
    angle = .55 + .12*cos(2*pi*tilt)

    def project(x, y, z=0):
        x, y = x-.3, y-1.42
        rx, ry = x*cos(yaw)-y*sin(yaw), x*sin(yaw)+y*cos(yaw)
        return (round(WIDTH/2+scale*rx), round(HEIGHT/2-scale*(ry*cos(angle)+z*sin(angle))),
                ry*sin(angle)-z*cos(angle))

    for i in range(-5, 12):
        at = i/2
        for bounds in (((at,-3),(at,6)), ((-4,at),(5,at))):
            paint.line([project(*p)[:2] for p in bounds], COLORS[1])

    vertices = DATA["vertices"]
    outline = [project(*vertices[v])[:2] for v in DATA["square"]]
    for a, b in pairwise(outline + outline[:1]):
        for i in range(0, 100, 11):
            pts = [tuple(round(u+(v-u)*t) for u,v in zip(a,b)) for t in (i/100,(i+5)/100)]
            paint.line(pts, COLORS[2], width=2)

    faces = []
    for part in DATA["pieces"]:
        points = [vertices[v] for v in part["source"]]
        lift = 0
        if part["pivot"]:
            lift = (.24 if part["turn"] > 0 else .36)*sin(pi*step)
            px, py = vertices[part["pivot"]]
            turn = part["turn"]*step*pi/2
            points = [(px+cos(turn)*(x-px)-sin(turn)*(y-py),
                       py+sin(turn)*(x-px)+cos(turn)*(y-py)) for x,y in points]
        tops = [project(*p,lift) for p in points]
        bottoms = [project(*p,lift-.1) for p in points]
        for i in range(len(points)):
            j = (i+1)%len(points)
            faces.append(([tops[i],tops[j],bottoms[j],bottoms[i]],COLORS[4],COLORS[4]))
        faces.append((tops,part["color"],COLORS[3]))
    faces.sort(reverse=True, key=lambda f:sum(point[2] for point in f[0])/len(f[0]))
    for points,color,outline_color in faces:
        paint.polygon([p[:2] for p in points], fill=color, outline=outline_color, width=2)

    label = "HOUSE" if step == 0 else "SQUARE" if step == 1 else "TWO QUARTER TURNS"
    paint.rounded_rectangle((16,14,174,42),radius=6,fill=COLORS[0],outline=COLORS[2])
    paint.text((27,21),label,font=ImageFont.load_default(size=13),fill=COLORS[-1])
    return scene.quantize(palette=PALETTE, dither=Image.Dither.NONE)


def main():
    frames, durations = [], []
    for i in range(48):
        angle = 2*pi*i/48
        progress = min(1,max(0,(.5-.5*cos(angle)-.12)/.76))
        frames.append(image_at(progress,i/48))
        durations.append(100 if progress in (0,1) else 54)
    frames[0].save(HERE/"preview.gif",save_all=True,append_images=frames[1:],duration=durations,loop=0,optimize=True)


if __name__ == "__main__":
    main()
