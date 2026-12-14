#!/usr/bin/env python3
"""OMLCC 16-razinski dijagram — HRVATSKA inačica.

Pokretanje:  python3 fig_omlcc16_hr.py [izlazni_direktorij]
Hrvatske nazive razina preuzima iz tablice 2.3 i odjeljaka 2.2.1–2.2.3 rukopisa;
kanonski engleski naziv zadržan je kao sekundarna (sitna, prigušena) oznaka radi
preslike na tekst knjige, u kojemu razine stoje pod engleskim imenom.
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import textwrap

INK = '#1C2B4A'; INK2 = '#334463'; ACC = '#C0502E'; ACC2 = '#0F766E'; SOFT = '#EEF2F8'
MUTED = '#5A6B80'; LINEC = '#D5DDE8'; DEEP = '#8E3A20'

# (broj, hrvatski naziv, engleski kanonski naziv, shema, boja)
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

fig, ax = plt.subplots(figsize=(12.1, 5.6), dpi=200)
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')

COLW, GAP = 47.6, 4.8
TOP, ROWH, ROWGAP = 79.0, 7.6, 0.9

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
    wrapped = textwrap.fill(schema, 64)
    ax.text(x + 3.6, y + ROWH * 0.19, wrapped, ha='left', va='center',
            fontsize=6.8, color=MUTED, style='italic', zorder=4, linespacing=1.1)

# --- novi entitet (ne nova razina) ---
ax.add_patch(FancyBboxPatch((0.4, 82.5), 95.4, 9.6, boxstyle='round,pad=0,rounding_size=1.1',
                            fc='white', ec=ACC, lw=1.7, ls=(0, (5, 3)), zorder=2))
ax.text(2.6, 89.4, 'NOVI ENTITET U SUSTAVU — ne nova razina', ha='left', va='center',
        fontsize=9.8, color=ACC, fontweight='bold', zorder=4)
ax.text(2.6, 86.2, 'jezični model, suprisutan s ljudima:', ha='left', va='center',
        fontsize=8.4, color=INK2, zorder=4)
for k, (lab, col) in enumerate((('suradnik — sukomunikator, suradnik', ACC2),
                                ('potencijalni suparnik za resurse — računalo, energija, podaci', ACC))):
    bx, bw = (30.0, 28.5) if k == 0 else (60.5, 35.0)
    ax.add_patch(FancyBboxPatch((bx, 84.1), bw, 4.2, boxstyle='round,pad=0,rounding_size=0.8',
                                fc='white' if k else '#F4FAF8', ec=col, lw=1.1, zorder=3))
    ax.text(bx + bw / 2, 86.2, lab, ha='center', va='center', fontsize=7.0, color=col,
            fontweight='bold', zorder=4)

# legenda + petlja emergencije
ax.text(50, 98.4, 'OMLCC — 16 razina ontološke složenosti',
        ha='center', va='center', fontsize=11.5, color=ACC, fontweight='bold')
band = [('1–7  materijalna', INK2), ('8  informacijska / računalna', ACC2), ('9–11  psihološka', ACC2),
        ('12–15  društvena', ACC), ('16  kulturna', DEEP)]
bx = 3.0
for lab, col in band:
    ax.add_patch(FancyBboxPatch((bx, 2.0), 1.5, 3.2, boxstyle='round,pad=0,rounding_size=0.6',
                                fc=col, ec='none'))
    ax.text(bx + 2.4, 3.6, lab, ha='left', va='center', fontsize=8.0, color=INK2)
    bx += 19.0
ax.text(50, 7.4, 'Svaka razina: mreža x  →  emergentni entitet {svojstvo}  →  mreža x+1   (Emmeche, Køppe & Stjernfelt 1997)',
        ha='center', va='center', fontsize=8.6, color=INK2)
fig.tight_layout()
import os, sys
out_dir = sys.argv[1] if len(sys.argv) > 1 else '/home/agent/knjiga-emergencija/figure'
os.makedirs(out_dir, exist_ok=True)
fig.savefig(os.path.join(out_dir, 'fig_omlcc16_hr.png'), facecolor='white',
            bbox_inches='tight', pad_inches=0.06)
print('saved', os.path.join(out_dir, 'fig_omlcc16_hr.png'))
