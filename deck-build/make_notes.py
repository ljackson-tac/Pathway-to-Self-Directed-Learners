"""Pull speaker notes from ../lighthouse-faculty-session.md into notes.json."""
import re, json
m = open("../lighthouse-faculty-session.md").read()
notes = re.findall(r'\*\*Speaker notes:\*\* (.*)', m)
types = re.findall(r'\*\*Minutes:\*\* (\d+) · \*\*Type:\*\* (.*)', m)
out = [f"[{a} min · {t.strip()}] {n}" for (a, t), n in zip(types, notes)]
sc = re.findall(r'  - \*\*([A-D])\.\*\* (.*)', m)
out[4] += " Scenarios: " + " ".join(f"{a}. {b}" for a, b in sc)
out = [o.replace('**', '').replace('*', '') for o in out]
json.dump(out, open("notes.json", "w"), ensure_ascii=False, indent=0)
print(len(out))
