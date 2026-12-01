"""Generates the profile README artwork (light + dark SVGs).

Run:  python3 tools/gen_assets.py
All images are self-hosted SVGs (no third-party image services that can go
down or get rate-limited). Animations are CSS-only and switch off when the
viewer prefers reduced motion.
"""
import os
from html import escape

OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
FONT = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

THEMES = {
    "dark": dict(
        bg="#0D1117", card="#161B22", card2="#1C2230", border="#30363D",
        text="#E6EDF3", muted="#8B949E", soft="#21262D", grid="#FFFFFF",
        grid_o="0.035", glow_o="0.55", chip="#21262D",
        phone="#0B0C10", screen="#0E0F13", scard="#16171D", sline="#2A2D37",
        stext="#ECEDF3", smuted="#A2A6B6",
    ),
    "light": dict(
        bg="#FFFFFF", card="#F6F8FA", card2="#EEF1F6", border="#D0D7DE",
        text="#1F2328", muted="#59636E", soft="#EAEEF2", grid="#1F2328",
        grid_o="0.045", glow_o="0.28", chip="#EAEEF2",
        phone="#1F2328", screen="#F6F7FB", scard="#FFFFFF", sline="#E3E4ED",
        stext="#13141A", smuted="#575B6A",
    ),
}

ACCENT = ["#6366F1", "#8B5CF6", "#06B6D4"]

REDUCED = """
@media (prefers-reduced-motion: reduce) {
  * { animation: none !important; }
}"""


def defs(t):
    return f"""
<defs>
  <linearGradient id="acc" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{ACCENT[0]}"/><stop offset=".55" stop-color="{ACCENT[1]}"/><stop offset="1" stop-color="{ACCENT[2]}"/>
  </linearGradient>
  <linearGradient id="hero" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#4F46E5"/><stop offset="1" stop-color="#7C3AED"/>
  </linearGradient>
  <linearGradient id="logo" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#6366F1"/><stop offset="1" stop-color="#8B5CF6"/>
  </linearGradient>
  <radialGradient id="g1"><stop offset="0" stop-color="{ACCENT[0]}" stop-opacity="{t['glow_o']}"/><stop offset="1" stop-color="{ACCENT[0]}" stop-opacity="0"/></radialGradient>
  <radialGradient id="g2"><stop offset="0" stop-color="{ACCENT[2]}" stop-opacity="{t['glow_o']}"/><stop offset="1" stop-color="{ACCENT[2]}" stop-opacity="0"/></radialGradient>
  <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
    <path d="M32 0H0V32" fill="none" stroke="{t['grid']}" stroke-opacity="{t['grid_o']}"/>
  </pattern>
  <filter id="shadow" x="-20%" y="-20%" width="140%" height="160%">
    <feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#000" flood-opacity=".28"/>
  </filter>
</defs>"""


def stride_logo(x, y, s):
    """Stride app icon at (x, y) with size s."""
    k = s / 512
    return f"""<g transform="translate({x} {y}) scale({k})">
  <rect width="512" height="512" rx="116" fill="url(#logo)"/>
  <rect x="118" y="336" width="56" height="58" rx="20" fill="#fff" fill-opacity=".35"/>
  <rect x="228" y="298" width="56" height="96" rx="20" fill="#fff" fill-opacity=".55"/>
  <rect x="338" y="246" width="56" height="148" rx="20" fill="#fff" fill-opacity=".75"/>
  <path d="M112 226 L190 290 L382 112" fill="none" stroke="#fff" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M300 106 L392 102 L388 194" fill="none" stroke="#fff" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/>
</g>"""


