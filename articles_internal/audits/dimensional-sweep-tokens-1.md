# Dimensional unit sweep — slice 1

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

Inventory of the 50 files in `articles_internal/audits/_sweep-list-1.txt`, taken before conversion.

> **Status 2026-12-06.** The inventory below is a pre-conversion snapshot. All 548 real units it lists were then converted to the Original Planck Units; the 50 files now carry none (two `\mathrm{J}` hits remain and are the operator label `\mathrm{J}_{\mathrm{rfl}}`). The figures here stay as counted, not as a description of the current text.

**Counting rule.** One occurrence = one `\mathrm{...}` token inside math, located by the regex in part 5. An exponent written after the brace (`\mathrm{GeV}^{4}`) is folded into the token (`GeV^{4}`); an exponent written inside (`\mathrm{GeV^{4}}`) gives the same token, so the two spellings aggregate. A composite such as `\mathrm{J\,m^2\cdot m^{-2}}` counts once. Unit-looking subscripts are counted separately in part 2 and are not units.

**Base.** The 50 files hold 2658 `\mathrm{...}` occurrences: 548 real units (parts 1, 3, 4), 136 unit-looking subscripts (part 2), 1974 other labels and words.

**Provenance.** `_sweep-list-1.txt` and this report's first draft were deleted from `articles_internal/audits/` by a process outside this session at 21:05 (directory mtime). The 50 paths were recovered from the session record, all 50 verified present, and every count below re-derived from the article files afterwards; the totals are unchanged (2658 / 548 / 48).

## 1. Totals

| token | occurrences | files |
|---|---:|---:|
| `kg` | 141 | 11 |
| `GeV` | 137 | 24 |
| `MeV` | 73 | 12 |
| `TeV` | 55 | 18 |
| `eV` | 17 | 8 |
| `K` | 15 | 4 |
| `m` | 13 | 4 |
| `s` | 11 | 3 |
| `GeV^{-1}` | 10 | 2 |
| `GeV^{4}` | 10 | 4 |
| `s^{-1}` | 10 | 2 |
| `J` | 8 | 2 |
| `GeV^2` | 6 | 2 |
| `m^{-1}` | 6 | 2 |
| `kg^{2}` | 5 | 2 |
| `MeV^{2}` | 3 | 1 |
| `V\,m^{-2}` | 3 | 1 |
| `m^{-3}` | 3 | 1 |
| `GeV^{2}` | 2 | 2 |
| `TeV^{-2}` | 2 | 2 |
| `eV^{2}` | 2 | 2 |
| `fm` | 2 | 1 |
| `keV^{2}` | 2 | 1 |
| `m/s` | 2 | 2 |
| `A\,m^{-2}` | 1 | 1 |
| `GeV^{-2}` | 1 | 1 |
| `J\,m^2` | 1 | 1 |
| `J\,m^2\cdot m^{-2}` | 1 | 1 |
| `J\,s` | 1 | 1 |
| `eV^{4}` | 1 | 1 |
| `kg\,m\,s^{-1}` | 1 | 1 |
| `m\,s^{-1}` | 1 | 1 |
| `m^2\,s^{-1}\cdot m^{-2}` | 1 | 1 |
| `s^{-2}` | 1 | 1 |
| **TOTAL** | **548** | **48** |

Family totals, each token counted once under its leading label; they sum to 548: GeV 166 in 26 files; kg 147 in 12; MeV 76 in 12; TeV 57 in 19; m 26 in 5; s 22 in 5; eV 20 in 9; K 15 in 4; J 11 in 2; V 3 in 1; fm 2 in 1; keV 2 in 1; A 1 in 1.

Absent as standalone tokens: `\mathrm{mm}`, `\mathrm{nm}`, `\mathrm{ms}`, `\mathrm{ns}`, `\mathrm{Hz}`, `\mathrm{N}`, `\mathrm{Pa}`, `\mathrm{W}`, `\mathrm{C}`, `\mathrm{T}`, `\mathrm{g}`, `\mathrm{mol}`. Volt and ampere occur only inside `V\,m^{-2}` and `A\,m^{-2}`. The two `\mathrm{g}` hits are `\Theta_{\mathrm{g},\imath\jmath}` subscripts (part 2).

## 2. Collisions — unit-looking tokens that are not units

**136 occurrences in 24 file/token groups.** Not one required the AMBIGUOUS class: every hit was decidable from its own line.

