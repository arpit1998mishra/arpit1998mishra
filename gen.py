"""Generates the animated hacker-style SVGs for the GitHub profile README."""
import html
import os
import random
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)

FONT = "'JetBrains Mono','Fira Code','Cascadia Code',Consolas,Menlo,'DejaVu Sans Mono','Courier New',monospace"
GREEN = "#00ff41"
MID = "#00c83a"
DIM = "#0f9d3a"
SOFT = "#9be9a8"
DARK = "#003b00"
CYAN = "#00e5ff"
MAG = "#ff2bd6"
WHITE = "#e6edf3"
BG = "#05080a"


def esc(s):
    return html.escape(s, quote=True)


def disc(attr, pts, T):
    """SMIL discrete animation over one loop of T seconds. pts = [(t, value), ...]."""
    pts = sorted(pts, key=lambda p: p[0])
    merged = []
    for t, v in pts:
        kt = round(min(max(t / T, 0), 0.9999), 4)
        if merged and kt <= merged[-1][0]:
            merged[-1] = (merged[-1][0], v)
        else:
            merged.append((kt, v))
    if merged[0][0] != 0:
        merged.insert(0, (0, merged[0][1]))
    kts = ";".join(f"{k:g}" for k, _ in merged)
    vals = ";".join(str(v) for _, v in merged)
    return (f'<animate attributeName="{attr}" dur="{T:g}s" repeatCount="indefinite" '
            f'calcMode="discrete" keyTimes="{kts}" values="{vals}"/>')