def phone(t, x, y, w=230, screen="home", dark_screen=None):
    """A phone mockup showing a simplified Stride screen."""
    h = w * 2.05
    r = w * 0.14
    pad = w * 0.045
    sx, sy, sw, sh = x + pad, y + pad, w - 2 * pad, h - 2 * pad
    sc = dark_screen or t
    u = sw / 200  # unit
    parts = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{t["phone"]}" filter="url(#shadow)"/>',
             f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="{r - pad}" fill="{sc["screen"]}"/>',
             f'<rect x="{sx + sw/2 - 18*u}" y="{sy + 6*u}" width="{36*u}" height="{8*u}" rx="{4*u}" fill="{t["phone"]}"/>']
    cx = sx + 12 * u
    cw = sw - 24 * u
    yy = sy + 26 * u
    if screen == "home":
        parts += [
            f'<text x="{cx}" y="{yy + 8*u}" font-family="{FONT}" font-size="{7.5*u}" fill="{sc["smuted"]}">Good morning</text>',
            f'<text x="{cx}" y="{yy + 21*u}" font-family="{FONT}" font-size="{12*u}" font-weight="700" fill="{sc["stext"]}">Hi, Abdelrahman</text>',
            f'<circle cx="{sx + sw - 22*u}" cy="{yy + 13*u}" r="{9*u}" fill="#6366F1" fill-opacity=".18"/>',
            f'<text x="{sx + sw - 22*u}" y="{yy + 17*u}" text-anchor="middle" font-family="{FONT}" font-size="{10*u}" font-weight="700" fill="#6366F1">A</text>',
        ]
        yy += 32 * u
        hh = 62 * u
        ring_c = (cx + cw - 30 * u, yy + hh / 2)
        rr = 19 * u
        circ = 2 * 3.14159 * rr
        parts += [
            f'<rect x="{cx}" y="{yy}" width="{cw}" height="{hh}" rx="{12*u}" fill="url(#hero)"/>',
            f'<text x="{cx + 11*u}" y="{yy + 17*u}" font-family="{FONT}" font-size="{7*u}" fill="#fff" fill-opacity=".85">Today\'s focus</text>',
            f'<text x="{cx + 11*u}" y="{yy + 33*u}" font-family="{FONT}" font-size="{12.5*u}" font-weight="700" fill="#fff">3 of 5 done</text>',
            f'<text x="{cx + 11*u}" y="{yy + 47*u}" font-family="{FONT}" font-size="{6.5*u}" fill="#fff" fill-opacity=".9">Keep going, you\'re on a roll.</text>',
            f'<circle cx="{ring_c[0]}" cy="{ring_c[1]}" r="{rr}" fill="none" stroke="#fff" stroke-opacity=".25" stroke-width="{5*u}"/>',
            f'<circle class="ring" cx="{ring_c[0]}" cy="{ring_c[1]}" r="{rr}" fill="none" stroke="#fff" stroke-width="{5*u}" stroke-linecap="round" '
            f'stroke-dasharray="{circ:.1f}" stroke-dashoffset="{circ*0.4:.1f}" transform="rotate(-90 {ring_c[0]} {ring_c[1]})" style="--c:{circ:.1f};--o:{circ*0.4:.1f}"/>',
            f'<text x="{ring_c[0]}" y="{ring_c[1] + 3*u}" text-anchor="middle" font-family="{FONT}" font-size="{8.5*u}" font-weight="700" fill="#fff">60%</text>',
        ]
        yy += hh + 10 * u
        bw = (cw - 8 * u) / 2
        for i, (title, val, col) in enumerate([("Learning", "7-day streak", "#F59E0B"), ("Job hunt", "4 this week", "#06B6D4")]):
            bx = cx + i * (bw + 8 * u)
            parts += [
                f'<rect x="{bx}" y="{yy}" width="{bw}" height="{46*u}" rx="{10*u}" fill="{sc["scard"]}" stroke="{sc["sline"]}"/>',
                f'<rect x="{bx + 8*u}" y="{yy + 8*u}" width="{12*u}" height="{12*u}" rx="{3.5*u}" fill="{col}" fill-opacity=".2"/>',
                f'<circle cx="{bx + 14*u}" cy="{yy + 14*u}" r="{2.8*u}" fill="{col}"/>',
                f'<text x="{bx + 8*u}" y="{yy + 30*u}" font-family="{FONT}" font-size="{6*u}" fill="{sc["smuted"]}">{title}</text>',
                f'<text x="{bx + 8*u}" y="{yy + 40*u}" font-family="{FONT}" font-size="{7.5*u}" font-weight="700" fill="{sc["stext"]}">{val}</text>',
            ]
        yy += 56 * u
        parts.append(f'<text x="{cx}" y="{yy + 4*u}" font-family="{FONT}" font-size="{8*u}" font-weight="700" fill="{sc["stext"]}">Up next</text>')
        yy += 10 * u
        tasks = [("Finish onboarding flow", "#DC2626", True), ("Apply to 2 Flutter roles", "#B45309", False),
                 ("Bloc course · lesson 12", "#0E7490", False)]
        for i, (title, col, done) in enumerate(tasks):
            ty = yy + i * 30 * u
            parts += [
                f'<rect x="{cx}" y="{ty}" width="{cw}" height="{25*u}" rx="{8*u}" fill="{sc["scard"]}" stroke="{sc["sline"]}"/>',
                f'<rect x="{cx + 7*u}" y="{ty + 7.5*u}" width="{10*u}" height="{10*u}" rx="{2.5*u}" '
                + (f'fill="#6366F1"/>' if done else f'fill="none" stroke="{sc["smuted"]}" stroke-width="{1.3*u}"/>'),
            ]
            if done:
                parts.append(f'<path d="M{cx + 9.5*u} {ty + 12.5*u} l{2.3*u} {2.3*u} l{4*u} {-4.4*u}" fill="none" stroke="#fff" stroke-width="{1.4*u}" stroke-linecap="round" stroke-linejoin="round"/>')
            parts += [
                f'<text x="{cx + 23*u}" y="{ty + 15.5*u}" font-family="{FONT}" font-size="{7*u}" font-weight="600" '
                f'fill="{sc["smuted"] if done else sc["stext"]}"' + (' text-decoration="line-through"' if done else '') + f'>{escape(title)}</text>',
                f'<circle cx="{cx + cw - 9*u}" cy="{ty + 12.5*u}" r="{2.6*u}" fill="{col}"/>',
            ]
        # nav bar
        ny = sy + sh - 30 * u
        parts.append(f'<rect x="{sx}" y="{ny}" width="{sw}" height="{30*u}" fill="{sc["scard"]}"/>')
        for i in range(5):
            nx = sx + sw * (i + 0.5) / 5
            if i == 0:
                parts.append(f'<rect x="{nx - 11*u}" y="{ny + 6*u}" width="{22*u}" height="{11*u}" rx="{5.5*u}" fill="#6366F1" fill-opacity=".2"/>')
            parts.append(f'<circle cx="{nx}" cy="{ny + 11.5*u}" r="{3*u}" fill="{"#6366F1" if i == 0 else sc["smuted"]}"/>')
            parts.append(f'<rect x="{nx - 7*u}" y="{ny + 20*u}" width="{14*u}" height="{2.4*u}" rx="{1.2*u}" fill="{sc["smuted"]}" fill-opacity=".6"/>')
    elif screen == "jobs":
        parts += [
            f'<text x="{cx}" y="{yy + 14*u}" font-family="{FONT}" font-size="{12*u}" font-weight="700" fill="{sc["stext"]}">Log application</text>',
        ]
        yy += 26 * u
        parts += [
            f'<text x="{cx}" y="{yy}" font-family="{FONT}" font-size="{6.5*u}" font-weight="600" fill="{sc["smuted"]}">Job link</text>',
            f'<rect x="{cx}" y="{yy + 4*u}" width="{cw}" height="{22*u}" rx="{7*u}" fill="{sc["scard"]}" stroke="#6366F1" stroke-width="{1.2*u}"/>',
            f'<text x="{cx + 8*u}" y="{yy + 18*u}" font-family="{MONO}" font-size="{6*u}" fill="{sc["stext"]}">linkedin.com/jobs/view/3912…</text>',
        ]
        yy += 34 * u
        # duplicate warning
        wb, wf = ("#45300A", "#FDE68A") if sc is THEMES["dark"] else ("#FEF3C7", "#78350F")
        parts += [
            f'<g class="pop"><rect x="{cx}" y="{yy}" width="{cw}" height="{56*u}" rx="{9*u}" fill="{wb}"/>',
            f'<text x="{cx + 9*u}" y="{yy + 15*u}" font-family="{FONT}" font-size="{7.6*u}" font-weight="700" fill="{wf}">You already applied to this job</text>',
            f'<text x="{cx + 9*u}" y="{yy + 27*u}" font-family="{FONT}" font-size="{6.2*u}" fill="{wf}">Flutter Developer at Acme · Nov 3 · Interview</text>',
            f'<text x="{cx + cw - 9*u}" y="{yy + 46*u}" text-anchor="end" font-family="{FONT}" font-size="{6.8*u}" font-weight="700" fill="{wf}">View it</text>',
            f'<text x="{cx + cw - 42*u}" y="{yy + 46*u}" text-anchor="end" font-family="{FONT}" font-size="{6.8*u}" font-weight="700" fill="{wf}">Add anyway</text></g>',
        ]
        yy += 66 * u
        for label, val in [("Company", "Acme"), ("Role", "Flutter Developer")]:
            parts += [
                f'<text x="{cx}" y="{yy}" font-family="{FONT}" font-size="{6.5*u}" font-weight="600" fill="{sc["smuted"]}">{label}</text>',
                f'<rect x="{cx}" y="{yy + 4*u}" width="{cw}" height="{22*u}" rx="{7*u}" fill="{sc["scard"]}" stroke="{sc["sline"]}"/>',
                f'<text x="{cx + 8*u}" y="{yy + 18*u}" font-family="{FONT}" font-size="{7*u}" fill="{sc["stext"]}">{val}</text>',
            ]
            yy += 34 * u
        parts.append(f'<text x="{cx}" y="{yy}" font-family="{FONT}" font-size="{6.5*u}" font-weight="600" fill="{sc["smuted"]}">Where did you find it?</text>')
        xx = cx
        for i, lab in enumerate(["LinkedIn", "Wuzzuf", "Indeed", "Referral"]):
            wdt = (len(lab) * 4.2 + 14) * u
            sel = i == 0
            parts += [
                f'<rect x="{xx}" y="{yy + 5*u}" width="{wdt}" height="{15*u}" rx="{7.5*u}" fill="{"#6366F1" if sel else sc["scard"]}" '
                f'fill-opacity="{".2" if sel else "1"}" stroke="{"#6366F1" if sel else sc["sline"]}"/>',
                f'<text x="{xx + wdt/2}" y="{yy + 15*u}" text-anchor="middle" font-family="{FONT}" font-size="{6.3*u}" font-weight="600" fill="{"#6366F1" if sel else sc["stext"]}">{lab}</text>',
            ]
            xx += wdt + 5 * u
        by = sy + sh - 36 * u
        parts += [
            f'<rect x="{cx}" y="{by}" width="{cw}" height="{24*u}" rx="{8*u}" fill="#4F46E5"/>',
            f'<text x="{cx + cw/2}" y="{by + 15.5*u}" text-anchor="middle" font-family="{FONT}" font-size="{7.8*u}" font-weight="700" fill="#fff">Save application</text>',
        ]
    return "\n".join(parts)


# --------------------------------------------------------------------- header
def header(t, name):
    W, H = 1200, 340
    role_txt = (f'<text x="72" y="262" font-family="{MONO}" font-size="19" fill="{t["muted"]}">'
                f'<tspan fill="{ACCENT[0]}">&gt;</tspan> Flutter · Dart · Clean Architecture · Bloc · Firebase'
                f'<tspan class="caret" fill="{ACCENT[1]}" font-weight="700"> _</tspan></text>')
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Abdelrahman Khaled — Flutter Developer</title>
<desc id="d">Hi, I'm Abdelrahman Khaled, a Flutter developer from Cairo who builds fast, accessible and beautiful mobile apps.</desc>
<style>
  .blob1 {{ animation: drift1 14s ease-in-out infinite alternate; }}
  .blob2 {{ animation: drift2 18s ease-in-out infinite alternate; }}
  .float {{ animation: float 6s ease-in-out infinite; }}
  .float2 {{ animation: float 7s ease-in-out -2s infinite; }}
  .pulse {{ animation: pulse 2s ease-in-out infinite; transform-origin: 84px 66px; }}
  .caret {{ animation: blink 1.1s steps(1) infinite; }}
  .fadein {{ animation: fadein .9s ease-out both; }}
  .ring {{ animation: ring 2.4s cubic-bezier(.2,.8,.2,1); }}
  @keyframes drift1 {{ from {{ transform: translate(0,0); }} to {{ transform: translate(-60px,30px); }} }}
  @keyframes drift2 {{ from {{ transform: translate(0,0); }} to {{ transform: translate(50px,-30px); }} }}
  @keyframes float {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-10px); }} }}
  @keyframes pulse {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: .35; }} }}
  @keyframes blink {{ 50% {{ opacity: 0; }} }}
  @keyframes fadein {{ from {{ transform: translateY(10px); }} to {{ transform: none; }} }}
  @keyframes ring {{ from {{ stroke-dashoffset: var(--c); }} to {{ stroke-dashoffset: var(--o); }} }}
  {REDUCED}
