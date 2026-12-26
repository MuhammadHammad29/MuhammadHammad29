"""Builds themed GitHub stats and top-language cards (dark and light) and tidies the snake SVGs.

Runs in GitHub Actions. Usage: python3 scripts/build-stats.py <out_dir>
Needs GITHUB_TOKEN (and optionally GITHUB_USER) in the environment.
Set STATS_FIXTURE=path.json to render from saved data instead of calling the API.
"""
import datetime as dt, html, json, os, re, sys, urllib.request

OUT = sys.argv[1]
USER = os.environ.get("GITHUB_USER", "MuhammadHammad29")
HIDE_LANGS = {"Jupyter Notebook", "Blade", "PLpgSQL", "PowerShell", "Shell", "Dockerfile", "Inno Setup"}
e = html.escape

PAL = {
 "dark": dict(card="#110F2A", border="#2A2756", text="#F5F3FF", sub="#C9C6E8", muted="#8582B3", a1="#A78BFA", a2="#22D3EE", a3="#F472B6", chip="#1C1945", track="#221F4A"),
 "light": dict(card="#FFFFFF", border="#E3DEF8", text="#1E1B4B", sub="#3F3C6E", muted="#6E6B98", a1="#7C3AED", a2="#0891B2", a3="#DB2777", chip="#F3EFFF", track="#EEEAFB"),
}
SANS = "'Segoe UI', Inter, -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"
EASE = "cubic-bezier(.2,.7,.2,1)"
LANG_COLORS = ["a1", "a2", "a3", "a1", "a2", "a3"]

QUERY = """query($login:String!){ user(login:$login){
  repositories(ownerAffiliations:OWNER, isFork:false, privacy:PUBLIC, first:100){ totalCount
    nodes{ name languages(first:10, orderBy:{field:SIZE, direction:DESC}){ edges{ size node{ name } } } } }
  pullRequests{ totalCount }
  contributionsCollection{ totalCommitContributions restrictedContributionsCount totalPullRequestContributions
    contributionCalendar{ totalContributions weeks{ contributionDays{ contributionCount date } } } } } }"""

def fetch():
    fx = os.environ.get("STATS_FIXTURE")
    if fx:
        return json.load(open(fx))
    req = urllib.request.Request("https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json", "User-Agent": "profile-stats"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if "errors" in data:
        raise SystemExit(f"GraphQL error: {data['errors']}")
    return data["data"]["user"]

def streaks(days):
    days = sorted(days, key=lambda d: d["date"])
    today = dt.date.today().isoformat()
    longest = cur = 0
    for d in days:
        cur = cur + 1 if d["contributionCount"] > 0 else 0
        longest = max(longest, cur)
    current = 0
    for d in reversed(days):
        if d["date"] == today and d["contributionCount"] == 0:
            continue  # today isn't over yet
        if d["contributionCount"] > 0: current += 1
        else: break
    return current, longest

def card_frame(c, W, H, label, inner):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{e(label)}">
<defs>
  <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c['a1']}"/><stop offset=".55" stop-color="{c['a2']}"/><stop offset="1" stop-color="{c['a3']}"/></linearGradient>
  <clipPath id="cc"><rect width="{W}" height="{H}" rx="18"/></clipPath>
  <style>
    .in {{ opacity:0; animation: rise .7s {EASE} forwards; }}
    .bar {{ transform-origin: left; transform: scaleX(0); animation: grow 1.1s {EASE} forwards; }}
    @keyframes rise {{ from {{ opacity:0; transform: translateY(8px); }} to {{ opacity:1; transform:none; }} }}
    @keyframes grow {{ to {{ transform: scaleX(1); }} }}
    @media (prefers-reduced-motion: reduce) {{ .in,.bar {{ animation:none; opacity:1; transform:none; }} }}
  </style>
</defs>
<g clip-path="url(#cc)"><rect width="{W}" height="{H}" fill="{c['card']}"/>
  <rect x="-260" y="0" width="260" height="3" fill="url(#brand)"><animate attributeName="x" values="-260;{W};{W}" keyTimes="0;.5;1" dur="6s" repeatCount="indefinite"/></rect></g>
