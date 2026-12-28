#!/usr/bin/env python3
# Builds the custom animated SVG assets for the profile README. Standard library only.
import math, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SANS = "system-ui,-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif"

THEMES = {
    "dark":  dict(bg0="#0D1117", bg1="#101A0C", panel="#0F141B", line="#1F2A17",
                  accent="#C6FF00", accent2="#84CC16", deep="#3F6212",
                  text="#E6EDF3", muted="#8B949E", gridop="0.05", blobop="0.30", pillop="0.35"),
    "light": dict(bg0="#FFFFFF", bg1="#F2F7E8", panel="#F6F8FA", line="#D8E3C4",
                  accent="#3F6212", accent2="#65A30D", deep="#A3E635",
                  text="#1F2328", muted="#57606A", gridop="0.07", blobop="0.20", pillop="0.45"),
}

def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
def head(w, h): return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
                        f'viewBox="0 0 {w} {h}" fill="none" role="img">')

def hero(c):
    W, H = 1200, 320
    return f'''{head(W,H)}<title>Daim Ali - Full Stack Developer</title>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c['bg0']}"/><stop offset=".55" stop-color="{c['bg1']}"/><stop offset="1" stop-color="{c['bg0']}"/></linearGradient>
<linearGradient id="nm" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c['accent']}"/><stop offset=".5" stop-color="{c['text']}"/><stop offset="1" stop-color="{c['accent']}"/>
<animate attributeName="x1" values="-1;1;-1" dur="7s" repeatCount="indefinite"/><animate attributeName="x2" values="0;2;0" dur="7s" repeatCount="indefinite"/></linearGradient>
<linearGradient id="ul" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c['accent']}" stop-opacity="0"/><stop offset=".5" stop-color="{c['accent']}"/><stop offset="1" stop-color="{c['accent']}" stop-opacity="0"/></linearGradient>
<linearGradient id="scan" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c['accent']}" stop-opacity="0"/><stop offset=".5" stop-color="{c['accent']}" stop-opacity=".10"/><stop offset="1" stop-color="{c['accent']}" stop-opacity="0"/></linearGradient>
<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="55"/></filter>
<filter id="glow" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<pattern id="grid" width="34" height="34" patternUnits="userSpaceOnUse"><path d="M34 0H0v34" stroke="{c['accent']}" stroke-opacity="{c['gridop']}"/></pattern>
<clipPath id="clip"><rect width="{W}" height="{H}" rx="20"/></clipPath>
</defs>
<g clip-path="url(#clip)">
<rect width="{W}" height="{H}" rx="20" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#grid)"/>
<ellipse cx="250" cy="70" rx="230" ry="150" fill="{c['deep']}" opacity="{c['blobop']}" filter="url(#blur)"><animateTransform attributeName="transform" type="translate" values="0 0;70 40;0 0" dur="19s" repeatCount="indefinite"/></ellipse>
<ellipse cx="950" cy="250" rx="260" ry="160" fill="{c['accent2']}" opacity="{c['blobop']}" filter="url(#blur)"><animateTransform attributeName="transform" type="translate" values="0 0;-80 -50;0 0" dur="23s" repeatCount="indefinite"/></ellipse>
<ellipse cx="620" cy="300" rx="200" ry="120" fill="{c['accent']}" opacity="{c['blobop']}" filter="url(#blur)"><animateTransform attributeName="transform" type="translate" values="0 0;50 -30;0 0" dur="27s" repeatCount="indefinite"/></ellipse>
<rect x="0" y="-90" width="{W}" height="90" fill="url(#scan)"><animate attributeName="y" values="-90;{H}" dur="7s" repeatCount="indefinite"/></rect>
<g stroke="{c['accent']}" stroke-width="2" opacity=".65" stroke-linecap="round"><path d="M28 62V32h30"/><path d="M{W-28} {H-62}v30h-30"/><animate attributeName="opacity" values=".25;.8;.25" dur="4s" repeatCount="indefinite"/></g>
<text x="64" y="132" font-family="{SANS}" font-size="78" font-weight="800" letter-spacing="3" fill="url(#nm)" filter="url(#glow)">DAIM ALI</text>
<text x="66" y="172" font-family="{MONO}" font-size="16.5" letter-spacing="2.6" fill="{c['muted']}">FULL STACK DEVELOPER &#183; ASP.NET CORE &#183; MERN &#183; WORDPRESS &#183; SEO</text>
<rect x="66" y="190" height="3" rx="1.5" width="0" fill="url(#ul)"><animate attributeName="width" values="0;640" dur="1.6s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".2 .8 .2 1"/></rect>
<g transform="translate(66,214)"><rect width="330" height="38" rx="19" fill="{c['panel']}" stroke="{c['accent']}" stroke-opacity=".45"/>
<circle cx="22" cy="19" r="5" fill="{c['accent']}"><animate attributeName="r" values="4;7;4" dur="1.8s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;.35;1" dur="1.8s" repeatCount="indefinite"/></circle>
<text x="40" y="24" font-family="{MONO}" font-size="13.5" letter-spacing="1.4" fill="{c['text']}">AVAILABLE FOR REMOTE WORK</text></g>
<g transform="translate(1010,160)">
<circle r="78" stroke="{c['accent']}" stroke-opacity=".18"/>
<circle r="58" stroke="{c['accent']}" stroke-opacity=".28" stroke-dasharray="6 10"><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="24s" repeatCount="indefinite"/></circle>
<circle r="94" stroke="{c['accent']}" stroke-opacity=".14" stroke-dasharray="2 14"><animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="34s" repeatCount="indefinite"/></circle>
<text y="14" text-anchor="middle" font-family="{MONO}" font-size="40" font-weight="700" fill="{c['accent']}">&lt;/&gt;<animate attributeName="opacity" values=".45;1;.45" dur="3.4s" repeatCount="indefinite"/></text></g>
<text x="{W-64}" y="{H-30}" text-anchor="end" font-family="{MONO}" font-size="12.5" letter-spacing="1.6" fill="{c['muted']}">MULTAN, PAKISTAN &#183; UTC+5</text>
</g></svg>'''