| file:line | token | what it actually is |
|---|---|---|
| ai-physics-review.md:16, 16, 194, 284, 284, 293, 293, 312, 312, 320, 320, 326, 329, 329, 329, 361, 364, 364, 373, 392, 392, 424, 424, 424, 424, 424, 424, 430, 430 | `rpd` | `\theta_{\mathrm{rpd}}`, rapidity of a boost |
| an-external-construction-of-space-from-quaternionic-spinors.md:283 | `H` | `\mathrm{H}_{\mathrm{hvs}}`, Heaviside step |
| an-external-construction-of-space-from-quaternionic-spinors.md:408 | `rad` | `10^{-3}\,\mathrm{rad}`, a plane angle |
| continuum-yang-mills-without-a-measure-correlations-reconstruction-and-the-subsequential-limit.md:188, 218 | `J` | `\mathrm{J}_{\mathrm{rfl}}=-\natural`, time reflection |
| covariant-local-equilibrium-and-tolman-temperature.md:67, 69, 112, 113, 293, 294, 296 | `rpd` | `\theta_{\mathrm{rpd}}`, rapidity of a boost |
| crossing-in-electrodynamics-one-amplitude-four-processes.md:252, 337 | `cm` | `p_{\mathrm{cm}}`, centre-of-mass momentum |
| dirac-matter-graphene-dirac-cones-and-topological-insulators-in-biquaternionic-form.md:73, 73, 79, 138 | `c` | label: chirality eigenspace / Green's function |
| energy-and-information-four-conservation-laws-from-one-identity.md:273, 273 | `c` | label: chirality eigenspace / Green's function |
| energy-and-information-four-conservation-laws-from-one-identity.md:183, 396, 397, 398, 404, 416, 423, 423, 424, 424, 430, 430, 442, 450, 620, 620, 622, 622, 692, 760, 771, 812, 812, 836, 836, 836 | `rpd` | `\theta_{\mathrm{rpd}}`, rapidity of a boost |
| exercise-four-momentum-conservation-in-a-collision.md:20, 20, 20, 179, 179, 183, 183, 302, 302, 404, 404 | `rpd` | `\theta_{\mathrm{rpd}}`, rapidity of a boost |
| exercise-plane-wave-propagation-in-a-medium.md:297, 297, 413 | `e` | `J_{\mathrm{e}}`, electric current |
| exercise-plane-wave-propagation-in-a-medium.md:297, 297, 413 | `m` | `J_{\mathrm{m}}` magnetic current; `S_{\mathrm{m}}` matter action |
| exercise-the-relativistic-kinematics-of-a-two-body-decay.md:10, 10, 61, 100, 100, 102, 102, 102, 102, 102, 105, 105, 127, 127, 128, 128, 135, 135, 143, 402, 402, 427, 427, 436 | `rpd` | `\theta_{\mathrm{rpd}}`, rapidity of a boost |
| gauge-groups-at-each-energy-interval-of-the-biquaternion-model.md:50 | `P` | `M_{\mathrm{P}}`, Planck-mass label |
| gravitation-as-curvature.md:114 | `m` | `J_{\mathrm{m}}` magnetic current; `S_{\mathrm{m}}` matter action |
| introduction-to-the-biquaternion-universe.md:157, 157 | `rpd` | `\theta_{\mathrm{rpd}}`, rapidity of a boost |
| jets-the-qcd-cross-section-and-the-infrared-structure.md:338 | `rpd` | `\upsilon_{\mathrm{rpd}}`, pseudorapidity, not rapidity |
| landau-levels-in-biquaternionic-form.md:172, 174 | `s` | sector label: `\omega_{\mathrm{s},c}`, `\Theta_{\mathrm{s}}`, `\mathcal L_{\mathrm{s}}` |
| minimal-coupling-and-the-total-action-with-the-primordial-model.md:134 | `g` | `\Theta_{\mathrm{g},\imath\jmath}`, gauge part |
| minimal-coupling-and-the-total-action-with-the-primordial-model.md:159, 162, 162 | `s` | sector label: `\omega_{\mathrm{s},c}`, `\Theta_{\mathrm{s}}`, `\mathcal L_{\mathrm{s}}` |
| minimal-coupling-and-the-total-action-with-the-standard-model.md:119 | `g` | `\Theta_{\mathrm{g},\imath\jmath}`, gauge part |
| minimal-coupling-and-the-total-action-with-the-standard-model.md:121 | `s` | sector label: `\omega_{\mathrm{s},c}`, `\Theta_{\mathrm{s}}`, `\mathcal L_{\mathrm{s}}` |
| radiation-from-accelerated-charges-in-biquaternionic-form.md:228, 477, 484, 572, 611, 611 | `rad` | label `rad`: `u_{\mathrm{rad}}`, `K_{\mathrm{rad}\,\imath}` |
| rank-five-from-three-the-weak-factors-as-a-condensate-index.md:88, 268 | `S` | `\mathrm{S}(\mathrm{U}(2)\times\mathrm{U}(2))`, group |
| **TOTAL** | | **136 occurrences in 24 groups** |

## 3. Per-file inventory of real units