</style>
{defs(t)}
<rect width="{W}" height="{H}" rx="24" fill="{t['card']}" stroke="{t['border']}"/>
<clipPath id="clip"><rect width="{W}" height="{H}" rx="24"/></clipPath>
<g clip-path="url(#clip)">
  <rect width="{W}" height="{H}" rx="24" fill="url(#grid)"/>
  <circle class="blob1" cx="930" cy="80" r="260" fill="url(#g1)"/>
  <circle class="blob2" cx="1080" cy="320" r="220" fill="url(#g2)"/>
</g>
<g class="fadein">
  <rect x="72" y="52" width="292" height="30" rx="15" fill="{t['soft']}" stroke="{t['border']}"/>
  <circle class="pulse" cx="90" cy="67" r="5" fill="#22C55E"/>
  <text x="104" y="72" font-family="{FONT}" font-size="14" font-weight="600" fill="{t['text']}">Flutter Developer · Cairo, Egypt</text>
  <text x="70" y="150" font-family="{FONT}" font-size="54" font-weight="800" fill="{t['text']}" letter-spacing="-1">Hi, I'm <tspan fill="url(#acc)">{escape(name)}</tspan></text>
  <text x="72" y="196" font-family="{FONT}" font-size="22" fill="{t['muted']}">I craft fast, accessible and beautiful mobile apps with Flutter.</text>
  <rect x="72" y="222" width="56" height="4" rx="2" fill="url(#acc)"/>
</g>
{role_txt}
<g clip-path="url(#clip)">
<g class="float">{phone(t, 880, 36, w=150, screen="home", dark_screen=THEMES["dark"])}</g>
<g class="float2">{phone(t, 1000, 70, w=150, screen="home", dark_screen=THEMES["light"])}</g>
</g>
</svg>"""
    return svg


# --------------------------------------------------------------------- stride spotlight
def spotlight(t):
    W, H = 1200, 560
    chips = ["Flutter 3.50", "Cubit", "Hive", "go_router", "EN / العربية", "Light & Dark", "Lottie", "a11y"]
    xx, chip_svg = 64, []
    cy = 470
    for c in chips:
        w = len(c) * 8.4 + 26
        if xx + w > 640:
            xx = 64
            cy += 40
        chip_svg.append(f'<rect x="{xx}" y="{cy}" width="{w}" height="30" rx="15" fill="{t["chip"]}" stroke="{t["border"]}"/>'
                        f'<text x="{xx + w/2}" y="{cy + 20}" text-anchor="middle" font-family="{FONT}" font-size="13.5" font-weight="600" fill="{t["text"]}">{escape(c)}</text>')
        xx += w + 8
    feats = [
        ("#22C55E", "Tasks", "Fast capture, smart ordering, reminders, Undo."),
        ("#F59E0B", "Learning tracker", "Lessons or hours, streaks, finish-date forecast."),
        ("#06B6D4", "Job applications", "Paste a link — warned before you apply twice."),
    ]
    feat_svg = []
    for i, (col, title, desc) in enumerate(feats):
        fy = 284 + i * 60
        feat_svg.append(
            f'<g class="fadein" style="animation-delay:{.2 + i*.15}s">'
            f'<rect x="64" y="{fy}" width="40" height="40" rx="12" fill="{col}" fill-opacity=".16"/>'
            f'<circle cx="84" cy="{fy + 20}" r="7" fill="{col}"/>'
            f'<text x="120" y="{fy + 17}" font-family="{FONT}" font-size="18" font-weight="700" fill="{t["text"]}">{title}</text>'
            f'<text x="120" y="{fy + 38}" font-family="{FONT}" font-size="15" fill="{t["muted"]}">{escape(desc)}</text></g>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Stride — featured project</title>
<desc id="d">Stride is a bilingual Flutter app for tasks, course progress tracking and job applications with duplicate detection.</desc>
<style>
  .float {{ animation: float 6s ease-in-out infinite; }}
  .float2 {{ animation: float 7s ease-in-out -3s infinite; }}
  .fadein {{ animation: fadein .8s ease-out both; }}
  .pop {{ animation: pop 4s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
  .ring {{ animation: ring 2.4s cubic-bezier(.2,.8,.2,1); }}
  .shine {{ animation: shine 5s ease-in-out infinite; }}
  @keyframes float {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-12px); }} }}
  @keyframes fadein {{ from {{ transform: translateY(8px); }} to {{ transform: none; }} }}
  @keyframes pop {{ 0%,70%,100% {{ transform: scale(1); }} 78% {{ transform: scale(1.035); }} 86% {{ transform: scale(1); }} }}
  @keyframes ring {{ from {{ stroke-dashoffset: var(--c); }} to {{ stroke-dashoffset: var(--o); }} }}
  @keyframes shine {{ 0%,100% {{ opacity: .55; }} 50% {{ opacity: 1; }} }}
  {REDUCED}
</style>
{defs(t)}
<rect width="{W}" height="{H}" rx="24" fill="{t['card']}" stroke="{t['border']}"/>
<clipPath id="clip"><rect width="{W}" height="{H}" rx="24"/></clipPath>
<g clip-path="url(#clip)">
  <rect width="{W}" height="{H}" fill="url(#grid)"/>
  <circle class="shine" cx="930" cy="250" r="330" fill="url(#g1)"/>
  <circle class="shine" cx="1150" cy="520" r="200" fill="url(#g2)"/>
</g>
<g class="fadein">
  <rect x="64" y="52" width="170" height="28" rx="14" fill="url(#acc)"/>
  <text x="149" y="71" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="700" fill="#fff" letter-spacing="1">FEATURED PROJECT</text>
  {stride_logo(64, 104, 76)}
  <text x="160" y="152" font-family="{FONT}" font-size="48" font-weight="800" fill="{t['text']}" letter-spacing="-1">Stride</text>
  <text x="162" y="178" font-family="{FONT}" font-size="17" font-weight="600" fill="url(#acc)">Small steps. Real progress.</text>
  <text x="64" y="224" font-family="{FONT}" font-size="17" fill="{t['muted']}">An offline-first app for learners &amp; job seekers — designed</text>
  <text x="64" y="246" font-family="{FONT}" font-size="17" fill="{t['muted']}">end-to-end: design system, UX flows, motion and accessibility.</text>
</g>
{''.join(feat_svg)}
{''.join(chip_svg)}
<g class="float">{phone(t, 745, 40, w=225, screen="home", dark_screen=THEMES["light"])}</g>
<g class="float2">{phone(t, 925, 86, w=225, screen="jobs", dark_screen=THEMES["dark"])}</g>
</svg>"""


# --------------------------------------------------------------------- project cards
PROJECTS = [
    ("taborq", "Taborq", "ITI final project", ["Real-time queue management with live", "booking and queue tracking."],
     ["Flutter", "Cubit", "Firestore"], "#6366F1", "queue"),
    ("se7ty", "Se7ty", "Healthcare", ["Book appointments, discover physicians", "and manage your schedule."],
     ["Flutter", "Firebase"], "#10B981", "health"),
    ("bookia", "Bookia", "E-commerce", ["Browse and buy programming books", "with a clean shopping flow."],
     ["Flutter", "REST", "MVVM + Cubit"], "#F59E0B", "book"),
    ("cashwave", "Cash Wave", "Personal finance", ["Track income and spending with a calm", "UI and on-device storage."],
     ["Flutter", "SQLite", "Hive"], "#06B6D4", "wave"),
]

ICONS = {
    "queue": lambda c: f'<circle cx="0" cy="-8" r="6" fill="{c}"/><path d="M-11 9 a11 9 0 0 1 22 0" fill="{c}"/><rect x="-16" y="13" width="32" height="4" rx="2" fill="{c}" fill-opacity=".5"/>',
    "health": lambda c: f'<rect x="-5" y="-15" width="10" height="30" rx="3" fill="{c}"/><rect x="-15" y="-5" width="30" height="10" rx="3" fill="{c}"/>',
    "book": lambda c: f'<path d="M-15 -12 h12 a4 4 0 0 1 3 2 a4 4 0 0 1 3 -2 h12 v26 h-12 a3 3 0 0 0 -3 2 a3 3 0 0 0 -3 -2 h-12 z" fill="{c}"/><path d="M0 -10 v26" stroke="#fff" stroke-opacity=".6" stroke-width="2"/>',
    "wave": lambda c: f'<path d="M-16 4 q4 -8 8 0 t8 0 t8 0 t8 0" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round"/><path d="M-16 -6 q4 -8 8 0 t8 0 t8 0 t8 0" fill="none" stroke="{c}" stroke-opacity=".5" stroke-width="4" stroke-linecap="round"/>',
}


