# __Original Planck Units: The 1899 Set__

## Status

Internal working note, 2026-12-06. The provenance companion to *Physics Units and the Original Planck Units*, which adopts this set in §*The Original Planck Units: The 1899 Set*.

**What this note is.** Planck's natural units as he defined them in 1899: length, mass, time and temperature built from $c$, $G$ and the two radiation constants. The note records how he built them, what they are worth in SI, which equalities they satisfy, and what the four constants become once the scales are taken as units.

**Scope.** This note states Planck's set. It names no other set, quotes no other scale and compares nothing.

## 1. Provenance

**The paper.** Max Planck, "Ueber irreversible Strahlungsvorgaenge", *Sitzungsberichte der Koeniglich Preussischen Akademie der Wissenschaften zu Berlin* **5** (1899) 440-480. At the end of it he proposes units of length, mass, time and temperature that depend on no terrestrial body.

**The constants he had in hand.** The two constants of the radiation law, together with the gravitational constant. Those two radiation constants correspond to the modern pair $h$ and $k_B$: the first is the action, the second the action divided by the temperature scale. The letters $h$ and $k_B$ are the notation that settled after 1900.

**It is one year early.** The paper is 1899; the quantum hypothesis is December 1900. The action constant entered through the Wien approximation to the black-body law, before it had a quantum to belong to.

**The claim he made for the units.** That units so built are independent of special bodies or substances and therefore keep their meaning *for all times and for all, including extraterrestrial and non-human, cultures*  -  the sentence that makes them natural rather than conventional. It is a metrological claim, not a quantum one, and it survives the later quantum reading unchanged.

**The action constant, later denoted $h$ and later called the quantum of action, is whole.** It is the action of one cycle, and, in the quantum language that came a year later, every equality below is one quantum of it.

## 2. The Definitions

**The original three.** The unique combinations of $c$, $h$ and $G$ carrying the dimensions of length, time and mass:

$$
l_P=\sqrt{\frac{hG}{c^{3}}},\qquad
t_P=\sqrt{\frac{hG}{c^{5}}},\qquad
m_P=\sqrt{\frac{hc}{G}} .
$$

**The rest of the set follows from these and from the constants.** Planck's own four are length, mass, time and temperature; the others are those four read through $c$, $h$ and $k_B$, plus the charge row, which is the one addition: 1899 had no charge, and a charge scale needs a permittivity.

$$
E_P=m_Pc^{2}=\sqrt{\frac{hc^{5}}{G}},\qquad
T_P=\frac{E_P}{k_B},\qquad
f_P=\frac{1}{t_P},\qquad
\nu_P=\frac{1}{l_P},\qquad
p_P=m_Pc .
$$

**The scale is one object in every dimension.** Every entry is $m_P$ read through a constant: $l_P=h/(m_Pc)$ is its Compton wavelength, $t_P=l_P/c$ its light-crossing time, $f_P=m_Pc^{2}/h$ its rest frequency, $T_P$ its rest temperature, $p_P$ its rest momentum. Nothing independent enters.

**The interlock is exact.**

$$
l_Pm_P=\frac{h}{c},\qquad
E_Pt_P=h,\qquad
p_Pl_P=h,\qquad
E_P=hf_P,\qquad
q_P=\sqrt{\epsilon_0hc},\qquad
\frac{l_P}{m_P}=\frac{G}{c^{2}} .
$$

Each identity is one quantum, whole, read retrospectively. The action of one Planck cell, in each dimension, is $h$.

## 3. The Numbers

**Computed with the 2019 SI values of the constants.**

