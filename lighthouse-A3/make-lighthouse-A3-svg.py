"""Build the Lighthouse as an A3 landscape SVG with live text, white background, vivid colors.
Adapted from the original A3 figure script: same tiers, columns and text;
Tiers 1-6 form the striped tower, Tier 7 is the lantern room, the base is the rock."""
from xml.sax.saxutils import escape as esc

W, H = 1587, 1123  # A3 landscape at 96 px/in (420 x 297 mm)
FONT = "Arial, Helvetica, sans-serif"
INK, MUT, TEAL = "#111827", "#4B5563", "#0F766E"

# bottom-to-top palette is listed top-to-bottom here (Tier 7 first)
TIERS = [
  dict(n=7, name=["Self-Directed", "Learners"], sub="Student-owned", fill="#FACC15", txt=INK,
       code="PDP 3C · 3D (partial)", pdp=["Reflection time and rubrics only.", "Beyond the floor."], beyond=True,
       dok="DOK 4 · Extended Thinking", desc=["Investigation and synthesis over time."], bloom="Bloom's: Evaluate · Create"),
  dict(n=6, name=["Student Voice, Choice", "& Collaboration"], sub="Shared ownership", fill="#F59E0B", txt=INK,
       code="PDP 3B · 3C", pdp=["Questioning & Discussion", "Leading Students to Learning"],
       dok="DOK 3 · Strategic Thinking", desc=["Reasoning with evidence; more than", "one answer."], bloom="Bloom's: Analyze · Evaluate"),
  dict(n=5, name=["Formative Assessment", "& Feedback"], sub="Checks at every level", fill="#15803D", txt="#FFFFFF",
       code="PDP 3D · 3E", pdp=["Formative Assessment", "Flexibility & Sensitivity"],
       dok="DOK 1 → 3", desc=["Each check matches the lesson's target."], bloom="Bloom's: Understand · Apply · Analyze"),
  dict(n=4, name=["Active, Explicit", "Instruction"], sub="Teacher-led → guided", fill="#0F766E", txt="#FFFFFF",
       code="PDP 3A · 3C · 1A", pdp=["Communication · Leading to Learning", "Content & Pedagogy"],
       dok="DOK 1–2 · Recall & Skills", desc=["Fluency before strategy."], bloom="Bloom's: Remember · Understand · Apply"),
  dict(n=3, name=["Clarity & High", "Expectations"], sub="Set the target", fill="#0369A1", txt="#FFFFFF",
       code="PDP 2B · 3A", pdp=["Creating a Learning Culture", "Communication with Students"],
       dok="Set the target DOK", desc=["For the lesson's final task."], bloom="Bloom's: name the target level"),
  dict(n=2, name=["Relationships &", "a Safe Climate"], sub="Condition for risk", fill="#2563EB", txt="#FFFFFF",
       code="PDP 2A · 1B", pdp=["Respectful & Harmonious Environment", "Getting to Know the Student"],
       dok="Essential for DOK 3–4", desc=["Open tasks need it to be safe to be", "wrong."], bloom="Enables every level"),
  dict(n=1, name=["Routines &", "Procedures"], sub="Condition for focus", fill="#1E3A8A", txt="#FFFFFF",
       code="PDP 2C · 2D · 2E", pdp=["Routines & Procedures · Behavior", "Organizing the Learning Environment"],
       dok="Frees time for complexity", desc=["Routines free working memory for", "thinking."], bloom="Enables every level"),
]

TOP, ROW, GAP = 250, 100, 6            # tier block geometry
CX = 665                               # lighthouse center
W_TOP, W_BOT = 300, 470                # shaft width at Tier 7 top and Tier 1 bottom
Y_END = TOP + 7 * ROW + 6 * GAP
def width_at(y): return W_TOP + (y - TOP) / (Y_END - TOP) * (W_BOT - W_TOP)
def ty(i): return TOP + i * (ROW + GAP)

out = []
def add(s): out.append(s)
def text(x, y, s, size, fill=INK, weight="normal", anchor="start", extra=""):
    add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}" {extra}>{esc(s)}</text>')

add(f'<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="297mm" viewBox="0 0 {W} {H}">')
add('<defs>'
    '<linearGradient id="arrowGrad" x1="0" y1="1" x2="0" y2="0">'
    '<stop offset="0" stop-color="#1E3A8A"/><stop offset="0.35" stop-color="#0369A1"/>'
    '<stop offset="0.65" stop-color="#15803D"/><stop offset="1" stop-color="#F59E0B"/></linearGradient>'
    '<pattern id="stripes" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
    '<rect width="14" height="14" fill="#FEF3C7"/><rect width="7" height="14" fill="#F59E0B"/></pattern>'
    '</defs>')
add(f'<rect id="background" width="{W}" height="{H}" fill="#FFFFFF"/>')

