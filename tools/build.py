"""Build entry.png: write the front page as HTML, shoot it with headless Edge at 2x, shrink to 1024.

usage: python tools/build.py            -> build/edition.html, build/shot.png, entry.png
       python tools/build.py --check    -> also prints layout overflow found by the page itself
"""
import html
import pathlib
import re
import subprocess
import sys

from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import art  # noqa: E402
import edition as E  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

REGION_COLOURS = {
    "Europe": "#2c4f86", "North America": "#b0322f", "Middle East": "#b8742a",
    "East Asia": "#2e7d6b", "South Asia": "#7b4c9a", "Southeast Asia": "#4f8f3a",
    "Africa": "#8a5a2b", "Latin America": "#c0508a", "Oceania": "#2f8fb0",
}
SURE_COLOURS = {"OFFICIAL": "#1f5fa8", "CONFIRMED": "#1e7a4f", "REPORTED": "#6b6b6b",
                "CLAIM": "#c4262e", "ONGOING": "#b8742a"}

MAP_W, MAP_H = 360.0, 138.0   # frame of land_path.txt (lon+180, 80-lat)


def esc(s):
    return html.escape(s, quote=True)


def sure_tag(s):
    return f'<span class="sure" style="--c:{SURE_COLOURS[s]}">{s}</span>'


def lead_html(i, s):
    chips = "".join(f'<span class="chip{" alt" if k else ""}">{esc(c)}</span>' for k, c in enumerate(s["chips"]))
    return f'''
    <article class="lead">
      <div class="pic">{art.scene(s["scene"], 320, 130)}<span class="pin">{i}</span><div class="chips {s.get("chip_pos", "bl")}">{chips}</div></div>
      <div class="meta"><span class="place" style="color:{REGION_COLOURS[s["region"]]}">{esc(s["place"]).upper()}</span>
        <span class="dot">·</span><span class="tag">{s["tag"]}</span>{sure_tag(s["sure"])}</div>
      <h2>{esc(s["head"])}</h2>
      <p class="dek">{esc(s["dek"])}</p>
      <p class="why"><b>WHY IT MATTERS</b> {esc(s["why"])}</p>
      <p class="src">Source: {esc(s["src"])}</p>
    </article>'''


def card_html(i, s):
    return f'''
    <article class="card">
      <div class="pic">{art.scene(s["scene"], 200, 84)}<span class="pin s">{i}</span><span class="chip c">{esc(s["chip"])}</span></div>
      <div class="meta s"><span class="place" style="color:{REGION_COLOURS[s["region"]]}">{esc(s["place"]).upper()}</span>{sure_tag(s["sure"])}</div>
      <h3>{esc(s["head"])}</h3>
      <p class="dek s">{esc(s["dek"])}</p>
    </article>'''


def project(lat, lon, w, h):
    return (lon + 180) / 360 * w, (80 - lat) / MAP_H * h


def map_svg(w, h):
    land = (ROOT / "tools" / "land_path.txt").read_text(encoding="utf-8")
    sx, sy = w / MAP_W, h / MAP_H
    parts = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">',
             f'<rect width="{w}" height="{h}" fill="#dde8ef"/>',
             f'<g transform="scale({sx:.4f} {sy:.4f})"><path d="{land}" fill="#efe7d6" stroke="#b9ab8f" stroke-width="0.35"/></g>']
    for b in E.BRIEF:
        x, y = project(b[5], b[6], w, h)
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.4" fill="{REGION_COLOURS[b[3]]}" stroke="#fff" stroke-width=".7"/>')
    pins = [(s["lat"], s["lon"], s["region"]) for s in E.LEADS + E.CARDS]
    # nudge pins that would overlap
    placed = []
    for n, (lat, lon, reg) in enumerate(pins, 1):
        x, y = project(lat, lon, w, h)
        for (px, py) in placed:
            if abs(px - x) < 11 and abs(py - y) < 11:
                y += 11 if y >= py else -11
        placed.append((x, y))
        r = 7.2 if n <= 3 else 6
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{REGION_COLOURS[reg]}" stroke="#fff" stroke-width="1.2"/>'
                     f'<text x="{x:.1f}" y="{y + 3.2:.1f}" text-anchor="middle" font-family="Segoe UI, Arial" '
                     f'font-weight="800" font-size="{8.6 if n <= 3 else 7.6}" fill="#fff">{n}</text>')
    parts.append("</svg>")
    return "".join(parts)


