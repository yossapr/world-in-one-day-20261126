"""Turn Natural Earth 1:110m land (public domain) into one SVG path in an equirectangular frame.

usage: python tools/make_map.py <ne_110m_land.geojson>   -> writes tools/land_path.txt
The frame spans longitude -180..180 and latitude LAT_TOP..LAT_BOTTOM onto a 360 x SPAN box,
so a point maps to (lon + 180, LAT_TOP - lat).
"""
import json
import pathlib
import sys

LAT_TOP = 80.0
LAT_BOTTOM = -58.0


def ring_to_path(ring):
    pts = []
    last = None
    for lon, lat in ring:
        if lat < LAT_BOTTOM - 2:
            lat = LAT_BOTTOM - 2
        p = (round(lon + 180, 1), round(LAT_TOP - lat, 1))
        if p != last:
            pts.append(p)
            last = p
    if len(pts) < 3:
        return ""
    head = f"M{pts[0][0]:g} {pts[0][1]:g}"
    return head + "".join(f"L{x:g} {y:g}" for x, y in pts[1:]) + "Z"


def main(src):
    data = json.loads(pathlib.Path(src).read_text(encoding="utf-8"))
    parts = []
    for feat in data["features"]:
        g = feat["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for poly in polys:
            outer = poly[0]
            lats = [p[1] for p in outer]
            if max(lats) < LAT_BOTTOM:  # Antarctica is off the frame
                continue
            parts.append(ring_to_path(outer))
    out = pathlib.Path(__file__).with_name("land_path.txt")
    out.write_text("".join(parts), encoding="utf-8")
    print(out, len(parts), "rings")


if __name__ == "__main__":
    main(sys.argv[1])
