# __Planck Units: The Conventions__

## Status

Internal working note, 2026-12-05. The single statement of the Planck conventions.

**What this note is.** The constants, the scales, the rule, the residues, the working table, the conversion factors and the interlock, each stated once. It is not a procedure. The procedure that applies these conventions to an article is *Migration to Original Planck Ratios: Step One*.

**Why it is separate.** A procedure that restates its conventions drifts from them. The conventions are fixed here; the procedure points at them and never repeats a table.

**Which set these are.** The scales below are the *reduced* ones, built from $h/(2\pi)$; Planck's own 1899 definitions use $h$ and are $\sqrt{2\pi}$ larger in every scale that carries the action. The original set, its numbers and the ledger of what the difference costs are in *Original Planck Units: The 1899 Set*. Nothing else in this note is affected: $l_P=ct_P$ and $l_P/m_P=G/c^{2}$ hold in both sets, and the $2\pi$ residue of Sec. 4 is the same $2\pi$ seen from the other side.

**The file is pure ASCII.** The corpus's charge glyph is spelled $q_{\mathrm{chg}}$ here so that the note renders identically in every editor and pipeline.

**Contents.** Sec. 1 Constants; Sec. 2 Scales; Sec. 3 Rule; Sec. 4 Residues; Sec. 5 Working Table; Sec. 6 Conversion Factors; Sec. 7 Interlock; Sec. 8 The Fold; Sec. 9 Summary. Cite a section by number from the procedure.

## 1. The Constants

**Six constants enter, and the table lists the action as a seventh row.** The six are $c$, $h$, $G$, $k_B$, $\epsilon_0$ and $e$; $h/(2\pi)$ is listed beside $h$ because it, and not $h$, is the action anchor the scales are built from.

| Constant | Symbol | Dimension | Value |
|---|---|---|---|
| Speed of light | $c$ | $\mathrm{L}\,\mathrm{T}^{-1}$ | $299\,792\,458\ \mathrm{m\,s^{-1}}$ |
| Planck constant | $h$ | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}$ | $6.626\,070\,15\times10^{-34}\ \mathrm{J\,s}$ |
| Action over $2\pi$ | $h/(2\pi)$ | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}$ | $1.054\,572\times10^{-34}\ \mathrm{J\,s}$ |
| Gravitational constant | $G$ | $\mathrm{M}^{-1}\,\mathrm{L}^{3}\,\mathrm{T}^{-2}$ | $6.674\,30\times10^{-11}\ \mathrm{m^{3}\,kg^{-1}\,s^{-2}}$ |
| Boltzmann constant | $k_B$ | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-2}\,\Theta^{-1}$ | $1.380\,649\times10^{-23}\ \mathrm{J\,K^{-1}}$ |
| Vacuum permittivity | $\epsilon_0$ | $\mathrm{Q}^{2}\,\mathrm{M}^{-1}\,\mathrm{L}^{-3}\,\mathrm{T}^{2}$ | $8.854\,188\times10^{-12}\ \mathrm{F\,m^{-1}}$ |
| Elementary charge | $e$ | $\mathrm{Q}$ | $1.602\,176\,634\times10^{-19}\ \mathrm{C}$ |

**The corpus writes $h$ and keeps the $2\pi$.** There is no barred letter anywhere in the corpus. The action anchor is $h/(2\pi)$, and the $2\pi$ is written out at every step.

## 2. The Scales

**The defining three.** The Planck length, time and mass are the unique combinations of $c$, $h/(2\pi)$ and $G$ carrying those dimensions:

$$
l_P=\sqrt{\frac{hG}{2\pi c^{3}}},\qquad t_P=\sqrt{\frac{hG}{2\pi c^{5}}},\qquad m_P=\sqrt{\frac{hc}{2\pi G}} .
$$

They interlock: $l_P=ct_P$ and $l_P/m_P=G/c^{2}$ exactly.

**The full set.** One scale per dimension, including speed, action and charge.