def card(t, slug, title, kind, lines, stack, color, icon):
    W, H = 580, 210
    # Darker label shades on light backgrounds keep text contrast >= 4.5:1.
    darker = {"#6366F1": "#4F46E5", "#10B981": "#047857", "#F59E0B": "#B45309", "#06B6D4": "#0E7490"}
    label_color = color if t is THEMES["dark"] else darker.get(color, color)
    chips, xx = [], 32
    for s in stack:
        w = len(s) * 7.6 + 22
        chips.append(f'<rect x="{xx}" y="160" width="{w}" height="26" rx="13" fill="{t["chip"]}" stroke="{t["border"]}"/>'
                     f'<text x="{xx + w/2}" y="177.5" text-anchor="middle" font-family="{FONT}" font-size="12.5" font-weight="600" fill="{t["text"]}">{escape(s)}</text>')
        xx += w + 6
    desc = "".join(f'<text x="32" y="{114 + i*22}" font-family="{FONT}" font-size="15" fill="{t["muted"]}">{escape(l)}</text>' for i, l in enumerate(lines))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(title)} — {escape(' '.join(lines))}">
<style>
  .glow {{ animation: glow 4s ease-in-out infinite; }}
  @keyframes glow {{ 0%,100% {{ opacity: .5; }} 50% {{ opacity: 1; }} }}
  {REDUCED}
