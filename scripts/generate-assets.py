"""Generates the animated SVG assets for the GitHub profile README (dark and light)."""
import os, sys, html
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
e = html.escape

PAL = {
 "dark": dict(bg1="#0B0A1A", bg2="#17113A", card="#110F2A", card2="#16133A", border="#2A2756", text="#F5F3FF", sub="#C9C6E8", muted="#8582B3",
              a1="#A78BFA", a2="#22D3EE", a3="#F472B6", chip="#1C1945", chipText="#E4DDFF", dot="#25224F", glowA="#7C3AED", glowB="#06B6D4", glowC="#DB2777"),
 "light": dict(bg1="#FFFFFF", bg2="#F4F1FF", card="#FFFFFF", card2="#FAF8FF", border="#E3DEF8", text="#1E1B4B", sub="#3F3C6E", muted="#6E6B98",
              a1="#7C3AED", a2="#0891B2", a3="#DB2777", chip="#F3EFFF", chipText="#5B21B6", dot="#E7E2FA", glowA="#C4B5FD", glowB="#A5F3FC", glowC="#FBCFE8"),
}
SANS = "'Segoe UI', Inter, -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"
EASE = "cubic-bezier(.2,.7,.2,1)"

def write(name, svg):
    with open(os.path.join(OUT, name), "w") as f: f.write(svg)

def grad_defs(c, gid="brand"):
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c["a1"]}"/><stop offset=".55" stop-color="{c["a2"]}"/><stop offset="1" stop-color="{c["a3"]}"/></linearGradient>'

