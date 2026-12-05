# __Original Planck Units: The 1899 Set__

## Status

Internal working note, 2026-12-05. The provenance companion to *Physics Units and the Original Planck Units*, which adopts this set in §*The Original Planck Units*.

**What this note is.** Planck's natural units as he defined them in 1899: length, mass, time and temperature built from $c$, $G$ and $h$. The set that *Physics Units and the Original Planck Units* states is this one; the set the literature states is the later reduced set, built from $h/(2\pi)$ instead of $h$. The two differ by $\sqrt{2\pi}$ in every scale that carries the action, and the difference is not a rewriting: it is a choice of which equality defines the scale.

**Why it is not pedantry.** A factor of $\sqrt{2\pi}$ on a length survives in a table with two significant figures ($1.6$ against $4.1$) but disappears in the order of magnitude $10^{-35}\ \mathrm{m}$ by which Planck scales are usually quoted, and it is fatal in a claim such as "the Planck length is the Compton wavelength of the Planck mass". Under $h$ that sentence is exactly true of the plain Compton wavelength; under $h/(2\pi)$ it is true only of the reduced one, and the plain one is $2\pi$ times longer. The corpus writes $2\pi$ out at every step and never hides it in a letter, so it is the corpus, of all places, that must keep its Planck set straight.

**Contents.** Sec. 1 Provenance; Sec. 2 The definitions; Sec. 3 The numbers; Sec. 4 What the set asserts; Sec. 5 Why the reduced set took over; Sec. 6 The ledger; Sec. 7 The third candidate; Sec. 8 Which set this corpus uses; Sec. 9 The audit; Sec. 10 Summary.

## 1. Provenance

**The paper.** Max Planck, "Ueber irreversible Strahlungsvorgaenge", *Sitzungsberichte der Koeniglich Preussischen Akademie der Wissenschaften zu Berlin* **5** (1899) 440-480. At the end of it he proposes units of length, mass, time and temperature that depend on no terrestrial body.

**The constants he had in hand.** The two constants of the radiation law, which he wrote $a$ and $b$, together with the gravitational constant, which he wrote $f$. In the notation that settled after 1900 the pair is $h$ and $k_B$. So "Planck's units are built from $c$, $G$, $h$ and $k_B$" is a statement in later letters about constants he already had.

**It is one year early.** The paper is 1899; the quantum hypothesis is December 1900. The action constant entered through the Wien approximation to the black-body law, before it had a quantum to belong to.

**The claim he made for the units.** That units so built are independent of special bodies or substances and therefore keep their meaning *for all times and for all, including extraterrestrial and non-human, cultures*  -  the sentence that makes them natural rather than conventional. It is a metrological claim, not a quantum one, and it survives the later quantum reading unchanged.

**He used no barred letter, and could not have.** The barred symbol for $h/(2\pi)$ was introduced by Dirac in a paper received in December 1926 and published in 1927, the one that put the emission and absorption of radiation into quantum-field form; this corpus does not write it at all. The quantity $h/(2\pi)$ is older than the symbol  -  it is the unit of angular momentum in Bohr's 1913 quantization  -  but in 1899 neither the quantity nor the letter was in play. Planck's action constant is $h$, whole.

**Hence the historical fact this note records.** The Planck scales of the modern literature are not Planck's. His definitions differ from them by a factor of $\sqrt{2\pi}$, because the modern definitions use $h/(2\pi)$ where he used $h$. The modern set is the reduced set; his is the original one.

## 2. The Definitions

**The original three.** The unique combinations of $c$, $h$ and $G$ carrying the dimensions of length, time and mass:

$$
l_P=\sqrt{\frac{hG}{c^{3}}},\qquad
t_P=\sqrt{\frac{hG}{c^{5}}},\qquad
m_P=\sqrt{\frac{hc}{G}} .
$$

**The rest of the set follows from these and from the constants.** Planck's own four are length, mass, time and temperature; $E_P$, $f_P$, $\nu_P$ and $p_P$ are those four read through $c$ and $h$, and the charge row is the one addition, since a charge scale needs $\epsilon_0$ and 1899 had no use for it. The addition costs nothing here: $q_P$ appears only in the ledger's charge row.