</style>
<defs><radialGradient id="cg"><stop offset="0" stop-color="{color}" stop-opacity="{t['glow_o']}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient></defs>
<rect width="{W}" height="{H}" rx="20" fill="{t['card']}" stroke="{t['border']}"/>
<clipPath id="clip"><rect width="{W}" height="{H}" rx="20"/></clipPath><g clip-path="url(#clip)"><circle class="glow" cx="{W - 40}" cy="20" r="170" fill="url(#cg)"/></g>
<rect x="32" y="28" width="52" height="52" rx="15" fill="{color}" fill-opacity=".15"/>
<g transform="translate(58 54)">{ICONS[icon](color)}</g>
<text x="100" y="52" font-family="{FONT}" font-size="22" font-weight="800" fill="{t['text']}">{escape(title)}</text>
<text x="100" y="74" font-family="{FONT}" font-size="13.5" font-weight="600" fill="{label_color}">{escape(kind)}</text>
<g transform="translate({W - 56} 40)"><circle r="16" fill="{t['soft']}" stroke="{t['border']}"/><path d="M-4 4 L4 -4 M-3 -4 H4 V3" fill="none" stroke="{t['text']}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g>
{desc}
{''.join(chips)}
</svg>"""


# --------------------------------------------------------------------- Al-Bararah spotlight
import math
import re as _re

_AR_RE = _re.compile("[ء-يٱ-ۓ]")
FONT_AR = "'Amiri', 'Noto Naskh Arabic', 'Traditional Arabic', 'Geeza Pro', 'Segoe UI', Tahoma, serif"

BR = {
    "dark": dict(card="#0F1B15", border="#22362C", text="#EAF1EC", muted="#9DB0A5", pri="#2E8B57",
                 gold="#D4AF37", goldtxt="#E2C25A", chip="#162A20", glow="0.5", pat="#D4AF37", pat_o="0.07"),
    "light": dict(card="#FFFFFF", border="#E6DFD0", text="#1A1D1A", muted="#566058", pri="#0F5132",
                  gold="#C59B27", goldtxt="#7A5C08", chip="#F1EBDD", glow="0.30", pat="#0F5132", pat_o="0.07"),
}
BRS = {  # phone screen palettes
    "light": dict(screen="#FAF8F5", card="#FFFFFF", text="#1A1D1A", muted="#6B726C", border="#EAE4D8",
                  pri="#0F5132", gold="#C59B27", tint="#E8EEEA"),
    "dark": dict(screen="#0B1410", card="#13221B", text="#EAF1EC", muted="#93A59A", border="#22362C",
                 pri="#2E8B57", gold="#D4AF37", tint="#1A3326"),
}


def _tx(x, y, s, size, fill, weight=500, anchor="end", font=None, extra=""):
    """Text helper: forces RTL paragraph order for Arabic so mixed digits/punctuation read correctly."""
    if _AR_RE.search(s):
        s = "‫" + s + "‬"
    ff = font or (FONT_AR if font is None and _AR_RE.search(s) else FONT)
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-family="{ff}" font-size="{size:.1f}" '
            f'font-weight="{weight}" fill="{fill}" {extra}>{escape(s)}</text>')


def _star(cx, cy, r, inner=0.72, pts=8):
    p = []
    for i in range(pts * 2):
        rad = r if i % 2 == 0 else r * inner
        a = -math.pi / 2 + i * math.pi / pts
        p.append(f"{cx + rad*math.cos(a):.1f} {cy + rad*math.sin(a):.1f}")
    return "M" + "L".join(p) + "Z"


def _bar_logo(x, y, s, gold):
    k = s / 100
    return (f'<g transform="translate({x} {y}) scale({k})"><rect width="100" height="100" rx="24" fill="url(#brLogo)"/>'
            f'<path d="{_star(50, 50, 34)}" fill="none" stroke="{gold}" stroke-width="3"/>'
            f'<path d="{_star(50, 50, 21)}" fill="none" stroke="{gold}" stroke-opacity=".6" stroke-width="2"/>'
            f'<circle cx="50" cy="50" r="9" fill="none" stroke="{gold}" stroke-width="3"/><circle cx="50" cy="50" r="2.6" fill="{gold}"/></g>')


def _bar_nav(sx, sy, sw, sh, u, sc, active):
    ny = sy + sh - 30 * u
    out = [f'<rect x="{sx}" y="{ny}" width="{sw}" height="{30*u}" fill="{sc["card"]}"/>',
           f'<rect x="{sx}" y="{ny}" width="{sw}" height="{0.6*u}" fill="{sc["border"]}"/>']
    for i in range(5):
        nx = sx + sw - sw * (i + 0.5) / 5
        on = i == active
        if on:
            out.append(f'<rect x="{nx - 12*u}" y="{ny + 5*u}" width="{24*u}" height="{12*u}" rx="{6*u}" fill="{sc["pri"]}" fill-opacity=".2"/>')
        out.append(f'<circle cx="{nx}" cy="{ny + 11*u}" r="{3*u}" fill="{sc["pri"] if on else sc["muted"]}"/>')
        out.append(f'<rect x="{nx - 7*u}" y="{ny + 20*u}" width="{14*u}" height="{2.4*u}" rx="{1.2*u}" fill="{sc["muted"]}" fill-opacity=".55"/>')
    return "".join(out)


def _bar_phone(uid_, x, y, w, sc, kind):
    h = w * 2.05
    r = w * 0.14
    pad = w * 0.045
    sx, sy, sw, sh = x + pad, y + pad, w - 2 * pad, h - 2 * pad
    u = sw / 200
    cx, cw = sx + 12 * u, sw - 24 * u
    rx_ = cx + cw
    p = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#0A0C0B" filter="url(#shadow)"/>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="#D4AF37" stroke-opacity=".28"/>',
         f'<clipPath id="{uid_}"><rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="{r - pad}"/></clipPath>',
         f'<g clip-path="url(#{uid_})"><rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="{sc["screen"]}"/>']
    yy = sy + 24 * u
    if kind == "home":
        # hero
        p += [f'<rect x="{cx}" y="{yy}" width="{cw}" height="{54*u}" rx="{12*u}" fill="url(#brHero)"/>',
              f'<path d="{_star(cx + 40*u, yy + 40*u, 26*u)}" fill="none" stroke="#fff" stroke-opacity=".10"/>',
              f'<path d="{_star(cx + 100*u, yy + 8*u, 20*u)}" fill="none" stroke="#fff" stroke-opacity=".08"/>',
              f'<circle cx="{cx + 24*u}" cy="{yy + 27*u}" r="{11*u}" fill="#F3E7B6"/>',
              f'<circle cx="{cx + 29*u}" cy="{yy + 24*u}" r="{10*u}" fill="#14573A"/>',
              _tx(rx_ - 10*u, yy + 17*u, "صباح الخير", 12*u, "#F6F1E4", 800),
              _tx(rx_ - 10*u, yy + 31*u, "٦ جمادى الآخرة ١٤٤٨ هـ", 7.4*u, "#E2C25A", 700),
              _tx(rx_ - 10*u, yy + 44*u, "الثلاثاء ١٧ نوفمبر ٢٠٢٦", 6*u, "#F6F1E4", 500, extra='fill-opacity=".8"')]
        yy += 62 * u
        # prayer card
        p += [f'<rect x="{cx}" y="{yy}" width="{cw}" height="{68*u}" rx="{11*u}" fill="{sc["card"]}" stroke="{sc["border"]}"/>',
              _tx(rx_ - 9*u, yy + 12*u, "القاهرة، مصر", 5.8*u, sc["muted"], 600),
              _tx(rx_ - 9*u, yy + 22*u, "صلاة الظهر بعد", 6*u, sc["muted"], 500),
              _tx(rx_ - 9*u, yy + 38*u, "٠١:٢٤:٣٩", 15*u, sc["pri"], 800),
              _tx(cx + 9*u, yy + 36*u, "١١:٤٩ ص", 8*u, sc["gold"], 800, "start"),
              f'<rect x="{cx + 9*u}" y="{yy + 43*u}" width="{cw - 18*u}" height="{3.4*u}" rx="{1.7*u}" fill="{sc["gold"]}" fill-opacity=".2"/>',
              f'<rect class="grow" x="{cx + 9*u + (cw - 18*u)*0.4}" y="{yy + 43*u}" width="{(cw - 18*u)*0.6}" height="{3.4*u}" rx="{1.7*u}" fill="{sc["gold"]}"/>']
        names = ["الفجر", "الظهر", "العصر", "المغرب"]
        cwid = (cw - 18*u - 3 * 4*u) / 4
        for i, n in enumerate(names):
            bx = rx_ - 9*u - (i + 1) * cwid - i * 4*u
            nxt = i == 1
            p += [f'<rect x="{bx}" y="{yy + 51*u}" width="{cwid}" height="{12*u}" rx="{5*u}" fill="{sc["pri"] if nxt else "none"}" stroke="{sc["pri"] if nxt else sc["border"]}"/>',
                  _tx(bx + cwid/2, yy + 59.2*u, n, 5.4*u, "#fff" if nxt else sc["text"], 700, "middle")]
        yy += 76 * u
        # ayah card
        p += [f'<rect x="{cx}" y="{yy}" width="{cw}" height="{66*u}" rx="{11*u}" fill="{sc["card"]}" stroke="{sc["border"]}"/>',
              f'<path d="{_star(cx + cw/2, yy + 36*u, 30*u)}" fill="none" stroke="{sc["gold"]}" stroke-opacity=".14"/>',
              f'<circle cx="{rx_ - 14*u}" cy="{yy + 12*u}" r="{5*u}" fill="{sc["gold"]}" fill-opacity=".2"/>',
              _tx(rx_ - 23*u, yy + 14*u, "آية اليوم", 7*u, sc["text"], 800),
              _tx(cx + cw/2, yy + 42*u, "إِنَّ مَعَ ٱلْعُسْرِ يُسْرًا", 16*u, sc["text"], 400, "middle", FONT_AR),
              _tx(cx + cw/2, yy + 58*u, "سورة الشرح · الآية ٦", 5.6*u, sc["muted"], 500, "middle")]
        yy += 74 * u
        # quick access
        tw = (cw - 3 * 6*u) / 4
        for i, lab in enumerate(["القبلة", "الزكاة", "المتشابهات", "الأدعية"]):
            bx = rx_ - (i + 1) * tw - i * 6*u
            p += [f'<rect x="{bx}" y="{yy}" width="{tw}" height="{38*u}" rx="{9*u}" fill="{sc["card"]}" stroke="{sc["border"]}"/>',
                  f'<rect x="{bx + tw/2 - 8*u}" y="{yy + 6*u}" width="{16*u}" height="{16*u}" rx="{5*u}" fill="{sc["tint"]}"/>',
                  f'<circle cx="{bx + tw/2}" cy="{yy + 14*u}" r="{3*u}" fill="{sc["pri"]}"/>',
                  _tx(bx + tw/2, yy + 31*u, lab, 5.2*u, sc["text"], 700, "middle")]
        p.append(_bar_nav(sx, sy, sw, sh, u, sc, 0))
    else:  # qibla
        mx = sx + sw / 2
        cy_ = yy + 118 * u
        R = 58 * u
        p += [_tx(mx, yy + 10*u, "اتجاه القبلة", 9.5*u, sc["text"], 800, "middle"),
              _tx(mx, yy + 40*u, "١٣٥°", 27*u, sc["pri"], 800, "middle"),
              _tx(mx, yy + 52*u, "جنوب شرق", 6*u, sc["muted"], 500, "middle"),
              f'<circle class="shine" cx="{mx}" cy="{cy_ - R}" r="{22*u}" fill="url(#brGlow)"/>',
              f'<circle cx="{mx}" cy="{cy_}" r="{R + 4*u}" fill="{sc["card"]}" stroke="{sc["gold"]}" stroke-width="{1.6*u}"/>']
        ticks = []
        for d in range(0, 360, 10):
            a = math.radians(d)
            long_ = d % 30 == 0
            r1 = R - (9 * u if long_ else 5 * u)
            ticks.append(f'<line x1="{mx + R*math.sin(a):.1f}" y1="{cy_ - R*math.cos(a):.1f}" x2="{mx + r1*math.sin(a):.1f}" y2="{cy_ - r1*math.cos(a):.1f}" '
                         f'stroke="{sc["gold"] if long_ else sc["muted"]}" stroke-width="{1.3*u if long_ else 0.7*u}" stroke-linecap="round" stroke-opacity="{1 if long_ else .6}"/>')
        for d, lab in [(0, "ش"), (90, "ق"), (180, "ج"), (270, "غ")]:
            a = math.radians(d)
            lx, ly = mx + (R - 20*u) * math.sin(a), cy_ - (R - 20*u) * math.cos(a)
            ticks.append(f'<g transform="rotate({d} {lx:.1f} {ly:.1f})">{_tx(lx, ly + 3.2*u, lab, 9*u, sc["pri"], 800, "middle")}</g>')
        p.append(f'<g class="spin" style="transform-origin:{mx:.1f}px {cy_:.1f}px">{"".join(ticks)}</g>')
        p += [f'<path d="M{mx} {cy_ - 40*u} L{mx - 5*u} {cy_} L{mx + 5*u} {cy_} Z" fill="{sc["gold"]}"/>',
              f'<path d="M{mx - 5*u} {cy_} L{mx + 5*u} {cy_} L{mx} {cy_ + 18*u} Z" fill="{sc["muted"]}" fill-opacity=".4"/>',
              f'<circle cx="{mx}" cy="{cy_}" r="{4.2*u}" fill="{sc["card"]}" stroke="{sc["gold"]}" stroke-width="{1.4*u}"/>',
              f'<rect x="{mx - 7*u}" y="{cy_ - R - 8*u}" width="{14*u}" height="{15*u}" rx="{2.4*u}" fill="#0B0F0D" stroke="#D4AF37" stroke-width="{.7*u}"/>',
              f'<rect x="{mx - 7*u}" y="{cy_ - R - 3.6*u}" width="{14*u}" height="{2.8*u}" fill="#D4AF37"/>']
        chip_y = cy_ + R + 14 * u
        p += [f'<rect x="{mx - 52*u}" y="{chip_y}" width="{104*u}" height="{16*u}" rx="{8*u}" fill="{sc["pri"]}" fill-opacity=".16"/>',
              _tx(mx + 6*u, chip_y + 10.6*u, "تم ضبط اتجاه القبلة", 6.4*u, sc["pri"], 800, "middle"),
              f'<path d="M{mx - 40*u} {chip_y + 8*u} l{2.4*u} {2.4*u} l{4.4*u} {-4.8*u}" fill="none" stroke="{sc["pri"]}" stroke-width="{1.4*u}" stroke-linecap="round" stroke-linejoin="round"/>',
              f'<rect x="{cx}" y="{chip_y + 22*u}" width="{cw}" height="{26*u}" rx="{9*u}" fill="{sc["card"]}" stroke="{sc["border"]}"/>',
              _tx(rx_ - 9*u, chip_y + 33*u, "المسافة إلى مكة المكرمة", 5.8*u, sc["muted"], 600),
              _tx(rx_ - 9*u, chip_y + 43*u, "١٬٢٧٠ كم", 9.5*u, sc["text"], 800)]
        p.append(_bar_nav(sx, sy, sw, sh, u, sc, 3))
    p.append("</g>")
    p.append(f'<rect x="{sx + sw/2 - 18*u}" y="{sy + 6*u}" width="{36*u}" height="{8*u}" rx="{4*u}" fill="#0A0C0B"/>')
    return "\n".join(p)


def albararah(t, mode):
    b = BR[mode]
    W, H = 1200, 560
    other = "dark" if mode == "light" else "light"
    chips = ["Flutter", "Cubit", "Retrofit", "GetIt", "go_router", "just_audio", "AR / EN", "Light & Dark"]
    xx, cy, chip_svg = 64, 462, []
    for c in chips:
        w = len(c) * 8.4 + 26
        if xx + w > 650:
            xx, cy = 64, cy + 40
        chip_svg.append(f'<rect x="{xx}" y="{cy}" width="{w}" height="30" rx="15" fill="{b["chip"]}" stroke="{b["border"]}"/>'
                        f'<text x="{xx + w/2}" y="{cy + 20}" text-anchor="middle" font-family="{FONT}" font-size="13.5" font-weight="600" fill="{b["text"]}">{escape(c)}</text>')
        xx += w + 8
    feats = [("#2E8B57", "Quran study suite", "Tafsir, word-by-word meanings, mutashabihat, audio."),
             ("#D4AF37", "Prayer & Qibla", "Adhan reminders, calculation methods, live compass."),
             ("#14B8A6", "Zakat & Hijri tools", "Live nisab, wealth + crop zakat, calendar converter.")]
    feat_svg = []
    for i, (col, title, desc) in enumerate(feats):
        fy = 292 + i * 56
        feat_svg.append(
            f'<g class="fadein" style="animation-delay:{.2 + i*.15}s">'
            f'<rect x="64" y="{fy}" width="38" height="38" rx="12" fill="{col}" fill-opacity=".16"/>'
            f'<path d="{_star(83, fy + 19, 10)}" fill="{col}"/>'
            f'<text x="118" y="{fy + 16}" font-family="{FONT}" font-size="18" font-weight="700" fill="{b["text"]}">{escape(title)}</text>'
            f'<text x="118" y="{fy + 36}" font-family="{FONT}" font-size="14.5" fill="{b["muted"]}">{escape(desc)}</text></g>')
    pat = "".join(f'<path d="{_star(40 + c*80 + (40 if r % 2 else 0), 30 + r*44, 20, .62)}" />' for r in range(14) for c in range(16))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Al-Bararah — featured project</title>
<desc id="d">Al-Bararah is an Arabic-first Flutter Islamic companion app: Quran with tafsir and word meanings, prayer times, Qibla compass, azkar, zakat calculator and Hijri calendar.</desc>
<style>
  .float {{ animation: float 6s ease-in-out infinite; }}
  .float2 {{ animation: float 7s ease-in-out -3s infinite; }}
  .fadein {{ animation: fadein .8s ease-out both; }}
  .shine {{ animation: shine 4s ease-in-out infinite; }}
  .spin {{ animation: spin 60s linear infinite; }}
  .grow {{ animation: grow 2.6s cubic-bezier(.2,.8,.2,1); transform-box: fill-box; transform-origin: right center; }}
  @keyframes float {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-12px); }} }}
  @keyframes fadein {{ from {{ transform: translateY(8px); }} to {{ transform: none; }} }}
  @keyframes shine {{ 0%,100% {{ opacity: .55; }} 50% {{ opacity: 1; }} }}
  @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
  @keyframes grow {{ from {{ transform: scaleX(.05); }} to {{ transform: scaleX(1); }} }}
  {REDUCED}
</style>
<defs>
  <linearGradient id="brHero" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B3D26"/><stop offset="1" stop-color="#1B6E47"/></linearGradient>
  <linearGradient id="brLogo" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0F5132"/><stop offset="1" stop-color="#1B6E47"/></linearGradient>
  <linearGradient id="brGold" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#C59B27"/><stop offset="1" stop-color="#F0D77A"/></linearGradient>
  <radialGradient id="brG1"><stop offset="0" stop-color="#2E8B57" stop-opacity="{b['glow']}"/><stop offset="1" stop-color="#2E8B57" stop-opacity="0"/></radialGradient>
  <radialGradient id="brG2"><stop offset="0" stop-color="#D4AF37" stop-opacity="{b['glow']}"/><stop offset="1" stop-color="#D4AF37" stop-opacity="0"/></radialGradient>
  <radialGradient id="brGlow"><stop offset="0" stop-color="#E2C25A" stop-opacity=".75"/><stop offset="1" stop-color="#E2C25A" stop-opacity="0"/></radialGradient>
  <filter id="shadow" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#000" flood-opacity=".30"/></filter>
</defs>
<rect width="{W}" height="{H}" rx="24" fill="{b['card']}" stroke="{b['border']}"/>
<clipPath id="clip"><rect width="{W}" height="{H}" rx="24"/></clipPath>
<g clip-path="url(#clip)">
  <g fill="none" stroke="{b['pat']}" stroke-opacity="{b['pat_o']}">{pat}</g>
  <circle class="shine" cx="930" cy="250" r="340" fill="url(#brG1)"/>
  <circle class="shine" cx="1160" cy="540" r="210" fill="url(#brG2)"/>
</g>
<g class="fadein">
  <rect x="64" y="50" width="232" height="28" rx="14" fill="url(#brGold)"/>
  <text x="180" y="69" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="800" fill="#1A1D1A" letter-spacing="1">NEW · FEATURED PROJECT</text>
  {_bar_logo(64, 100, 76, "#E2C25A")}
  <text x="160" y="148" font-family="{FONT}" font-size="48" font-weight="800" fill="{b['text']}" letter-spacing="-1">Al-Bararah</text>
  {_tx(646, 150, "البررة", 50, b['gold'], 700, "end", "'Aref Ruqaa', 'Amiri', 'Noto Naskh Arabic', 'Traditional Arabic', serif")}
  <text x="162" y="176" font-family="{FONT}" font-size="17" font-weight="600" fill="{b['goldtxt']}">One calm companion for daily worship.</text>
  <text x="64" y="224" font-family="{FONT}" font-size="17" fill="{b['muted']}">An Arabic-first Islamic app on a live REST API (33 endpoints),</text>
  <text x="64" y="246" font-family="{FONT}" font-size="17" fill="{b['muted']}">built with Cubit, full RTL, and light &amp; dark themes.</text>
</g>
{''.join(feat_svg)}
{''.join(chip_svg)}
<g class="float">{_bar_phone("phA", 698, 38, 228, BRS[mode], "home")}</g>
<g class="float2">{_bar_phone("phB", 950, 84, 228, BRS[other], "qibla")}</g>
</svg>"""