# ---------------- HERO ----------------
PHRASES = [
    "Full-stack engineer",
    "Technical Co-Founder @ Waka Consulting",
    "I build web, mobile and backend systems",
    "Next.js · NestJS · Flutter · PostgreSQL",
    "From schema design to production on a VPS",
]
def hero(p):
    c = PAL[p]; W, H = 1200, 400
    CH = 11.0      # approx monospace char width at 18px
    per = 4.2      # seconds per phrase
    T = per * len(PHRASES)
    ty, tx = 216, 90
    typing = []
    for i, ph in enumerate(PHRASES):
        w = len(ph) * CH + 6
        s = i * per
        # fractions within global cycle
        t0 = s / T; t1 = (s + 1.3) / T; t2 = (s + per - 0.9) / T; t3 = (s + per - 0.25) / T
        kt = f"0;{t0:.4f};{t1:.4f};{t2:.4f};{t3:.4f};1"
        vals = f"0;0;{w:.0f};{w:.0f};0;0"
        xvals = f"{tx};{tx};{tx+w:.0f};{tx+w:.0f};{tx};{tx}"
        ov = "0;1;1;1;0;0" if i else "1;1;1;1;0;0"
        okt = f"0;{t0:.4f};{t1:.4f};{t2:.4f};{t3+0.0001:.4f};1"
        typing.append(f'''<clipPath id="tc{i}"><rect x="{tx}" y="{ty-22}" width="0" height="32"><animate attributeName="width" values="{vals}" keyTimes="{kt}" dur="{T}s" begin="1.2s" repeatCount="indefinite"/></rect></clipPath>''')
        typing.append(f'''<text clip-path="url(#tc{i})" x="{tx}" y="{ty}" font-family="{MONO}" font-size="18" font-weight="600" fill="url(#typeGrad)">{e(ph)}</text>''')
        typing.append(f'''<rect x="{tx}" y="{ty-17}" width="10" height="21" rx="2" fill="{c['a2']}" opacity="0"><animate attributeName="x" values="{xvals}" keyTimes="{kt}" dur="{T}s" begin="1.2s" repeatCount="indefinite"/><animate attributeName="opacity" values="{ov}" keyTimes="{okt}" dur="{T}s" begin="1.2s" repeatCount="indefinite" calcMode="discrete"/></rect>''')
    clips = "".join(t for t in typing if t.startswith("<clipPath"))
    body = "".join(t for t in typing if not t.startswith("<clipPath"))

    nodes = [(850,118,"Next.js","web"),(1066,118,"Flutter","mobile"),(958,222,"NestJS","api"),(850,326,"PostgreSQL","data"),(1066,326,"Redis","cache")]
    edges = [(0,2),(1,2),(2,3),(2,4)]
    nodesvg = []
    for i,(x,y,l,s) in enumerate(nodes):
        d = 0.8 + i*0.12
        nodesvg.append(f'''<g class="node" style="animation-delay:{d:.2f}s">
  <rect x="{x-64}" y="{y-27}" width="128" height="54" rx="14" fill="{c['card']}" stroke="url(#brandDiag)" stroke-opacity=".9"/>
  <circle cx="{x-45}" cy="{y}" r="4.5" fill="{[c['a1'],c['a3'],c['a2'],c['a1'],c['a3']][i]}"><animate attributeName="r" values="4.5;6;4.5" dur="2.6s" begin="{i*0.45:.2f}s" repeatCount="indefinite"/></circle>
  <text x="{x-32}" y="{y-3}" font-family="{SANS}" font-size="15" font-weight="650" fill="{c['text']}">{l}</text>
  <text x="{x-32}" y="{y+14}" font-family="{MONO}" font-size="10.5" fill="{c['muted']}">{s}</text>
</g>''')
    edgesvg = []
    for i,(a,b) in enumerate(edges):
        x1,y1 = nodes[a][:2]; x2,y2 = nodes[b][:2]
        if y1 < y2: y1 += 27; y2 -= 27
        else: y1 -= 27; y2 += 27
        d = f"M{x1},{y1} C{x1},{(y1+y2)/2} {x2},{(y1+y2)/2} {x2},{y2}"
        edgesvg.append(f'<path d="{d}" fill="none" stroke="{c["border"]}" stroke-width="2"/>')
        edgesvg.append(f'<path d="{d}" fill="none" stroke="url(#brandDiag)" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="8 16" class="flow"/>')
        edgesvg.append(f'<circle r="3.5" fill="{c["a2"]}"><animateMotion dur="2.4s" begin="{i*0.6:.1f}s" repeatCount="indefinite" path="{d}"/></circle>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Muhammad Hammad Sabir. {e(' / '.join(PHRASES))}">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c['bg1']}"/><stop offset="1" stop-color="{c['bg2']}"/></linearGradient>
  {grad_defs(c)}
  <linearGradient id="brandDiag" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c['a1']}"/><stop offset="1" stop-color="{c['a2']}"/></linearGradient>
  <linearGradient id="typeGrad" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c['a2']}"/><stop offset="1" stop-color="{c['a1']}"/></linearGradient>
  <linearGradient id="nameGrad" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{c['text']}"/><stop offset=".45" stop-color="{c['text']}"/><stop offset=".75" stop-color="{c['a1']}"/><stop offset="1" stop-color="{c['a3']}"/>
  </linearGradient>
  <radialGradient id="gA"><stop offset="0" stop-color="{c['glowA']}" stop-opacity=".55"/><stop offset="1" stop-color="{c['glowA']}" stop-opacity="0"/></radialGradient>
  <radialGradient id="gB"><stop offset="0" stop-color="{c['glowB']}" stop-opacity=".40"/><stop offset="1" stop-color="{c['glowB']}" stop-opacity="0"/></radialGradient>
  <radialGradient id="gC"><stop offset="0" stop-color="{c['glowC']}" stop-opacity=".30"/><stop offset="1" stop-color="{c['glowC']}" stop-opacity="0"/></radialGradient>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1.2" fill="{c['dot']}"/></pattern>
  <clipPath id="card"><rect width="{W}" height="{H}" rx="22"/></clipPath>
  {clips}
  <style>
    .fade {{ opacity:0; animation: up .9s {EASE} forwards; }}
    .node {{ opacity:0; animation: pop .7s {EASE} forwards; transform-box: fill-box; transform-origin: center; }}
    .flow {{ stroke-dashoffset: 48; animation: dash 1.8s linear infinite; }}
    @keyframes up {{ from {{ opacity:0; transform: translateY(14px); }} to {{ opacity:1; transform: none; }} }}
    @keyframes pop {{ from {{ opacity:0; transform: scale(.9); }} to {{ opacity:1; transform: scale(1); }} }}
    @keyframes dash {{ to {{ stroke-dashoffset: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .fade,.node {{ animation:none; opacity:1; }} .flow {{ animation:none; }} }}
  </style>
</defs>
<g clip-path="url(#card)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#dots)" opacity=".8"/>
  <circle cx="160" cy="40" r="320" fill="url(#gA)"><animateTransform attributeName="transform" type="translate" values="0 0; 70 40; 0 0" dur="14s" repeatCount="indefinite"/></circle>
  <circle cx="1000" cy="360" r="330" fill="url(#gB)"><animateTransform attributeName="transform" type="translate" values="0 0; -80 -30; 0 0" dur="17s" repeatCount="indefinite"/></circle>
  <circle cx="640" cy="420" r="260" fill="url(#gC)"><animateTransform attributeName="transform" type="translate" values="0 0; 40 -50; 0 0" dur="19s" repeatCount="indefinite"/></circle>
  <rect x="-400" y="0" width="400" height="3" fill="url(#brand)"><animate attributeName="x" values="-400;{W};{W}" keyTimes="0;.55;1" dur="7s" begin="1s" repeatCount="indefinite"/></rect>
</g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="22" fill="none" stroke="{c['border']}"/>

<g class="fade" style="animation-delay:.1s">
  <rect x="64" y="64" width="250" height="30" rx="15" fill="{c['chip']}" stroke="{c['border']}"/>
  <circle cx="84" cy="79" r="4.5" fill="{c['a3']}"><animate attributeName="opacity" values="1;.3;1" dur="2s" repeatCount="indefinite"/></circle>
  <text x="97" y="84" font-family="{MONO}" font-size="12.5" fill="{c['chipText']}">Waka Consulting · co-founder</text>
</g>
<text class="fade" style="animation-delay:.3s" x="62" y="164" font-family="{SANS}" font-size="54" font-weight="800" letter-spacing="-1.2" fill="url(#nameGrad)">Muhammad Hammad Sabir</text>
<g class="fade" style="animation-delay:.6s">
  <text x="64" y="{ty}" font-family="{MONO}" font-size="19" font-weight="700" fill="{c['a3']}">&gt;_</text>
</g>
{body}
<text class="fade" style="animation-delay:.9s" x="64" y="268" font-family="{SANS}" font-size="17" fill="{c['sub']}">Reliable full-stack delivery with owner-level technical judgment.</text>
<text class="fade" style="animation-delay:1.05s" x="64" y="294" font-family="{SANS}" font-size="17" fill="{c['muted']}">AI where it earns its place, not as the whole pitch.</text>
{''.join(edgesvg)}
{''.join(nodesvg)}
</svg>'''

# ---------------- SECTION HEADER ----------------
def header(num, title, kicker, p):
    c = PAL[p]; W, H = 1200, 72
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{e(title)}">
<defs>
  {grad_defs(c)}
  <style>
    .t {{ opacity:0; animation: in .8s {EASE} .1s forwards; }}
    .line {{ transform-origin: left; transform: scaleX(0); animation: grow 1.2s {EASE} .25s forwards; }}
    @keyframes in {{ from {{ opacity:0; transform: translateX(-10px); }} to {{ opacity:1; transform: none; }} }}
    @keyframes grow {{ to {{ transform: scaleX(1); }} }}
    @media (prefers-reduced-motion: reduce) {{ .t,.line {{ animation:none; opacity:1; transform:none; }} }}
  </style>
</defs>
<g class="t">
  <rect x="2" y="16" width="44" height="30" rx="9" fill="{c['chip']}" stroke="{c['border']}"/>
  <text x="24" y="36" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="700" fill="url(#brand)">{num}</text>
  <text x="62" y="41" font-family="{SANS}" font-size="26" font-weight="750" fill="{c['text']}">{e(title)}</text>
  <text x="{W-2}" y="40" text-anchor="end" font-family="{MONO}" font-size="12.5" fill="{c['muted']}">{e(kicker)}</text>
</g>
<rect x="2" y="62" width="{W-4}" height="1" fill="{c['border']}"/>
<rect class="line" x="2" y="61" width="{W-4}" height="3" rx="1.5" fill="url(#brand)"/>
</svg>'''

# ---------------- STACK ----------------
STACK = [
  ("Frontend", "a1", ["Next.js", "React", "TypeScript", "Tailwind CSS", "shadcn/ui", "Radix UI"]),
  ("Backend",  "a2", ["NestJS", "Node.js", "Prisma", "REST", "Socket.IO", "JWT auth"]),
  ("Data",     "a3", ["PostgreSQL", "MySQL", "Redis", "PostGIS"]),
  ("Mobile",   "a1", ["Flutter", "Dart"]),
  ("Delivery", "a2", ["Docker Compose", "Nginx", "Linux VPS", "GitHub Actions", "Playwright"]),
]
def stack(p):
    c = PAL[p]; W = 1200; rowH = 56; top = 26; H = top*2 + rowH*len(STACK) - 12
    out = []; k = 0
    for r,(group, col, items) in enumerate(STACK):
        y = top + r*rowH
        out.append(f'<g class="g" style="animation-delay:{r*0.08:.2f}s"><circle cx="34" cy="{y+19}" r="5" fill="{c[col]}"/><text x="50" y="{y+24}" font-family="{MONO}" font-size="13" font-weight="600" letter-spacing="1.2" fill="{c["muted"]}">{group.upper()}</text></g>')
        x = 196
        for it in items:
            w = int(len(it)*8.7 + 36)
            out.append(f'''<g class="chip" style="animation-delay:{0.25+k*0.045:.2f}s"><rect x="{x}" y="{y+1}" width="{w}" height="36" rx="18" fill="{c['chip']}" stroke="{c[col]}" stroke-opacity=".45"/><text x="{x+w/2}" y="{y+24}" text-anchor="middle" font-family="{SANS}" font-size="14.5" font-weight="550" fill="{c['chipText']}">{e(it)}</text></g>''')
            x += w + 10; k += 1
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Tech stack">
<defs>
  {grad_defs(c)}
  <clipPath id="cc"><rect width="{W}" height="{H}" rx="18"/></clipPath>
  <style>
    .chip,.g {{ opacity:0; animation: rise .6s {EASE} forwards; }}
    @keyframes rise {{ from {{ opacity:0; transform: translateY(8px); }} to {{ opacity:1; transform:none; }} }}
    @media (prefers-reduced-motion: reduce) {{ .chip,.g {{ animation:none; opacity:1; }} }}
  </style>
</defs>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="18" fill="{c['card']}" stroke="{c['border']}"/>
<g clip-path="url(#cc)"><rect x="-300" y="0" width="300" height="3" fill="url(#brand)"><animate attributeName="x" values="-300;{W};{W}" keyTimes="0;.5;1" dur="6s" repeatCount="indefinite"/></rect></g>
{''.join(out)}
</svg>'''

# ---------------- ICONS (24x24 stroke) ----------------
ICONS = {
 "box":   "M3 7l9-4 9 4-9 4-9-4z M3 7v10l9 4 9-4V7 M12 11v10",
 "cart":  "M3 4h2l2.4 10.2a2 2 0 0 0 2 1.6h7.6a2 2 0 0 0 2-1.5L21 8H6 M10 20.5h.01 M17 20.5h.01",
 "bike":  "M5.5 17.5m-3.5 0a3.5 3.5 0 1 0 7 0a3.5 3.5 0 1 0 -7 0 M18.5 17.5m-3.5 0a3.5 3.5 0 1 0 7 0a3.5 3.5 0 1 0 -7 0 M5.5 17.5L9 9h5l4.5 8.5 M9 9l3-4h3",
 "court": "M3 5h18v14H3z M12 5v14 M12 12m-3 0a3 3 0 1 0 6 0a3 3 0 1 0 -6 0",
 "car":   "M5 16l1.5-5.5A2 2 0 0 1 8.4 9h7.2a2 2 0 0 1 1.9 1.5L19 16 M3 16h18v3H3z M7 19v1.5 M17 19v1.5",
 "card":  "M3 6h18v12H3z M7 10h4 M7 14h7 M15.5 10.5m-1.5 0a1.5 1.5 0 1 0 3 0a1.5 1.5 0 1 0 -3 0",
 "chart": "M4 19V5 M4 19h16 M8 15l3-4 3 2 4-6",
 "mail":  "M3 6h18v12H3z M3 7l9 6 9-6",
 "graph": "M6 6m-2 0a2 2 0 1 0 4 0a2 2 0 1 0 -4 0 M18 6m-2 0a2 2 0 1 0 4 0a2 2 0 1 0 -4 0 M12 18m-2 0a2 2 0 1 0 4 0a2 2 0 1 0 -4 0 M7.5 7.5l3.5 8.5 M16.5 7.5l-3.5 8.5 M8 6h8",
 "shoe":  "M3 15c0-3 1-6 2-8l4 2 2 3 6 1c2 .4 4 1.5 4 3v2H3z M3 17h18",
}

# ---------------- CARD ----------------
def wrap(text, n):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur)+len(w)+1 > n: lines.append(cur); cur = w
        else: cur = (cur+" "+w).strip()
    if cur: lines.append(cur)
    return lines
def card(p, icon, badge, title, summary, highlight, chips, private, accent):
    c = PAL[p]; W, H = 590, 318
    lines = wrap(summary, 60)[:3]
    chipsvg = []; x = 28
    for it in chips:
        w = int(len(it)*7.6 + 24)
        if x + w > W - 28: break
        chipsvg.append(f'<rect x="{x}" y="262" width="{w}" height="28" rx="14" fill="{c["chip"]}" stroke="{c["border"]}"/><text x="{x+w/2}" y="280.5" text-anchor="middle" font-family="{SANS}" font-size="12.5" fill="{c["chipText"]}">{e(it)}</text>')
        x += w + 8
    ac = c[accent]
    badgecol = c['muted'] if private else c['a2']
    bw = int(len(badge)*7.5 + 46)
    lock = (f'<path d="M0 7h11v8H0z M2.5 7V4.5a3 3 0 0 1 6 0V7" fill="none" stroke="{badgecol}" stroke-width="1.6" stroke-linejoin="round" transform="translate({W-28-bw+16} 32)"/>'
            if private else f'<circle cx="{W-28-bw+21}" cy="42" r="4" fill="{badgecol}"><animate attributeName="opacity" values="1;.35;1" dur="2.2s" repeatCount="indefinite"/></circle>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{e(title)}: {e(summary)}">
<defs>
  {grad_defs(c)}
  <linearGradient id="bd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{ac}" stop-opacity=".9"/><stop offset=".5" stop-color="{c['border']}"/><stop offset="1" stop-color="{c['border']}"/></linearGradient>
  <radialGradient id="glow" cx="0" cy="0" r="1"><stop offset="0" stop-color="{ac}" stop-opacity=".22"/><stop offset="1" stop-color="{ac}" stop-opacity="0"/></radialGradient>
  <clipPath id="cc"><rect width="{W}" height="{H}" rx="18"/></clipPath>
  <style>
    .in {{ opacity:0; animation: rise .7s {EASE} forwards; }}
    @keyframes rise {{ from {{ opacity:0; transform: translateY(10px); }} to {{ opacity:1; transform:none; }} }}
    @media (prefers-reduced-motion: reduce) {{ .in {{ animation:none; opacity:1; }} }}
  </style>
</defs>
<g clip-path="url(#cc)">
  <rect width="{W}" height="{H}" fill="{c['card']}"/>
  <circle cx="0" cy="0" r="1" fill="url(#glow)" transform="translate(40 30) scale(320 260)"/>
  <rect x="-260" y="0" width="260" height="3" fill="url(#brand)"><animate attributeName="x" values="-260;{W};{W}" keyTimes="0;.5;1" dur="5.5s" repeatCount="indefinite"/></rect>
</g>
<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="18" fill="none" stroke="url(#bd)" stroke-width="1.5"/>
<g class="in" style="animation-delay:.05s">
  <rect x="28" y="26" width="46" height="46" rx="13" fill="{c['chip']}" stroke="{ac}" stroke-opacity=".5"/>
  <path d="{ICONS[icon]}" transform="translate(39 37)" fill="none" stroke="{ac}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="{W-28-bw}" y="29" width="{bw}" height="27" rx="13.5" fill="{c['chip']}" stroke="{c['border']}"/>
  {lock}
  <text x="{W-28-bw+34}" y="47" font-family="{MONO}" font-size="11.5" letter-spacing=".6" fill="{badgecol}">{e(badge)}</text>
</g>
<text class="in" style="animation-delay:.12s" x="28" y="112" font-family="{SANS}" font-size="24" font-weight="750" fill="{c['text']}">{e(title)}</text>
<g class="in" style="animation-delay:.2s">
{''.join(f'<text x="28" y="{144+i*23}" font-family="{SANS}" font-size="15" fill="{c["sub"]}">{e(l)}</text>' for i,l in enumerate(lines))}
</g>
<g class="in" style="animation-delay:.28s">
  <rect x="28" y="222" width="3" height="18" rx="1.5" fill="{ac}"/>
  <text x="40" y="236" font-family="{MONO}" font-size="12.5" fill="{ac}">{e(highlight)}</text>
</g>
<g class="in" style="animation-delay:.36s">{''.join(chipsvg)}</g>
</svg>'''

CASES = [
  ("erp",     "box",   "PRIVATE · CLIENT", "Cargo & Freight ERP", "Clearing, freight-forwarding and invoicing system for a logistics company, built around a single shipment-file record.", "role-based auth · rotating sessions · PDF invoices", ["Next.js 16","Prisma","PostgreSQL","Playwright","Docker"], "a1"),
  ("commerce","cart",  "PRIVATE · CLIENT", "Commerce Platform", "Storefront and installable admin app for a retail brand, with catalogue import, stock tracking and cash-on-delivery orders.", "serializable checkout · idempotent orders", ["Next.js 16","NestJS 11","Prisma 7","PostgreSQL","Docker"], "a3"),
  ("riders",  "bike",  "PRIVATE · CLIENT", "On-Demand Rider Platform", "Flutter app for backup delivery riders, with a real-time backend and an admin panel for rider verification and operations.", "live tracking · geo queries · verification flow", ["Flutter","NestJS","Socket.IO","PostGIS","Redis"], "a2"),
  ("sports",  "court", "PRIVATE · CLIENT", "Sports Facility Booking", "Facility-management system with a live booking marketplace, letting venues run courts, schedules, customers and payments.", "Redis slot holds · end-to-end tests", ["Next.js","NestJS","Prisma 7","Redis","MinIO"], "a1"),
  ("autoops", "car",   "PRIVATE · CLIENT", "Car-Service Operations", "Operations console, API and public intake site for a managed car-service business, with the API as the system of record.", "monorepo · design handoff to console", ["NestJS","Next.js","Prisma","PostgreSQL","Docker"], "a3"),
  ("idcards", "card",  "PRIVATE · CLIENT", "ID Card Printing Desktop App", "Offline Windows app for managing staff card records and printing double-sided cards on an industrial card printer.", "offline-first · locked-down local data · installer", ["C#",".NET 8","WPF","Inno Setup"], "a2"),
]
OPEN = [
  ("stockmento", "chart", "OPEN SOURCE", "StockMento", "Learning and paper-trading platform for the Pakistan Stock Exchange, with courses, labs and a real-time trading simulator.", "market, limit & stop-limit orders · live ticks", ["Next.js","NestJS","Prisma","PostgreSQL","Redis"], "a1"),
  ("spam",       "mail",  "OPEN SOURCE", "DE/EN Spam Classifier", "Multilingual email spam detection for German and English using TF-IDF and classical ML models, served as a Streamlit app.", "NB · logistic regression · SVM", ["Python","scikit-learn","NLP","Streamlit"], "a3"),
  ("bfs",        "graph", "OPEN SOURCE", "Parallel BFS", "Sequential vs. OpenMP-parallel breadth-first search, benchmarked across thread counts on synthetic and real-world graphs.", "level-synchronous frontier · benchmarks", ["C++","OpenMP","Graphs"], "a2"),
  ("solestreet", "shoe",  "OPEN SOURCE", "SoleStreet", "Storefront for a shoe brand with shop, product pages, wishlist, cart and checkout flows.", "typed contexts · component library", ["Next.js","TypeScript","Radix UI","Tailwind"], "a1"),
]

for p in PAL:
    write(f"hero-{p}.svg", hero(p))
    write(f"stack-{p}.svg", stack(p))
    for i,(t,k) in enumerate([("About","who I am"), ("Case studies","private client work"), ("Open source","public repositories"), ("Tech stack","what I ship with"), ("Activity","on GitHub"), ("How I work","principles")], 1):
        write(f"h{i}-{p}.svg", header(f"{i:02d}", t, k, p))
    for slug, *rest in CASES + OPEN:
        icon, badge, title, summary, hl, chips, acc = rest
        write(f"card-{slug}-{p}.svg", card(p, icon, badge, title, summary, hl, chips, badge.startswith("PRIVATE"), acc))
print(len(os.listdir(OUT)), "files")

# ---------------- LINK BADGES (one version works on light and dark) ----------------
def badge(label, value, color, icon=None):
    H = 28; fs = 11
    pad = 12; iconw = 18 if icon else 0
    ltl = len(label) * 8.6
    vtl = len(value) * 9.4
    lw = int(ltl + pad * 2 + iconw)
    vw = int(vtl + pad * 2)
    W = lw + vw
    ic = ""
    if icon == "globe":
        cx, cy, r = pad + 6, H / 2, 6
        ic = (f'<g fill="none" stroke="#FFFFFF" stroke-width="1.3">'
              f'<circle cx="{cx}" cy="{cy}" r="{r}"/>'
              f'<ellipse cx="{cx}" cy="{cy}" rx="2.6" ry="{r}"/>'
              f'<path d="M{cx-r} {cy}h{2*r}"/>'
              f'<path d="M{cx-r+1} {cy-3.2}h{2*r-2} M{cx-r+1} {cy+3.2}h{2*r-2}"/></g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{e(label)}: {e(value)}">
<rect width="{lw}" height="{H}" fill="#1E1B4B"/>
<rect x="{lw}" width="{vw}" height="{H}" fill="{color}"/>
{ic}
<text x="{pad + iconw}" y="18.5" font-family="Verdana, DejaVu Sans, sans-serif" font-size="{fs}" textLength="{ltl:.0f}" lengthAdjust="spacingAndGlyphs" fill="#FFFFFF">{e(label.upper())}</text>
<text x="{lw + pad}" y="18.5" font-family="Verdana, DejaVu Sans, sans-serif" font-size="{fs}" font-weight="700" textLength="{vtl:.0f}" lengthAdjust="spacingAndGlyphs" fill="#FFFFFF">{e(value.upper())}</text>
</svg>'''

write("badge-linkedin.svg", badge("LinkedIn", "muhammad-hammad-sabir", "#7C3AED"))
write("badge-website.svg", badge("Website", "wakaconsulting.com", "#0891B2", icon="globe"))
