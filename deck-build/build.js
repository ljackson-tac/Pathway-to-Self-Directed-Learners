// Builds the Session 1 faculty deck (Lighthouse version) as a .pptx for upload to Google Slides.
// Run: python3 make_notes.py && NODE_PATH=<dir with pptxgenjs> node build.js
const pptxgen = require("pptxgenjs");
const notes = require("./notes.json");
const pres = new pptxgen();
pres.layout = "LAYOUT_16x9"; // 10 x 5.625 in
pres.title = "Building the Bridges: From the PDP Floor to Self-Directed Learners";

const NAVY = "0F2346", TEAL = "126E82", GOLD = "F4BE2E", BG = "FFFFFF", INK = "1B2433",
  MUT = "5A6678", TINT_N = "E3EAF4", TINT_G = "FBF0CF", TINT_T = "DDEFF1", CARD = "F1F4F8", WHITE = "FFFFFF";
const F = "Arial";
const IMG = { lighthouse: 1700 / 1106, tier3panel: 1700 / 1047 };
let n = 0;

function slide(dark) {
  const s = pres.addSlide();
  s.background = { color: dark ? NAVY : BG };
  s.addNotes(notes[n++]);
  return s;
}
function title(s, t, dark, size) {
  s.addText(t, { x: 0.5, y: 0.3, w: 9, h: 0.75, fontFace: F, fontSize: size || 28, bold: true,
    color: dark ? WHITE : NAVY, valign: "middle", margin: 0, isTextBox: true });
}
function text(s, t, o) {
  s.addText(t, Object.assign({ fontFace: F, fontSize: 16, color: INK, margin: 0, valign: "top", isTextBox: true }, o));
}
function card(s, x, y, w, h, fill, t, o) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, fill: { color: fill }, line: { type: "none" }, rectRadius: 0.08 });
  if (t) text(s, t, Object.assign({ x: x + 0.18, y: y + 0.14, w: w - 0.36, h: h - 0.28 }, o));
}
function img(s, name, x, y, w) {
  const r = name === "tier3panel" ? IMG.tier3panel : IMG.lighthouse;
  s.addImage({ path: name + ".jpg", x, y, w, h: w / r });
  return w / r;
}
function circ(s, x, y, d, label, fill, color) {
  s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: fill }, line: { type: "none" } });
  text(s, label, { x, y, w: d, h: d, align: "center", valign: "middle", bold: true, fontSize: 16, color });
}

// 1 Welcome: title on top, full Lighthouse below
let s = slide(true);
text(s, "Building the Bridges", { x: 0.5, y: 0.3, w: 9, h: 0.6, fontSize: 30, bold: true, color: WHITE, valign: "middle" });
text(s, "From the PDP Floor to Self-Directed Learners  ·  HQTL PD Session 1 of 6  ·  December", { x: 0.5, y: 0.92, w: 9, h: 0.35, fontSize: 15, color: "C9D5E6" });
img(s, "lighthouse", 1.97, 1.45, 6.06);

// 2 Hook
s = slide(true);
text(s, "Think of a moment a student took charge of their own learning.", { x: 0.8, y: 1.0, w: 8.4, h: 1.4, fontSize: 30, bold: true, color: WHITE, valign: "bottom" });
text(s, "What had to be in place first?", { x: 0.8, y: 2.55, w: 8.4, h: 0.7, fontSize: 30, bold: true, color: GOLD });
text(s, "1 minute alone  ·  2 minutes with a partner", { x: 0.8, y: 4.2, w: 8.4, h: 0.4, fontSize: 16, color: "C9D5E6" });

// 3 Goal
s = slide(false);
title(s, "Our goal: self-directed learners");
text(s, [{ text: "High Quality Teaching and Learning = ", options: {} },
  { text: "self-directed learners", options: { bold: true, color: TEAL } },
  { text: ". Students who:", options: {} }], { x: 0.5, y: 1.25, w: 4.2, h: 0.9 });
[["1", "set goals"], ["2", "choose strategies"], ["3", "judge their own progress"]].forEach(([k, t], i) => {
  const y = 2.35 + i * 0.72;
  circ(s, 0.5, y, 0.5, k, TEAL, WHITE);
  text(s, t, { x: 1.15, y, w: 3.5, h: 0.5, valign: "middle", fontSize: 18, bold: true, color: NAVY });
});
img(s, "hl_tier7", 4.9, 1.25, 4.6);