# --------------------------------------------------------------------- Skin Health spotlight
FONT_SK = "'Noto Sans Arabic', 'Cairo', 'Segoe UI', Tahoma, sans-serif"
SKIN_LOGO_B64 = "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"
SK = {
    "dark": dict(card="#17100C", border="#33231B", text="#F4ECE4", muted="#BBA999", gold="#D6A55C", goldtxt="#E3B877",
                 chip="#241811", glow="0.42", pat="#D6A55C", pat_o="0.06"),
    "light": dict(card="#FBF8F3", border="#E8DDD0", text="#2C1810", muted="#6E5B50", gold="#C4924A", goldtxt="#8A5A1A",
                  chip="#F0E6D8", glow="0.30", pat="#6B3427", pat_o="0.05"),
}
SKS = dict(screen="#FBF8F3", card="#FFFFFF", text="#2C1810", muted="#8A766B", border="#E2D8CF",
           brown="#6B3427", gold="#C4924A", nude="#F0EAE0", green="#4A7C59", red="#A63228")


def _sx(x, y, s, size, fill, weight=500, anchor="end", extra=""):
    if _AR_RE.search(s):
        s = "‫" + s + "‬"
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-family="{FONT_SK}" font-size="{size:.1f}" '
            f'font-weight="{weight}" fill="{fill}" {extra}>{escape(s)}</text>')


def _sk_nav(sx, sy, sw, sh, u, active):
    c = SKS
    ny = sy + sh - 30 * u
    out = [f'<rect x="{sx}" y="{ny}" width="{sw}" height="{30*u}" fill="{c["card"]}"/>',
           f'<rect x="{sx}" y="{ny}" width="{sw}" height="{0.6*u}" fill="{c["border"]}"/>']
    for i in range(5):
        nx = sx + sw - sw * (i + 0.5) / 5
        on = i == active
        if on:
            out.append(f'<rect x="{nx - 12*u}" y="{ny + 5*u}" width="{24*u}" height="{12*u}" rx="{6*u}" fill="{c["brown"]}" fill-opacity=".14"/>')
        out.append(f'<circle cx="{nx}" cy="{ny + 11*u}" r="{3*u}" fill="{c["brown"] if on else c["muted"]}"/>')
        out.append(f'<rect x="{nx - 7*u}" y="{ny + 20*u}" width="{14*u}" height="{2.4*u}" rx="{1.2*u}" fill="{c["muted"]}" fill-opacity=".5"/>')
    return "".join(out)


