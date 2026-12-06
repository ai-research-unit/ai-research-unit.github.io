# __Physics Units and the Original Planck Units__

----> <a href="../articles_physics_simplified/physics-units-and-the-original-planck-units_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The article does two things. It fixes the physical dimensions the corpus writes, and it states the Planck units the corpus works in.

The first part is short: five dimensions, their SI units, and the one rule that makes a dimension check possible - both sides of a display carry the same dimension.

The second part is the Planck layer. There are two Planck systems in the literature, and they differ by $\sqrt{2\pi}$ in every scale that carries the action: Planck's own of 1899, built on $h$, and the later reduced set, built on $h/(2\pi)$. **The corpus uses the original set, built on $h$, and uses it exclusively.** The reason is a rule of the corpus and not a preference of taste: the barred letter is never written and the $2\pi$ is never absorbed, so a set built on $h/(2\pi)$ would hide the $2\pi$ one layer below the text, where no reader could check a phase against it. Working in these units is the statement that a physical quantity is written as a dimensionless ratio to the Planck scale of its dimension, and the rest of the article is that statement made exact.

**A unit element is not a physical unit.** The base $e_t,\vec e_x,\vec e_y,\vec e_z$ of *Algebra and Element Conventions*, §*The Base and Its Units* is algebraic: its structure constants are $0$ or $\pm1$, and the biquaternion norm is a sum of four squares of coefficients. No element of $\mathbb{B}$ carries a metre, a second or a kilogram. A physical unit enters only where an element is identified with a physical quantity, and that identification is a convention of the article that makes it.

## The Physics Dimensions

**The series uses the SI.** Length is measured in metres, time in seconds, mass in kilograms, temperature in kelvin and charge in coulomb. Four of the five are base units of the SI. The coulomb is not: the base unit of current is the ampere, and the coulomb is $\mathrm{C}=\mathrm{A\,s}$.

**The corpus writes five dimensions, and every other dimension is a power of them.** A quantity is *fundamental* here in one sense only: its dimension is one of the five, and no unit is fundamental in the sense that nature supplies it, because every unit is realised from the seven defining constants of the SI.

| Quantity | Dimension | Unit | Status |
|---|---|---|---|
| Length | $\mathrm{L}$ | metre ($\mathrm{m}$) | base |
| Time | $\mathrm{T}$ | second ($\mathrm{s}$) | base; written $t'=r'_t/c$ where a clock is read |
| Mass | $\mathrm{M}$ | kilogram ($\mathrm{kg}$) | base |
| Temperature | $\Theta$ | kelvin ($\mathrm{K}$) | base |
| Charge | $\mathrm{Q}$ | coulomb ($\mathrm{C}=\mathrm{A\,s}$) | derived unit, independent dimension |
| Energy | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-2}$ | joule ($\mathrm{J}$), or an electronvolt multiple | derived |
| Momentum | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-1}$ | $\mathrm{kg\,m\,s^{-1}}$ | derived |
| Action | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}$ | joule-second ($\mathrm{J\,s}$) | derived |
| Force | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-2}$ | newton ($\mathrm{N}$) | derived |
| Power | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-3}$ | watt ($\mathrm{W}$) | derived |
| Pressure | $\mathrm{M}\,\mathrm{L}^{-1}\,\mathrm{T}^{-2}$ | pascal ($\mathrm{Pa}$) | derived |
| Wave number | $\mathrm{L}^{-1}$ | $\mathrm{m^{-1}}$ | derived |
| Frequency | $\mathrm{T}^{-1}$ | hertz ($\mathrm{Hz}$) | derived |
| Charge density | $\mathrm{Q}\,\mathrm{L}^{-3}$ | $\mathrm{C\,m^{-3}}$ | derived |