| file | real units | tokens | lines |
|---|---:|---|---|
| a-bound-is-not-an-error-bar-the-weight-above-strong-coupling.md | 4 | `GeV` | 211, 212, 213, 214 |
| a-remainder-becomes-a-cause.md | 2 | `GeV` | 47, 48 |
| ai-physics-review.md | 6 | `GeV`, `TeV` | 196, 425, 432 |
| an-external-construction-of-space-from-quaternionic-spinors.md | 16 | `J`, `J\,m^2`, `J\,m^2\cdot m^{-2}`, `J\,s`, `eV`, `m`, `m\,s^{-1}`, `m^2\,s^{-1}\cdot m^{-2}`, `m^{-1}`, `s^{-1}` | 315, 397, 408 |
| asymptotic-freedom-and-the-running-of-the-strong-coupling.md | 62 | `GeV`, `MeV`, `TeV`, `eV`, `eV^{4}`, `kg` | 18, 73, 95, 98, 109, 124, 126, 128, 144, 159, 163, 174, 176, 180, 182, 184, 190, 192, 210, 212, 218, 220, 228, 246, 280, 282, 284, 288, 305, 309, 323 |
| causal-dissipative-fluid-physics-in-biquaternionic-form.md | 18 | `kg`, `m`, `m/s`, `m^{-1}`, `s` | 84, 145, 159, 205 |
| classification-of-the-bosons-in-the-primordial-model-one-grid-fifteen-generators-nine-massless-six-heavy.md | 1 | `TeV` | 188 |
| colour-coulomb-c-f-equals-four-thirds-and-the-potential-that-sets-the-tower.md | 3 | `GeV`, `GeV^{-1}` | 27, 130, 158 |
| confinement-is-a-statement-about-the-spectrum-not-a-term-of-the-density.md | 5 | `GeV`, `GeV^2`, `MeV` | 27, 60, 131, 151 |
| continuum-yang-mills-without-a-measure-correlations-reconstruction-and-the-subsequential-limit.md | 0 | — | — |
| covariant-local-equilibrium-and-tolman-temperature.md | 8 | `K` | 129, 143, 256, 272 |
| crossing-in-electrodynamics-one-amplitude-four-processes.md | 5 | `GeV`, `GeV^{2}`, `MeV` | 249, 261, 262 |
| debye-screening-the-debye-length-and-where-h-re-enters-a-classical-length.md | 6 | `K`, `m`, `m^{-3}` | 21, 22, 24, 25, 169 |
| dimensional-transmutation-makes-two-coordinates-one.md | 3 | `GeV` | 60, 77, 78 |
| dirac-matter-graphene-dirac-cones-and-topological-insulators-in-biquaternionic-form.md | 3 | `eV`, `m/s` | 20, 29, 205 |
| electric-screening-without-magnetic-screening-the-corner-s-one-classical-length.md | 13 | `GeV^2`, `GeV^{-1}`, `fm` | 15, 16, 26, 27, 56, 75, 76, 109, 132, 133, 135 |
| electroweak-precision-observables-the-oblique-parameters-s-t-u.md | 14 | `TeV^{-2}`, `kg`, `kg^{2}` | 192, 207, 213, 244, 246, 266, 277, 278, 282, 343, 344 |
| electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses.md | 46 | `MeV`, `TeV`, `TeV^{-2}`, `kg`, `kg^{2}` | 18, 26, 222, 324, 328, 330, 331, 333, 334, 336, 346, 359, 361, 364, 377, 380, 385, 388, 413, 416, 421, 424, 460, 492, 506, 518 |
| energy-and-information-four-conservation-laws-from-one-identity.md | 25 | `GeV`, `J`, `MeV`, `MeV^{2}`, `TeV`, `eV`, `keV^{2}`, `kg\,m\,s^{-1}` | 620, 624, 628, 676, 677, 678, 679, 680, 681, 819 |
| epsilon-is-one-over-gamma-beta-the-corner-that-prints-another-corner-s-number.md | 2 | `m` | 24, 39 |
| equilibrium-partition-function-in-a-moving-frame.md | 3 | `K` | 169, 246 |
| exercise-four-momentum-conservation-in-a-collision.md | 15 | `GeV`, `MeV`, `kg` | 246, 248, 250, 252, 260, 352, 382 |
| exercise-plane-wave-propagation-in-a-medium.md | 4 | `A\,m^{-2}`, `V\,m^{-2}` | 297, 413 |
| exercise-the-relativistic-kinematics-of-a-two-body-decay.md | 25 | `MeV` | 284, 287, 289, 291, 294, 300, 302, 304, 308, 310, 312, 314, 325, 329, 334, 336, 338, 342, 408 |
| fermi-s-constant-the-dimension-six-coefficient-that-became-a-parameter.md | 3 | `GeV`, `GeV^{-2}` | 19, 21, 67 |
| fermion-masslessness-above-m-vr-one-coefficient-set-to-zero-four-dirac-masses-and-one-ratio-preserved.md | 2 | `TeV`, `kg` | 79 |
| fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.md | 17 | `GeV^{4}`, `TeV`, `eV^{2}`, `kg` | 118, 165, 233, 314, 317, 323, 333, 335, 373, 386, 388 |
| forty-six-of-sixty-two-why-v-over-c-has-nothing-to-slow-down.md | 5 | `MeV`, `TeV`, `s` | 131, 174, 175, 347 |
| gauge-groups-at-each-energy-interval-of-the-biquaternion-model.md | 15 | `GeV`, `MeV`, `TeV` | 40, 60, 64, 81, 86, 110, 120, 126, 136, 192, 201, 202 |
| gravitation-as-curvature.md | 1 | `s^{-2}` | 82 |
| hadron-structure-from-qcd-the-bound-state-problem.md | 66 | `GeV`, `kg` | 14, 23, 26, 31, 33, 46, 51, 85, 86, 87, 89, 103, 107, 108, 109, 111, 138, 141, 149, 152, 158, 170, 172, 173, 175, 197, 294, 298, 314, 316, 318, 331, 338, 339, 340, 349 |
| hawking-radiation-in-biquaternionic-form.md | 4 | `K`, `kg` | 462, 464, 469 |
| introduction-to-the-biquaternion-universe.md | 1 | `TeV` | 153 |
| jets-the-qcd-cross-section-and-the-infrared-structure.md | 33 | `GeV`, `MeV` | 17, 46, 47, 50, 184, 208, 209, 210, 211, 212, 214, 216, 220, 221, 222, 223, 243, 245, 248, 250, 251, 255, 257, 321, 346 |
| lambda-equals-the-electron-mass-against-the-projections-m-w-two-cuts-that-must-not-be-confused.md | 2 | `GeV`, `MeV` | 22, 24 |
| landau-levels-in-biquaternionic-form.md | 1 | `eV` | 207 |
| lepton-flavour-in-the-primordial-model.md | 3 | `TeV` | 17, 87 |
| matching-at-m-c.md | 8 | `GeV`, `TeV` | 19, 20, 66, 113, 127, 203 |
| maxwells-theory-on-non-commutative-spaces-and-quaternions.md | 2 | `TeV` | 42, 338 |
| meson-mixing-rare-decays-and-the-unitarity-triangle-as-a-closure-test.md | 27 | `GeV`, `eV`, `kg`, `s`, `s^{-1}` | 16, 52, 53, 54, 64, 141, 144, 146, 152, 160, 198, 348, 363, 365 |
| minimal-coupling-and-the-total-action-with-the-primordial-model.md | 1 | `TeV` | 260 |
| minimal-coupling-and-the-total-action-with-the-standard-model.md | 4 | `GeV`, `GeV^{4}` | 199, 203, 204, 205 |
| minimal-coupling-at-one-loop-the-primordial-model-on-a-frame-the-curvature-potential-and-the-vacuum-energy.md | 6 | `GeV`, `GeV^{4}`, `TeV` | 29, 190, 193, 244, 255 |
| minimal-coupling-at-one-loop-the-standard-model-on-a-frame-the-running-vacuum-and-the-trace.md | 14 | `GeV`, `GeV^{2}`, `GeV^{4}`, `eV`, `eV^{2}`, `kg` | 83, 129, 149, 159, 169, 172, 205, 215, 228 |
| no-confinement-above-m-c.md | 21 | `GeV`, `MeV`, `TeV` | 10, 16, 17, 45, 46, 47, 48, 56, 59, 73, 79, 80, 89, 107, 108, 112, 121, 131, 133, 134 |
| one-number-one-line-turning-a-single-imported-coupling-into-every-scale-in-the-phase.md | 13 | `GeV`, `TeV` | 43, 65, 67, 75, 93, 95, 99 |
| one-point-eight-five-per-cent-of-nothing.md | 2 | `GeV` | 44, 45 |
| positronium-the-bound-state-of-the-pair-the-corner-integrated-out.md | 5 | `eV` | 21, 48, 201 |
| radiation-from-accelerated-charges-in-biquaternionic-form.md | 0 | — | — |
| rank-five-from-three-the-weak-factors-as-a-condensate-index.md | 3 | `GeV`, `TeV` | 218, 229, 230 |
| **TOTAL** | **548** | | |