def _sk_phone(uid_, x, y, w, kind):
    c = SKS
    h = w * 2.05
    r = w * 0.14
    pad = w * 0.045
    sx, sy, sw, sh = x + pad, y + pad, w - 2 * pad, h - 2 * pad
    u = sw / 200
    cx, cw = sx + 12 * u, sw - 24 * u
    rx_ = cx + cw
    p = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#1A0E0A" filter="url(#shadow)"/>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="#C4924A" stroke-opacity=".35"/>',
         f'<clipPath id="{uid_}"><rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="{r - pad}"/></clipPath>',
         f'<g clip-path="url(#{uid_})"><rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="{c["screen"]}"/>']
    yy = sy + 24 * u
    if kind == "home":
        p += [f'<circle cx="{rx_ - 9*u}" cy="{yy + 8*u}" r="{9*u}" fill="#C49A88"/>',
              f'<circle cx="{rx_ - 9*u}" cy="{yy + 5.5*u}" r="{3.4*u}" fill="#fff" fill-opacity=".85"/>',
              f'<path d="M{rx_ - 15.5*u} {yy + 14*u} a{6.5*u} {5*u} 0 0 1 {13*u} 0z" fill="#fff" fill-opacity=".85"/>',
              _sx(rx_ - 24*u, yy + 6*u, "الرئيسية", 9.5*u, c["text"], 800),
              _sx(rx_ - 24*u, yy + 14*u, "جلستك القادمة في الانتظار", 5.4*u, c["muted"], 500),
              f'<circle cx="{cx + 8*u}" cy="{yy + 8*u}" r="{8*u}" fill="{c["card"]}" stroke="{c["border"]}"/>',
              f'<circle cx="{cx + 8*u}" cy="{yy + 8*u}" r="{2.4*u}" fill="{c["gold"]}"/>']
        yy += 26 * u
        # current treatment card (brown hero)
        p += [f'<rect x="{cx}" y="{yy}" width="{cw}" height="{70*u}" rx="{12*u}" fill="url(#skHero)"/>',
              f'<circle cx="{cx + 22*u}" cy="{yy + 10*u}" r="{34*u}" fill="#fff" fill-opacity=".05"/>',
              _sx(rx_ - 10*u, yy + 14*u, "العلاج الحالي", 6*u, "#EBD3AE", 600),
              _sx(rx_ - 10*u, yy + 28*u, "إزالة الشعر بالليزر", 10.5*u, "#FFFFFF", 800),
              _sx(rx_ - 10*u, yy + 40*u, "الجلسة القادمة: 17 سبتمبر — 05:30 م", 5.6*u, "#F4E4CC", 500),
              _sx(cx + 10*u, yy + 52*u, "٦٠٪", 6.4*u, "#F6D9A3", 800, "start"),
              _sx(rx_ - 10*u, yy + 52*u, "تقدّم العلاج", 5.6*u, "#F4E4CC", 600),
              f'<rect x="{cx + 10*u}" y="{yy + 57*u}" width="{cw - 20*u}" height="{4.2*u}" rx="{2.1*u}" fill="#fff" fill-opacity=".22"/>',
              f'<rect class="grow" x="{cx + 10*u + (cw - 20*u)*0.4}" y="{yy + 57*u}" width="{(cw - 20*u)*0.6}" height="{4.2*u}" rx="{2.1*u}" fill="#E8B96A"/>']
        yy += 80 * u
        # quick actions
        labs = ["إحجز موعداً", "الأطباء", "العلاجات", "النتائج"]
        tw = (cw - 3 * 6*u) / 4
        for i, lab in enumerate(labs):
            bx = rx_ - (i + 1) * tw - i * 6*u
            p += [f'<rect x="{bx}" y="{yy}" width="{tw}" height="{36*u}" rx="{9*u}" fill="{c["card"]}" stroke="{c["border"]}"/>',
                  f'<rect x="{bx + tw/2 - 8*u}" y="{yy + 6*u}" width="{16*u}" height="{15*u}" rx="{5*u}" fill="{c["nude"]}"/>',
                  f'<circle cx="{bx + tw/2}" cy="{yy + 13.5*u}" r="{3*u}" fill="{c["brown"] if i == 0 else c["gold"]}"/>',
                  _sx(bx + tw/2, yy + 30*u, lab, 4.8*u, c["text"], 700, "middle")]
        yy += 46 * u
        # doctors
        p += [_sx(rx_, yy + 6*u, "أطباؤنا المتميزون", 7.4*u, c["text"], 800),
              _sx(cx, yy + 6*u, "عرض الكل", 5.4*u, c["gold"], 700, "start")]
        yy += 12 * u
        dw = (cw - 6*u) / 2
        for i, (nm, rt) in enumerate([("الطبيبة", "٤.٩"), ("الطبيب", "٤.٨")]):
            bx = rx_ - (i + 1) * dw - i * 6*u
            p += [f'<rect x="{bx}" y="{yy}" width="{dw}" height="{52*u}" rx="{10*u}" fill="{c["card"]}" stroke="{c["border"]}"/>',
                  f'<circle cx="{bx + dw - 16*u}" cy="{yy + 17*u}" r="{9*u}" fill="#E8D9C4"/>',
                  f'<circle cx="{bx + dw - 16*u}" cy="{yy + 14.5*u}" r="{3.4*u}" fill="{c["brown"]}" fill-opacity=".55"/>',
                  f'<path d="M{bx + dw - 22.5*u} {yy + 24*u} a{6.5*u} {5*u} 0 0 1 {13*u} 0z" fill="{c["brown"]}" fill-opacity=".55"/>',
                  _sx(bx + dw - 30*u, yy + 14*u, nm, 5.8*u, c["text"], 800),
                  _sx(bx + dw - 30*u, yy + 22*u, "★ " + rt, 5.2*u, c["gold"], 800),
                  f'<rect x="{bx + 8*u}" y="{yy + 34*u}" width="{dw - 16*u}" height="{12*u}" rx="{6*u}" fill="{c["brown"]}"/>',
                  _sx(bx + dw/2, yy + 42*u, "إحجز معه", 5.4*u, "#FFFFFF", 700, "middle")]
        p.append(_sk_nav(sx, sy, sw, sh, u, 0))
    else:  # booking review
        p += [_sx(rx_, yy + 8*u, "مراجعة الحجز", 10*u, c["text"], 800),
              _sx(rx_, yy + 17*u, "راجعي التفاصيل قبل التأكيد", 5.4*u, c["muted"], 500)]
        # stepper
        yy += 30 * u
        for i in range(5):
            bx = rx_ - i * ((cw - 10*u) / 4) - 5*u
            done = True
            p.append(f'<circle cx="{bx}" cy="{yy}" r="{5*u}" fill="{c["brown"]}"/>')
            p.append(f'<path d="M{bx - 2.2*u} {yy} l{1.6*u} {1.6*u} l{2.8*u} {-3.2*u}" fill="none" stroke="#fff" stroke-width="{1.1*u}" stroke-linecap="round" stroke-linejoin="round"/>')
            if i < 4:
                p.append(f'<rect x="{bx - (cw - 10*u)/4 + 5*u}" y="{yy - 0.5*u}" width="{(cw - 10*u)/4 - 10*u}" height="{1*u}" fill="{c["brown"]}"/>')
        yy += 14 * u
        rows = [("الخدمة", "إزالة الشعر بالليزر"), ("الطبيب", "الطبيبة"), ("الفرع", "الرياض — العليا"),
                ("التاريخ", "الخميس، 17 سبتمبر"), ("الوقت", "05:30 م")]
        p.append(f'<rect x="{cx}" y="{yy}" width="{cw}" height="{len(rows)*24*u + 8*u}" rx="{12*u}" fill="{c["card"]}" stroke="{c["border"]}"/>')
        for i, (k, v) in enumerate(rows):
            ry = yy + 8*u + i * 24*u
            p += [f'<rect x="{rx_ - 22*u}" y="{ry + 2*u}" width="{14*u}" height="{14*u}" rx="{5*u}" fill="{c["nude"]}"/>',
                  f'<circle cx="{rx_ - 15*u}" cy="{ry + 9*u}" r="{2.6*u}" fill="{c["gold"]}"/>',
                  _sx(rx_ - 28*u, ry + 7*u, k, 5*u, c["muted"], 600),
                  _sx(rx_ - 28*u, ry + 15*u, v, 6.6*u, c["text"], 800),
                  f'<text x="{cx + 10*u}" y="{ry + 12*u}" font-family="{FONT_SK}" font-size="{5*u}" font-weight="700" fill="{c["gold"]}">{escape(chr(0x202b) + "تعديل" + chr(0x202c))}</text>']
            if i < len(rows) - 1:
                p.append(f'<rect x="{cx + 10*u}" y="{ry + 20.5*u}" width="{cw - 20*u}" height="{0.6*u}" fill="{c["border"]}"/>')
        yy += len(rows) * 24*u + 18*u
        p += [f'<rect x="{cx}" y="{yy}" width="{cw}" height="{22*u}" rx="{11*u}" fill="{c["brown"]}"/>',
              _sx(cx + cw/2, yy + 14*u, "تأكيد الحجز", 7.4*u, "#FFFFFF", 800, "middle"),
              f'<rect x="{cx}" y="{yy + 28*u}" width="{cw}" height="{18*u}" rx="{9*u}" fill="none" stroke="{c["border"]}"/>',
              _sx(cx + cw/2, yy + 40*u, "تعديل الموعد", 6.2*u, c["muted"], 700, "middle")]
        p.append(_sk_nav(sx, sy, sw, sh, u, 1))
    p.append("</g>")
    p.append(f'<rect x="{sx + sw/2 - 18*u}" y="{sy + 6*u}" width="{36*u}" height="{8*u}" rx="{4*u}" fill="#1A0E0A"/>')
    return "\n".join(p)