**One multiple is admitted, and it is on an energy.** A value of an energy is written in $\mathrm{eV}$, $\mathrm{keV}$, $\mathrm{MeV}$, $\mathrm{GeV}$ or $\mathrm{TeV}$, because the scales the subject is measured at are those multiples and a value in joules hides the decade behind a power of ten that carries nothing. The conversion is exact, $1\ \mathrm{eV}=1.602\,176\,634\times10^{-19}\ \mathrm{J}$. The multiple is admitted for energy alone: a mass stays in kilograms, so the $c^{2}$ between a mass and its rest energy is never absorbed into a unit. The mole and the candela are not used.

**The dimension letters stand only in tables.** The corpus writes a dimension in upright roman, $\mathrm{L}$, $\mathrm{T}$, $\mathrm{M}$, $\Theta$, $\mathrm{Q}$, and a derived dimension as a product of powers, $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-2}$. Three of the letters carry another meaning elsewhere - $\mathsf M_2$ is the matrix map, $\mathsf T_{\imath\jmath}$ the energy-momentum tensor, $\Theta$ the complex angle of *Algebra and Element Conventions* - so a dimension letter stands in a table and never in an expression.

**Nothing is hidden: a display carries its whole dimension or none.** The two sides of a display carry the same dimension, every term of a sum carries it, and the argument of a logarithm, an exponential or a sine is a number. A conversion between quantities of different dimension goes through a constant on the page, and a display that drops one is a claim that the constant is one. A ratio of two quantities of one dimension is a pure number and hides nothing; the fine-structure constant $\alpha$, the electron $g$ factor and a mass ratio are of that kind, and they are the only numbers a transcendental function may take.

**The temporal coordinate is a length in the default writing.** The material position is $\tilde R_\Phi=i r'_t\,e_t+\vec r_\Phi$ with $r'_t$ in metres, and the four coefficients of an element are lengths. The seconds are $t'=r'_t/c$, and $c$ is the only conversion between the two writings; an article that reads a clock states it where the temporal slot is used.

**No reduced quantity is written.** The corpus writes no reduced length, no reduced wavelength and no phase length $\lambda/(2\pi)$ under a letter of its own. The wavelength is one full turn of the phase, $\lambda_m=1/\nu_m=h/(mc)$, $\lambda_\Phi=h/p_\Phi$ and $\lambda_t=h\,c/E$; one radian of the same phase is the quotient $\lambda/(2\pi)=1/(2\pi\nu)$, written where the radian is meant, with the $2\pi$ on the page. A letter for the quotient hides the $2\pi$, so a reader cannot check a phase against it, and the adjective *reduced* invites the reader to take the shorter length for the wavelength and lose a factor $2\pi$ in every ratio built on it. This is the rule that decides the Planck set below: it is the reason the corpus takes Planck's set and not the reduced one.

## The Original Planck Units: The 1899 Set

**The constants that build the set.** Six constants enter, and the action anchor is $h$. $h/(2\pi)$ is listed as a seventh row because the reduced set anchors on it, and because it survives here as a residue and not as a scale.

| Constant | Symbol | Dimension | Value |
|---|---|---|---|
| Speed of light | $c$ | $\mathrm{L}\,\mathrm{T}^{-1}$ | $299\,792\,458\ \mathrm{m\,s^{-1}}$ |
| Planck constant | $h$ | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}$ | $6.626\,070\,15\times10^{-34}\ \mathrm{J\,s}$ |
| Action over $2\pi$ | $h/(2\pi)$ | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}$ | $1.054\,572\times10^{-34}\ \mathrm{J\,s}$ |
| Gravitational constant | $G$ | $\mathrm{M}^{-1}\,\mathrm{L}^{3}\,\mathrm{T}^{-2}$ | $6.674\,30\times10^{-11}\ \mathrm{m^{3}\,kg^{-1}\,s^{-2}}$ |
| Boltzmann constant | $k_B$ | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-2}\,\Theta^{-1}$ | $1.380\,649\times10^{-23}\ \mathrm{J\,K^{-1}}$ |
| Vacuum permittivity | $\epsilon_0$ | $\mathrm{Q}^{2}\,\mathrm{M}^{-1}\,\mathrm{L}^{-3}\,\mathrm{T}^{2}$ | $8.854\,188\times10^{-12}\ \mathrm{F\,m^{-1}}$ |
| Elementary charge | $e$ | $\mathrm{Q}$ | $1.602\,176\,634\times10^{-19}\ \mathrm{C}$ |