$$
E_P=m_Pc^{2}=\sqrt{\frac{hc^{5}}{G}},\qquad
T_P=\frac{E_P}{k_B}=\sqrt{\frac{hc^{5}}{Gk_B^{2}}},\qquad
f_P=\frac{1}{t_P},\qquad
\nu_P=\frac{1}{l_P},\qquad
p_P=m_Pc,\qquad
q_P=\sqrt{4\pi\epsilon_0hc}.
$$

**The scale is one object in every dimension.** Every entry is $m_P$ read through a constant: $l_P=h/(m_Pc)$ is its Compton wavelength, $t_P=l_P/c$ its light-crossing time, $f_P=m_Pc^{2}/h$ its rest frequency, $T_P$ its rest temperature, $p_P$ its rest momentum. Nothing independent enters.

**The interlock is exact and carries no $2\pi$.**

$$
l_Pm_P=\frac{h}{c},\qquad
E_Pt_P=h,\qquad
p_Pl_P=h,\qquad
E_P=hf_P,\qquad
\frac{l_P}{m_P}=\frac{G}{c^{2}} .
$$

Each identity is one quantum, whole. That is what the $h$-based set buys: the action of one Planck cell in each dimension is $h$, not a radian's worth of it.

**With the reduced constant in place the same construction gives the reduced set,** which is the literature's and is no longer the corpus's:

$$
l_P^{\mathrm{red}}=\sqrt{\frac{hG}{2\pi c^{3}}}=\frac{l_P}{\sqrt{2\pi}},\qquad
m_P^{\mathrm{red}}=\sqrt{\frac{hc}{2\pi G}}=\frac{m_P}{\sqrt{2\pi}},
$$

and the same division for $t$, $E$, $T$, $p$ and $q$. Speeds, forces, powers and every combination of $c$ and $G$ alone  -  $c$, $c^{4}/G$, $c^{5}/G$, $c^{2}/G$  -  are untouched, because they never contained the action.

## 3. The Numbers

**The two sets side by side, computed with the 2019 SI values of the constants.** The ratio of each single scale is $\sqrt{2\pi}=2.506\,628\,275$; the two composites in the last rows take products of scales and are explained below. The $\sqrt{2\pi}$ is not $2\pi$: it is the square root of the action ratio $h/(h/2\pi)$, and confusing the two is the commonest error in reading such a table.

| Quantity | Original ($h$) | Reduced ($h/(2\pi)$) |
|---|---|---|
| Planck length | $4.051\,351\times10^{-35}\ \mathrm{m}$ | $1.616\,255\times10^{-35}\ \mathrm{m}$ |
| Planck time | $1.351\,385\times10^{-43}\ \mathrm{s}$ | $5.391\,246\times10^{-44}\ \mathrm{s}$ |
| Planck mass | $5.455\,512\times10^{-8}\ \mathrm{kg}$ | $2.176\,434\times10^{-8}\ \mathrm{kg}$ |
| Planck energy | $4.903\,170\times10^{9}\ \mathrm{J}$ | $1.956\,082\times10^{9}\ \mathrm{J}$ |
| Planck energy in GeV | $3.060\,318\times10^{19}\ \mathrm{GeV}$ | $1.220\,890\times10^{19}\ \mathrm{GeV}$ |
| Planck temperature | $3.551\,351\times10^{32}\ \mathrm{K}$ | $1.416\,784\times10^{32}\ \mathrm{K}$ |
| Planck momentum | $16.355\,21\ \mathrm{kg\,m\,s^{-1}}$ | $6.524\,786\ \mathrm{kg\,m\,s^{-1}}$ |
| Planck charge | $4.701\,297\times10^{-18}\ \mathrm{C}$ | $1.875\,546\times10^{-18}\ \mathrm{C}$ |
| Planck frequency | $7.399\,815\times10^{42}\ \mathrm{Hz}$ | $2.952\,099\times10^{42}\ \mathrm{Hz}$ |
| Planck wave number | $2.468\,313\times10^{34}\ \mathrm{m^{-1}}$ | $9.848\,856\times10^{33}\ \mathrm{m^{-1}}$ |
| Planck force | $1.210\,256\times10^{44}\ \mathrm{N}$ | same |
| Planck power | $3.628\,255\times10^{52}\ \mathrm{W}$ | same |
| Planck density | $8.204\,196\times10^{95}\ \mathrm{kg\,m^{-3}}$ | $5.154\,849\times10^{96}\ \mathrm{kg\,m^{-3}}$ |
| Planck acceleration | $2.218\,409\times10^{51}\ \mathrm{m\,s^{-2}}$ | $5.560\,726\times10^{51}\ \mathrm{m\,s^{-2}}$ |