LINES = [
    [("p", "$ "), ("cmd", "whoami")],
    [("out", "Daim Ali - Full Stack Developer / Multan, Pakistan")],
    [("p", "$ "), ("cmd", "cat stack.json")],
    [("dim", "{ "), ("key", '"backend"'), ("dim", ": "), ("str", '"ASP.NET Core / C# / EF Core / Node.js"'), ("dim", ",")],
    [("dim", "  "), ("key", '"frontend"'), ("dim", ": "), ("str", '"React / Next.js / TypeScript / Tailwind"'), ("dim", ",")],
    [("dim", "  "), ("key", '"cms_seo"'), ("dim", ": "), ("str", '"WordPress / Elementor / WooCommerce / CWV"'), ("dim", " }")],
    [("p", "$ "), ("cmd", "./status --now")],
    [("ok", "> "), ("out", "open to remote roles & freelance / CGPA 3.88 / ICPC Regional 2026")],
]

def terminal(c):
    W, H, T, x0, y0, lh, cw = 1200, 352, 20.0, 30, 86, 29, 9.02
    col = {"p": c['accent'], "cmd": c['text'], "out": c['muted'], "dim": c['muted'],
           "key": c['accent'], "str": c['accent2'], "ok": c['accent']}
    s = [head(W, H), "<title>Terminal - about Daim Ali</title>",
         f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="{c["bg0"]}" stroke="{c["line"]}"/>',
         f'<path d="M0 16A16 16 0 0 1 16 0h{W-32}a16 16 0 0 1 16 16v30H0z" fill="{c["panel"]}"/>',
         f'<line x1="0" y1="46" x2="{W}" y2="46" stroke="{c["line"]}"/>']
    for i, cc in enumerate(["#FF5F57", "#FEBC2E", "#28C840"]):
        s.append(f'<circle cx="{26+i*22}" cy="23" r="6" fill="{cc}" opacity=".9"/>')
    s.append(f'<text x="{W/2}" y="28" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{c["muted"]}">daim@multan: ~/profile</text>')
    s.append("<defs>")
    xs, ys = [(0.0, x0)], []
    for i, parts in enumerate(LINES):
        wpx = len("".join(p[1] for p in parts)) * cw
        st, dur = 0.5 + i * 1.55, 1.15
        kt = ";".join(f"{v:.4f}" for v in [0, st/T, (st+dur)/T, (T-1.1)/T, 1])
        s.append(f'<clipPath id="l{i}"><rect x="{x0-4}" y="{y0+i*lh-19}" height="26" width="0">'
                 f'<animate attributeName="width" values="0;0;{wpx+10:.0f};{wpx+10:.0f};0" keyTimes="{kt}" dur="{T}s" repeatCount="indefinite"/></rect></clipPath>')
        xs += [(st/T, x0), ((st+dur)/T, x0+wpx)]
        ys.append((st/T, y0 + i*lh - 14))
    s.append("</defs>")
    for i, parts in enumerate(LINES):
        s.append(f'<g clip-path="url(#l{i})"><text x="{x0}" y="{y0+i*lh}" font-family="{MONO}" font-size="15.5" xml:space="preserve">')
        s += [f'<tspan fill="{col[k]}">{esc(v)}</tspan>' for k, v in parts]
        s.append("</text></g>")
    xs += [((T-1.05)/T, x0), (1.0, x0)]
    yv = [ys[0][1]] + [v for _, v in ys] + [ys[-1][1]]
    yt = [0.0] + [k for k, _ in ys] + [1.0]
    s.append(f'<rect x="{x0}" y="{ys[0][1]}" width="9" height="17" fill="{c["accent"]}" opacity=".9">'
             f'<animate attributeName="x" values="{";".join(f"{v:.0f}" for _, v in xs)}" keyTimes="{";".join(f"{k:.4f}" for k, _ in xs)}" dur="{T}s" repeatCount="indefinite"/>'
             f'<animate attributeName="y" values="{";".join(map(str, yv))}" keyTimes="{";".join(f"{k:.4f}" for k in yt)}" calcMode="discrete" dur="{T}s" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values=".95;.95;0;0" keyTimes="0;.5;.5;1" dur="1s" repeatCount="indefinite"/></rect></svg>')
    return "\n".join(s)