**Planck had four of them.** $c$, $G$ and the two radiation constants that became $h$ and $k_B$: his paper of 1899 builds length, mass, time and temperature from those four alone. $\epsilon_0$ and $e$ enter only for the charge row below, which is the one addition the modern set makes to his. He used no barred letter - the symbol for $h/(2\pi)$ was introduced in 1926, and this corpus does not write it.

**The scales.** One scale per dimension, and the action anchor is $h$:

$$
l_P=\sqrt{\frac{hG}{c^{3}}},\qquad t_P=\sqrt{\frac{hG}{c^{5}}},\qquad m_P=\sqrt{\frac{hc}{G}} .
$$

| Quantity | Formula | Dimension | Value |
|---|---|---|---|
| Planck length | $l_P=\sqrt{\dfrac{hG}{c^{3}}}$ | $\mathrm{L}$ | $4.051\,351\times10^{-35}\ \mathrm{m}$ |
| Planck time | $t_P=\sqrt{\dfrac{hG}{c^{5}}}$ | $\mathrm{T}$ | $1.351\,385\times10^{-43}\ \mathrm{s}$ |
| Planck mass | $m_P=\sqrt{\dfrac{hc}{G}}$ | $\mathrm{M}$ | $5.455\,512\times10^{-8}\ \mathrm{kg}$ |
| Planck temperature | $T_P=\dfrac{m_Pc^{2}}{k_B}$ | $\Theta$ | $3.551\,351\times10^{32}\ \mathrm{K}$ |
| Planck energy | $E_P=m_Pc^{2}$ | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-2}$ | $4.903\,170\times10^{9}\ \mathrm{J}$ |
| Planck energy in GeV | $E_P$ | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-2}$ | $3.060\,318\times10^{19}\ \mathrm{GeV}$ |
| Planck momentum | $p_P=m_Pc$ | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-1}$ | $16.355\,21\ \mathrm{kg\,m\,s^{-1}}$ |
| Planck action | $h$ | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}$ | $6.626\,070\times10^{-34}\ \mathrm{J\,s}$ |
| Planck force | $F_P=\dfrac{c^{4}}{G}$ | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-2}$ | $1.210\,256\times10^{44}\ \mathrm{N}$ |
| Planck power | $E_P/t_P=\dfrac{c^{5}}{G}$ | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-3}$ | $3.628\,255\times10^{52}\ \mathrm{W}$ |
| Planck frequency | $f_P=\dfrac{1}{t_P}$ | $\mathrm{T}^{-1}$ | $7.399\,815\times10^{42}\ \mathrm{Hz}$ |
| Planck wave number | $\nu_P=\dfrac{1}{l_P}$ | $\mathrm{L}^{-1}$ | $2.468\,313\times10^{34}\ \mathrm{m^{-1}}$ |
| Planck area | $l_P^{2}$ | $\mathrm{L}^{2}$ | $1.641\,344\times10^{-69}\ \mathrm{m^{2}}$ |
| Planck volume | $l_P^{3}$ | $\mathrm{L}^{3}$ | $6.649\,660\times10^{-104}\ \mathrm{m^{3}}$ |
| Planck density | $\dfrac{m_P}{l_P^{3}}$ | $\mathrm{M}\,\mathrm{L}^{-3}$ | $8.204\,196\times10^{95}\ \mathrm{kg\,m^{-3}}$ |
| Planck acceleration | $\dfrac{l_P}{t_P^{2}}$ | $\mathrm{L}\,\mathrm{T}^{-2}$ | $2.218\,409\times10^{51}\ \mathrm{m\,s^{-2}}$ |
| Planck pressure | $F_P/l_P^{2}$ | $\mathrm{M}\,\mathrm{L}^{-1}\,\mathrm{T}^{-2}$ | $7.373\,564\times10^{112}\ \mathrm{Pa}$ |
| Planck charge | $q_P=\sqrt{4\pi\epsilon_0hc}$ | $\mathrm{Q}$ | $4.701\,297\times10^{-18}\ \mathrm{C}$ |