**Density and acceleration invert the factor, because they divide by the scales.** A density divides by $m/l^{3}$, so the original density is the reduced one over $(\sqrt{2\pi})^{2}$; an acceleration divides by $l/t^{2}$, so it is the reduced one over $\sqrt{2\pi}$.

**The conversion factors follow the same division.**

| 1 SI unit | In original Planck units | In reduced |
|---|---|---|
| $1\ \mathrm{m}$ | $2.468\,313\times10^{34}$ | $6.187\,142\times10^{34}$ |
| $1\ \mathrm{s}$ | $7.399\,815\times10^{42}$ | $1.854\,859\times10^{43}$ |
| $1\ \mathrm{kg}$ | $1.833\,009\times10^{7}$ | $4.594\,671\times10^{7}$ |
| $1\ \mathrm{K}$ | $2.815\,830\times10^{-33}$ | $7.058\,238\times10^{-33}$ |
| $1\ \mathrm{J}$ | $2.039\,497\times10^{-10}$ | $5.112\,261\times10^{-10}$ |
| $1\ \mathrm{C}$ | $2.127\,073\times10^{17}$ | $5.331\,781\times10^{17}$ |
| $1\ \mathrm{GeV}$ | $3.267\,635\times10^{-20}$ | $8.190\,745\times10^{-20}$ |

**Planck's own figures are not these, and the difference is not the $\sqrt{2\pi}$.** He evaluated his formulas with the constants of 1899, when $G$ and the radiation constants were known to a few parts in a thousand and worse. The formula is his; the arithmetic above is ours, and it is reproducible from the SI values in *Conventions* Sec. 1.

## 4. What the Set Asserts

**One coincidence and no residue: the Compton wavelength, the gravitational radius and the Planck length are one length.**

$$
\lambda_C(m_P)=\frac{h}{m_Pc}=l_P,\qquad
\frac{Gm_P}{c^{2}}=l_P,\qquad\text{hence}\qquad \lambda_C(m_P)=\frac{Gm_P}{c^{2}} .
$$

The Schwarzschild radius is twice it, $r_s=2Gm_P/c^{2}=2l_P$, and that factor of two is the geometry of the horizon and not a convention.

**The reduced set moves the $2\pi$ onto the quantum side.** There the coincidence is between the *reduced* wavelength and the gravitational radius:

$$
\frac{\lambda_C(m_P^{\mathrm{red}})}{2\pi}=\frac{h/(2\pi)}{m_P^{\mathrm{red}}c}=l_P^{\mathrm{red}}=\frac{Gm_P^{\mathrm{red}}}{c^{2}},
$$

so the plain Compton wavelength of the reduced Planck mass is $2\pi$ Planck lengths. Both statements are true; they are different statements about which length is being called Planck's.

**The action of a Planck cell is one quantum.** $p_Pl_P=h$ and $E_Pt_P=h$. A phase $\exp(2\pi iS/h)$ advances by $2\pi$ across one Planck length at the Planck momentum, and by $1$ in the reduced set, where $p_Pl_P=h/(2\pi)$. The original set counts phase in turns; the reduced set counts it in radians.

**That is the whole of the content difference, and it fixes the frequency rows.** Under $h$, $E=hf$ holds with $f=1/t_P$, so "the Planck frequency" is a frequency in hertz and "the Planck wave number" is turns per metre. Under $h/(2\pi)$, $E=(h/2\pi)\omega$ holds with $\omega=1/t_P$, so $1/t_P$ is an angular frequency in radians per second and $1/l_P$ an angular wave number in radians per metre. The reduced set has no natural cycle; every one of its frequency rows is a radian row. *Conventions* Sec. 2 now carries both rows for that reason: $1/(2\pi t_P)=2.952\,099\times10^{42}\ \mathrm{Hz}$ beside $1/t_P=1.854\,859\times10^{43}\ \mathrm{rad\,s^{-1}}$, and $1/(2\pi l_P)=9.848\,856\times10^{33}\ \mathrm{m^{-1}}$ beside $1/l_P=6.187\,142\times10^{34}\ \mathrm{rad\,m^{-1}}$. Its earlier version printed the angular numbers under the hertz and turns-per-metre labels, which is the slip the reduced normalization invites and the reason the two rows are spelled out here.