| Quantity | Formula | Value |
|---|---|---|
| Planck length | $l_P=\sqrt{hG/c^{3}}$ | $4.051\,351\times10^{-35}\ \mathrm{m}$ |
| Planck time | $t_P=\sqrt{hG/c^{5}}$ | $1.351\,385\times10^{-43}\ \mathrm{s}$ |
| Planck mass | $m_P=\sqrt{hc/G}$ | $5.455\,512\times10^{-8}\ \mathrm{kg}$ |
| Planck energy | $E_P=m_Pc^{2}$ | $4.903\,170\times10^{9}\ \mathrm{J}$ |
| Planck energy in GeV | $E_P$ | $3.060\,318\times10^{19}\ \mathrm{GeV}$ |
| Planck temperature | $T_P=E_P/k_B$ | $3.551\,351\times10^{32}\ \mathrm{K}$ |
| Planck momentum | $p_P=m_Pc$ | $16.355\,21\ \mathrm{kg\,m\,s^{-1}}$ |
| Planck frequency | $f_P=1/t_P$ | $7.399\,815\times10^{42}\ \mathrm{Hz}$ |
| Planck wavenumber | $\nu_P=1/l_P$ | $2.468\,313\times10^{34}\ \mathrm{m^{-1}}$ |
| Planck force | $F_P=c^{4}/G$ | $1.210\,256\times10^{44}\ \mathrm{N}$ |
| Planck power | $c^{5}/G$ | $3.628\,255\times10^{52}\ \mathrm{W}$ |
| Planck density | $m_P/l_P^{3}$ | $8.204\,196\times10^{95}\ \mathrm{kg\,m^{-3}}$ |
| Planck acceleration | $l_P/t_P^{2}$ | $2.218\,409\times10^{51}\ \mathrm{m\,s^{-2}}$ |
| Planck area | $l_P^{2}$ | $1.641\,344\times10^{-69}\ \mathrm{m^{2}}$ |
| Planck volume | $l_P^{3}$ | $6.649\,660\times10^{-104}\ \mathrm{m^{3}}$ |
| Planck pressure | $F_P/l_P^{2}$ | $7.373\,564\times10^{112}\ \mathrm{Pa}$ |
| Planck charge | $q_P=\sqrt{\epsilon_{0,\mathrm{unrat}}hc}$ | $4.701\,297\times10^{-18}\ \mathrm{C}$ |

**Planck's own figures are not these.** He evaluated his formulas with the constants of 1899, which were known much less precisely than today's. The formula is his; the arithmetic above is ours, and it is reproducible from the SI values in *Conventions* Sec. 1.

## 4. What the Set Asserts

**One exact identity: the Compton wavelength, the gravitational radius and the Planck length are one length.**

$$
\lambda_C(m_P)=\frac{h}{m_Pc}=l_P,\qquad
\frac{Gm_P}{c^{2}}=l_P,\qquad\text{hence}\qquad \lambda_C(m_P)=\frac{Gm_P}{c^{2}} .
$$

The Schwarzschild radius is twice it, $r_s=2Gm_P/c^{2}=2l_P$, and that factor of two is the geometry of the horizon and not a convention.

**The action of a Planck cell is one quantum, retrospectively.** $p_Pl_P=h$ and $E_Pt_P=h$.

**The frequency rows are cyclic: hertz and turns per metre.** Under $h$, $E=hf$ holds with $f=1/t_P$, so "the Planck frequency" is a cyclic frequency in hertz, and "the Planck wavenumber" is a cyclic wavenumber in turns per metre. Neither is an angular quantity: no full turn stands in either definition.

**Rest energy, mass and temperature remain one number.**

$$
\frac{E_{\mathrm{rest}}}{E_P}=\frac{m}{m_P}=\frac{T}{T_P},\qquad\text{and}\qquad \nu_m l_P=\frac{m}{m_P},
$$

where $\nu_m=mc/h$ is the mass read as a cyclic wavenumber, in turns per metre. Read as a cyclic frequency instead, the same statement is $f_m/f_P=m/m_P$, with $f_m=mc^{2}/h$.

## 5. The Residues

**Under the substitution $Q\mapsto Q/Q_P$, each constant becomes a fixed number.**

| Constant | Residue | Because |
|---|---|---|
| $c$ | $1$ | the speed anchor is $c$ |
| $G$ | $1$ | $G=l_Pc^{2}/m_P$ exactly |
| $h$ | $1$ | the action anchor is $h$ |
| $k_B$ | $1$ | $k_B=E_P/T_P$ |
| $\epsilon_0$ | $1$ | the charge anchor is $\epsilon_0$, Coulomb's law being $F=q_1q_2/(\epsilon_0r^{2})$ |
| $\mu_0$ | $1$ | $\mu_0\epsilon_0=1/c^{2}$, and both anchors read $1$ |
| $e$ | $e/q_P=\sqrt{\alpha_u}=0.034\,079\,5$ | it is not the charge anchor; $\alpha_u=e^{2}/(\epsilon_0hc)=1/861.023$ |