**The frequency row is a rate in hertz.** Under $h$ the energy of one cycle is $hf$, so $f_P=1/t_P$ and $E_P=hf_P$ exactly, and the wave number is turns per metre, $\nu_P=1/l_P$. The angular forms $2\pi f_P$ and $2\pi\nu_P$ are the same two scales read in radians, and neither gets a row, because $h$ counts cycles and this set has no natural radian.

**The speed, the force and the power do not know the action.** $c$, $c^{4}/G$ and $c^{5}/G$ are built from $c$ and $G$ alone and read the same in every Planck set. Only the scales that carry the action move between the sets, by $\sqrt{2\pi}$, and a composite that divides by such a scale moves the other way.

**The rule: every quantity is its ratio to the scale of its dimension.** A dimensionful quantity is replaced by

$$
m\longmapsto\frac{m}{m_P},\qquad r\longmapsto\frac{r}{l_P},\qquad t\longmapsto\frac{t}{t_P},\qquad E\longmapsto\frac{E}{E_P},\qquad T\longmapsto\frac{T}{T_P},
$$

and the ratio is a name, not a division: $m/m_P$ is read *the mass in Planck masses* and is written in full, with the SI value beside it. Collapsing it to the bare symbol is a separate declaration, taken at the head of an article, and it is not part of the substitution. This is the whole of what working in Planck units means: **the theory is written in dimensionless ratios, and no dimensionful number survives.**

**The residues.** Under that substitution each constant becomes a fixed number, so a constant is never a free symbol:

| Constant | Residue | Because |
|---|---|---|
| $c$ | $1$ | the speed anchor is $c$ |
| $G$ | $1$ | $G=l_Pc^{2}/m_P$ exactly, so $G$ is its own scale |
| $h$ | $1$ | the action anchor is $h$ |
| $k_B$ | $1$ | $k_B=E_P/T_P$, so $k_B$ is its own scale |
| $\epsilon_0$ | $1$ | the charge anchor is $\epsilon_0$ |
| $\mu_0$ | $1$ | $\mu_0\epsilon_0=1/c^{2}$, and $\epsilon_0=1$, $c=1$ |
| $h/(2\pi)$ | $1/(2\pi)=0.159\,154\,9$ | it is not the action anchor; $h$ is |
| $e$ | $e/q_P=\sqrt{\alpha/(2\pi)}=0.034\,079\,5$ | it is not the charge anchor; $q_P$ is |

**The electricity is two settings, and both are whole numbers.** $\epsilon_0=1$ is the charge anchor; $\mu_0=1$ follows from $\mu_0\epsilon_0=1/c^{2}$ with $c=1$. The charge the settings build is $\sqrt{\epsilon_0hc}$, and that is $1$; the Planck charge is larger by $\sqrt{4\pi}$, $q_P^{2}=4\pi\epsilon_0hc=4\pi$, so $q_P=\sqrt{4\pi}=3.544\,907$ in units of $\sqrt{\epsilon_0hc}$, while its SI value $4.701\,297\times10^{-18}\ \mathrm{C}$ is untouched. The charge ratio does not move: $e/q_P=\sqrt{\alpha/2\pi}=0.034\,079\,5$ either way, because $e$ and $q_P$ carry the same $\sqrt{4\pi}$, so $e$ alone reads $\sqrt{2\alpha}=0.120\,808$ against $\sqrt{\epsilon_0hc}$ and $\sqrt{\alpha/2\pi}$ against $q_P$. The $4\pi$ that the anchor used to carry now sits in the two laws, where it belongs and where a reader can see it: Coulomb's law $F=q_1q_2/(4\pi\epsilon_0r^{2})$ becomes $F=q_1q_2/(4\pi r^{2})$, and the flux law $\nabla\cdot E=\rho/\epsilon_0$ becomes $\nabla\cdot E=\rho$. **The $4\pi$ is the area of a sphere and it does not vanish from a law that divides by it; a law that multiplies by $\epsilon_0$ loses it.** Set the anchor the other way, on $4\pi\epsilon_0$, and the two laws swap signs of the $4\pi$ and $q_P$ reads $1$ - that is the reduced-style reading and it is not this set.

