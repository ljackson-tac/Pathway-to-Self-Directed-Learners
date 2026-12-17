"""Flat lighthouse icon (concept D) for headers, worksheets and slide corners.
Writes a navy version for light backgrounds and a white version for dark backgrounds."""

def icon(body, light, beam, beam_opacity):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">
<g id="beams" opacity="{beam_opacity}">
  <polygon points="300,150 496,96 496,204" fill="{beam}"/>
  <polygon points="212,150 16,96 16,204" fill="{beam}"/>
</g>
<g id="lighthouse" fill="{body}">
  <circle cx="256" cy="44" r="12"/>
  <rect x="251" y="50" width="10" height="26"/>
  <polygon points="190,112 322,112 256,72"/>
  <rect x="204" y="112" width="104" height="76"/>
  <rect x="180" y="188" width="152" height="14"/>
  <polygon points="214,200 298,200 327,436 185,436"/>
  <polygon points="140,470 168,442 186,430 326,430 344,442 372,470"/>
</g>
<rect id="lantern" x="222" y="126" width="68" height="48" fill="{light}"/>
<rect id="door" x="242" y="384" width="28" height="46" rx="14" fill="{light}"/>
<path id="sea" d="M96,494 Q116,482 136,494 T176,494 T216,494 T256,494 T296,494 T336,494 T376,494 T416,494"
      fill="none" stroke="{body}" stroke-width="8" stroke-linecap="round"/>
</svg>'''

open("lighthouse-icon.svg", "w").write(icon("#1E293B", "#FACC15", "#FACC15", 0.45))
open("lighthouse-icon-white.svg", "w").write(icon("#FFFFFF", "#FACC15", "#FFFFFF", 0.35))
print("ok")