// 4 At a glance
s = slide(false);
title(s, "Each tier makes the next one possible");
img(s, "lighthouse", 0.5, 1.2, 5.9);
[["Center", "Seven tiers, from routines (Tier 1) to self-directed learners (Tier 7)."],
 ["Left", "The PDP floor: what observers look for."],
 ["Right", "Thinking (Bloom's · DOK) and how much students own their learning."]].forEach(([h, t], i) => {
  card(s, 6.7, 1.2 + i * 1.25, 2.8, 1.15, i == 0 ? TINT_G : TINT_N, [
    { text: h, options: { bold: true, color: NAVY, breakLine: true } }, { text: t, options: { fontSize: 14 } }], { fontSize: 16 });
});

// 5 Which tier broke?
s = slide(false);
title(s, "Activity: Which tier broke?");
text(s, "A higher-tier practice failed. Which lower tier was missing? Name the tier and one PDP code.  Pairs · 3 min",
  { x: 0.5, y: 1.05, w: 9, h: 0.45, fontSize: 15, color: MUT });
[["A", "A group debate. Ten minutes go on moving desks and arguing about who speaks first."],
 ["B", "An open question: “Which solution is best, and why?” Silence. Later, students say they didn't want to look stupid."],
 ["C", "Peer review with a rubric. Feedback is “good job.” Students can't say what the task was for."],
 ["D", "A DOK 3 analysis task. Students can't start because they don't know the key terms."]].forEach(([k, t], i) => {
  const x = 0.5 + (i % 2) * 4.6, y = 1.7 + Math.floor(i / 2) * 1.75;
  card(s, x, y, 4.4, 1.55, CARD);
  circ(s, x + 0.2, y + 0.2, 0.5, k, GOLD, NAVY);
  text(s, t, { x: x + 0.9, y: y + 0.2, w: 3.3, h: 1.2 });
});

// 6 Debrief
s = slide(false);
title(s, "When a higher practice fails, look one tier lower");
const hdr = { bold: true, color: NAVY };
s.addTable([
  [{ text: "Scenario", options: hdr }, { text: "Higher practice", options: hdr }, { text: "Missing tier", options: hdr }, { text: "PDP", options: hdr }],
  [{ text: "A", options: { bold: true } }, "Group debate", "Tier 1 · Routines & Procedures", "2C"],
  [{ text: "B", options: { bold: true } }, "Open question", "Tier 2 · Relationships & a Safe Climate", "2A"],
  [{ text: "C", options: { bold: true } }, "Peer review with a rubric", "Tier 3 · Clarity & High Expectations", "2B · 3A"],
  [{ text: "D", options: { bold: true } }, "DOK 3 analysis task", "Tier 4 · Active, Explicit Instruction", "3C · 1A"]],
  { x: 0.5, y: 1.3, w: 9, colW: [1.3, 2.4, 3.9, 1.4], fontFace: F, fontSize: 16, color: INK, rowH: 0.55, valign: "middle",
    border: { type: "solid", pt: 1, color: "D5DBE3" } });
text(s, "Lessons move up and down the tiers. The Lighthouse is not a daily ladder.", { x: 0.5, y: 4.65, w: 9, h: 0.4, fontSize: 16, color: TEAL, bold: true });

// 7 F / O / R
s = slide(false);
title(s, "Foundational · Overlap · Responsive");
img(s, "hl_band", 0.5, 1.2, 5.6);
[["Foundational", "Tiers 1–2. Every classroom, every lesson.", TINT_N],
 ["Overlap", "Tier 3. Required, but the form is the teacher's choice.", TINT_T],
 ["Responsive", "Tiers 4–7. The teacher's choice, justified by PDP 3E.", TINT_G]]
  .forEach(([h, t, c], i) => card(s, 6.35, 1.2 + i * 1.25, 3.15, 1.15, c, [
    { text: h, options: { bold: true, color: NAVY, breakLine: true, fontSize: 14 } }, { text: t, options: { fontSize: 13 } }]));
text(s, "Provisional: TAC is collecting your input today.", { x: 0.5, y: 5.0, w: 9, h: 0.3, fontSize: 11, color: MUT });

// 8 Tier 3 WHAT / HOW
s = slide(false);
title(s, "Tier 3: the WHAT and the HOW");
text(s, "2B Creating a Learning Culture · 3A Communication with Students", { x: 0.5, y: 1.0, w: 9, h: 0.35, fontSize: 13, color: MUT });
img(s, "tier3panel", 1.8, 1.45, 6.4);

// 9 Tier 3 sort
s = slide(false);
title(s, "Activity: Tier 3 sort");
[["Foundational", "Every lesson", TINT_N], ["Overlap", "Required, many forms", TINT_T], ["Responsive", "A good lesson could skip it", TINT_G]]
  .forEach(([h, t, c], i) => card(s, 0.5 + i * 3.05, 1.2, 2.9, 2.75, c, [
    { text: h, options: { bold: true, color: NAVY, fontSize: 20, breakLine: true } }, { text: t, options: { color: MUT, fontSize: 14 } }]));