| Quantity | Formula | Dimension | Value |
|---|---|---|---|
| Planck length | $l_P=\sqrt{\dfrac{hG}{2\pi c^{3}}}$ | $\mathrm{L}$ | $1.616\,255\times10^{-35}\ \mathrm{m}$ |
| Planck time | $t_P=\sqrt{\dfrac{hG}{2\pi c^{5}}}$ | $\mathrm{T}$ | $5.391\,246\times10^{-44}\ \mathrm{s}$ |
| Planck mass | $m_P=\sqrt{\dfrac{hc}{2\pi G}}$ | $\mathrm{M}$ | $2.176\,434\times10^{-8}\ \mathrm{kg}$ |
| Planck speed | $c$ | $\mathrm{L}\,\mathrm{T}^{-1}$ | $2.997\,925\times10^{8}\ \mathrm{m\,s^{-1}}$ |
| Planck action | $h/(2\pi)$ | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}$ | $1.054\,572\times10^{-34}\ \mathrm{J\,s}$ |
| Planck temperature | $T_P=\dfrac{m_Pc^{2}}{k_B}$ | $\Theta$ | $1.416\,784\times10^{32}\ \mathrm{K}$ |
| Planck energy | $E_P=m_Pc^{2}$ | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-2}$ | $1.956\,082\times10^{9}\ \mathrm{J}$ |
| Planck momentum | $p_P=m_Pc$ | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-1}$ | $6.524\,786\ \mathrm{kg\,m\,s^{-1}}$ |
| Planck force | $F_P=\dfrac{c^{4}}{G}$ | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-2}$ | $1.210\,256\times10^{44}\ \mathrm{N}$ |
| Planck power | $E_P/t_P=\dfrac{c^{5}}{G}$ | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-3}$ | $3.628\,255\times10^{52}\ \mathrm{W}$ |
| Planck frequency | $f_P=\dfrac{1}{2\pi t_P}$ | $\mathrm{T}^{-1}$ | $2.952\,099\times10^{42}\ \mathrm{Hz}$ |
| Planck angular frequency | $\omega_P=\dfrac{1}{t_P}$ | $\mathrm{T}^{-1}$ | $1.854\,859\times10^{43}\ \mathrm{rad\,s^{-1}}$ |
| Planck wave number | $\nu_P=\dfrac{1}{2\pi l_P}$ | $\mathrm{L}^{-1}$ | $9.848\,856\times10^{33}\ \mathrm{m^{-1}}$ |
| Planck angular wave number | $2\pi\nu_P=\dfrac{1}{l_P}$ | $\mathrm{L}^{-1}$ | $6.187\,142\times10^{34}\ \mathrm{rad\,m^{-1}}$ |
| Planck area | $l_P^{2}$ | $\mathrm{L}^{2}$ | $2.612\,280\times10^{-70}\ \mathrm{m^{2}}$ |
| Planck volume | $l_P^{3}$ | $\mathrm{L}^{3}$ | $4.222\,111\times10^{-105}\ \mathrm{m^{3}}$ |
| Planck density | $\dfrac{m_P}{l_P^{3}}$ | $\mathrm{M}\,\mathrm{L}^{-3}$ | $5.154\,849\times10^{96}\ \mathrm{kg\,m^{-3}}$ |
| Planck acceleration | $\dfrac{l_P}{t_P^{2}}$ | $\mathrm{L}\,\mathrm{T}^{-2}$ | $5.560\,726\times10^{51}\ \mathrm{m\,s^{-2}}$ |
| Planck charge | $q_P=\sqrt{4\pi\epsilon_0\dfrac{hc}{2\pi}}$ | $\mathrm{Q}$ | $1.875\,546\times10^{-18}\ \mathrm{C}$ |

**Composite dimensions take the same product of scales.** A pressure or energy density is $F_P/l_P^{2}=E_P/l_P^{3}=4.632\,947\times10^{113}\ \mathrm{Pa}$. An electric field is $F_P/q_P=6.452\,817\times10^{61}\ \mathrm{V\,m^{-1}}$; a magnetic field is that over $c$, $2.152\,428\times10^{53}\ \mathrm{T}$. A rate is $1/t_P$; a cross-section is $l_P^{2}$.

## 3. The Rule

**Every dimensional quantity is replaced by its ratio to the scale of its own dimension:**