### 3b. Headings, table headers and captions naming a unit in words

No section heading and no caption names a unit; eight table-header rows do. They are listed in part 6.5.

## 4. The two numbers

**48 of the 50 files carry at least one real unit.**

**The total count of real units is 548.**

## 5. Exact commands run

Parts 1–4 and 6.2–6.3 come from one pass; shapes 2 and 3 are the second block, and shapes 4 and 5 the two greps that follow it. `$L` is the 50-path list.

```bash
# census first pass named in the brief
grep -nE '\\mathrm\{[^}]*\}' $L
grep -oE '\\mathrm\{' $L | wc -l        # 2658 token starts

# everything else, from one script
python3 - "$L" <<'EOF'
import sys,re,bisect,collections
files=[l for l in sys.argv[1].split('\n') if l.strip()]
pat=re.compile(r'\\mathrm\{((?:[^{}]|\{[^{}]*\})*)\}(\^\{[^{}]*\}|\^[A-Za-z0-9])?')
real_static={'GeV','GeV^2','GeV^{-1}','GeV^{-2}','GeV^{2}','GeV^{4}','MeV','MeV^{2}','TeV','TeV^{-2}',
 'eV','eV^{2}','eV^{4}','keV^{2}','kg','kg^{2}','fm','m/s','kg\\,m\\,s^{-1}','m\\,s^{-1}','m^{-1}',
 'm^{-3}','m^2\\,s^{-1}\\cdot m^{-2}','s^{-1}','s^{-2}','J\\,s','J\\,m^2','J\\,m^2\\cdot m^{-2}',
 'V\\,m^{-2}','A\\,m^{-2}'}
msubs={('exercise-plane-wave-propagation-in-a-medium.md',297),('exercise-plane-wave-propagation-in-a-medium.md',413),
       ('gravitation-as-curvature.md',114)}
ssubs={('landau-levels-in-biquaternionic-form.md',172),('landau-levels-in-biquaternionic-form.md',174),
       ('minimal-coupling-and-the-total-action-with-the-primordial-model.md',159),
       ('minimal-coupling-and-the-total-action-with-the-primordial-model.md',162),
       ('minimal-coupling-and-the-total-action-with-the-standard-model.md',121)}
real=[];sub=[];nall=0
for f in files:
    b=f.split('/')[-1]; t=open(f,encoding='utf-8').read(); nall+=len(pat.findall(t)); starts=[0]
    for line in t.split('\n')[:-1]: starts.append(starts[-1]+len(line)+1)
    for mo in pat.finditer(t):
        c=mo.group(1); e=mo.group(2) or ''; tok=c+e; ln=bisect.bisect_right(starts,mo.start())
        if tok in real_static: real.append((b,ln,tok))
        elif c in ('K','fm') and not e: real.append((b,ln,tok))
        elif c=='m' and not e: (sub if (b,ln) in msubs else real).append((b,ln,tok))
        elif c=='s' and not e: (sub if (b,ln) in ssubs else real).append((b,ln,tok))
        elif c=='J' and not e:
            (sub if (b.startswith('continuum-yang-mills') and ln in (188,218)) else real).append((b,ln,tok))
        elif c in ('cm','c','e','g','rad','rpd','H','P','S') and not e: sub.append((b,ln,tok))
print('all mathrm',nall,'real',len(real),'files',len({r[0] for r in real}),'subscript',len(sub))
c=collections.Counter(r[2] for r in real); fc=collections.defaultdict(set)
for b,ln,tok in real: fc[tok].add(b)
for tok,n in sorted(c.items(),key=lambda x:(-x[1],x[0])): print(n,len(fc[tok]),tok)
for b,ln,tok in sub: print('SUB',b,ln,tok)
EOF

```
Shapes 2 and 3 need a math-span parser, because a unit can follow a closing delimiter or precede an opening one:

```bash
python3 - "$L" <<'EOF'
import sys,re,collections
files=[l for l in sys.argv[1].split('\n') if l.strip()]
U=r'(?:GeV|MeV|TeV|keV|eV|kg|fm|nm|cm|mm|Hz|Pa|Wb|mol|W|J|K|C|N|m|s|g|T)'
def spans(t):
    out=[];i=0;n=len(t);cur=0
    while i<n:
        if t.startswith('$$',i):
            j=t.find('$$',i+2)
            if j<0: break
            out.append((cur,i,False)); out.append((i,j+2,True)); cur=j+2; i=j+2
        elif t[i]=='$' and (i==0 or t[i-1]!='\\'):
            j=i+1
            while j<n and not (t[j]=='$' and t[j-1]!='\\'): j+=1
            if j>=n: break
            out.append((cur,i,False)); out.append((i,j+1,True)); cur=j+1; i=j+1
        else: i+=1
    out.append((cur,n,False)); return out
bare=re.compile(r'^\s*('+U+r')\b'); hyb=re.compile(r'(?<![A-Za-z0-9\'’])('+U+r')\$\^')
nb=nh=0; fb=set(); fh=set()
for f in files:
    b=f.split('/')[-1]; t=open(f,encoding='utf-8').read()
    for s,e,im in spans(t):
        if im or s==0 or t[s-1]!='$': continue
        if bare.match(t[s:e]): nb+=1; fb.add(b)
    for l in t.split('\n'):
        for m in hyb.finditer(l): nh+=1; fh.add(b)
print('bare',nb,len(fb),'hybrid',nh,len(fh))
EOF
```
Reproducing the brief's two shape counts, and showing why they differ:

```bash
grep -ohE '\$[ ]+(GeV|MeV|TeV|keV|eV|kg|fm|nm|cm|mm|Hz|Wb|Pa|K|J)\b' $L | wc -l   # 174, 17 files (no bare m, s)
grep -ohE '\$[ ]+(GeV|MeV|TeV|keV|eV|kg|fm|nm|cm|mm|Hz|Wb|Pa|K|J|m|s)\b' $L | wc -l # 198 (adds bare m, s)
grep -ohE '([A-Za-z]+)\$\^' $L | wc -l                                              # 34 word-superscripts
```

## 6. The five shapes the token scan misses

### 6.1 Coverage of this slice

| shape | occurrences | files |
|---|---:|---:|
| 1. `\mathrm{unit}` inside math | 548 | 48 |
| 2. bare unit after a math run (`$420$ MeV`, `$6.9\times10^{-7}$ m`) | 202 | 21 |
| 2′. same, unit list without bare `m`, `s` (the brief's rule) | 174 | 17 |
| 3. hybrid (`GeV$^{-2}$`, `m$^{-3}$`, `kg m s$^{-1}$`) | 31 | 8 |
| 3′. same, admitting the table header `Mass$^2$` (the brief's rule) | 32 | 8 |
| 4. unit word in prose (`in kilograms`, `a centimetre`) | 6 | 4 |
| 5. table header naming a unit (`(kg)`, `(GeV)`) | 8 rows | 5 |
| 6. per-unit symbol on an operator (`l_P^{2}\Box`, quotient over a Planck unit) | 1 | 1 |

Shape 1 and shape 2 overlap on nothing: a token inside math is never a bare unit. Shape 3 overlaps shape 2 wherever a compound such as `kg m s$^{-1}$` is written, since its `kg` is bare and its `s` is hybrid.

### 6.2 Bare units after a math run

| file | occurrences | lines |
|---|---:|---|
| electric-screening-without-magnetic-screening-the-corner-s-one-classical-length.md | 26 | 15, 16, 30, 56, 57, 60, 75, 76, 108, 118, 121, 124, 131, 132, 133, 135, 140, 141, 155, 156, 157, 160 |
| fermi-s-constant-the-dimension-six-coefficient-that-became-a-parameter.md | 23 | 11, 30, 37, 51, 52, 68, 74, 86, 87, 90, 97, 100, 102, 103, 189, 204, 205, 207 |
| matching-at-m-c.md | 22 | 69, 79, 80, 113, 127, 169, 170, 197, 201, 203, 210, 218, 224, 234, 235 |
| confinement-is-a-statement-about-the-spectrum-not-a-term-of-the-density.md | 20 | 16, 60, 63, 73, 82, 96, 102, 103, 110, 131, 132, 142, 152, 153 |
| positronium-the-bound-state-of-the-pair-the-corner-integrated-out.md | 19 | 12, 33, 34, 35, 90, 142, 177, 181, 189, 190, 194, 202, 218, 225, 239, 241 |
| dimensional-transmutation-makes-two-coordinates-one.md | 14 | 14, 28, 74, 75, 78, 79, 84, 104, 118, 120, 132, 139, 152 |
| colour-coulomb-c-f-equals-four-thirds-and-the-potential-that-sets-the-tower.md | 13 | 16, 103, 104, 107, 108, 129, 130, 133, 134, 157 |
| debye-screening-the-debye-length-and-where-h-re-enters-a-classical-length.md | 12 | 35, 169, 170, 171, 205, 208, 209, 231 |
| lambda-equals-the-electron-mass-against-the-projections-m-w-two-cuts-that-must-not-be-confused.md | 11 | 10, 13, 36, 146, 201, 202, 226, 240 |
| exercise-the-relativistic-kinematics-of-a-two-body-decay.md | 10 | 280, 308, 327, 332 |
| hadron-structure-from-qcd-the-bound-state-problem.md | 10 | 138, 152, 158, 171, 252, 253, 256, 301, 318, 343 |
| rank-five-from-three-the-weak-factors-as-a-condensate-index.md | 8 | 243, 272, 273, 297, 310, 311 |
| landau-levels-in-biquaternionic-form.md | 3 | 207 |
| meson-mixing-rare-decays-and-the-unitarity-triangle-as-a-closure-test.md | 3 | 180, 181, 182 |
| exercise-four-momentum-conservation-in-a-collision.md | 2 | 246 |
| ai-physics-review.md | 1 | 432 |
| asymptotic-freedom-and-the-running-of-the-strong-coupling.md | 1 | 176 |
| dirac-matter-graphene-dirac-cones-and-topological-insulators-in-biquaternionic-form.md | 1 | 204 |
| electroweak-precision-observables-the-oblique-parameters-s-t-u.md | 1 | 266 |
| fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.md | 1 | 165 |
| maxwells-theory-on-non-commutative-spaces-and-quaternions.md | 1 | 345 |
| **TOTAL** | **202** | |

By unit: GeV 66, MeV 34, kg 26, TeV 19, m 16, fm 15, eV 13, s 8, K 2, T 1, nm 1, Wb 1.

### 6.3 Hybrid units

| file | occurrences | line:unit |
|---|---:|---|
| fermi-s-constant-the-dimension-six-coefficient-that-became-a-parameter.md | 13 | 11:GeV, 30:GeV, 37:GeV, 44:GeV, 52:GeV, 52:TeV, 68:GeV, 87:GeV, 87:GeV, 90:GeV, 102:GeV, 103:GeV, 204:GeV |
| hadron-structure-from-qcd-the-bound-state-problem.md | 9 | 213:s, 224:s, 252:s, 253:s, 256:s, 256:s, 262:s, 262:s, 320:s |
| meson-mixing-rare-decays-and-the-unitarity-triangle-as-a-closure-test.md | 3 | 180:s, 181:s, 182:s |
| debye-screening-the-debye-length-and-where-h-re-enters-a-classical-length.md | 2 | 205:m, 208:m |
| asymptotic-freedom-and-the-running-of-the-strong-coupling.md | 1 | 176:m |
| exercise-the-relativistic-kinematics-of-a-two-body-decay.md | 1 | 280:s |
| fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.md | 1 | 165:m |
| landau-levels-in-biquaternionic-form.md | 1 | 207:s |
| **TOTAL** | **31** | |

By unit: `s` 14, `GeV` 12, `m` 4, `TeV` 1. The three `word$^{...}$` forms that are not units — `length$^{2}$/time` (causal-dissipative 134), `Mass$^2$` (fixing-the-representative 153, a table header), `magnitude$^2$` (radiation 526) — are excluded; admitting `Mass$^2$` gives the brief's 32.

### 6.4 Unit words in prose

| file:line | word | text |
|---|---|---|
| asymptotic-freedom…:89 | kilograms | "A mass in this article is written in kilograms" |
| debye-screening…:162 | centimetre | "for the ionosphere it is of order a centimetre" |
| electroweak-precision…:250 | kilogram | "the reference mass must be quoted to the kilogram" |
| hadron-structure…:157 | kilograms | "To convert to kilograms one needs $a$" |
| introduction-to-the-biquaternion-universe:195 | metres | "Real coordinates of the material sector, all four in metres" |
| introduction-to-the-biquaternion-universe:196 | metres | "Real coordinates of the informational sector, all four in metres" |

Excluded after reading every candidate: 272 `second`/`seconds` (ordinal — "the second term", "second law", "second variation"), 53 `Coulomb` (the Coulomb term/field, a name), 27 `Gram` (Gram matrix), 10 `Newton` (Newton's constant), 8 `meter` (the article title "content-meter"), 3 `Gauss` (Gauss's law), 2 `day` ("every day"), 1 `ampere` in a link slug (`ampere-without-maxwells-addition…`).

### 6.5 Headers that name a unit

| file:line | header cell | unit named |
|---|---|---|
| asymptotic-freedom-and-the-running-of-the-strong-coupling.md:111 | `$Q$ (GeV)` | GeV |
| asymptotic-freedom-and-the-running-of-the-strong-coupling.md:148 | `$\Lambda$ (MeV)` | MeV |
| asymptotic-freedom-and-the-running-of-the-strong-coupling.md:184 | `$\alpha_s(2\ \mathrm{GeV})$` | GeV, inside math |
| causal-dissipative-fluid-physics-in-biquaternionic-form.md:136 | `$D_{\mathrm{th}}/c$ (fm)` and `$\tau_{q}$ (fm/$c$)` | fm, twice |
| electroweak-precision-observables-the-oblique-parameters-s-t-u.md:197 | `$m_1$, $m_2$ (kg)` | kg |
| fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.md:120 | `$M_{\xi_{\pm}}$ (kg)` and `$M_{\xi_{0}}$ (kg)` | kg, twice |
| fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.md:327 | `$M_{\xi_{\pm}}$ (kg)` and `$M_{\xi_{0}}$ (kg)` | kg, twice |
| hadron-structure-from-qcd-the-bound-state-problem.md:213 | `Value at $Q^{2}\approx8.6\times10^{-37}$ (kg m s$^{-1}$)$^{2}$` | kg, m, s |

### 6.6 Per-unit symbols on operators

`l_P`, `t_P`, `m_P`, `E_P`, `T_P`, `q_P` as quantities: **0 occurrences in all 50 files.** No display carries `l_P^{2}\Box`, `l_P^{4N}`, `l_P^{-2N}` or `1/l_P`.

Present instead:

| file:line | form | note |
|---|---|---|
| minimal-coupling-and-the-total-action-with-the-standard-model.md:194 | `(m_{p}/M_{\mathrm{Pl}})^{2}=5.9\times10^{-39}` | quotient over a Planck unit, and the reduced mass |
| epsilon-is-one-over-gamma-beta…:258 | `A\,e^{iS/\hbar}` | `\hbar`, not `h` |
| fermi-s-constant…:98 | `\hbar/\tau` | `\hbar`, not `h` |
| fermi-s-constant…:188 | `\hbar` listed beside `e` | `\hbar`, not `h` |

## 7. Authority check

The entries of `articles_physics/physics-units-and-the-original-planck-units.md` were recomputed from $h$, $c$, $G$, $k_B$ and the unrationalized $\epsilon_0=4\pi\times8.854\,187\,812\,8\times10^{-12}$. The recomputation used the SI definitions, not the printed table.

| entry | recomputed (7 s.f.) | units article | the brief |
|---|---|---|---|
| $1\ \mathrm{m}$ | $2.468\,313\times10^{34}$ | $2.468\,313\times10^{34}$ | $2.468\,312\times10^{34}$ |
| $1\ \mathrm{s}$ | $7.399\,815\times10^{42}$ | $7.399\,815\times10^{42}$ | $7.399\,816\times10^{42}$ |
| $1\ \mathrm{kg}$ | $1.833\,009\times10^{7}$ | $1.833\,009\times10^{7}$ | $1.833\,009\times10^{7}$ |
| $1\ \mathrm{K}$ | $2.815\,830\times10^{-33}$ | $2.815\,830\times10^{-33}$ | $2.815\,830\times10^{-33}$ |
| $1\ \mathrm{J}$ | $2.039\,497\times10^{-10}$ | $2.039\,497\times10^{-10}$ | $2.039\,497\times10^{-10}$ |
| $1\ \mathrm{C}$ | $2.127\,073\times10^{17}$ | $2.127\,073\times10^{17}$ | $2.127\,073\times10^{17}$ |
| $1\ \mathrm{GeV}$ | $3.267\,635\times10^{-20}$ | $3.267\,635\times10^{-20}$ | $3.267\,634\times10^{-20}$ |

The article is right on all seven against an independent recomputation. The brief differs in the seventh digit on three: $1\ \mathrm{m}$, $1\ \mathrm{s}$, $1\ \mathrm{GeV}$. The article wins, as instructed.

Also reproduced: $E_P=3.060\,318\times10^{19}\ \mathrm{GeV}$; the $\hbar$-built reduced energy $1.220\,890\times10^{19}\ \mathrm{GeV}$; $q_P=4.701\,297\times10^{-18}\ \mathrm{C}$; $\epsilon_0$ unrationalized $=1.112\,650\times10^{-10}\ \mathrm{F\,m^{-1}}$, exactly $4\pi$ times the SI value; $\alpha_u=1.161\,410\times10^{-3}=1/861.023$; $m_e/m_P=1.669\,758\times10^{-23}$.

### 7.1 The trap is live in this slice

Four files state the Planck mass as $1.22\times10^{19}\ \mathrm{GeV}$ — the $\hbar$-built reduced mass, $\sqrt{2\pi}$ below the set's $3.060\times10^{19}$:

| file:line | text |
|---|---|
| a-bound-is-not-an-error-bar-the-weight-above-strong-coupling.md:214 | `$M_P=1.22\times10^{19}\ \mathrm{GeV}$` |
| a-remainder-becomes-a-cause.md:48 | `$M_{P}=1.22\times10^{19}\ \mathrm{GeV}$` |
| one-number-one-line-turning-a-single-imported-coupling-into-every-scale-in-the-phase.md:43 | `$M_P=1.22\times10^{19}\ \mathrm{GeV}$` |
| one-point-eight-five-per-cent-of-nothing.md:45 | `$M_{P}=1.22\times10^{19}\ \mathrm{GeV}$` |

Faithful conversion gives $0.3987$, not $1$. Reported, not resolved: whether these cutoffs are meant to be reduced is physics.

## 8. Where the numbers disagree

| claim | value | measured here | what the difference is |
|---|---|---|---|
| bare units | 174 in 17 files | 202 in 21 | the brief's unit list omits bare `m` and `s`; adding them on one line gives 198, and 4 more sit after a line break |
| hybrid units | 32 in 8 files | 31 in 8 | the 32nd is `Mass$^2$`, a table header on a word, not a unit |
| prose unit words | 75 in 45 files | 6 in 4 | the brief's set is wider than unit-sense prose; mine excludes ordinals and names |
| corpus `\mathrm` units | 2071 in 331 files (brief) | 1840 in 196 (rough) | the shard census of 2026-12-05 says 1779 in 200; the brief's two sources already disagree, and a rough recount lands near the census, not the brief |

One more, not a unit question: the brief's operation is conversion, which edits articles; this slice was commissioned as a read-only inventory. Nothing was converted.