# Title and column headers
text(50, 82, "The Lighthouse: the PDP floor on the left, the path to self-direction on the right", 34, INK, "bold", extra='id="title"')
text(50, 114, "The light is the students' own: they learn to steer by it.", 18, MUT, extra='id="subtitle"')
text(50, 150, "Danielson domain · TAC PDP floor", 16, MUT, "bold")
text(905, 150, "Thinking: Webb's DOK · Bloom's", 16, MUT, "bold")
text(1336, 150, "Student dependence", 16, MUT, "bold")

LANTERN_W = 270                          # Tier 7 lantern room width
L0 = ty(0)
# Light beams (behind everything else on the lighthouse)
by = L0 + ROW / 2
add(f'<g id="beams" opacity="0.45">'
    f'<polygon points="{CX - LANTERN_W/2},{by - 14} 446,{by - 62} 446,{by + 62} {CX - LANTERN_W/2},{by + 14}" fill="#FDE047"/>'
    f'<polygon points="{CX + LANTERN_W/2},{by - 14} 890,{by - 62} 890,{by + 62} {CX + LANTERN_W/2},{by + 14}" fill="#FDE047"/></g>')

# Roof (cap over the lantern room) and finial
add(f'<g id="roof"><polygon points="{CX - LANTERN_W/2 - 18},{L0} {CX + LANTERN_W/2 + 18},{L0} {CX},{L0 - 72}" fill="#1E293B"/>'
    f'<rect x="{CX - 4}" y="{L0 - 92}" width="8" height="24" fill="#1E293B"/>'
    f'<circle cx="{CX}" cy="{L0 - 96}" r="8" fill="#1E293B"/></g>')

for i, t in enumerate(TIERS):
    y0 = ty(i); y1 = y0 + ROW
    wt, wb = width_at(y0), width_at(y1)
    add(f'<g id="tier{t["n"]}">')
    if t["n"] == 7:   # lantern room: glass panels with frame
        lx = CX - LANTERN_W / 2
        add(f'<rect x="{lx}" y="{y0}" width="{LANTERN_W}" height="{ROW}" fill="{t["fill"]}" stroke="#1E293B" stroke-width="5"/>')
        for k in (1, 3):   # no centre bar: it would cross the tier text
            mx = lx + k * LANTERN_W / 4
            add(f'<line x1="{mx}" y1="{y0}" x2="{mx}" y2="{y0 + 12}" stroke="#1E293B" stroke-width="4"/>'
                f'<line x1="{mx}" y1="{y1 - 12}" x2="{mx}" y2="{y1}" stroke="#1E293B" stroke-width="4"/>')
    else:
        add(f'<polygon points="{CX - wt/2:.1f},{y0} {CX + wt/2:.1f},{y0} {CX + wb/2:.1f},{y1} {CX - wb/2:.1f},{y1}" fill="{t["fill"]}"/>')
    text(CX, y0 + 22, f'TIER {t["n"]}', 13, t["txt"], "bold", "middle", 'letter-spacing="1"')
    text(CX, y0 + 46, t["name"][0], 21, t["txt"], "bold", "middle")
    text(CX, y0 + 69, t["name"][1], 21, t["txt"], "bold", "middle")
    text(CX, y0 + 90, t["sub"], 15, t["txt"], "normal", "middle")
    add('</g>')

    # PDP column (right-aligned at x=470)
    add(f'<g id="pdp{t["n"]}">')
    code_fill = "#B45309" if t.get("beyond") else INK
    text(422, y0 + 32, t["code"], 20, code_fill, "bold", "end")
    for k, line in enumerate(t["pdp"]):
        text(422, y0 + 56 + k * 21, line, 15.5, MUT, "normal", "end")
    if t.get("beyond"):
        add(f'<line x1="432" y1="{y0 + 14}" x2="432" y2="{y0 + 86}" stroke="#B45309" stroke-width="3" stroke-dasharray="5 5"/>')
    else:
        add(f'<line x1="432" y1="{y0 + 14}" x2="432" y2="{y0 + 86}" stroke="#D1D5DB" stroke-width="2"/>')
    add('</g>')

    # Thinking column
    add(f'<g id="dok{t["n"]}">')
    add(f'<line x1="905" y1="{y0 + 12}" x2="905" y2="{y0 + 88}" stroke="#D1D5DB" stroke-width="2"/>')
    text(918, y0 + 30, t["dok"], 19, INK, "bold")
    for k, line in enumerate(t["desc"]):
        text(918, y0 + 52 + k * 20, line, 15.5, MUT)
    text(918, y0 + 52 + len(t["desc"]) * 20 + 2, t["bloom"], 15, TEAL, "bold")
    add('</g>')

# Gallery (walkway and railing between lantern room and tower)
gy = ty(0) + ROW
gw = width_at(ty(1)) + 56
add(f'<g id="gallery"><rect x="{CX - gw/2}" y="{gy - 1}" width="{gw}" height="9" fill="#1E293B"/></g>')