text(s, [{ text: "Pairs · 4 min. ", options: { bold: true, color: TEAL } },
  { text: "Sort the 16 cards with the rule of thumb. Disagree? Write why on a sticky note.", options: {} }],
  { x: 0.5, y: 4.2, w: 9, h: 0.7 });

// 10 Compare
s = slide(false);
title(s, "Compare with the Lighthouse panel");
img(s, "tier3panel", 0.5, 1.2, 6.4);
card(s, 7.15, 1.2, 2.35, 3.94, TINT_G, [
  { text: "Your notes shape the final list.", options: { bold: true, color: NAVY, breakLine: true } },
  { text: " ", options: { breakLine: true } },
  { text: "These placements are provisional.", options: { fontSize: 14 } }]);

// 11 Transition
s = slide(true);
text(s, "The Lighthouse is not a new system.", { x: 0.5, y: 1.2, w: 4.4, h: 1.3, fontSize: 30, bold: true, color: WHITE, valign: "bottom" });
text(s, "It shows how the PDP components you are already observed on fit together.", { x: 0.5, y: 2.7, w: 4.2, h: 1.2, fontSize: 18, color: "C9D5E6" });
img(s, "hl_left", 5.0, 1.15, 4.6);

// 12 Home tier
s = slide(false);
title(s, "Every PDP code has a home tier");
img(s, "hl_left", 0.5, 1.2, 5.6);
[["Domain 2", "Classroom Environment → Tiers 1–3", TINT_N], ["Domain 3", "Instruction → Tiers 3–7", TINT_T], ["Domains 1 and 4", "Planning · Professional Responsibilities → the base", TINT_G]]
  .forEach(([h, t, c], i) => card(s, 6.35, 1.2 + i * 1.2, 3.15, 1.08, c, [
    { text: h, options: { bold: true, color: NAVY, breakLine: true } }, { text: t, options: { fontSize: 14 } }]));
text(s, "Tier 3 sits in both domains: it holds 2B and 3A.", { x: 0.5, y: 5.0, w: 9, h: 0.3, fontSize: 12, color: MUT });

// 13 Higher needs lower
s = slide(false);
title(s, "Higher codes need lower ones");
function flow(y, lows, high) {
  lows.forEach((t, i) => card(s, 0.5, y + i * 0.78, 3.6, 0.66, TINT_N, t, { valign: "middle", fontSize: 15 }));
  const mid = y + (lows.length * 0.78 - 0.12) / 2;
  s.addShape(pres.shapes.RIGHT_ARROW, { x: 4.35, y: mid - 0.22, w: 0.9, h: 0.44, fill: { color: TEAL }, line: { type: "none" } });
  card(s, 5.5, mid - 0.4, 4.0, 0.8, TINT_G, high, { valign: "middle", fontSize: 15, bold: true, color: NAVY });
}
flow(1.25, ["2C Managing Routines and Procedures", "2A Creating a Respectful and Harmonious Environment"], "3B Asking Questions and Using Discussion Techniques");
flow(3.15, ["2B · 3A Clear learning targets"], "3D Using Formative Assessment in Teaching");
text(s, "A weak higher criterion? The fix is often one tier lower.", { x: 0.5, y: 4.55, w: 9, h: 0.4, fontSize: 16, bold: true, color: TEAL });

// 14 Tier 7 beyond the floor
s = slide(false);
title(s, "Tier 7 sits beyond the PDP floor");
card(s, 0.5, 1.25, 4.3, 1.35, TINT_N, [{ text: "The PDP describes", options: { bold: true, color: NAVY, breakLine: true } },
  { text: "what the teacher does.", options: { fontSize: 18 } }]);
card(s, 0.5, 2.8, 4.3, 1.35, TINT_G, [{ text: "Tier 7 is about", options: { bold: true, color: NAVY, breakLine: true } },
  { text: "what students do: set goals and judge their progress.", options: { fontSize: 18 } }]);
text(s, "PDP traces only: reflection time (3C) and rubrics (3D).", { x: 0.5, y: 4.4, w: 4.3, h: 0.6, fontSize: 14, color: MUT });
img(s, "hl_tier7", 5.1, 1.25, 4.4);