ROW1 = ["ASP.NET Core", "C#", "EF Core", "SQL Server", "React", "Next.js", "TypeScript", "Node.js", "Express", "MongoDB"]
ROW2 = ["PostgreSQL", "Redis", "MySQL", "Tailwind CSS", "Vite", "WordPress", "Elementor", "WooCommerce",
        "Technical SEO", "Search Console", "Core Web Vitals", "Git", "Linux", "FastAPI", "Python", "C++"]

def marquee(c):
    W, H = 1200, 124
    s = [head(W, H), "<title>Tech stack</title>",
         f'''<defs><linearGradient id="fade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".07" stop-color="#fff"/><stop offset=".93" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask></defs>
<rect width="{W}" height="{H}" rx="16" fill="{c['bg0']}" stroke="{c['line']}"/><g mask="url(#m)">''']
    for items, y, dur, rev in [(ROW1, 42, 30, False), (ROW2, 94, 36, True)]:
        unit = sum(len(i)*8.1 + 44 for i in items)
        seq = items * max(1, math.ceil(W / unit))
        pills, x = [], 0
        for it in seq:
            w = len(it)*8.1 + 30
            pills.append((x, w, it)); x += w + 14
        total = x
        grp = []
        for off in (0, total):
            for px, w, it in pills:
                grp.append(f'<g transform="translate({px+off:.0f},{y-21})"><rect width="{w:.0f}" height="30" rx="15" fill="{c["panel"]}" stroke="{c["accent"]}" stroke-opacity="{c["pillop"]}"/>'
                           f'<circle cx="15" cy="15" r="3" fill="{c["accent"]}" opacity=".85"/>'
                           f'<text x="26" y="20" font-family="{MONO}" font-size="13.5" fill="{c["text"]}">{esc(it)}</text></g>')
        a, b = (0, -total) if not rev else (-total, 0)
        s.append(f'<g>{"".join(grp)}<animateTransform attributeName="transform" type="translate" from="{a} 0" to="{b} 0" dur="{dur}s" repeatCount="indefinite"/></g>')
    s.append("</g></svg>")
    return "\n".join(s)

def divider(c):
    W, H = 1200, 16
    return f'''{head(W,H)}<title>divider</title>
<defs><linearGradient id="d" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c['accent']}" stop-opacity="0"/><stop offset=".5" stop-color="{c['accent']}" stop-opacity=".55"/><stop offset="1" stop-color="{c['accent']}" stop-opacity="0"/></linearGradient>
<filter id="dg" x="-60%" y="-400%" width="220%" height="900%"><feGaussianBlur stdDeviation="4"/></filter></defs>
<rect y="7" width="{W}" height="1.5" fill="url(#d)"/>
<circle cy="8" r="3.5" fill="{c['accent']}" filter="url(#dg)"><animate attributeName="cx" values="0;{W}" dur="6s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.9;1" dur="6s" repeatCount="indefinite"/></circle>
<circle cy="8" r="2" fill="{c['accent']}"><animate attributeName="cx" values="0;{W}" dur="6s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.9;1" dur="6s" repeatCount="indefinite"/></circle></svg>'''