<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="18" fill="none" stroke="{c['border']}" stroke-width="1.5"/>
<text class="in" x="28" y="44" font-family="{SANS}" font-size="19" font-weight="750" fill="{c['text']}">{e(label)}</text>
{inner}
</svg>'''

def fmt(n): return f"{n:,}"

def stats_card(c, s):
    W, H = 590, 250
    rows = [("Contributions, last 12 months", fmt(s["total"]), "a1"),
            ("Commits", fmt(s["commits"]), "a2"),
            ("Pull requests", fmt(s["prs"]), "a3"),
            ("Public repositories", fmt(s["repos"]), "a1")]
    if s["private"]:
        rows.insert(1, ("Private contributions", fmt(s["private"]), "a3"))
    rows = rows[:4]
    out = []
    for i, (k, v, col) in enumerate(rows):
        y = 88 + i * 38
        out.append(f'<g class="in" style="animation-delay:{.1+i*.08:.2f}s"><circle cx="34" cy="{y-5}" r="4.5" fill="{c[col]}"/>'
                   f'<text x="48" y="{y}" font-family="{SANS}" font-size="15" fill="{c["sub"]}">{e(k)}</text>'
                   f'<text x="330" y="{y}" text-anchor="end" font-family="{MONO}" font-size="16" font-weight="700" fill="{c["text"]}">{v}</text></g>')
    # streak badge
    out.append(f'''<g class="in" style="animation-delay:.45s">
  <rect x="370" y="70" width="192" height="152" rx="16" fill="{c['chip']}" stroke="{c['border']}"/>
  <text x="466" y="124" text-anchor="middle" font-family="{SANS}" font-size="44" font-weight="800" fill="url(#brand)">{s['current'] if s['current'] else s['longest']}</text>
  <text x="466" y="150" text-anchor="middle" font-family="{SANS}" font-size="13.5" fill="{c['sub']}">{'day streak right now' if s['current'] else 'day longest streak'}</text>
  <rect x="398" y="166" width="136" height="1" fill="{c['border']}"/>
  <text x="466" y="196" text-anchor="middle" font-family="{MONO}" font-size="12.5" fill="{c['muted']}">{('longest: ' + str(s['longest']) + ' days') if s['current'] else 'last 12 months'}</text>
</g>''')
    return card_frame(c, W, H, "GitHub activity", "".join(out))

def langs_card(c, langs):
    W, H = 590, 250
    total = sum(v for _, v in langs) or 1
    top = langs[:6]
    out = []
    # stacked bar
    x = 28; bw = W - 56
    out.append(f'<rect x="28" y="66" width="{bw}" height="12" rx="6" fill="{c["track"]}"/>')
    segs = []
    for i, (name, v) in enumerate(top):
        w = bw * v / total
        segs.append(f'<rect x="{x:.1f}" y="66" width="{max(w,0):.1f}" height="12" fill="{c[LANG_COLORS[i]]}" opacity="{1 - (i//3)*0.45:.2f}"/>')
        x += w
    out.append(f'<clipPath id="barclip"><rect x="28" y="66" width="{bw}" height="12" rx="6"/></clipPath><g clip-path="url(#barclip)" class="bar" style="animation-delay:.2s">{"".join(segs)}</g>')
    for i, (name, v) in enumerate(top):
        col, row = i % 2, i // 2
        x0 = 28 + col * 280; y0 = 118 + row * 40
        pct = 100 * v / total
        out.append(f'<g class="in" style="animation-delay:{.3+i*.07:.2f}s"><circle cx="{x0+6}" cy="{y0-5}" r="5.5" fill="{c[LANG_COLORS[i]]}" opacity="{1 - (i//3)*0.45:.2f}"/>'
                   f'<text x="{x0+20}" y="{y0}" font-family="{SANS}" font-size="15" fill="{c["sub"]}">{e(name)}</text>'
                   f'<text x="{x0+250}" y="{y0}" text-anchor="end" font-family="{MONO}" font-size="14" font-weight="700" fill="{c["text"]}">{pct:.1f}%</text></g>')
    return card_frame(c, W, H, "Top languages", "".join(out))

def tidy_snake(path):
    """Drop snk's progress bar under the grid and crop the canvas to the grid."""
    if not os.path.exists(path): return
    s = open(path).read()
    s = re.sub(r'<rect class="u[^"]*"[^>]*/>', "", s)
    s = s.replace('viewBox="-16 -32 880 192" width="880" height="192"', 'viewBox="-16 -32 880 160" width="880" height="160"')
    open(path, "w").write(s)

def main():
    u = fetch()
    cc = u["contributionsCollection"]
    days = [d for w in cc["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    cur, longest = streaks(days)
    s = dict(total=cc["contributionCalendar"]["totalContributions"], commits=cc["totalCommitContributions"],
             private=cc["restrictedContributionsCount"], prs=u["pullRequests"]["totalCount"],
             repos=u["repositories"]["totalCount"], current=cur, longest=longest)
    agg = {}
    for r in u["repositories"]["nodes"]:
        for edge in r["languages"]["edges"]:
            n = edge["node"]["name"]
            if n in HIDE_LANGS: continue
            agg[n] = agg.get(n, 0) + edge["size"]
    langs = sorted(agg.items(), key=lambda kv: -kv[1])
    os.makedirs(OUT, exist_ok=True)
    for p, c in PAL.items():
        open(os.path.join(OUT, f"stats-{p}.svg"), "w").write(stats_card(c, s))
        open(os.path.join(OUT, f"langs-{p}.svg"), "w").write(langs_card(c, langs))
    for p in PAL:
        tidy_snake(os.path.join(OUT, f"snake-{p}.svg"))
    print("stats:", s, "langs:", langs[:6])

if __name__ == "__main__":
    main()