**$\pi$ enters no definition of this set.** The five settings are $c$, $G$, $h$, $k_B$ and $\epsilon_0$, and every one of them is a whole number. $\pi$ stands on the page in exactly two forms and in no third: as $2\pi$ wherever the anchor $h$ is written against the reduced $h/(2\pi)$, and as $4\pi$ wherever a sphere's area enters - which after the fold is Coulomb's law and the definition of $q_P$. Both are geometry and both are countable.

**The $1/(2\pi)$ is the whole of the difference, and it is the reason for the choice.** Every $2\pi$ that the reduced set absorbs into its scales appears here once, as $1/(2\pi)$, on the page, so the corpus's rule that the $2\pi$ is written is satisfied by the arithmetic and not by a convention.

**The charge residue differs from the literature's by $\sqrt{2\pi}$.** $\alpha$ is defined through $h/(2\pi)$, so $e^{2}/(4\pi\epsilon_0hc)=\alpha/(2\pi)$ and $e/q_P=\sqrt{\alpha/(2\pi)}$. The familiar $\sqrt{\alpha}=0.085\,424\,5$ belongs to the reduced set and is larger by $\sqrt{2\pi}$; the two are the same charge read against two scales.

**At rest, one number carries three of the scales.** Since $E_{\mathrm{rest}}=mc^{2}$, $T=mc^{2}/k_B$ and $\nu_m=mc/h$, with $m_Pc\,l_P=h$,

$$
\frac{E_{\mathrm{rest}}}{E_P}=\frac{m}{m_P}=\frac{T}{T_P}=\nu_m l_P ,
$$

and the mass wave number is that number and not its $2\pi$ reciprocal. This is the first place the original set is simpler: the reduced set would put a $2\pi$ into the identity. Away from rest the energy takes the temporal chain, $E/E_P=\nu_t^{\prime}l_P$ and $p/p_P=\nu_\Phi l_P$, from $\nu_t^{\prime}=E/(hc)$, $\nu_\Phi=p/h$ and $hc/l_P=E_P$, and the triangle $\nu_t^{\prime\,2}=\nu_\Phi^{2}+\nu_m^{2}$ survives multiplication by $l_P^{2}$, so the substitution changes no relation.

**The fold, and the exclusive declaration.** Full Planck units are written once, at the head of an article, as

$$
c=G=h=k_B=\epsilon_0=1 ,
$$

with $h/(2\pi)$ left at $1/(2\pi)$, $e$ at $\sqrt{\alpha/(2\pi)}$, and $\mu_0=1$ following from $\epsilon_0=1$ and $c=1$. **These five settings, with these two residues, are the corpus's Planck system, and no article declares another.** The reduced set, $c=G=h/(2\pi)=k_B=4\pi\epsilon_0=1$, is what most of the literature uses and is not the corpus's; where a reduced number is needed because a source prints one, it is converted on the page, by $\sqrt{2\pi}$ for a length, time, mass, energy, temperature, charge, momentum or frequency and by $1/(2\pi)$ for a density or an energy density, with the factor written beside the number and never absorbed into it.

