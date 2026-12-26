import os, sys, html
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

PAL = {
 "dark": dict(bg1="#0B1120", bg2="#111B33", card="#0F172A", border="#1E293B", text="#F8FAFC", sub="#CBD5E1", muted="#64748B",
              accent="#3B82F6", accent2="#22D3EE", chip="#16213D", chipText="#BFDBFE", dot="#1E293B", glowA="#2563EB", glowB="#06B6D4"),
 "light": dict(bg1="#F8FAFC", bg2="#EEF4FF", card="#FFFFFF", border="#DCE3EE", text="#0F172A", sub="#334155", muted="#64748B",
              accent="#2563EB", accent2="#0891B2", chip="#EAF1FF", chipText="#1E40AF", dot="#DCE3EE", glowA="#93C5FD", glowB="#A5F3FC"),
}
SANS = "'Segoe UI', Inter, -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"
e = html.escape

def write(name, svg):
    with open(os.path.join(OUT, name), "w") as f: f.write(svg)

# ---------------- HERO ----------------
def hero(m, p):
    c = PAL[p]
    W, H = 1200, 380
    nodes = [  # x, y, label, sub
        (840, 110, "Next.js", "web"), (1060, 110, "Flutter", "mobile"),
        (950, 210, "NestJS", "api"),
        (840, 310, "PostgreSQL", "data"), (1060, 310, "Redis", "cache"),
    ]
    edges = [(0,2),(1,2),(2,3),(2,4)]
    def node(i, n):
        x,y,l,s = n; d = 0.9 + i*0.15
        return f'''<g class="node" style="animation-delay:{d:.2f}s">
  <rect x="{x-62}" y="{y-26}" width="124" height="52" rx="12" fill="{c['card']}" stroke="{c['border']}"/>
  <circle cx="{x-44}" cy="{y}" r="4" fill="{c['accent2']}"><animate attributeName="opacity" values="1;.35;1" dur="2.4s" begin="{i*0.4:.1f}s" repeatCount="indefinite"/></circle>
  <text x="{x-32}" y="{y-3}" font-family="{SANS}" font-size="15" font-weight="600" fill="{c['text']}">{l}</text>
  <text x="{x-32}" y="{y+14}" font-family="{MONO}" font-size="10.5" fill="{c['muted']}">{s}</text>
</g>'''
    def edge(i, a, b):
        x1,y1 = nodes[a][0], nodes[a][1]; x2,y2 = nodes[b][0], nodes[b][1]
        # offset to node borders vertically
        if y1 < y2: y1 += 26; y2 -= 26
        else: y1 -= 26; y2 += 26
        path = f"M{x1},{y1} C{x1},{(y1+y2)/2} {x2},{(y1+y2)/2} {x2},{y2}"
        return f'''<path d="{path}" fill="none" stroke="{c['border']}" stroke-width="2"/>
<path d="{path}" fill="none" stroke="url(#flow)" stroke-width="2" stroke-linecap="round" stroke-dasharray="10 14" class="flow" style="animation-delay:{i*0.3:.1f}s"/>'''
    typed = "> shipping reliable products, end to end"
    tw = len(typed) * 9.65
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Muhammad Hammad Sabir, full-stack engineer and Technical Co-Founder at Waka Consulting">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c['bg1']}"/><stop offset="1" stop-color="{c['bg2']}"/></linearGradient>
  <linearGradient id="flow" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c['accent']}"/><stop offset="1" stop-color="{c['accent2']}"/></linearGradient>
  <linearGradient id="nameGrad" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c['text']}"/><stop offset=".55" stop-color="{c['text']}"/><stop offset="1" stop-color="{c['accent']}"/></linearGradient>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1.2" fill="{c['dot']}"/></pattern>
  <radialGradient id="gA"><stop offset="0" stop-color="{c['glowA']}" stop-opacity=".55"/><stop offset="1" stop-color="{c['glowA']}" stop-opacity="0"/></radialGradient>
  <radialGradient id="gB"><stop offset="0" stop-color="{c['glowB']}" stop-opacity=".45"/><stop offset="1" stop-color="{c['glowB']}" stop-opacity="0"/></radialGradient>
  <clipPath id="card"><rect width="{W}" height="{H}" rx="20"/></clipPath>
  <clipPath id="typeClip"><rect x="64" y="262" width="0" height="30"><animate attributeName="width" from="0" to="{tw:.0f}" begin="1.4s" dur="2.2s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".4 0 .2 1"/></rect></clipPath>
  <style>
    .fade {{ opacity:0; animation: up .9s cubic-bezier(.2,.7,.2,1) forwards; }}
    .node {{ opacity:0; animation: pop .7s cubic-bezier(.2,.7,.2,1) forwards; transform-box: fill-box; transform-origin: center; }}
    .flow {{ stroke-dashoffset: 48; animation: dash 1.6s linear infinite; }}
    .cursor {{ animation: blink 1s steps(1) infinite; }}
    @keyframes up {{ from {{ opacity:0; transform: translateY(14px); }} to {{ opacity:1; transform: translateY(0); }} }}
    @keyframes pop {{ from {{ opacity:0; transform: scale(.92); }} to {{ opacity:1; transform: scale(1); }} }}
    @keyframes dash {{ to {{ stroke-dashoffset: 0; }} }}
    @keyframes blink {{ 0%,50% {{ opacity:1; }} 50.01%,100% {{ opacity:0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .fade,.node {{ animation:none; opacity:1; }} .flow,.cursor {{ animation:none; }} }}
  </style>
</defs>
<g clip-path="url(#card)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#dots)" opacity=".7"/>
  <circle cx="180" cy="60" r="300" fill="url(#gA)" opacity=".6">
    <animateTransform attributeName="transform" type="translate" values="0 0; 60 40; 0 0" dur="14s" repeatCount="indefinite"/>
  </circle>
  <circle cx="980" cy="330" r="320" fill="url(#gB)" opacity=".55">
    <animateTransform attributeName="transform" type="translate" values="0 0; -70 -30; 0 0" dur="16s" repeatCount="indefinite"/>
  </circle>
</g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="20" fill="none" stroke="{c['border']}"/>

<g class="fade" style="animation-delay:.1s">
  <rect x="64" y="70" width="232" height="28" rx="14" fill="{c['chip']}" stroke="{c['border']}"/>
  <circle cx="82" cy="84" r="4" fill="{c['accent2']}"><animate attributeName="opacity" values="1;.3;1" dur="2s" repeatCount="indefinite"/></circle>
  <text x="94" y="89" font-family="{MONO}" font-size="12.5" fill="{c['chipText']}">full-stack · web · mobile</text>
</g>
<text class="fade" style="animation-delay:.3s" x="62" y="160" font-family="{SANS}" font-size="52" font-weight="700" letter-spacing="-1" fill="url(#nameGrad)">Muhammad Hammad Sabir</text>
<text class="fade" style="animation-delay:.55s" x="64" y="204" font-family="{SANS}" font-size="21" fill="{c['sub']}">Full-stack engineer <tspan fill="{c['muted']}">·</tspan> Technical Co-Founder, <tspan fill="{c['accent']}" font-weight="600">Waka Consulting</tspan></text>
<text class="fade" style="animation-delay:.75s" x="64" y="236" font-family="{SANS}" font-size="16" fill="{c['muted']}">Web, mobile and backend systems, from schema to production.</text>
<g clip-path="url(#typeClip)">
  <text x="64" y="284" font-family="{MONO}" font-size="16" fill="{c['accent2']}">{e(typed)}</text>
</g>
<rect class="cursor" x="64" y="270" width="9" height="18" fill="{c['accent2']}">
  <animate attributeName="x" from="64" to="{64+tw:.0f}" begin="1.4s" dur="2.2s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".4 0 .2 1"/>
</rect>

<g>
{''.join(edge(i,a,b) for i,(a,b) in enumerate(edges))}
{''.join(node(i,n) for i,n in enumerate(nodes))}
</g>
</svg>'''

# ---------------- SECTION HEADER ----------------
def header(num, title, p):
    c = PAL[p]; W, H = 1200, 64
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{e(title)}">
<defs>
  <linearGradient id="sweep" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{c['accent']}" stop-opacity="0"/><stop offset=".5" stop-color="{c['accent2']}"/><stop offset="1" stop-color="{c['accent']}" stop-opacity="0"/>
  </linearGradient>
  <style>
    .t {{ opacity:0; animation: in .8s cubic-bezier(.2,.7,.2,1) .1s forwards; }}
    .line {{ transform-origin: left; transform: scaleX(0); animation: grow 1.1s cubic-bezier(.2,.7,.2,1) .25s forwards; }}
    @keyframes in {{ from {{ opacity:0; transform: translateX(-10px); }} to {{ opacity:1; transform: none; }} }}
    @keyframes grow {{ to {{ transform: scaleX(1); }} }}
    @media (prefers-reduced-motion: reduce) {{ .t,.line {{ animation:none; opacity:1; transform:none; }} }}
  </style>
</defs>
<g class="t">
  <text x="2" y="38" font-family="{MONO}" font-size="14" fill="{c['accent']}">{num}</text>
  <text x="40" y="40" font-family="{SANS}" font-size="24" font-weight="650" fill="{c['text']}">{e(title)}</text>
</g>
<rect x="2" y="56" width="{W-4}" height="1" fill="{c['border']}"/>
<rect class="line" x="2" y="55" width="{W-4}" height="2" fill="{c['accent']}" opacity=".9"/>
<rect x="-300" y="55" width="300" height="2" fill="url(#sweep)">
  <animate attributeName="x" values="-300;{W};{W}" keyTimes="0;.6;1" dur="6s" begin="1.4s" repeatCount="indefinite"/>
</rect>
</svg>'''

# ---------------- STACK ----------------
STACK = [
  ("Frontend", ["Next.js", "React", "TypeScript", "Tailwind CSS", "shadcn/ui"]),
  ("Backend",  ["NestJS", "Node.js", "Prisma", "REST", "Socket.IO"]),
  ("Data",     ["PostgreSQL", "MySQL", "Redis"]),
  ("Mobile",   ["Flutter", "Dart"]),
  ("Delivery", ["Docker Compose", "Nginx", "Linux VPS", "GitHub Actions"]),
]
def stack(p):
    c = PAL[p]; W = 1200; rowH = 54; top = 24; H = top*2 + rowH*len(STACK) - 10
    out = []; k = 0
    for r,(group, items) in enumerate(STACK):
        y = top + r*rowH
        out.append(f'<text class="g" style="animation-delay:{r*0.08:.2f}s" x="28" y="{y+24}" font-family="{MONO}" font-size="13" letter-spacing="1" fill="{c["muted"]}">{group.upper()}</text>')
        x = 190
        for it in items:
            w = int(len(it)*8.6 + 34)
            out.append(f'''<g class="chip" style="animation-delay:{0.25+k*0.05:.2f}s">
  <rect x="{x}" y="{y+2}" width="{w}" height="34" rx="17" fill="{c['chip']}" stroke="{c['border']}"/>
  <text x="{x+w/2}" y="{y+24}" text-anchor="middle" font-family="{SANS}" font-size="14.5" font-weight="500" fill="{c['chipText']}">{e(it)}</text>
</g>''')
            x += w + 10; k += 1
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Tech stack">
<defs><style>
  .chip,.g {{ opacity:0; animation: rise .6s cubic-bezier(.2,.7,.2,1) forwards; }}
  @keyframes rise {{ from {{ opacity:0; transform: translateY(8px); }} to {{ opacity:1; transform:none; }} }}
  @media (prefers-reduced-motion: reduce) {{ .chip,.g {{ animation:none; opacity:1; }} }}
</style></defs>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="{c['card']}" stroke="{c['border']}"/>
{''.join(out)}
</svg>'''

# ---------------- PROJECT CARD ----------------
def wrap(text, n):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur)+len(w)+1 > n: lines.append(cur); cur = w
        else: cur = (cur+" "+w).strip()
    if cur: lines.append(cur)
    return lines
def card(slug, badge, title, summary, chips, metric, p, private=False):
    c = PAL[p]; W, H = 590, 290
    lines = wrap(summary, 62)[:3]
    chipsvg = []; x = 28
    for it in chips:
        w = int(len(it)*7.6 + 24)
        if x + w > W - 28: break
        chipsvg.append(f'<rect x="{x}" y="206" width="{w}" height="28" rx="14" fill="{c["chip"]}" stroke="{c["border"]}"/><text x="{x+w/2}" y="224.5" text-anchor="middle" font-family="{SANS}" font-size="12.5" fill="{c["chipText"]}">{e(it)}</text>')
        x += w + 8
    bcol = c['muted'] if private else c['accent2']
    lock = f'<path d="M0 6 h10 v8 h-10z M2 6 v-2 a3 3 0 0 1 6 0 v2" fill="none" stroke="{bcol}" stroke-width="1.6" transform="translate(40 34)"/>' if private else f'<circle cx="45" cy="42" r="4" fill="{bcol}"/>'
    bw = int(len(badge)*7.4 + 44)
    return slug, f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{e(title)}">
<defs>
  <linearGradient id="edge" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{c['accent']}" stop-opacity="0"/><stop offset=".5" stop-color="{c['accent2']}"/><stop offset="1" stop-color="{c['accent']}" stop-opacity="0"/>
  </linearGradient>
  <clipPath id="cc"><rect width="{W}" height="{H}" rx="16"/></clipPath>
  <style>
    .in {{ opacity:0; animation: rise .7s cubic-bezier(.2,.7,.2,1) forwards; }}
    @keyframes rise {{ from {{ opacity:0; transform: translateY(10px); }} to {{ opacity:1; transform:none; }} }}
    @media (prefers-reduced-motion: reduce) {{ .in {{ animation:none; opacity:1; }} }}
  </style>
</defs>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="{c['card']}" stroke="{c['border']}"/>
<g clip-path="url(#cc)">
  <rect x="-240" y="0" width="240" height="2" fill="url(#edge)">
    <animate attributeName="x" values="-240;{W};{W}" keyTimes="0;.5;1" dur="5s" repeatCount="indefinite"/>
  </rect>
</g>
<g class="in" style="animation-delay:.05s">
  <rect x="28" y="28" width="{bw}" height="28" rx="14" fill="{c['chip']}" stroke="{c['border']}"/>
  {lock}
  <text x="58" y="47" font-family="{MONO}" font-size="12" letter-spacing=".5" fill="{bcol}">{e(badge)}</text>
  <text x="{W-28}" y="47" text-anchor="end" font-family="{MONO}" font-size="12" fill="{c['muted']}">{e(metric)}</text>
</g>
<text class="in" style="animation-delay:.15s" x="28" y="98" font-family="{SANS}" font-size="25" font-weight="700" fill="{c['text']}">{e(title)}</text>
<g class="in" style="animation-delay:.25s">
{''.join(f'<text x="28" y="{132+i*23}" font-family="{SANS}" font-size="15" fill="{c["sub"]}">{e(l)}</text>' for i,l in enumerate(lines))}
</g>
<g class="in" style="animation-delay:.35s">{''.join(chipsvg)}</g>
</svg>'''

CARDS = [
  ("stockmento", "OPEN SOURCE", "StockMento", "Learning and paper-trading platform for the Pakistan Stock Exchange, with courses, trading labs and a real-time order-matching simulator.", ["Next.js","NestJS","Prisma","PostgreSQL","Redis","Socket.IO"], "monorepo", False),
  ("waka", "COMPANY SITE", "Waka Consulting", "The company website for my consultancy: fast, search-friendly pages with a contact pipeline, deployed in Docker on our own VPS.", ["Next.js","MySQL","Nodemailer","Docker","Linux VPS"], "wakaconsulting.com", True),
  ("spam", "OPEN SOURCE", "DE/EN Spam Classifier", "Multilingual email spam detection for German and English using TF-IDF and classical ML models, served as a Streamlit app.", ["Python","scikit-learn","NLP","Streamlit"], "ML", False),
  ("bfs", "OPEN SOURCE", "Parallel BFS", "Sequential vs. OpenMP-parallel breadth-first search, benchmarked across thread counts on synthetic and real-world graphs.", ["C++","OpenMP","Benchmarks"], "HPC", False),
]

for p in PAL:
    write(f"hero-{p}.svg", hero(None, p))
    write(f"stack-{p}.svg", stack(p))
    for i,t in enumerate(["About", "Selected work", "Tech stack", "Activity", "How I work"], 1):
        write(f"h{i}-{p}.svg", header(f"{i:02d}", t, p))
    for args in CARDS:
        slug, svg = card(*args[:6], p, private=args[6])
        write(f"card-{slug}-{p}.svg", svg)
print("ok", sorted(os.listdir(OUT)))