**Rest energy, mass and temperature remain one number in either set,** which is the residue-free part:

$$
\frac{E_{\mathrm{rest}}}{E_P}=\frac{m}{m_P}=\frac{T}{T_P}.
$$

The mass wave number is the same number only up to the phase convention: $\nu_m l_P=m/m_P$ under $h$, and $2\pi\nu_m l_P=m/m_P$ under $h/(2\pi)$.

## 5. Why the Reduced Set Took Over

**Because the equations that were written after 1926 carry $h/(2\pi)$ and not $h$.** The Dirac equation carries the reduced constant in front of the derivative, $(i\,h/(2\pi)\,\gamma^{\mu}\partial_{\mu}-mc)\psi=0$; the commutator is $[x,p]=i\,h/(2\pi)$; the mode expansion of a field is a sum over $e^{2\pi i\nu x}$ with $\nu$ the wave number and $2\pi\nu$ the angular one. In that notation the reduced constant is the unit that makes the algebra read cleanly, so the natural units were rebuilt around it, and the rebuilding happened without a decision being recorded: the definitions were simply rewritten with $h/(2\pi)$ in place of $h$.

**The cost is one $2\pi$ per frequency, per wave number, per action, and per charge.** It is paid silently wherever a paper writes "$h/(2\pi)=c=1$" and then quotes a frequency in hertz.

**The benefit is real and is not to be dismissed.** Angular variables are the ones in which rotations, commutators and Fourier transforms are linear; a set that makes $\omega$ and $2\pi\nu$ the natural rows is the right set for quantum field theory, and that is why it won.

**A corpus that writes $2\pi$ out can have both.** It could use the reduced *scales* for bookkeeping and keep the $2\pi$ visible, which is what the no-barred-letter rule already forces. What it cannot do is call the reduced set "Planck's" without saying which of the two it means. That is the only thing this note asks to be fixed.

## 6. The Ledger

**Same physics, two ledgers. Each row is a place the $2\pi$ can sit, and each system puts it somewhere.**

| Row | Original ($h$) | Reduced ($h/(2\pi)$) |
|---|---|---|
| action quantum | $h=1$ | $h/(2\pi)=1$ |
| the other constant's residue | $h/(2\pi)=1/(2\pi)$ | $h=2\pi$ |
| phase per Planck action | $2\pi$ | $1$ radian |
| energy against frequency | $E=hf$, $f=1/t_P$ | $E=(h/2\pi)\omega$, $\omega=1/t_P$ |
| Planck frequency in hertz | $1/t_P$ | $1/(2\pi t_P)$ |
| Planck wave number in turns per metre | $1/l_P$ | $1/(2\pi l_P)$ |
| Compton wavelength of $m_P$ | $l_P$ | $2\pi l_P$ |
| gravitational radius of $m_P$ | $l_P$ | $l_P$ |
| Schwarzschild radius of $m_P$ | $2l_P$ | $2l_P$ |
| elementary charge over $q_P$ | $\sqrt{\alpha/(2\pi)}=0.034\,079$ | $\sqrt{\alpha}=0.085\,424$ |
| black-hole entropy per Planck area | $\pi/2$ | $1/4$ |
| $c$, $G$, $c^{4}/G$, $c^{5}/G$ | unchanged | unchanged |

**The charge row is the one that surprises.** $\alpha$ is defined with $h/(2\pi)$, so under $h$ the charge ratio carries $\sqrt{1/(2\pi)}$ and Coulomb's law stays clean: $F=q_1q_2/r^{2}$ in Planck ratios, with $e/q_P=\sqrt{\alpha/(2\pi)}$. Under $h/(2\pi)$ the ratio is the familiar $\sqrt{\alpha}$ and the $2\pi$ has moved into $h$. Either way one row carries it.