**The conversion factors.** Multiplying a value in an SI unit by the entry gives its value in these Planck units: $1\ \mathrm{m}=2.468\,313\times10^{34}$, $1\ \mathrm{s}=7.399\,815\times10^{42}$, $1\ \mathrm{kg}=1.833\,009\times10^{7}$, $1\ \mathrm{K}=2.815\,830\times10^{-33}$, $1\ \mathrm{J}=2.039\,497\times10^{-10}$, $1\ \mathrm{C}=2.127\,073\times10^{17}$, $1\ \mathrm{GeV}=3.267\,635\times10^{-20}$, $1\ \mathrm{J\,s}=1.509\,190\times10^{33}$.

**The action factor is the one to check first.** $1\ \mathrm{J\,s}$ is $h^{-1}$ Planck actions here and $(h/2\pi)^{-1}$ in the reduced set; the ratio is $2\pi$ and not $\sqrt{2\pi}$, because action is the one dimension in which the two scales differ by the full turn. An article whose action column carries $9.48\times10^{33}$ has converted with the other set.

**The physics lives in the ratios that remain.** Setting the constants to one removes no content, it relocates it: every prediction is a dimensionless function of dimensionless inputs, $f(m/m_P,\,T/T_P,\,r/l_P)$, and the parameters of that function are the physics. The couplings are of this kind, $\alpha=1/137.036$, and so are the hierarchies: $m_e/m_P=1.669\,758\times10^{-23}$, and the smallness of a Higgs mass in Planck masses is the hierarchy problem stated in these units. A number written in Planck units converts back by $Q=Q_{\mathrm{ratio}}\,Q_P$, so the change is bookkeeping and no information is lost.

**The coincidence that names the set.** With $m=m_P$ the Compton wavelength, the gravitational radius and the Planck length are one length with no factor in front, $\lambda_C(m_P)=h/(m_Pc)=l_P$ and $Gm_P/c^{2}=l_P$, hence $\lambda_C(m_P)=Gm_P/c^{2}$. The Schwarzschild radius is twice it, and that factor of two is the geometry of the horizon rather than a convention. In the reduced set the same statement reads $\lambda_C(m_P^{\mathrm{red}})/(2\pi)=l_P^{\mathrm{red}}=Gm_P^{\mathrm{red}}/c^{2}$: the $2\pi$ has moved onto the quantum side. Both readings are true; only the first is Planck's.

## Summary

**Five dimensions.** Length, time, mass, temperature and charge, with $\mathrm{L}$, $\mathrm{T}$, $\mathrm{M}$, $\Theta$ and $\mathrm{Q}$ written only in tables; every other dimension is a product of powers of them. A display carries its whole dimension or none, a conversion goes through a constant on the page, and a pure number is the only argument a transcendental function may take.

**Planck's original set.** Six constants, one scale per dimension, and the action anchor is $h$: $l_P=4.051\,351\times10^{-35}\ \mathrm{m}$, $m_P=5.455\,512\times10^{-8}\ \mathrm{kg}$, $t_P=1.351\,385\times10^{-43}\ \mathrm{s}$, $T_P=3.551\,351\times10^{32}\ \mathrm{K}$, $q_P=4.701\,297\times10^{-18}\ \mathrm{C}$. The constants become residues, all $1$ except $h/(2\pi)\to1/(2\pi)$ and $e/q_P\to\sqrt{\alpha/(2\pi)}$.

**Only ratios, and only this set.** Every physical quantity is written as its ratio to the Planck scale of its dimension - $m/m_P$, $r/l_P$, $t/t_P$, $E/E_P$, $T/T_P$ - so the corpus works in dimensionless ratios and in no other units at the Planck layer. The fold is $c=G=h=k_B=\epsilon_0=1$ with those two residues, declared at the head of an article, and no article declares another system.

## Further Reading

- [Common Elements Conventions](common-elements-conventions.html), for the glyph catalogue, the operators, the four-vectors, the fields and the observables.
- [Algebra and Element Conventions](algebra-and-element-conventions.html), for the base, the conjugations and the tilde-free glyphs.
- [The Three Wavenumbers of a Particle](the-three-wavenumbers-of-a-particle.html), for the three wave numbers and the three wavelengths whose units are fixed here.