# --------------------------------------------------------------------------- header
def header():
    W, H = 900, 280
    rnd = random.Random(42)
    o = []
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
             f'role="img" aria-label="Arpit Mishra - IT Professional, Azure, Microsoft 365, Security">')
    o.append(f"""<defs>
<style>
text{{font-family:{FONT};}}
.rain{{animation:fall linear infinite;}}
@keyframes fall{{from{{transform:translateY(-400px)}}to{{transform:translateY({H + 20}px)}}}}
.name{{font-size:62px;font-weight:800;letter-spacing:4px;}}
.gc{{mix-blend-mode:screen;opacity:.75;animation:gc 4.2s steps(1,end) infinite;}}
.gm{{mix-blend-mode:screen;opacity:.75;animation:gm 4.2s steps(1,end) infinite;}}
@keyframes gc{{0%{{transform:translate(-2px,0)}}40%{{transform:translate(-3px,1px)}}41%{{transform:translate(-2px,0)}}86%{{transform:translate(-9px,-2px)}}88%{{transform:translate(6px,2px)}}90%{{transform:translate(-4px,0)}}92%{{transform:translate(-2px,0)}}}}
@keyframes gm{{0%{{transform:translate(2px,0)}}40%{{transform:translate(3px,-1px)}}41%{{transform:translate(2px,0)}}86%{{transform:translate(8px,2px)}}88%{{transform:translate(-7px,-1px)}}90%{{transform:translate(4px,0)}}92%{{transform:translate(2px,0)}}}}
.main{{animation:flick 4.2s steps(1,end) infinite;}}
@keyframes flick{{0%{{opacity:1}}87%{{opacity:.55}}88%{{opacity:1}}95%{{opacity:.8}}96%{{opacity:1}}}}
.s1,.s2{{opacity:0;}}
.s1{{animation:s1 4.2s steps(1,end) infinite;}}
.s2{{animation:s2 4.2s steps(1,end) infinite;}}
@keyframes s1{{0%{{opacity:0;transform:none}}86%{{opacity:1;transform:translate(14px,0)}}88%{{opacity:1;transform:translate(-10px,0)}}90%{{opacity:1;transform:translate(6px,0)}}92%{{opacity:0;transform:none}}}}
@keyframes s2{{0%{{opacity:0;transform:none}}87%{{opacity:1;transform:translate(-16px,0)}}89%{{opacity:1;transform:translate(9px,0)}}91%{{opacity:0;transform:none}}}}
.scan{{animation:scan 7s linear infinite;}}
@keyframes scan{{from{{transform:translateY(-80px)}}to{{transform:translateY({H + 10}px)}}}}
.sweep{{animation:sweep 3.2s ease-in-out infinite alternate;}}
@keyframes sweep{{from{{transform:translateX(0)}}to{{transform:translateX(360px)}}}}
.blink{{animation:blink 1s steps(1,end) infinite;}}
@keyframes blink{{50%{{opacity:0}}}}
.pulse{{animation:pulse 1.6s ease-in-out infinite;}}
@keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}
.granted{{animation:granted 5s steps(1,end) infinite;}}
@keyframes granted{{0%{{fill:{GREEN}}}70%{{fill:#05080a}}72%{{fill:{GREEN}}}74%{{fill:#05080a}}76%{{fill:{GREEN}}}}}
</style>
<clipPath id="card"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12"/></clipPath>
<linearGradient id="trail" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="{GREEN}" stop-opacity="0"/>
  <stop offset=".75" stop-color="{GREEN}" stop-opacity=".55"/>
  <stop offset="1" stop-color="{GREEN}" stop-opacity="1"/>
</linearGradient>
<radialGradient id="vig" cx=".5" cy=".48" r=".62">
  <stop offset="0" stop-color="{BG}" stop-opacity=".96"/>
  <stop offset=".55" stop-color="{BG}" stop-opacity=".82"/>
  <stop offset="1" stop-color="{BG}" stop-opacity=".1"/>
</radialGradient>
<linearGradient id="scanbar" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="{GREEN}" stop-opacity="0"/>
  <stop offset=".5" stop-color="{GREEN}" stop-opacity=".07"/>
  <stop offset="1" stop-color="{GREEN}" stop-opacity="0"/>
</linearGradient>
<linearGradient id="sweepg" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="{GREEN}" stop-opacity="0"/>
  <stop offset=".5" stop-color="#c8ffd6" stop-opacity="1"/>
  <stop offset="1" stop-color="{GREEN}" stop-opacity="0"/>
</linearGradient>
<pattern id="lines" width="4" height="3" patternUnits="userSpaceOnUse">
  <rect width="4" height="1" fill="#000" opacity=".35"/>
</pattern>
<filter id="glow" x="-20%" y="-50%" width="140%" height="200%">
  <feGaussianBlur stdDeviation="4" result="b"/>
  <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
<filter id="soft" x="-10%" y="-50%" width="120%" height="200%">
  <feGaussianBlur stdDeviation="1.6" result="b"/>
  <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
<clipPath id="slice1"><rect x="0" y="86" width="{W}" height="10"/></clipPath>
<clipPath id="slice2"><rect x="0" y="108" width="{W}" height="7"/></clipPath>
</defs>""")

    o.append(f'<rect width="{W}" height="{H}" rx="12" fill="{BG}"/>')
    o.append('<g clip-path="url(#card)">')

    # matrix rain
    chars = "01ABCDEF0123456789#$%*+=?:;<>{}[]/|"
    o.append('<g opacity=".6">')
    x = 6
    while x < W:
        size = rnd.choice([14, 14, 14, 12, 11])
        step = size + 3
        n = rnd.randint(9, 22)
        dur = rnd.uniform(4.5, 11) * (14 / size)
        delay = -rnd.uniform(0, dur)
        op = rnd.uniform(.35, 1) if size == 14 else rnd.uniform(.2, .5)
        spans = []
        for i in range(n):
            c = esc(rnd.choice(chars))
            fill = ' fill="#e8ffe8"' if i == n - 1 else ""
            spans.append(f'<tspan x="{x}" dy="{step}"{fill}>{c}</tspan>')
        o.append(f'<text class="rain" style="animation-duration:{dur:.2f}s;animation-delay:{delay:.2f}s" '
                 f'font-size="{size}" fill="url(#trail)" opacity="{op:.2f}" y="0">{"".join(spans)}</text>')
        x += rnd.choice([16, 18, 18, 20])
    o.append("</g>")
    o.append(f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')

    # top HUD line
    o.append(f'<text x="28" y="32" font-size="12" fill="{DIM}">root@arpit:~# ./init_profile.sh --mode=stealth</text>')
    o.append(f'<circle cx="{W - 230}" cy="28" r="4" fill="#ff3b3b" class="pulse"/>')
    o.append(f'<text x="{W - 28}" y="32" font-size="12" fill="{DIM}" text-anchor="end">SECURE CHANNEL // AES-256</text>')

    # glitch name
    cx = W / 2
    ny = 128
    o.append('<g filter="url(#glow)">')
    o.append(f'<text class="name gc" x="{cx}" y="{ny}" text-anchor="middle" fill="{CYAN}">ARPIT MISHRA</text>')
    o.append(f'<text class="name gm" x="{cx}" y="{ny}" text-anchor="middle" fill="{MAG}">ARPIT MISHRA</text>')
    o.append(f'<text class="name main" x="{cx}" y="{ny}" text-anchor="middle" fill="{GREEN}">ARPIT MISHRA</text>')
    o.append("</g>")
    o.append(f'<g clip-path="url(#slice1)"><text class="name s1" x="{cx}" y="{ny}" text-anchor="middle" fill="#d6ffe0">ARPIT MISHRA</text></g>')
    o.append(f'<g clip-path="url(#slice2)"><text class="name s2" x="{cx}" y="{ny}" text-anchor="middle" fill="{CYAN}">ARPIT MISHRA</text></g>')

    # underline with sweeping light
    lx0, lw = cx - 220, 440
    o.append(f'<rect x="{lx0}" y="148" width="{lw}" height="1.5" fill="{DARK}"/>')
    o.append(f'<rect class="sweep" x="{lx0}" y="147" width="80" height="3.5" fill="url(#sweepg)"/>')

    # typing subtitle (cycles through roles)
    phrases = [
        "IT Professional · Dubai, UAE",
        "Azure · Microsoft 365 · Hybrid Infrastructure",
        "Security · Compliance · Automation",
        "Terraform · Entra ID · Microsoft Sentinel",
        "CCNA · MTCNA · Full-stack Developer",
    ]
    fs, cw = 18, 10.8
    sy = 190
    slot = 4.6
    T = slot * len(phrases)
    cur_pts = []
    for k, p in enumerate(phrases):
        full = "> " + p
        n = len(full)
        w = n * cw
        x0 = cx - w / 2
        s0 = k * slot
        type_dt, erase_dt = 0.05, 0.018
        t_type = s0 + 0.25
        t_erase = s0 + slot - 0.25 - n * erase_dt
        pts = [(0, 0)]
        for i in range(n + 1):
            pts.append((t_type + i * type_dt, round(i * cw, 1)))
            cur_pts.append((t_type + i * type_dt, round(x0 + i * cw, 1)))
        for j in range(1, n + 1):
            pts.append((t_erase + j * erase_dt, round((n - j) * cw, 1)))
            cur_pts.append((t_erase + j * erase_dt, round(x0 + (n - j) * cw, 1)))
        if k == 0:
            cur_pts.insert(0, (0, round(x0, 1)))
        cid = f"tp{k}"
        o.append(f'<clipPath id="{cid}"><rect x="{x0:.1f}" y="{sy - fs - 2}" height="{fs + 10}" width="0">'
                 f'{disc("width", pts, T)}</rect></clipPath>')
        o.append(f'<text clip-path="url(#{cid})" x="{x0:.1f}" y="{sy}" font-size="{fs}" textLength="{w:.1f}" '
                 f'lengthAdjust="spacing" fill="{SOFT}" filter="url(#soft)"><tspan fill="{GREEN}">&gt; </tspan>{esc(p)}</text>')
    o.append(f'<rect class="blink" y="{sy - fs + 3}" width="{cw:.1f}" height="{fs + 1}" fill="{GREEN}" x="{cur_pts[0][1]}">'
             f'{disc("x", cur_pts, T)}</rect>')

    # bottom status bar
    by = H - 26
    o.append(f'<line x1="28" y1="{by - 18}" x2="{W - 28}" y2="{by - 18}" stroke="{DARK}" stroke-dasharray="2 4"/>')
    o.append(f'<circle cx="34" cy="{by - 4}" r="4" fill="{GREEN}" class="pulse"/>')
    o.append(f'<text x="46" y="{by}" font-size="12" fill="{MID}">SYSTEM ONLINE</text>')
    o.append(f'<text x="{cx - 40}" y="{by}" font-size="12" fill="{DIM}" text-anchor="middle">NODE: DUBAI-UAE  //  UPLINK: AZURE</text>')
    o.append(f'<text x="{W - 28}" y="{by}" font-size="12" fill="{DIM}" text-anchor="end">ACCESS: <tspan class="granted" font-weight="700">GRANTED</tspan></text>')

    # CRT overlays
    o.append(f'<rect class="scan" width="{W}" height="80" fill="url(#scanbar)"/>')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#lines)"/>')
    o.append("</g>")

    # HUD corner brackets + frame
    o.append(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="none" stroke="{GREEN}" stroke-opacity=".25"/>')
    L = 22
    for (x, y, dx, dy) in [(10, 10, 1, 1), (W - 10, 10, -1, 1), (10, H - 10, 1, -1), (W - 10, H - 10, -1, -1)]:
        o.append(f'<path d="M{x} {y + dy * L} V{y} H{x + dx * L}" fill="none" stroke="{GREEN}" stroke-width="2"/>')
    o.append("</svg>")
    return "\n".join(o)


# --------------------------------------------------------------------------- terminal
def terminal():
    W = 900
    fs, cw, lh = 15, 9.0, 23
    pad_x, top = 26, 36 + 30
    T_HOLD = 6.0
    PROMPT_USER, PROMPT_HOST = "root", "arpit"
    prompt_len = len(f"{PROMPT_USER}@{PROMPT_HOST}:~# ")

    # script: ("cmd", text) | ("out", [(col_chars, text, color, bold)]) | ("gap",) | ("bar", label)
    script = [
        ("cmd", "whoami"),
        ("out", [(2, "Arpit Mishra", GREEN, True)]),
        ("out", [(2, "IT Professional · Dubai, UAE", SOFT, False)]),
        ("out", [(2, "IT & cybersecurity — Azure, Microsoft 365, hybrid infrastructure", SOFT, False)]),
        ("gap",),
        ("cmd", "nmap -sV --script=skills arpit.local"),
        ("bar", "Scanning arpit.local"),
        ("out", [(2, "PORT", WHITE, True), (13, "STATE", WHITE, True), (20, "SERVICE", WHITE, True), (34, "VERSION", WHITE, True)]),
        ("out", [(2, "443/tcp", CYAN, False), (13, "open", GREEN, False), (20, "azure", GREEN, True), (34, "hub-spoke landing zones · terraform · devops", SOFT, False)]),
        ("out", [(2, "636/tcp", CYAN, False), (13, "open", GREEN, False), (20, "entra-id", GREEN, True), (34, "identity · microsoft 365 · hybrid", SOFT, False)]),
        ("out", [(2, "514/tcp", CYAN, False), (13, "open", GREEN, False), (20, "sentinel", GREEN, True), (34, "siem · security · compliance", SOFT, False)]),
        ("out", [(2, "8291/tcp", CYAN, False), (13, "open", GREEN, False), (20, "mikrotik", GREEN, True), (34, "routing · lan/wi-fi · ftth/fttx · cctv", SOFT, False)]),
        ("out", [(2, "8006/tcp", CYAN, False), (13, "open", GREEN, False), (20, "proxmox", GREEN, True), (34, "virtualization · vms · home lab", SOFT, False)]),
        ("out", [(2, "3000/tcp", CYAN, False), (13, "open", GREEN, False), (20, "full-stack", GREEN, True), (34, "web apps · chatbots · erp · superset", SOFT, False)]),
        ("out", [(2, "Certs:", WHITE, True), (9, "CCNA · MTCNA · TP-Link OCNA · Cisco IT Essentials", "#ffd866", False)]),
        ("gap",),
        ("cmd", "./connect.sh"),
        ("out", [(2, "[+]", GREEN, True), (6, "web", CYAN, False), (16, "arpitmishra.online", WHITE, False)]),
        ("out", [(2, "[+]", GREEN, True), (6, "linkedin", CYAN, False), (16, "linkedin.com/in/arpitmishrait", WHITE, False)]),
        ("out", [(2, "connection established. say hi 👋", DIM, False)]),
        ("prompt",),
    ]
    n_lines = len(script)
    H = top + n_lines * lh + 8

    # ---- timeline
    t = 0.5
    events = []  # (kind, line_index, payload, times)
    cur = []     # (t, x, y)
    type_dt = 0.075
    for i, item in enumerate(script):
        y = top + i * lh
        kind = item[0]
        if kind in ("cmd", "prompt"):
            events.append(("prompt", i, None, t))
            cur.append((t, round(pad_x + prompt_len * cw, 1), y - fs + 3))
            if kind == "prompt":
                break
            cmd = item[1]
            t += 0.45
            starts = []
            for c in range(len(cmd) + 1):
                starts.append(t + c * type_dt)
                cur.append((t + c * type_dt, round(pad_x + (prompt_len + c) * cw, 1), y - fs + 3))
            events.append(("type", i, cmd, starts))
            t += len(cmd) * type_dt + 0.4
            # cursor drops to the next line while output prints
            cur.append((t, pad_x, y - fs + 3 + lh))
        elif kind == "out":
            events.append(("out", i, item[1], t))
            t += 0.09
            cur.append((t, pad_x, y - fs + 3 + lh))
        elif kind == "gap":
            t += 0.5
            cur.append((t, pad_x, y - fs + 3 + lh))
        elif kind == "bar":
            events.append(("bar", i, item[1], t))
            t += 1.9
            cur.append((t, pad_x, y - fs + 3 + lh))
    T = round(t + T_HOLD, 2)
    t_off = T - 0.35

    o = []
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
             f'role="img" aria-label="Terminal: whoami, skills scan and contact links for Arpit Mishra">')
    o.append(f"""<defs>
<style>
text{{font-family:{FONT};font-size:{fs}px;}}
.blink{{animation:blink 1s steps(1,end) infinite;}}
@keyframes blink{{50%{{opacity:0}}}}
.scan{{animation:scan 6s linear infinite;}}
@keyframes scan{{from{{transform:translateY(-60px)}}to{{transform:translateY({H}px)}}}}
</style>
<filter id="glow" x="-5%" y="-5%" width="110%" height="110%">
  <feGaussianBlur stdDeviation="1.4" result="b"/>
  <feComponentTransfer in="b" result="b2"><feFuncA type="linear" slope=".7"/></feComponentTransfer>
  <feMerge><feMergeNode in="b2"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
<pattern id="lines" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".28"/></pattern>
<linearGradient id="scanbar" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="{GREEN}" stop-opacity="0"/>
  <stop offset=".5" stop-color="{GREEN}" stop-opacity=".05"/>
  <stop offset="1" stop-color="{GREEN}" stop-opacity="0"/>
</linearGradient>
<clipPath id="win"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="10"/></clipPath>
</defs>""")
    # window chrome
    o.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="10" fill="#0a0e13" stroke="{GREEN}" stroke-opacity=".3"/>')
    o.append('<g clip-path="url(#win)">')
    o.append(f'<rect width="{W}" height="36" fill="#121820"/>')
    o.append(f'<line x1="0" y1="36" x2="{W}" y2="36" stroke="{GREEN}" stroke-opacity=".2"/>')
    for k, col in enumerate(["#ff5f56", "#ffbd2e", "#27c93f"]):
        o.append(f'<circle cx="{22 + k * 20}" cy="18" r="6" fill="{col}"/>')
    o.append(f'<text x="{W / 2}" y="23" font-size="13" fill="#8b949e" text-anchor="middle">root@arpit: ~ — bash — {W // 9}×{n_lines}</text>')

    o.append('<g filter="url(#glow)">')

    def vis(t_on):
        return disc("opacity", [(0, 0), (t_on, 1), (t_off, 0)], T)

    def prompt_text(y):
        return (f'<tspan fill="{GREEN}" font-weight="700">{PROMPT_USER}@{PROMPT_HOST}</tspan>'
                f'<tspan fill="{WHITE}">:</tspan><tspan fill="{CYAN}">~</tspan>'
                f'<tspan fill="{WHITE}"># </tspan>')

    for kind, i, payload, tm in events:
        y = top + i * lh
        if kind == "prompt":
            o.append(f'<text x="{pad_x}" y="{y}" textLength="{prompt_len * cw:.1f}" lengthAdjust="spacing" '
                     f'opacity="0" xml:space="preserve">{prompt_text(y)}{vis(tm)}</text>')
        elif kind == "type":
            cmd, starts = payload, tm
            x0 = pad_x + prompt_len * cw
            pts = [(0, 0)] + [(s, round(c * cw, 1)) for c, s in enumerate(starts)] + [(t_off, 0)]
            cid = f"c{i}"
            o.append(f'<clipPath id="{cid}"><rect x="{x0:.1f}" y="{y - fs - 2}" height="{lh}" width="0">'
                     f'{disc("width", pts, T)}</rect></clipPath>')
            o.append(f'<text clip-path="url(#{cid})" x="{x0:.1f}" y="{y}" fill="{WHITE}" textLength="{len(cmd) * cw:.1f}" '
                     f'lengthAdjust="spacing" xml:space="preserve">{esc(cmd)}</text>')
        elif kind == "out":
            parts = []
            for col, txt, color, bold in payload:
                fw = ' font-weight="700"' if bold else ""
                parts.append(f'<text x="{pad_x + col * cw:.1f}" y="{y}" fill="{color}"{fw}>{esc(txt)}</text>')
            o.append(f'<g opacity="0">{"".join(parts)}{vis(tm)}</g>')
        elif kind == "bar":
            label = payload
            blocks = 24
            bx = pad_x + 2 * cw
            o.append(f'<g opacity="0"><text x="{bx:.1f}" y="{y}" fill="{SOFT}">{esc(label)}</text>{vis(tm)}</g>')
            bar_x = bx + (len(label) + 2) * cw
            bw = 9.0
            # frame
            o.append(f'<g opacity="0"><text x="{bar_x - cw:.1f}" y="{y}" fill="{DIM}">[</text>'
                     f'<text x="{bar_x + blocks * bw + 2:.1f}" y="{y}" fill="{DIM}">]</text>'
                     f'<rect x="{bar_x:.1f}" y="{y - fs + 4}" width="{blocks * bw:.1f}" height="{fs - 2}" fill="{DARK}" opacity=".6"/>{vis(tm)}</g>')
            # fill
            fill_pts = [(0, 0)]
            pct_pts = [(0, "0%")]
            for b in range(blocks + 1):
                tb = tm + 0.15 + b * 0.065
                fill_pts.append((tb, round(b * bw, 1)))
                pct_pts.append((tb, f"{round(100 * b / blocks)}%"))
            fill_pts.append((t_off, 0))
            o.append(f'<rect x="{bar_x:.1f}" y="{y - fs + 4}" height="{fs - 2}" width="0" fill="{GREEN}">'
                     f'{disc("width", fill_pts, T)}</rect>')
            # percentage counter: one text per step would be heavy; use a few milestones
            px = bar_x + blocks * bw + 2 + 2 * cw
            milestones = [0, 6, 12, 18, 24]
            for mi, b in enumerate(milestones):
                t_on = tm + 0.15 + b * 0.065
                t_next = tm + 0.15 + milestones[mi + 1] * 0.065 if mi + 1 < len(milestones) else t_off
                pct = round(100 * b / blocks)
                col = GREEN if pct == 100 else SOFT
                o.append(f'<text x="{px:.1f}" y="{y}" fill="{col}" opacity="0">{pct}%'
                         f'{disc("opacity", [(0, 0), (t_on, 1), (t_next, 0)], T)}</text>')
            done_t = tm + 0.15 + blocks * 0.065 + 0.1
            o.append(f'<text x="{px + 6 * cw:.1f}" y="{y}" fill="{GREEN}" opacity="0">✔ 1 host up{vis(done_t)}</text>')
    o.append("</g>")

    # cursor
    cur.sort(key=lambda p: p[0])
    o.append(f'<rect class="blink" width="{cw:.1f}" height="{fs + 2}" fill="{GREEN}" x="{cur[0][1]}" y="{cur[0][2]}">'
             f'{disc("x", [(a, b) for a, b, _ in cur] + [(t_off, cur[0][1])], T)}'
             f'{disc("y", [(a, c) for a, _, c in cur] + [(t_off, cur[0][2])], T)}</rect>')

    o.append(f'<rect class="scan" width="{W}" height="60" fill="url(#scanbar)"/>')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#lines)"/>')
    o.append("</g></svg>")
    return "\n".join(o), T


# --------------------------------------------------------------------------- footer
def footer():
    W, H = 900, 70
    cx = W / 2
    label = "[ END OF TRANSMISSION ]"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="End of transmission">
<defs>
<style>
text{{font-family:{FONT};}}
.run{{animation:run 3.4s linear infinite;}}
.runr{{animation:runr 3.4s linear infinite;}}
@keyframes run{{from{{transform:translateX(0)}}to{{transform:translateX({cx - 170 - 20}px)}}}}
@keyframes runr{{from{{transform:translateX(0)}}to{{transform:translateX(-{cx - 170 - 20}px)}}}}
.flk{{animation:flk 3s steps(1,end) infinite;}}
@keyframes flk{{0%{{opacity:1}}80%{{opacity:.3}}82%{{opacity:1}}86%{{opacity:.5}}88%{{opacity:1}}}}
.blink{{animation:blink 1s steps(1,end) infinite;}}
@keyframes blink{{50%{{opacity:0}}}}
</style>
<linearGradient id="fadeL" x1="0" x2="1"><stop offset="0" stop-color="{GREEN}" stop-opacity="0"/><stop offset="1" stop-color="{GREEN}" stop-opacity=".6"/></linearGradient>
<linearGradient id="fadeR" x1="0" x2="1"><stop offset="0" stop-color="{GREEN}" stop-opacity=".6"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></linearGradient>
<filter id="glow" x="-50%" y="-200%" width="200%" height="500%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<rect x="20" y="28" width="{cx - 170 - 20}" height="1.5" fill="url(#fadeL)"/>
<rect x="{cx + 170}" y="28" width="{cx - 170 - 20}" height="1.5" fill="url(#fadeR)"/>
<circle class="run" cx="20" cy="28.7" r="3" fill="#d6ffe0" filter="url(#glow)"/>
<circle class="runr" cx="{W - 20}" cy="28.7" r="3" fill="#d6ffe0" filter="url(#glow)"/>
<text class="flk" x="{cx}" y="34" font-size="16" font-weight="700" fill="{GREEN}" text-anchor="middle" filter="url(#glow)">{esc(label)}</text>
<text x="{cx}" y="58" font-size="12" fill="{DIM}" text-anchor="middle">// stay curious · stay secure //<tspan class="blink" fill="{GREEN}"> _</tspan></text>
</svg>"""


h = header()
term, T = terminal()
f = footer()
for name, data in [("header.svg", h), ("terminal.svg", term), ("footer.svg", f)]:
    with open(os.path.join(OUT, "assets", name), "w", encoding="utf-8") as fh:
        fh.write(data)
    print(name, len(data.encode()), "bytes")
print("terminal loop", T, "s")