$$
m\;\longmapsto\;\frac{m}{m_P},\qquad
r\;\longmapsto\;\frac{r}{l_P},\qquad
t\;\longmapsto\;\frac{t}{t_P},\qquad
E\;\longmapsto\;\frac{E}{E_P},
$$

and the same for every other dimension, from Sec. 5. The ratio is dimensionless by construction. No generic letter stands for the quantity: $Q$ is the generic element of the algebra and is spent on nothing else.

**The ratio is a name, not a division.** $\dfrac{m}{m_P}$ is read *the mass in Planck masses*, and written in full. It is not evaluated, not collapsed to a bare $m$, and not replaced by a decimal at the point of writing. Collapsing it is a later, separate declaration, and it is not part of the rule.

**The reading extends to every scale.** $E/E_P$ is the energy in Planck energies; $\lambda/l_P$ is the wavelength in Planck lengths; $q_{\mathrm{chg}}/q_P$ is the charge in Planck charges.

**The ratio stays visible because this step is the ratio layer and not the fold.** *Physics Units and Common Elements Conventions* admits a unit declaration when it is named at the head of the article and its scope is bounded, and Planck units are that declaration for this corpus (Sec. 8). This step does not spend it. Every quantity is written as its ratio, the SI value stays beside it, and no constant is set to one, so no conversion is deleted and nothing needs licensing. The collapse to the bare symbol is the later step, and it is the step that spends the declaration.

## 4. The Residues

**A constant is not a free symbol; it carries a residue.** Substituting the scales into an equation turns each constant into a fixed number. The residues are:

| Constant | Residue | Because |
|---|---|---|
| $c$ | $1$ | the speed anchor is $c$ |
| $G$ | $1$ | $G=l_Pc^{2}/m_P$ exactly, so $G$ is its own scale |
| $h/(2\pi)$ | $1$ | the action anchor is $h/(2\pi)$ |
| $k_B$ | $1$ | $k_B=E_P/T_P$, so $k_B$ is its own scale |
| $4\pi\epsilon_0$ | $1$ | the charge anchor is $4\pi\epsilon_0$, since $q_P^{2}=4\pi\epsilon_0\,hc/(2\pi)$ |
| $h$ | $2\pi$ | $h$ is not the action anchor; $h/(2\pi)$ is |
| $e$ | $e/q_P=\sqrt{\alpha}=0.085\,424\,5$ | $e$ is not the charge anchor; $q_P$ is |

**The $2\pi$ is not an exception, it is a residue.** $h$ divided by the Planck action is $2\pi$. The corpus's rule that the $2\pi$ stays written is satisfied automatically: every $2\pi$ in a converted article is that one residue.

**$\epsilon_0$ alone is $1/(4\pi)$, and that is consistent.** When charge is measured in $q_P$, Coulomb's law $F=q_1q_2/(4\pi\epsilon_0r^{2})$ becomes $F=q_1q_2/r^{2}$ in ratios: the $4\pi$ in $4\pi\epsilon_0$ cancels the $4\pi$ of the law, which is why the anchor is the combination $4\pi\epsilon_0$ and not $\epsilon_0$.

**$\sqrt{\alpha}$ is present in step one.** The elementary charge leaves $\sqrt{\alpha}$, not $1$. Setting $q_P=1$ and $4\pi\epsilon_0=1$ is the separate Coulomb fold, which the corpus admits as a declaration and which does not change any ratio of step one.

## 5. The Working Table

**The operational form of the rule.** Every quantity an article can carry falls in one of these rows. The symbol column gives the glyph the corpus fixes where it fixes one, and otherwise names the quantity so the article's own letter stands.