def footer(c):
    W, H = 1200, 190
    return f'''{head(W,H)}<title>Let us build something great</title>
<defs><linearGradient id="fb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c['bg0']}"/><stop offset=".5" stop-color="{c['bg1']}"/><stop offset="1" stop-color="{c['bg0']}"/></linearGradient>
<linearGradient id="ft" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c['accent']}"/><stop offset=".5" stop-color="{c['text']}"/><stop offset="1" stop-color="{c['accent']}"/>
<animate attributeName="x1" values="-1;1;-1" dur="6s" repeatCount="indefinite"/><animate attributeName="x2" values="0;2;0" dur="6s" repeatCount="indefinite"/></linearGradient>
<filter id="fbl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="48"/></filter>
<clipPath id="fc"><rect width="{W}" height="{H}" rx="20"/></clipPath></defs>
<g clip-path="url(#fc)"><rect width="{W}" height="{H}" rx="20" fill="url(#fb)"/>
<ellipse cx="220" cy="170" rx="240" ry="110" fill="{c['deep']}" opacity="{c['blobop']}" filter="url(#fbl)"><animateTransform attributeName="transform" type="translate" values="0 0;90 -30;0 0" dur="18s" repeatCount="indefinite"/></ellipse>
<ellipse cx="980" cy="30" rx="240" ry="110" fill="{c['accent2']}" opacity="{c['blobop']}" filter="url(#fbl)"><animateTransform attributeName="transform" type="translate" values="0 0;-80 40;0 0" dur="22s" repeatCount="indefinite"/></ellipse>
<path d="M0 150 Q150 128 300 150 T600 150 T900 150 T1200 150 V190 H0Z" fill="{c['accent']}" opacity=".07"><animateTransform attributeName="transform" type="translate" values="0 0;-300 0;0 0" dur="16s" repeatCount="indefinite"/></path>
<path d="M0 162 Q150 142 300 162 T600 162 T900 162 T1200 162 V190 H0Z" fill="{c['accent']}" opacity=".10"><animateTransform attributeName="transform" type="translate" values="-300 0;0 0;-300 0" dur="20s" repeatCount="indefinite"/></path>
<text x="600" y="82" text-anchor="middle" font-family="{SANS}" font-size="42" font-weight="800" letter-spacing="1.5" fill="url(#ft)">LET'S BUILD SOMETHING GREAT</text>
<g transform="translate(600,116)"><circle cx="-176" cy="-5" r="4.5" fill="{c['accent']}"><animate attributeName="opacity" values="1;.3;1" dur="1.8s" repeatCount="indefinite"/></circle>
<text text-anchor="middle" font-family="{MONO}" font-size="14.5" letter-spacing="1.2" fill="{c['muted']}">daimx1214@gmail.com &#183; Multan, Pakistan &#183; UTC+5</text></g>
<g stroke="{c['accent']}" stroke-width="2" opacity=".6" stroke-linecap="round"><path d="M28 52V28h26"/><path d="M{W-28} {H-52}v24h-26"/><animate attributeName="opacity" values=".25;.75;.25" dur="4.5s" repeatCount="indefinite"/></g>
</g></svg>'''

def proof(c):
    W,H=1200,150
    items=[("3.88 / 4.00","CGPA \u00b7 BS CS, MNSUAM"),("ICPC 2026","Regional participant"),("200+","LeetCode & CodeChef problems"),("2 live sites","WordPress client work")]
    cells=""
    for i,(big,small) in enumerate(items):
        x=24+i*294
        cells+=f'<g opacity="0"><animate attributeName="opacity" values="0;1" begin="{0.25+i*0.35}s" dur="0.7s" fill="freeze"/><rect x="{x}" y="24" width="270" height="102" rx="14" fill="{c["panel"]}" stroke="{c["line"]}"/><rect x="{x}" y="24" width="4" height="102" rx="2" fill="{c["accent"]}"><animate attributeName="opacity" values=".35;1;.35" dur="3s" begin="{i*0.5}s" repeatCount="indefinite"/></rect><text x="{x+28}" y="72" font-family="{SANS}" font-size="31" font-weight="800" fill="{c["text"]}">{esc(big)}</text><text x="{x+28}" y="100" font-family="{MONO}" font-size="12.5" letter-spacing=".6" fill="{c["muted"]}">{esc(small)}</text></g>'
    return f"{head(W,H)}<title>Proof points</title><rect width=\"{W}\" height=\"{H}\" rx=\"16\" fill=\"{c['bg0']}\" stroke=\"{c['line']}\"/>{cells}</svg>"


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for theme, colors in THEMES.items():
        for name, builder in [("hero", hero), ("terminal", terminal), ("marquee", marquee),
                              ("divider", divider), ("footer", footer), ("proof", proof)]:
            path = os.path.join(OUT, f"{name}-{theme}.svg")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(builder(colors))
            print("built", os.path.basename(path))