**Every constant reads $1$, and one ratio does not.** The five independent settings $c$, $G$, $h$, $k_B$ and $\epsilon_0$ read $1$; $\mu_0$ follows from $\mu_0\epsilon_0=1/c^{2}$ and also reads $1$. The charge scale is not a sixth constant: it is $\sqrt{\epsilon_0hc}$, built from three of the settings, and it reads $1$ because they do. The single measured number in the table is $e/q_P$.

**The charge anchor is unrationalized.** $\epsilon_0$ is defined by Coulomb's law

$$
F=\frac{q_1q_2}{\epsilon_0r^{2}} ,
$$

and its value in this convention is $\epsilon_0=1.112\,650\times10^{-10}\ \mathrm{F\,m^{-1}}$, with $\mu_0=10^{-7}\ \mathrm{H\,m^{-1}}$ and $\mu_0\epsilon_0=1/c^{2}$. The charge scale is

$$
q_P=\sqrt{\epsilon_0hc}=4.701\,297\times10^{-18}\ \mathrm{C} .
$$

**A rationalized convention would rescale $\epsilon_0$ and $q_P$ by a fixed convention factor; that factor is not part of this set and is not quoted here.** The one arithmetic error to avoid is taking an $\epsilon_0$ from a rationalized table and using it in the law above while keeping this $q_P$: the pair then describes a different charge.

**The coupling in this convention.**

$$
\alpha_u=\frac{e^{2}}{\epsilon_0hc}=1.161\,410\times10^{-3}=\frac{1}{861.023},
\qquad
\frac{e}{q_P}=\sqrt{\alpha_u}=0.034\,079\,5 .
$$

The square root is the ratio of two charges, so it is the square root of the coupling and not the coupling itself: $\alpha_u=1/861.023$ and $e/q_P=0.034\,079\,5$ are the same statement written once for a squared charge and once for a charge.

**The fold.**

$$
c=G=h=k_B=\epsilon_0=1,\qquad\text{and}\qquad \mu_0=1\ \text{follows} .
$$

## 6. The Audit

**Every claim above is checkable, and these are the checks.**

1. $p_Pl_P/h$ and $E_Pt_P/h$ are each $1$ to twelve digits.
2. $l_P/m_P=G/c^{2}$ to machine precision.
3. $\lambda_C(m_P)/l_P=1$ and $r_s(m_P)/l_P=2$.
4. $\sqrt{hG/c^{3}}$ from the 2019 SI values reproduces $4.051\,351\times10^{-35}\ \mathrm{m}$.
5. $m_Pc^{2}/k_B$ from the same values reproduces $3.551\,351\times10^{32}\ \mathrm{K}$.
6. $F_P=c^{4}/G$ and $c^{5}/G$ contain no radiation constant and are unchanged by any revaluation of $h$ or $k_B$.

## 7. Summary

**Planck's 1899 units are built from $c$, $G$, $h$ and $k_B$, with $h$ whole.**

**The set is $l_P=\sqrt{hG/c^{3}}$, $m_P=\sqrt{hc/G}$, $t_P=l_P/c$, $T_P=m_Pc^{2}/k_B$:** $4.051\times10^{-35}\ \mathrm{m}$, $5.456\times10^{-8}\ \mathrm{kg}$, $1.351\times10^{-43}\ \mathrm{s}$, $3.551\times10^{32}\ \mathrm{K}$.

**The set is the one in which the Compton wavelength, the gravitational radius and the Planck length are the same length,** in which one Planck cell carries one quantum of action, and in which the Planck frequency is a frequency in hertz.

**The constants become ones,** the charge scale among them, and the fold $c=G=h=k_B=\epsilon_0=1$ is declared once at the head of an article; the only residue that is not a whole number is $e/q_P=\sqrt{\alpha_u}=0.034\,079\,5$, with $\alpha_u=e^{2}/(\epsilon_0hc)=1/861.023$.

## Further Reading

- M. Planck, "Ueber irreversible Strahlungsvorgaenge", *Sitzungsber. Kgl. Preuss. Akad. Wiss. Berlin* **5** (1899) 440-480. The proposal is in its closing pages, together with the universality sentence.
- *Physics Units and the Original Planck Units*  -  the corpus's declaration of this set, with the working table, the residues and the conversion factors.
- *Migration to Original Planck Ratios: Step One, the Procedure*  -  the procedure that applies the scales.