| Quantity | Glyph the corpus fixes | Replaced by |
|---|---|---|
| mass | $m$, never a count and never an index | $m/m_P$ |
| length, radius, coordinate | $r$, $x$, $r_\imath$ | $r/l_P$ |
| time in seconds | $t$ | $t/t_P$ |
| proper time | $\tau$, one per world line | $\tau/t_P$ |
| wavelength | $\lambda$; $\lambda_m$, $\lambda_\Phi$, $\lambda_t$ | $\lambda/l_P$ |
| wave number | $\nu=1/\lambda$; three per particle, $\nu_m$, $\nu_\Phi$, $\nu_t'$ | $\nu\,l_P$ |
| frequency in hertz | $f$, or the angular $\omega=2\pi f$ | $f\,t_P$ |
| energy | $E$ | $E/E_P$ |
| momentum | $p_\Phi$, $p_\imath$ | $p/p_P$ |
| force | $F$ | $F/F_P$ |
| temperature | $T$ | $T/T_P$ |
| charge | $q_{\mathrm{chg}}$; the elementary charge $e$ | $q_{\mathrm{chg}}/q_P$ |
| velocity | $v$ | $v/c$ |
| action | $S$ | $S/(h/(2\pi))$ |
| mass density | $\rho_{\mathrm{num}}$ | $\rho\,l_P^{3}/m_P$ |
| energy density | $w_{\mathrm{fl}}$ | $w\,l_P^{3}/E_P$ |
| pressure | $p_{\mathrm{th}}$, $p_{\mathrm{qnt}}$ | $p\,l_P^{3}/E_P$ |
| area, cross-section | the article's letter; the corpus fixes none | $\sigma/l_P^{2}$ |
| volume | the article's letter; the corpus fixes none | $V/l_P^{3}$ |
| acceleration | the article's letter; the corpus fixes none | $a\,t_P^{2}/l_P$ |
| power, luminosity | the article's letter; the corpus fixes none | $P\,t_P/E_P$ |

**The wave number is $\nu$.** It is the number of turns per unit length, $\nu=1/\lambda$. The angular wave number $k=2\pi\nu$, radians per length, is not used in this corpus: an article that meets $k$ has met the angular wave number there, and the turns-per-length here. A particle has three, $\nu_m$, $\nu_{\Phi}$ and $\nu_t'$, with $\nu_t'^{\,2}=\nu_{\Phi}^{2}+\nu_m^{2}$. The letter $\nu$ is never an index, never a frequency in hertz, never a particle species and never a wavelength; the space index is the dotless $\imath$.

**The three wave numbers and the three wavelengths interlock.** $\lambda_m=1/\nu_m=h/(mc)$, $\lambda_\Phi=1/\nu_\Phi=h/p_\Phi$, $\lambda_t=1/\nu_t'=hc/E$. The reciprocal of a wavelength is a wave number and nothing else, so $1/(2\pi\nu_m)$ is a length written as a quotient and never given a glyph of its own.

**The reserved letters bind the glyph column.** An angle is $\theta$, a scale is $\varrho$, a wave number $\nu$, a wavelength $\lambda$, an eigenvalue $\eta$, the imaginary $i$, the speed $c$, the sectors $\Phi$ and $\Psi$, the proper time $\tau$, the mass $m$; the generic element is $Q$ and the generic field $\xi$. A quantity in the table above whose glyph would be $\lambda$, $\nu$, $\tau$ or $Q$ takes another letter, and a scalar that is none of the eleven takes $\digamma$ with a role label. The dimension column reproduces the letters $\mathrm{L}$, $\mathrm{T}$, $\mathrm{M}$, $\Theta$, $\mathrm{Q}$ of the units article, which stand in tables and nowhere in an expression.

## 6. The Conversion Factors

**Multiplying a value in an SI unit by the entry gives its value in Planck units.**

| 1 SI unit | In Planck units |
|---|---|
| $1\ \mathrm{m}$ | $6.187\,142\times10^{34}$ |
| $1\ \mathrm{s}$ | $1.854\,859\times10^{43}$ |
| $1\ \mathrm{kg}$ | $4.594\,671\times10^{7}$ |
| $1\ \mathrm{K}$ | $7.058\,238\times10^{-33}$ |
| $1\ \mathrm{J}$ | $5.112\,261\times10^{-10}$ |
| $1\ \mathrm{C}$ | $5.331\,781\times10^{17}$ |
| $1\ \mathrm{eV}$ | $8.190\,745\times10^{-29}$ |
| $1\ \mathrm{GeV}$ | $8.190\,745\times10^{-20}$ |
| $1\ \mathrm{m\,s^{-1}}$ | $3.335\,641\times10^{-9}$ |
| $1\ \mathrm{J\,s}$ | $9.482\,522\times10^{33}$ |
| $1\ \mathrm{N}$ | $8.262\,718\times10^{-45}$ |
| $1\ \mathrm{m^{-2}}$ | $2.612\,280\times10^{-70}$ |

