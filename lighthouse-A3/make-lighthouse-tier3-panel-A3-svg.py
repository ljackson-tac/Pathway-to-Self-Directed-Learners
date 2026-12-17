"""Build the Tier 3 panel (Lighthouse version) as an A3 landscape SVG (page 2).
Same content as lighthouse-A3-v2/make-lighthouse-tier3-panel-A3-svg.py, plus a small lighthouse locator with Tier 3 highlighted."""
import textwrap
from xml.sax.saxutils import escape as esc

W, H = 1587, 1123  # A3 landscape at 96 px/in
FONT = "Arial, Helvetica, sans-serif"
INK, MUT = "#111827", "#4B5563"
BLUE, AMBER_D = "#1E3A8A", "#B45309"

COLS = [
  dict(id="foundational", head="FOUNDATIONAL", sub="Required in every lesson, in every classroom",
       head_color=BLUE, fill="#EFF6FF", border="#2563EB", chip=BLUE, items=[
    ("2B", "Course objectives are clear and achievable."),
    ("2B", "Teacher is prepared with materials; students are expected to come prepared."),
    ("2B", "Students know the academic and behavioral expectations."),
    ("2B", "A comfortable climate where students feel motivated to learn."),
    ("2B", "Curiosity and creativity are encouraged."),
    ("2B", "Respectful, open communication is modeled and encouraged."),
    ("2B", "Mistakes are treated as chances to learn."),
    ("3A", "Instructions are clear, short and pitched to students' level."),
    ("3A", "The learning objective is shared in every activity."),
    ("3A", "Academic language, active listening, respectful verbal and nonverbal cues."),
    ("3A", "Regular, supportive e-mail contact about the course (outside the lesson)."),
  ]),
  dict(id="overlap", head="OVERLAP", sub="The WHAT is Foundational · the HOW is Responsive",
       head_color=AMBER_D, fill="url(#stripes2)", border=AMBER_D, chip=AMBER_D, items=[
    ("DOK", "Every lesson names the target level of its final task. Which DOK / Bloom's level fits is the teacher's call."),
    ("3A", "Students see what success looks like. The teacher chooses the model: worked example, exemplar or demonstration."),
    ("3A", "Every lesson checks whether learning took place. The method comes from the Tier 5 repertoire."),
  ], footer="Observers look for the WHAT in every lesson and judge the HOW by its fit."),
  dict(id="responsive", head="RESPONSIVE", sub="Used when the lesson calls for it",
       head_color=AMBER_D, fill="#FEF3C7", border="#F59E0B", chip=AMBER_D, items=[
    ("2B", "Teaches learning methods (graphic organizers, note-taking). Which method, and when, depends on the lesson. Leads up to Tier 7: students choosing their own strategies."),
    ("2B", "Showcases student work and encourages peer-to-peer sharing. Leads up to Tier 6: collaboration."),
  ]),
]

out = []
def add(s): out.append(s)
def text(x, y, s, size, fill=INK, weight="normal", anchor="start", extra=""):
    add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}" {extra}>{esc(s)}</text>')

add(f'<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="297mm" viewBox="0 0 {W} {H}">')
add('<defs><pattern id="stripes2" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
    '<rect width="16" height="16" fill="#FFFFFF"/><rect width="6" height="16" fill="#FEF3C7"/></pattern></defs>')
add(f'<rect id="background" width="{W}" height="{H}" fill="#FFFFFF"/>')

text(50, 82, "Tier 3 · Clarity & High Expectations: where Foundational meets Responsive", 34, INK, "bold", extra='id="title"')
text(50, 120, "Every Tier 3 indicator in TAC's PDP Appraisal Categories (2B Creating a Learning Culture · "
     "3A Communication with Students), sorted by whether it belongs in every lesson.", 16, MUT)

GAP, X0, TOPY, BOT = 30, 50, 160, 975
CW = (W - 2 * X0 - 2 * GAP) / 3
for i, c in enumerate(COLS):
    x = X0 + i * (CW + GAP)
    add(f'<g id="{c["id"]}">')
    add(f'<rect x="{x:.1f}" y="{TOPY}" width="{CW:.1f}" height="{BOT - TOPY}" rx="14" fill="{c["fill"]}" '
        f'stroke="{c["border"]}" stroke-width="3"/>')
    text(x + 26, TOPY + 48, c["head"], 26, c["head_color"], "bold")
    text(x + 26, TOPY + 76, c["sub"], 16, INK, "bold")
    y = TOPY + 120
    for code, item in c["items"]:
        lines = textwrap.wrap(item, 42)
        cw = 46 if code == "DOK" else 38
        add(f'<rect x="{x + 26:.1f}" y="{y - 17}" width="{cw}" height="24" rx="5" fill="{c["chip"]}"/>')
        text(x + 26 + cw / 2, y, code, 13, "#FFFFFF", "bold", "middle")
        for k, line in enumerate(lines):
            text(x + 26 + cw + 14, y + k * 22, line, 17, INK)
        y += len(lines) * 22 + 16
    if c.get("footer"):
        fy = BOT - 70
        add(f'<line x1="{x + 26:.1f}" y1="{fy}" x2="{x + CW - 26:.1f}" y2="{fy}" stroke="{AMBER_D}" stroke-width="1.5"/>')
        for k, line in enumerate(textwrap.wrap(c["footer"], 48)):
            text(x + 26, fy + 26 + k * 21, line, 16, AMBER_D, "bold")
    add('</g>')

add('<g id="rule-of-thumb">')
text(50, 1025, "Rule of thumb:", 19, AMBER_D, "bold")
text(198, 1025, "if an observer should see it in any lesson, it is Foundational. If it is required but can take many forms, it is Overlap.", 19, INK)
text(50, 1053, "If a good lesson could leave it out, it is Responsive.", 19, INK)
add('</g>')

# Locator: small lighthouse, Tier 3 band highlighted
LX, LB, BH = 1488, 140, 13            # centre x, tower bottom y, band height
def hw(y): return 15 + (y - (LB - 6 * BH)) / (6 * BH) * 11
add('<g id="locator">')
for k in range(6):                     # k = 0 is Tier 1 (bottom)
    yb = LB - k * BH; yt = yb - BH + 1.5
    fill = "#E30A17" if k == 2 else "#E5E7EB"
    add(f'<polygon points="{LX - hw(yt):.1f},{yt:.1f} {LX + hw(yt):.1f},{yt:.1f} {LX + hw(yb):.1f},{yb:.1f} {LX - hw(yb):.1f},{yb:.1f}" fill="{fill}"/>')
top = LB - 6 * BH
add(f'<rect x="{LX - 21}" y="{top - 3}" width="42" height="4" fill="#1E293B"/>')
add(f'<rect x="{LX - 12}" y="{top - 20}" width="24" height="17" fill="#FACC15" stroke="#1E293B" stroke-width="2"/>')
add(f'<polygon points="{LX - 17},{top - 20} {LX + 17},{top - 20} {LX},{top - 34}" fill="#1E293B"/>')
add(f'<polygon points="{LX - 38},{LB + 8} {LX - 30},{LB} {LX + 30},{LB} {LX + 38},{LB + 8}" fill="#1E293B"/>')
add('</g>')
text(LX - 42, LB - 2 * BH - 3, "Tier 3", 15, "#E30A17", "bold", "end")
text(W - 50, H - 28, "Source: TAC PDP Appraisal Categories, updated 20 Nov 2023", 12, MUT, "normal", "end")
add('</svg>')
open("lighthouse-A3-tier3-panel.svg", "w").write("\n".join(out))
print("ok")
