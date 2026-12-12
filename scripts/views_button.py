"""Draw the rounded 'Views' pill with the current profile view count.

Usage: python scripts/views_button.py [count]
Without a count it reads the live total from komarev.com and subtracts the
hits made by this script itself (tracked in assets/.views-fetches).
"""
import pathlib, re, sys, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "views-pill.svg"
FETCHES = ROOT / "assets" / ".views-fetches"
URL = "https://komarev.com/ghpvc/?username=varunc-cyber"


def live_count() -> int:
    runs = int(FETCHES.read_text().strip()) if FETCHES.exists() else 0
    req = urllib.request.Request(URL, headers={"User-Agent": "readme-views-button"})
    svg = urllib.request.urlopen(req, timeout=30).read().decode()
    nums = [int(n.replace(",", "")) for n in re.findall(r">\s*([\d,]+)\s*<", svg)]
    runs += 1
    FETCHES.write_text(f"{runs}\n")
    return max(max(nums) - runs, 0)


def draw(count: int) -> str:
    label, num = "Views", f"{count:,}"
    h = 37
    tw = len(label) * 7.6
    nw = len(num) * 8.2 + 16
    gw = 14 + 8 + tw + 10 + nw
    w = int(gw + 40)
    x0 = (w - gw) / 2
    nx = x0 + 22 + tw + 10
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="'Segoe UI',Inter,Helvetica,Arial,sans-serif">
<style>.b{{animation:g 3s ease-in-out infinite}}@keyframes g{{50%{{stroke:#a78bfa}}}}</style>
<rect x="7" y="2" width="{w-14}" height="{h-4}" rx="{(h-4)/2}" fill="#16142a" stroke="#4b4370" stroke-width="1.2" class="b"/>
<g transform="translate({x0+7:.1f} {h/2})"><path d="M-8 0 Q0 -7 8 0 Q0 7 -8 0Z" fill="none" stroke="#c4b5fd" stroke-width="1.6"/><circle r="2.4" fill="#c4b5fd"><animate attributeName="r" values="2.4;1.2;2.4" dur="3s" repeatCount="indefinite"/></circle></g>
<text x="{x0+22:.1f}" y="{h/2+5}" font-size="13.5" font-weight="600" fill="#e9e6ff">{label}</text>
<rect x="{nx:.1f}" y="8" width="{nw:.1f}" height="{h-16}" rx="{(h-16)/2}" fill="#8b5cf6"/>
<text x="{nx+nw/2:.1f}" y="{h/2+4.5}" font-size="12.5" font-weight="700" fill="#fff" text-anchor="middle">{num}</text>
</svg>'''


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else live_count()
    OUT.write_text(draw(n))
    print(f"views: {n}")