// 15 PDP match: blank lighthouse tower
s = slide(false);
title(s, "Activity: PDP match");
const cols = ["FACC15", "F59E0B", "15803D", "0F766E", "0369A1", "2563EB", "1E3A8A"];
["Tier 7", "Tier 6", "Tier 5", "Tier 4", "Tier 3", "Tier 2", "Tier 1"].forEach((t, i) => {
  const w = 2.2 + i * 0.35, x = 2.75 - w / 2;
  s.addShape(pres.shapes.RECTANGLE, { x, y: 1.15 + i * 0.5, w, h: 0.44, fill: { color: cols[i] }, line: { type: "none" } });
  text(s, t, { x, y: 1.15 + i * 0.5, w, h: 0.44, align: "center", valign: "middle", bold: true, fontSize: 14, color: i < 2 ? INK : WHITE });
});
s.addShape(pres.shapes.RECTANGLE, { x: 0.5, y: 4.7, w: 4.5, h: 0.44, fill: { color: "1E293B" }, line: { type: "none" } });
text(s, "Base: Domains 1 and 4", { x: 0.5, y: 4.7, w: 4.5, h: 0.44, align: "center", valign: "middle", bold: true, fontSize: 14, color: "FDE047" });
card(s, 5.5, 1.15, 4.0, 3.99, CARD, [
  { text: "Pairs · 3 min", options: { bold: true, color: TEAL, breakLine: true } },
  { text: " ", options: { breakLine: true } },
  { text: "Match each PDP card to its tier.", options: { breakLine: true } },
  { text: " ", options: { breakLine: true } },
  { text: "Some codes fit more than one tier.", options: { bold: true, color: NAVY } }], { fontSize: 18 });

// 16 Three reminders
s = slide(false);
title(s, "Three reminders before we close");
[["Not a daily ladder", "Lessons move up and down the tiers."],
 ["Higher thinking is for every student", "Not only the advanced group."],
 ["Judge the task, not the verb", "Bloom's names the type of thinking. DOK names its complexity."]].forEach(([h, t], i) => {
  const x = 0.5 + i * 3.05;
  card(s, x, 1.3, 2.9, 3.2, CARD);
  circ(s, x + 0.2, 1.5, 0.55, String(i + 1), TEAL, WHITE);
  text(s, [{ text: h, options: { bold: true, color: NAVY, fontSize: 18, breakLine: true } }, { text: " ", options: { breakLine: true, fontSize: 8 } },
    { text: t, options: { fontSize: 15 } }], { x: x + 0.2, y: 2.25, w: 2.5, h: 2.1 });
});

// 17 Turn-and-talk
s = slide(false);
title(s, "Turn-and-talk");
text(s, "Which tier is strongest in your classroom?", { x: 0.5, y: 1.4, w: 4.2, h: 1.0, fontSize: 24, bold: true, color: NAVY });
text(s, "Which needs work?", { x: 0.5, y: 2.5, w: 4.2, h: 0.6, fontSize: 24, bold: true, color: TEAL });
text(s, "New partner · 90 seconds each", { x: 0.5, y: 3.6, w: 4.2, h: 0.6, fontSize: 15, color: MUT });
img(s, "lighthouse", 4.9, 1.25, 4.6);

// 18 Exit ticket
s = slide(false);
title(s, "Exit ticket");
[["One Foundational practice I will make visible next week.", TINT_N], ["One question I still have.", TINT_G]].forEach(([t, c], i) => {
  const x = 0.5 + i * 4.6;
  card(s, x, 1.3, 4.4, 2.9, c);
  circ(s, x + 0.25, 1.55, 0.6, String(i + 1), NAVY, WHITE);
  text(s, t, { x: x + 0.25, y: 2.4, w: 3.9, h: 1.6, fontSize: 22, bold: true, color: NAVY });
});
text(s, "Alone · leave it at the door", { x: 0.5, y: 4.5, w: 9, h: 0.4, fontSize: 15, color: MUT });

// 19 What's next: Lighthouse left, months right
s = slide(true);
title(s, "What's next: one part of the Lighthouse each month", true, 26);
img(s, "lighthouse", 0.5, 1.2, 5.94);
[["Jan · Tiers 1–2", "1E3A8A"], ["Feb · Tiers 3–4", "0369A1"], ["Mar · Tier 5", "15803D"], ["Apr · Tier 6", "F59E0B"], ["May · Tier 7", "FACC15"]]
  .forEach(([t, c], i) => {
    const y = 1.3 + i * 0.62;
    s.addShape(pres.shapes.OVAL, { x: 6.75, y, w: 0.42, h: 0.42, fill: { color: c }, line: { color: "FFFFFF", width: 1.5 } });
    text(s, t, { x: 7.3, y, w: 2.3, h: 0.42, valign: "middle", fontSize: 16, bold: true, color: WHITE });
  });
text(s, "Before January: teach your entry routine and bring what it freed up.", { x: 6.75, y: 4.4, w: 2.85, h: 0.95, fontSize: 14, bold: true, color: GOLD });

pres.writeFile({ fileName: "lighthouse-faculty-session.pptx" }).then(f => console.log("wrote", f, n, "slides"));