**The factors and the direct division must agree.** The electron mass $9.109\,384\times10^{-31}\ \mathrm{kg}$ times $4.594\,671\times10^{7}$ is $4.185\,462\times10^{-23}$, which is $m/m_P$ computed directly.

## 7. The Interlock

**At rest, one number carries three of the scales.**

$$
\frac{E_{\mathrm{rest}}}{E_P}=\frac{m}{m_P}=\frac{T}{T_P}=2\pi\,\nu_m l_P .
$$

The rest energy is $E_{\mathrm{rest}}=mc^{2}$ and the temperature is $T=mc^{2}/k_B$, so those three are one number; the mass wave number is its $2\pi$ reciprocal, because $\nu_m=mc/h$ and $m_Pc\,l_P=h/(2\pi)$.

**The qualifier is not decoration.** In general $E=\gamma mc^{2}$, so $E/E_P=m/m_P$ only at rest. A reader who checks the chain against a moving electron finds that it fails, and it should: away from rest the energy is carried by the temporal wave number,

$$
\frac{E}{E_P}=2\pi\,\nu_t' l_P ,
$$

which follows from $\nu_t'=E/(hc)$ and $hc/l_P=m_Pc^{2}=E_P$. At rest $\nu_t'=\nu_m$ and the two chains coincide; in motion $\nu_t'>\nu_m$.

**The momentum carries a third scale the same way.**

$$
\frac{p}{p_P}=2\pi\,\nu_\Phi l_P ,
$$

from $\nu_\Phi=p/h$ and $h/(2\pi l_P)=m_Pc=p_P$.

**The triangle is homogeneous.** $\nu_t'^{\,2}=\nu_\Phi^{2}+\nu_m^{2}$ survives multiplication by $l_P^{2}$, so the substitution changes no triangle: it is the same relation read in Planck units.

**The interlock is the consistency condition of any converted article.** Two ratios of one physical object that disagree mean one of them was converted with the wrong factor. For a moving object the energy takes the temporal chain and the mass keeps the mass chain; using the mass chain for a kinetic energy is the standard error.

## 8. The Fold

**The declaration exists now, and this is its form.** *Physics Units* admits a named unit declaration at the head of an article, so full Planck units are written once as

$$
c=G=\frac{h}{2\pi}=k_B=4\pi\epsilon_0=1,
$$

with $h$ left at $2\pi$ and $e$ at $\sqrt{\alpha}$. The five settings delete five conversions; the named system is the licence, and the head of the article is where the licence is written.

**The barred letter stays out.** The action is set to one under its own name, $h/(2\pi)$. The corpus still writes no barred letter, because that letter hides the $2\pi$ and the $2\pi$ is exactly what the residue table spends.

**The fold is not step one.** Step one writes $m/m_P$ with the SI value beside it and sets nothing to one. The fold is the later step that replaces the visible ratio by its bare value. It is admitted from the head of an article and never in the middle of a display that has already used the ratio form.

**Every ratio of step one survives the fold.** The fold changes the writing and not a single value. What remains on the page is the residue table: $h$ to $2\pi$, $e$ to $\sqrt{\alpha}$, and the rest to $1$.

## 9. Summary

**Six constants, one scale per dimension.** $c$, $h$ and $h/(2\pi)$, $G$, $k_B$, and for charge $\epsilon_0$ and $e$. The scale of each dimension is listed, and composites take products.

**The rule maps a quantity to its ratio:** $m\mapsto m/m_P$, $r\mapsto r/l_P$, and the same for every dimension  -  a name in Planck units and never a collapse.

**The residues are fixed numbers.** $c$, $G$, $h/(2\pi)$, $k_B$ and $4\pi\epsilon_0$ map to $1$; $h$ maps to $2\pi$; $e$ maps to $\sqrt{\alpha}=0.085\,424\,5$.

**The conversion factors reproduce the direct division**, and the interlock is the check.
