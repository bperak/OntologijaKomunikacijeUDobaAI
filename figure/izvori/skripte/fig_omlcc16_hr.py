#!/usr/bin/env python3
"""OMLCC 16-razinski dijagram — HRVATSKA inačica, preinačen položaj novoga entiteta.

Novi entitet više NIJE okvir iznad ljestvice (čitalo se kao „sedamnaesta razina"),
nego okomita isprekidana zagrada s desne strane koja OBUHVAĆA razine 8–16 — vizualno
pokazuje da entitet ulazi u postojeće razine, a ne dodaje novu.
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import textwrap

INK = '#1C2B4A'; INK2 = '#334463'; ACC = '#C0502E'; ACC2 = '#0F766E'; SOFT = '#EEF2F8'
MUTED = '#5A6B80'; LINEC = '#D5DDE8'; DEEP = '#8E3A20'

LEVELS = [
    ('01', 'Postojanje', 'Existence', 'A (entitet) postoji', MUTED),
    ('02', 'Nastajanje', 'Emergence', 'A (oblik) postaje B (preobrazba)', MUTED),
    ('03', 'Materijalna struktura', 'MaterialStructure', 'A (dio) dioJe B (cjelina) · {tvar–predmet, član–skup}', INK2),
    ('04', 'Prostorno', 'Spatial', 'A (lik) u_prostornom_odnosu B (podloga) · {mjesto–područje}', INK2),
    ('05', 'Sila', 'Force', 'A (struktura sile) djeluje na B (trpitelj) · {porcija–masa}', INK2),
    ('06', 'Kretanje', 'Motion', 'A (pokretač) giba se B (put) s (vozilo) · {pokretač–put}', INK2),
    ('07', 'Slijed i radnja', 'SequenceActivity', 'A (aktivnost) ima slijed (3–6) · {obilježje–događaj}', INK2),
    ('08', 'Informacijski sustav', 'InformationSystem', 'A (organizam) djeluje / reagira na B (okoliš 1–8)', ACC2),
    ('09', 'Opažanje', 'Perception', 'A (opažač 8–11) opaža B (objekt opažanja 1–8)', ACC2),
    ('10', 'Afekt', 'Affect', 'A (doživljavatelj 8–14) doživljava B (afektivno stanje 10)', ACC2),
    ('11', 'Kognicija', 'Cognition', 'A (mislilac 8–14) misli B (mentalna reprezentacija 11)', ACC2),
    ('12', 'Društveni identitet', 'SocIdentity', 'A (osoba 8–14) identificira se kao B (društveni identitet 12)', ACC),
    ('13', 'Društvena interakcija', 'SocBehaviourInteraction', 'A (osoba·agent) izvodi B (društvena interakcija 13)', ACC),
    ('14', 'Komunikacija', 'SocCommunication', 'A (komunikator) komunicira s B o C na D (kod)', ACC),
    ('15', 'Institucija', 'SocCulturalInstitution', 'konvencionalne norme i institucionalizirana moć, mandatirane kulturnim modelom', ACC),
    ('16', 'Kulturni model', 'CulturalModel', 'vrijednosti, uvjerenja, institucije koje dijeli zajednica na lokalitetu B u rasponu C', DEEP),
]

fig, ax = plt.subplots(figsize=(16.6, 5.8), dpi=200)
ax.set_xlim(0, 122); ax.set_ylim(0, 100); ax.axis('off')

COLW, GAP = 41.0, 3.5
TOP, ROWH, ROWGAP = 79.0, 7.6, 0.9
Y_LO = 11.9                      # dno ljestvice
Y_HI = TOP                       # vrh ljestvice

for idx, (num, hr, en, schema, col) in enumerate(LEVELS):
    c = 0 if idx < 8 else 1
    r = idx % 8
    x = 0.4 + c * (COLW + GAP)
    y = TOP - r * (ROWH + ROWGAP) - ROWH
    ax.add_patch(FancyBboxPatch((x, y), COLW, ROWH, boxstyle='round,pad=0,rounding_size=1.0',
                                fc='white', ec=LINEC, lw=1.0, zorder=2))
    ax.add_patch(FancyBboxPatch((x, y), 2.6, ROWH, boxstyle='round,pad=0,rounding_size=0.9',
                                fc=col, ec='none', zorder=3))
    ax.text(x + 3.6, y + ROWH * 0.74, f'{num}  {hr}', ha='left', va='center',
            fontsize=8.6, color=col, fontweight='bold', zorder=4)
    ax.text(x + 3.6, y + ROWH * 0.50, en, ha='left', va='center',
            fontsize=6.2, color=MUTED, zorder=4)
    wrapped = textwrap.fill(schema, 56)
    ax.text(x + 3.6, y + ROWH * 0.19, wrapped, ha='left', va='center',
            fontsize=6.8, color=MUTED, style='italic', zorder=4, linespacing=1.1)

# --- novi entitet: okomita isprekidana zagrada koja OBUHVAĆA razine 8–16 ---
BX, BW = 88.5, 31.0
CX = BX + BW / 2
ax.add_patch(FancyBboxPatch((BX, Y_LO), BW, Y_HI - Y_LO, boxstyle='round,pad=0,rounding_size=1.1',
                            fc='white', ec=ACC, lw=1.7, ls=(0, (5, 3)), zorder=2))
ax.add_patch(FancyArrowPatch((BX, 46), (86.2, 46), arrowstyle='-|>', mutation_scale=17,
                             lw=1.4, color=ACC, zorder=5))
panel = [
    ('NOVI ENTITET', 9.0, ACC, 'bold', 76.5),
    ('U SUSTAVU —', 9.0, ACC, 'bold', 72.5),
    ('ne nova razina', 7.8, ACC, 'normal', 68.5),
    ('jezični model,', 7.0, INK2, 'normal', 63.0),
    ('suprisutan s ljudima:', 7.0, INK2, 'normal', 59.3),
    ('suradnik — sukomunikator', 6.8, ACC2, 'bold', 53.5),
    ('potencijalni suparnik za resurse', 6.6, ACC, 'bold', 49.5),
    ('sudjeluje u', 6.8, MUTED, 'normal', 42.5),
    ('razinama 8–16', 7.4, INK2, 'bold', 38.8),
]
for txt, fs, col, w, y in panel:
    ax.text(CX, y, txt, ha='center', va='center', fontsize=fs, color=col,
            fontweight=w, zorder=4)

# naslov, legenda, podnožje
ax.text(58, 98.4, 'OMLCC — 16 razina ontološke složenosti',
        ha='center', va='center', fontsize=11.5, color=ACC, fontweight='bold')
band = [('1–7  materijalna', INK2), ('8  informacijska / računalna', ACC2), ('9–11  psihološka', ACC2),
        ('12–15  društvena', ACC), ('16  kulturna', DEEP)]
bx = 3.0
for lab, col in band:
    ax.add_patch(FancyBboxPatch((bx, 2.0), 1.5, 3.2, boxstyle='round,pad=0,rounding_size=0.6',
                                fc=col, ec='none'))
    ax.text(bx + 2.4, 3.6, lab, ha='left', va='center', fontsize=8.0, color=INK2)
    bx += 19.0
ax.text(58, 7.4, 'Svaka razina: mreža x  →  emergentni entitet {svojstvo}  →  mreža x+1   (Emmeche, Køppe & Stjernfelt 1997)',
        ha='center', va='center', fontsize=8.6, color=INK2)
fig.tight_layout()
import os, sys
out_dir = sys.argv[1] if len(sys.argv) > 1 else '/home/agent/knjiga-emergencija/figure'
os.makedirs(out_dir, exist_ok=True)
fig.savefig(os.path.join(out_dir, 'fig_omlcc16_hr.png'), facecolor='white',
            bbox_inches='tight', pad_inches=0.06)
print('saved', os.path.join(out_dir, 'fig_omlcc16_hr.png'))