def page():
    total, regions, nfields = E.counts()
    nreg = len(regions)
    strip = "".join(
        f'<div class="seg" style="background:{REGION_COLOURS[r]}">{esc(r).upper()} <b>{c}</b></div>' for r, c in regions)
    kpis = "".join(f'<div class="kpi"><b>{esc(n)}</b><span>{esc(t)}</span></div>' for n, t in E.KPIS)
    tl = "".join(f'<div class="t"><b>{t}</b> {esc(x)}</div>' for t, x in E.TIMELINE)
    leads = "".join(lead_html(i, s) for i, s in enumerate(E.LEADS, 1))
    cards = "".join(card_html(i, s) for i, s in enumerate(E.CARDS, len(E.LEADS) + 1))
    first = len(E.LEADS) + len(E.CARDS) + 1
    brief_rows = [f'<li><span class="n" style="background:{REGION_COLOURS[b[3]]}">{k}</span>'
                  f'<b>{esc(b[0])}:</b> {esc(b[1])} <i>({esc(b[2])})</i></li>'
                  for k, b in enumerate(E.BRIEF, first)]
    half = (len(brief_rows) + 1) // 2
    brief = f'<ul>{"".join(brief_rows[:half])}</ul><ul>{"".join(brief_rows[half:])}</ul>'
    notday = " · ".join(f'{esc(a)} <i>({esc(d)})</i>' for a, d in E.NOT_TODAY)
    notyet = " · ".join(f'{esc(a)} <i>({esc(d)})</i>' for a, d in E.NOT_YET)
    sub = ("A storm grounds Macy's 100th parade, EU leaders deadlock over Ukraine money, "
           "the Gulf war hits Kuwait and Congo's Ebola cases pass 12,000")

    css = (ROOT / "tools" / "style.css").read_text(encoding="utf-8")
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>
<div id="page">
  <div class="topbar"><span>THE WORLD IN ONE DAY</span>
    <span>{total} STORIES · {nreg} REGIONS · {nfields} FIELDS · ALL FROM {E.DATE_SHORT}</span></div>
  <h1>{E.DATE_LONG.split(" ", 1)[0]} <span class="red">{E.DATE_LONG.split(" ", 1)[1]}</span></h1>
  <p class="sub">{sub}</p>
  <div class="kpis">{kpis}</div>
  <div class="strip">{strip}</div>
  <section class="leads">{leads}</section>
  <section class="cards">{cards}</section>
  <section class="low">
    <div class="map"><div class="h">WHERE IT HAPPENED <span>pins = pictures 1–{len(E.LEADS) + len(E.CARDS)} · dots = briefs</span></div>{map_svg(344, 112)}<div class="tl"><span class="tlh">THE DAY IN UTC</span>{tl}</div></div>
    <div class="brief"><div class="h">ALSO ON 26 NOVEMBER · {len(E.BRIEF)} MORE DATED STORIES</div><div class="cols">{brief}</div></div>
  </section>
  <section class="check"><b class="lab">DATE CHECK</b>
    <span><b>Left out, other days:</b> {notday}. <b>Not yet:</b> {notyet}.</span></section>
  <footer><span>Every story happened or was first reported on {E.DATE_LONG}. Drawn scenes are illustrations, not photos.
    OFFICIAL = authority's own statement · CONFIRMED = 2+ outlets · REPORTED = 1 outlet · CLAIM = one side only.</span></footer>
</div>
<script>
const bad=[];
document.querySelectorAll('h2,h3,.dek,.why,.src,.meta,.chip,.kpi span,.t,.seg,li,.check span,footer span,.sub,h1,.topbar span').forEach(e=>{{
  if(e.scrollWidth>e.clientWidth+1||e.scrollHeight>e.clientHeight+1)bad.push((e.className||e.tagName)+':'+e.textContent.trim().slice(0,28)+':'+(e.scrollWidth-e.clientWidth));}});
const p=document.getElementById('page');
const out=document.createElement('pre');out.id='qc';
const ck=document.querySelector('.check').getBoundingClientRect().bottom, ft=document.querySelector('footer').getBoundingClientRect().top;out.textContent='PAGE_H='+p.scrollHeight+' SLACK='+Math.round(ft-ck)+' OVER='+JSON.stringify(bad);
document.body.appendChild(out);
</script>
</body></html>'''


def main():
    BUILD.mkdir(exist_ok=True)
    src = BUILD / "edition.html"
    src.write_text(page(), encoding="utf-8")
    url = src.resolve().as_uri()
    shot = BUILD / "shot.png"
    common = [EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
              "--force-device-scale-factor=2", "--window-size=1024,1024", "--run-all-compositor-stages-before-draw",
              "--virtual-time-budget=3000"]
    subprocess.run(common + [f"--screenshot={shot}", url], check=True, capture_output=True, timeout=120)
    if "--check" in sys.argv:
        dom = subprocess.run(common + ["--dump-dom", url], check=True, capture_output=True, timeout=120).stdout.decode("utf-8", "replace")
        m = re.search(r'<pre id="qc">(.*?)</pre>', dom, re.S)
        print("QC:", html.unescape(m.group(1)) if m else "no qc block")
    im = Image.open(shot).convert("RGB")
    im = im.resize((1024, 1024), Image.LANCZOS)
    out = ROOT / "entry.png"
    im.save(out, optimize=True)
    size = out.stat().st_size
    if size > 1_000_000:
        im.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(out, optimize=True)
        size = out.stat().st_size
    print(out, im.size, size, "bytes")


if __name__ == "__main__":
    main()