**The entropy row is the sharpest.** $S=k_BA/(4l_P^{2})$ is a statement about the reduced area, so in the original area the coefficient is $\pi/2$, not $1/4$. A paper that says "a quarter per Planck area" has already chosen the reduced set, usually without saying so.

## 7. The Third Candidate

**Two lengths can be equated, and the factor in front of the gravitational radius is $1$, $2\pi$ or $2$.** Writing the imposed equality as $\lambda_C=\kappa\,Gm/c^{2}$ fixes the mass and the length:

| Imposed | $\kappa$ | Mass | $\lambda_C$ | $Gm/c^{2}$ | Name |
|---|---|---|---|---|---|
| $\lambda_C=Gm/c^{2}$ | $1$ | $\sqrt{hc/G}$ | $l_P$ | $l_P$ | original, Planck 1899 |
| $\lambda_C=2\pi\,Gm/c^{2}$ | $2\pi$ | $\sqrt{hc/(2\pi G)}$ | $2\pi\,l^{\mathrm{red}}_P$ | $l^{\mathrm{red}}_P$ | reduced, the modern default |
| $\lambda_C=2\,Gm/c^{2}$ | $2$ | $\sqrt{hc/(2G)}$ | $2\sqrt{\pi}\,l^{\mathrm{red}}_P$ | $\sqrt{\pi}\,l^{\mathrm{red}}_P$ | the wave equals the horizon radius |

**The two length columns differ by the same $\kappa$, and the name belongs to the set, not to the wavelength.** Only in the first row are the two columns equal. In the second the gravitational radius is the reduced Planck length and the Compton wavelength is $2\pi$ times it; in the third the gravitational radius is $\sqrt{\pi}$ reduced Planck lengths and the wavelength is twice that. A reader who checks the middle row against Sec. 4 will find the same $2\pi$ there and not a discrepancy.

**The third row is not Planck's and is not anyone's.** It equates the Compton wavelength to the Schwarzschild radius instead of the gravitational radius, giving $m=\sqrt{hc/(2G)}=3.857\,629\times10^{-8}\ \mathrm{kg}$ and a wavelength of $5.729\,475\times10^{-35}\ \mathrm{m}$, which is $2\sqrt{\pi}$ times the reduced Planck length and $\sqrt{2}$ times the original. It has a reading  -  the wavelength equals the Schwarzschild radius, so the wave reaches the horizon and stops halfway through it  -  but it is a different coincidence from Planck's, and calling its mass *the* Planck mass would be a fourth convention.

**The middle row is the one the literature uses, and it is the one with the $2\pi$ in the definition.** Read as a statement about a wavelength it says that a length divided into $2\pi$ equal arcs matches the gravitational radius; read as a statement about phase it says that one radian of the Compton wave matches it. That is the same relocation of $2\pi$ as the ledger records.

**The table is the answer to "which Planck mass".** There is no such thing as the Planck mass without the equality that defines it. Planck's is the first row, the only one whose factor is $1$: there the wavelength and the gravitational radius are the same length, not the same length up to a radian.

## 8. Which Set This Corpus Uses

**The internal corpus printed one.** Both internal notes tabulated the reduced set until this decision. Their scales, conversion factors, residues and worked numbers are now the original set's, and the two notes are the record of the change.

**The published corpus prints a few, and the earlier claim that it printed none was wrong.** The first version of this section searched for $1.616$, $2.176$, $1.854\times10^{43}$, $5.391\times10^{-44}$, $1.416\times10^{32}$ and $1.956$, found none, and concluded that no published article evaluates a Planck scale. It does: the reduced Planck energy is printed as $1.22\times10^{19}\ \mathrm{GeV}$ in the running of $\alpha_4$, the reduced Planck scale as $1.2\times10^{16}$ and $1.22\times10^{16}\ \mathrm{TeV}$, the reduced Planck time as $5.4\times10^{-44}\ \mathrm{s}$, the reduced Planck length as $1.6\times10^{-35}\ \mathrm{m}$, and Planck-mass counts of $1.5\times10^{22}$ and $2.8\times10^{5}$. One of those articles carries $\alpha_4(M_P)=0.0135$ in its title. The search missed them because it looked for mantissas with more digits than the pages print.