def skinhealth(t, mode):
    b = SK[mode]
    W, H = 1200, 560
    chips = ["Flutter", "Cubit", "Dio", "go_router", "ScreenUtil", "Lottie", "RTL Arabic", "16 tests"]
    xx, cy, chip_svg = 64, 462, []
    for cname in chips:
        w = len(cname) * 8.4 + 26
        if xx + w > 650:
            xx, cy = 64, cy + 40
        chip_svg.append(f'<rect x="{xx}" y="{cy}" width="{w}" height="30" rx="15" fill="{b["chip"]}" stroke="{b["border"]}"/>'
                        f'<text x="{xx + w/2}" y="{cy + 20}" text-anchor="middle" font-family="{FONT}" font-size="13.5" font-weight="600" fill="{b["text"]}">{escape(cname)}</text>')
        xx += w + 8
    feats = [("#C4924A", "Guided booking", "Service, doctor, branch, date and time, then review."),
             ("#A63228", "Treatments & results", "Progress tracking, before / after and care guides."),
             ("#4A7C59", "Secure account", "Register, OTP and password reset on a live REST API.")]
    feat_svg = []
    for i, (col, title, desc) in enumerate(feats):
        fy = 292 + i * 56
        feat_svg.append(
            f'<g class="fadein" style="animation-delay:{.2 + i*.15}s">'
            f'<rect x="64" y="{fy}" width="38" height="38" rx="12" fill="{col}" fill-opacity=".16"/>'
            f'<circle cx="83" cy="{fy + 19}" r="7" fill="{col}"/><circle cx="83" cy="{fy + 19}" r="2.6" fill="{b["card"]}"/>'
            f'<text x="118" y="{fy + 16}" font-family="{FONT}" font-size="18" font-weight="700" fill="{b["text"]}">{escape(title)}</text>'
            f'<text x="118" y="{fy + 36}" font-family="{FONT}" font-size="14.5" fill="{b["muted"]}">{escape(desc)}</text></g>')
    dots = "".join(f'<circle cx="{30 + c_*60 + (30 if r % 2 else 0)}" cy="{26 + r*52}" r="2.2"/>' for r in range(11) for c_ in range(21))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Skin Health — featured project</title>
<desc id="d">Skin Health is an Arabic-first Flutter app for a dermatology clinic: guided booking, treatment progress, before and after results, care guides and a secure account flow.</desc>
<style>
  .float {{ animation: float 6s ease-in-out infinite; }}
  .float2 {{ animation: float 7s ease-in-out -3s infinite; }}
  .fadein {{ animation: fadein .8s ease-out both; }}
  .shine {{ animation: shine 4s ease-in-out infinite; }}
  .grow {{ animation: grow 2.6s cubic-bezier(.2,.8,.2,1); transform-box: fill-box; transform-origin: right center; }}
  @keyframes float {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-12px); }} }}
  @keyframes fadein {{ from {{ transform: translateY(8px); }} to {{ transform: none; }} }}
  @keyframes shine {{ 0%,100% {{ opacity: .55; }} 50% {{ opacity: 1; }} }}
  @keyframes grow {{ from {{ transform: scaleX(.05); }} to {{ transform: scaleX(1); }} }}
  {REDUCED}
</style>
<defs>
  <linearGradient id="skHero" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8A4A36"/><stop offset="1" stop-color="#5A2A1F"/></linearGradient>
  <linearGradient id="skGold" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#C4924A"/><stop offset="1" stop-color="#EBC98A"/></linearGradient>
  <radialGradient id="skG1"><stop offset="0" stop-color="#C4924A" stop-opacity="{b['glow']}"/><stop offset="1" stop-color="#C4924A" stop-opacity="0"/></radialGradient>
  <radialGradient id="skG2"><stop offset="0" stop-color="#A63228" stop-opacity="{b['glow']}"/><stop offset="1" stop-color="#A63228" stop-opacity="0"/></radialGradient>
  <filter id="shadow" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#000" flood-opacity=".30"/></filter>
</defs>
<rect width="{W}" height="{H}" rx="24" fill="{b['card']}" stroke="{b['border']}"/>
<clipPath id="clip"><rect width="{W}" height="{H}" rx="24"/></clipPath>
<g clip-path="url(#clip)">
  <g fill="{b['pat']}" fill-opacity="{b['pat_o']}">{dots}</g>
  <circle class="shine" cx="930" cy="250" r="340" fill="url(#skG1)"/>
  <circle class="shine" cx="1160" cy="540" r="210" fill="url(#skG2)"/>
</g>
<g class="fadein">
  <rect x="64" y="50" width="214" height="28" rx="14" fill="url(#skGold)"/>
  <text x="171" y="69" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="800" fill="#2C1810" letter-spacing="1">FEATURED · CLINIC APP</text>
  <rect x="64" y="100" width="76" height="76" rx="20" fill="#FBF8F3" stroke="#E2D8CF"/>
  <image x="70" y="106" width="64" height="64" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{SKIN_LOGO_B64}" xlink:href="data:image/png;base64,{SKIN_LOGO_B64}"/>
  <text x="160" y="148" font-family="{FONT}" font-size="48" font-weight="800" fill="{b['text']}" letter-spacing="-1">Skin Health</text>
  <text x="162" y="176" font-family="{FONT}" font-size="17" font-weight="600" fill="{b['goldtxt']}">Clinic care, from booking to results.</text>
  <text x="64" y="224" font-family="{FONT}" font-size="17" fill="{b['muted']}">An Arabic-first dermatology clinic app, designed end to end:</text>
  <text x="64" y="246" font-family="{FONT}" font-size="17" fill="{b['muted']}">booking flow, treatment tracking, RTL and adaptive sizing.</text>
</g>
{''.join(feat_svg)}
{''.join(chip_svg)}
<g class="float">{_sk_phone("skA", 698, 38, 228, "home")}</g>
<g class="float2">{_sk_phone("skB", 950, 84, 228, "book")}</g>
</svg>"""


# --------------------------------------------------------------------- footer / divider
def footer(t):
    W, H = 1200, 120
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Thanks for visiting">
<style>
  .w1 {{ animation: wave 10s linear infinite; }} .w2 {{ animation: wave 14s linear infinite reverse; }}
  @keyframes wave {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-600px); }} }}
  {REDUCED}
</style>
{defs(t)}
<g opacity=".9">
  <path class="w1" d="M0 70 Q150 30 300 70 T600 70 T900 70 T1200 70 T1500 70 T1800 70 V120 H0 Z" fill="url(#acc)" fill-opacity=".35"/>
  <path class="w2" d="M0 85 Q150 55 300 85 T600 85 T900 85 T1200 85 T1500 85 T1800 85 V120 H0 Z" fill="url(#acc)" fill-opacity=".55"/>
</g>
<text x="600" y="40" text-anchor="middle" font-family="{FONT}" font-size="16" fill="{t['muted']}">Thanks for stopping by — let's build something great.</text>
</svg>"""


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for mode, t in THEMES.items():
        files = {
            f"header-{mode}.svg": header(t, "Abdelrahman"),
            f"stride-{mode}.svg": spotlight(t),
            f"albararah-{mode}.svg": albararah(t, mode),
            f"skinhealth-{mode}.svg": skinhealth(t, mode),
            f"footer-{mode}.svg": footer(t),
        }
        for p in PROJECTS:
            files[f"card-{p[0]}-{mode}.svg"] = card(t, *p)
        for name, svg in files.items():
            with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
                f.write(svg)
    print("ok", sorted(os.listdir(OUT)))