# Base: the rock the lighthouse stands on
r0, r1 = Y_END + 8, Y_END + 92
add(f'<g id="base"><polygon points="{CX - 300},{r1} {CX - 272},{r0 + 26} {CX - 238},{r0} {CX + 238},{r0} '
    f'{CX + 272},{r0 + 26} {CX + 300},{r1}" fill="#1E293B"/>')
wy = r1 + 10
waves = " ".join(f"Q{x + 15},{wy - 7} {x + 30},{wy} T{x + 60},{wy}" for x in range(CX - 330, CX + 330, 60))
add(f'<path d="M{CX - 330},{wy} {waves}" fill="none" stroke="#93C5FD" stroke-width="3" stroke-linecap="round"/>')
text(CX, Y_END + 44, "Domain 1 · Planning & Preparation", 18, "#FDE047", "bold", "middle")
text(CX, Y_END + 74, "Domain 4 · Professional Responsibilities", 18, "#FDE047", "bold", "middle")
add('</g>')

# Domain brackets
def bracket(x, ya, yb, color, label, gid):
    add(f'<g id="{gid}"><path d="M{x + 26},{ya} H{x + 10} Q{x},{ya} {x},{ya + 10} V{yb - 10} Q{x},{yb} {x + 10},{yb} H{x + 26}" '
        f'fill="none" stroke="{color}" stroke-width="4" stroke-linecap="round"/>')
    my = (ya + yb) / 2
    mh = len(label) * 7.6 + 14
    add(f'<rect x="{x - 12}" y="{my - mh/2}" width="24" height="{mh}" fill="#FFFFFF"/>')
    text(x, my, label, 14, color, "bold", "middle", f'transform="rotate(-90 {x} {my})" dominant-baseline="central"')
    add('</g>')
bracket(58, ty(0) + 8, ty(4) + ROW - 8, TEAL, "Domain 3 · Instruction", "domain3")
bracket(100, ty(4) + 8, ty(6) + ROW - 8, "#1E3A8A", "Domain 2 · Classroom Environment", "domain2")

# Vertical band: Responsive / Overlap / Foundational
bx, bw = 1232, 44
def band(ya, yb, fill, label, color, gid, stroke=None, size=15):
    s = f' stroke="{stroke}" stroke-width="3"' if stroke else ""
    add(f'<g id="{gid}"><rect x="{bx}" y="{ya}" width="{bw}" height="{yb - ya}" rx="8" fill="{fill}"{s}/>')
    cx, cy = bx + bw / 2, (ya + yb) / 2
    if label:
        text(cx, cy, label, size, color, "bold", "middle", f'transform="rotate(-90 {cx} {cy})" dominant-baseline="central"')
    add('</g>')
band(ty(0), ty(3) + ROW, "#F59E0B", "Responsive · 3E · teacher's choice", INK, "band-responsive")
band(ty(4) + 2, ty(4) + ROW - 2, "url(#stripes)", None, INK, "band-overlap", stroke="#B45309")
ocx, ocy = bx + bw / 2, ty(4) + ROW / 2
add(f'<rect x="{ocx - 11}" y="{ocy - 36}" width="22" height="72" rx="4" fill="#FFFFFF"/>')
text(ocx, ocy, "Overlap", 14, INK, "bold", "middle", f'transform="rotate(-90 {ocx} {ocy})" dominant-baseline="central" id="overlap-label"')
band(ty(5), ty(6) + ROW, "#1E3A8A", "Foundational · every classroom", "#FFFFFF", "band-foundational", size=12.5)

# Student-dependence arrow
ax = 1308
add(f'<g id="arrow"><rect x="{ax - 8}" y="200" width="16" height="{ty(6) + ROW - 200}" rx="8" fill="url(#arrowGrad)"/>'
    f'<polygon points="{ax},150 {ax - 24},205 {ax + 24},205" fill="#F59E0B"/></g>')

# Student-dependence stages
stages = [(ty(0) + 10, "Student-owned", ["Students set goals,", "choose strategies and", "judge their own progress."]),
          (ty(1) + 10, "Shared ownership", ["Students reason with", "peers and make real", "choices."]),
          (ty(2) + 60, "Guided", ["Students practise with", "support; feedback shows", "them the next step."]),
          (ty(5) + 10, "Teacher-directed", ["Students depend on the", "teacher's routines,", "climate and clear targets."])]
for k, (y, h, lines) in enumerate(stages):
    add(f'<g id="stage{k + 1}"><line x1="1340" y1="{y}" x2="1340" y2="{y + 82}" stroke="#D1D5DB" stroke-width="2"/>')
    text(1352, y + 18, h, 18, INK, "bold")
    for j, line in enumerate(lines):
        text(1352, y + 40 + j * 20, line, 15, MUT)
    add('</g>')

text(W - 50, H - 28, "Source: TAC PDP Appraisal Categories, updated 20 Nov 2023", 12, MUT, "normal", "end")
add('</svg>')
open("lighthouse-A3-landscape.svg", "w").write("\n".join(out))
print("ok")