**So the choice is not free, and it was taken with the cost in view.** The corpus adopts the original set; the five places above are conversions owed, listed with their new values in *Physics Units and the Original Planck Units*, Part II, under *The fold, and the exclusive declaration*. The $\alpha_4$ chain is the one that moves a title.

**The gain is now the corpus's.** The rule that $h$ is written and the $2\pi$ written out is matched by the scales themselves, and the three-way coincidence $\lambda_C=Gm/c^{2}=l_P$ holds in the corpus's own units with no factor in front.

## 9. The Audit

**Every claim above is checkable, and these are the checks.**

1. $p_Pl_P/h$ and $E_Pt_P/h$ are each $1$ to twelve digits, in the original set. In the reduced set they are $1/(2\pi)$.
2. $l_P/m_P=G/c^{2}$ to machine precision, in both sets  -  the identity is normalization-independent, which is why it cannot be used to tell them apart.
3. $\lambda_C(m_P)/l_P=1$ and $r_s(m_P)/l_P=2$ in the original set; $\lambda_C(m_P)/l_P=2\pi$ in the reduced set.
4. The ratio of every single action-carrying scale between the sets is $\sqrt{2\pi}=2.506\,628\,275$ to nine digits; the density ratio is $1/(2\pi)$ and the acceleration ratio $1/\sqrt{2\pi}$, as the products of scales require; the ratio of $c$, $F_P$ and $E_P/t_P=c^{5}/G$ between the sets is $1$.
5. $e/q_P$ is $\sqrt{\alpha/(2\pi)}$ in the original set and $\sqrt{\alpha}$ in the reduced one, with $\alpha=7.297\,352\,6\times10^{-3}$ in both.
6. The black-hole coefficient $k_BA/(4l_P^{2})$ is $\pi/2$ per original Planck area and $1/4$ per reduced one.
7. The barred letter occurs zero times in this note.

## 10. Summary

**Planck's 1899 units are built from $c$, $G$, $h$ and $k_B$, with $h$ whole.** His action constant is the one later named $h$; he had no barred letter and the symbol did not exist until Dirac 1926.

**The original set is $l_P=\sqrt{hG/c^{3}}$, $m_P=\sqrt{hc/G}$, $t_P=l_P/c$, $T_P=m_Pc^{2}/k_B$:** $4.051\times10^{-35}\ \mathrm{m}$, $5.456\times10^{-8}\ \mathrm{kg}$, $1.351\times10^{-43}\ \mathrm{s}$, $3.551\times10^{32}\ \mathrm{K}$.

**The modern set is the reduced one, smaller by $\sqrt{2\pi}$ in every scale that carries the action.** Mass $2.176\times10^{-8}\ \mathrm{kg}$, length $1.616\times10^{-35}\ \mathrm{m}$.

**The original set is the one in which the Compton wavelength, the gravitational radius and the Planck length are the same length,** in which one Planck cell carries one quantum of action, and in which the Planck frequency is a frequency in hertz. The reduced set moves the $2\pi$ onto the quantum side: one radian per cell, and a reduced Compton wavelength.

**The corpus now uses it, and the switch has a bill.** The reduced numbers printed on published pages are five places, listed in *Physics Units and the Original Planck Units*, Part II Sec. 9, and each is a conversion owed. Nothing else on a published page depends on the choice.

## Further Reading

- M. Planck, "Ueber irreversible Strahlungsvorgaenge", *Sitzungsber. Kgl. Preuss. Akad. Wiss. Berlin* **5** (1899) 440-480. The proposal is in its closing pages, together with the universality sentence.
- P. A. M. Dirac, "The quantum theory of the emission and absorption of radiation", *Proc. R. Soc. A* **114** (1927) 243; received 2 December 1926. The paper introduces the barred letter, standing for $h/(2\pi)$.
- N. Bohr, "On the constitution of atoms and molecules", *Phil. Mag.* **26** (1913) 1. Angular momentum in units of $h/(2\pi)$, ten years before the symbol.
- *Physics Units and the Original Planck Units*  -  the corpus's declaration of this set, with the working table, the residues and the conversion factors.
- *Migration to Original Planck Ratios: Step One, the Procedure*  -  the procedure that applies the scales.
