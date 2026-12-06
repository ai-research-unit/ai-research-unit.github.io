# __Migration to Original Planck Ratios: Step One, the Procedure__

## Scope

Internal working note, 2026-12-06. **Step one only.**

**The convention.** The corpus is written in the original Planck units of 1899, and in that convention a letter is already its own ratio. The letter $m$ is the mass in Planck masses, $r$ the length in Planck lengths, $t$ the time in Planck times, $E$ the energy in Planck energies, $T$ the temperature in Planck temperatures, $q$ the charge in Planck charges. The division by the Planck unit is what the choice of units performs, once, and thereafter the letter alone means the ratio. **No denominator is written, because the unit system is the denominator.**

**The operation.** Read every dimensional letter as the ratio it already is, delete every printed scale, every quotient over a scale and every unit token, and convert every quoted number from its SI unit into the number of Planck units. The goal is a text in which no dimensional object and no printed scale survives.

**What it does not do.** It introduces no declaration and no head-matter: the units are the convention the corpus is written in, not a setting an article adopts. The one exception is a sentence, and it is a reminder rather than an addition. An article that uses the dimension convention may say in one line that it works in the Original Planck Units, so every equation is written in dimensionless ratios in those units, the ratio implicit in the letter, and no dimensionful number survives. That sentence is permitted only where the dimension convention is in play, it is written once, and it is not repeated at the head of every article. It keeps no SI column; that column is a scaffold for checking the arithmetic, and it is removed.

**The defect need not carry a unit token.** A printed $l_P$ in front of an operator, a quotient $E/E_P$ inside a display, a table column headed "length in metres" and the phrase "one Planck length" where a number belongs all pass a token scan.

## The Ratio Is Implicit in the Letter

**One statement.** The number written for a quantity $Q$ is its ratio to the Planck unit of its own dimension, and the letter that stands for $Q$ stands for that number:

$$
Q\ \longleftrightarrow\ \frac{Q}{Q_P},\qquad [Q_P]=[Q],\qquad \text{the number is a pure number.}
$$

The division is never printed. **The test of an expression is therefore not whether a quotient appears but whether a scale appears.**

**Three questions, asked of every expression.** (1) Does each letter name a quantity of one dimension? (2) Is each number beside a letter the value in the Planck unit of that dimension rather than in an SI unit? (3) Is no Planck scale printed as a factor or as a denominator? Any "no" is a defect, and the fix is in the number or in the scale, never in the answer.

| Form | Verdict |
|---|---|
| $m$, $E$, $r$, $t$, $T$, $\nu$ | the convention: the letter is the ratio |
| $m/m_P$, $E/E_P$, $r/l_P$ | **a defect, though a correct one**: the scale is printed |
| $m/E_P$, $E/m_P$ | **a defect and wrong**: the dimensions do not interlock and $\mathrm{L^{2}T^{-2}}$ survives |
| $l_P^{2}\Box_\Phi$ | **a defect**: a scale in front of an operator |
| $\dfrac{1}{l_P}\lambda$ | **a defect**: a scale in front of a letter |
| $\alpha$, $v/c$, $m_e/m_p$, an angle | a pure number already: no scale and no change |
| "the mass is $1.669\,758\times10^{-23}$ Planck masses" | correct: the number is the ratio and the unit is named once |
| "the mass is $9.109\,384\times10^{-31}\ \mathrm{kg}$" | **a defect**: a value in an SI unit |

**The second row is the one that gets argued about.** $m/m_P$ is arithmetically right and notationally wrong: it prints the denominator that the convention has already divided by. An article that writes it has made no error of arithmetic and has not migrated.

**The third row is invisible because the numbers coincide.** $E_P=m_Pc^{2}$, so $E/m_P$ and $E/E_P$ give the same digits and the wrong one passes a numeric check. The dimension is the test, not the arithmetic.

**The invariant, stated once.** No dimensional quantity survives and no scale is printed. Every number in a migrated article is a pure number, and every letter names a quantity of one dimension whose value is that number of Planck units. The Planck units survive in prose and in table headers as the name of the unit a number is expressed in, and never as a factor in an equation.

**The goal of step one, in one line.** Rewrite every equation of the corpus in ratios. Each dimensional letter already is its ratio to the Planck unit of its dimension, so the rewrite removes the printed scale and the unit token and leaves the letter in place; when it is done no dimensional quantity remains and only ratios do.

**The sentence that may say so.** An article that uses the dimension convention may carry the goal in one line, as a reminder and not as a setting:

> This article works in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

It is permitted only where the dimension convention is in play, it is written once, and it changes no symbol. It is not head-matter for every article: the set is the convention the corpus is written in, and the letter is already the ratio before the sentence is read.

## The Objects, and Their Units

**The goal is to convert the text, not to annotate it.** A table that prints a ratio column beside an SI column is a scaffold, not a migration. The article is migrated when every value it prints is a number of Planck units, every scale it printed is gone, and the algebra it states is an algebra of pure numbers.

**Propagation is automatic because the convention is uniform.** Addition, multiplication, powers and functions act on pure numbers, and those numbers are the ratios; a sum of two ratios of one dimension is a ratio of that dimension, and no separate rule of propagation is needed. The one requirement is that the two terms of a sum share a dimension, which they must or the source equation was wrong.

**The test is one line: no scale may be printed.** Read the display and look for $l_P$, $t_P$, $m_P$, $E_P$, $T_P$, $q_P$ as a factor or a denominator. A display that shows one is unfinished even when its arithmetic is right.

**One table, and this is the master list.** Every dimension the corpus prints, with its Planck unit. A dimension with no row of its own is a product of rows that have one, and its unit is the product of their units. The numerical value of each Planck unit is in *Physics Units and the Original Planck Units*, §*The Original Planck Units*, and is not repeated here. Each object is written with its own letter, the letter carries the ratio, and the unit column is what the letter counts.

| Object | Dimension | Planck unit |
|---|---|---|
| position | $\mathrm{L}$ | $l_P$ |
| coordinate time | $\mathrm{T}$ | $t_P$ |
| velocity | $\mathrm{L}\,\mathrm{T}^{-1}$ | $c_P=c$ |
| acceleration | $\mathrm{L}\,\mathrm{T}^{-2}$ | $c/t_P$ |
| mass | $\mathrm{M}$ | $m_P$ |
| moment of inertia | $\mathrm{M}\,\mathrm{L}^{2}$ | $m_Pl_P^{2}=hl_P/c$ |
| momentum | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-1}$ | $p_P=m_Pc=h/l_P$ |
| wave number | $\mathrm{L}^{-1}$ | $k_P=1/l_P$ |
| frequency, decay rate | $\mathrm{T}^{-1}$ | $1/t_P$ |
| action | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}$ | $h_P=E_Pt_P=h$ |
| angular momentum, spin | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}$ | $h$ |
| force | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-2}$ | $E_P/l_P$ |
| power | $\mathrm{E}\,\mathrm{T}^{-1}$ | $E_P/t_P$ |
| energy | $\mathrm{E}$ | $E_P$ |
| temperature | $\Theta$ | $T_P=E_P/k_B$ |
| entropy, heat capacity | $\mathrm{E}\,\Theta^{-1}$ | $k_B$ |
| entropy density | $\mathrm{E}\,\mathrm{L}^{-3}\,\Theta^{-1}$ | $k_B/l_P^{3}$ |
| specific heat, specific entropy | $\mathrm{L}^{2}\,\mathrm{T}^{-2}\,\Theta^{-1}$ | $k_B/m_P$ |
| thermal conductivity | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-3}\,\Theta^{-1}$ | $k_B/(l_Pt_P)$ |
| energy density, pressure | $\mathrm{E}\,\mathrm{L}^{-3}$ | $E_P/l_P^{3}$ |
| mass density | $\mathrm{M}\,\mathrm{L}^{-3}$ | $m_P/l_P^{3}$ |
| areal mass density | $\mathrm{M}\,\mathrm{L}^{-2}$ | $m_P/l_P^{2}$ |
| number density | $\mathrm{L}^{-3}$ | $n_P=1/l_P^{3}$ |
| mass flow rate | $\mathrm{M}\,\mathrm{T}^{-1}$ | $m_P/t_P$ |
| area, cross section | $\mathrm{L}^{2}$ | $l_P^{2}$ |
| volume | $\mathrm{L}^{3}$ | $l_P^{3}$ |
| cross section times velocity | $\mathrm{L}^{3}\,\mathrm{T}^{-1}$ | $l_P^{3}/t_P$ |
| number flux | $\mathrm{L}^{-2}\,\mathrm{T}^{-1}$ | $1/(l_P^{2}t_P)$ |
| intensity, energy flux | $\mathrm{M}\,\mathrm{T}^{-3}$ | $E_P/(l_P^{2}t_P)$ |
| power density | $\mathrm{M}\,\mathrm{L}^{-1}\,\mathrm{T}^{-3}$ | $E_P/(l_P^{3}t_P)$ |
| diffusivity, kinematic viscosity | $\mathrm{L}^{2}\,\mathrm{T}^{-1}$ | $l_P^{2}/t_P$ |
| dynamic viscosity | $\mathrm{M}\,\mathrm{L}^{-1}\,\mathrm{T}^{-1}$ | $m_P/(l_Pt_P)$ |
| surface tension | $\mathrm{M}\,\mathrm{T}^{-2}$ | $m_P/t_P^{2}$ |
| specific energy, gravitational potential | $\mathrm{L}^{2}\,\mathrm{T}^{-2}$ | $c^{2}$ |
| curvature | $\mathrm{L}^{-2}$ | $1/l_P^{2}$ |
| gradient | $\mathrm{L}^{-1}$ | $1/l_P$ |
| Laplacian | $\mathrm{L}^{-2}$ | $1/l_P^{2}$ |
| d'Alembertian | $\mathrm{L}^{-2}$ | $1/l_P^{2}$ |
| time derivative | $\mathrm{T}^{-1}$ | $1/t_P$ |
| measure, four-volume | $\mathrm{L}^{4}$ | $l_P^{4}$ |
| measure, time | $\mathrm{T}$ | $t_P$ |
| scalar field | $\mathrm{L}^{-1}$ | $1/l_P$ |
| spinor field | $\mathrm{L}^{-3/2}$ | $l_P^{-3/2}$ |
| Green's function, propagator | $\mathrm{L}^{n-4}$ | $l_P^{n-4}$ |
| charge | $\mathrm{Q}$ | $q_P=\sqrt{\epsilon_0hc}$ |
| current | $\mathrm{Q}\,\mathrm{T}^{-1}$ | $q_P/t_P$ |
| charge density | $\mathrm{Q}\,\mathrm{L}^{-3}$ | $q_P/l_P^{3}$ |
| surface charge density | $\mathrm{Q}\,\mathrm{L}^{-2}$ | $q_P/l_P^{2}$ |
| current density | $\mathrm{Q}\,\mathrm{L}^{-2}\,\mathrm{T}^{-1}$ | $q_P/(l_P^{2}t_P)$ |
| electric dipole moment | $\mathrm{Q}\,\mathrm{L}$ | $q_Pl_P$ |
| magnetic dipole moment | $\mathrm{Q}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}$ | $q_Pl_P^{2}/t_P$ |
| gauge potential | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-1}\,\mathrm{Q}^{-1}$ | $A_P=p_P/q_P=h/(l_Pq_P)$ |
| electric field | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-2}\,\mathrm{Q}^{-1}$ | $E_{\imath P}=F_P/q_P$ |
| magnetic field | $\mathrm{M}\,\mathrm{T}^{-1}\,\mathrm{Q}^{-1}$ | $B_{\imath P}=E_{\imath P}/c$ |
| $H$ field, magnetisation | $\mathrm{Q}\,\mathrm{L}^{-1}\,\mathrm{T}^{-1}$ | $H_{\imath P}=h/(q_Pl_P^{2})=A_P/l_P$ |
| magnetic flux | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}\,\mathrm{Q}^{-1}$ | $h/q_P$ |
| vacuum permittivity | $\mathrm{Q}^{2}\mathrm{M}^{-1}\mathrm{L}^{-3}\mathrm{T}^{2}$ | $\epsilon_{0P}=q_P^{2}/(hc)$ |
| permeability | $\mathrm{M}\,\mathrm{L}\,\mathrm{Q}^{-2}$ | $\mu_{0P}=1/(\epsilon_{0P}c^{2})$ |
| impedance | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}\,\mathrm{Q}^{-2}$ | $Z_P=h/q_P^{2}=1/(\epsilon_0c)$ |
| covariant derivative | of $\partial_\mu$ | $l_P$ |
| Fermi constant | $\mathrm{E}^{-2}$ | $E_P^{-2}$ |
| Lagrangian density | $\mathrm{E}\,\mathrm{L}^{-3}$ | $E_P/l_P^{3}$ |

**A composite takes the product of its rows, and the corpus prints no composite that needs a row of its own.** Pressure is the force row over the area row and is also the energy-density row; a luminosity is the power row; a Hubble rate is the frequency row; a cosmological constant is the curvature row; $\langle\sigma v\rangle$ is the area row times the velocity row; a conductivity over a density is the diffusivity row; a power per volume is the power row over the volume row. Multiplying the rows multiplies their units, and the product of the ratios is the ratio of the product.

**The dimensionless objects are absent from the table on purpose.** $\alpha$, $\beta=v/c$, an angle, a mass ratio, the $g$ factor, a strain, an efficiency and the argument of an exponential take no row and no unit; a row for them would divide a pure number by a Planck unit of a dimension it does not have.

**A velocity is the one object whose ratio the physics already wrote.** $v/c$ is the $\beta$ the relativity articles carry, and it was a ratio before the migration began. That row is the model for the rest: the migration does not create ratios, it removes the units in which the ratios were quoted.

**A mass and an angular wavenumber are different objects, and the corpus's box needs the second.** The letter in $\Box_\Phi-\kappa_m^{2}$ is the angular wavenumber in Planck units, $\kappa_m$, not the mass ratio $m$. The two are related by one full turn: $\kappa_m$ is a full turn times $m$. **The turn is a conversion and not a notation,** so it appears where a reader passes between the two and nowhere in a display that already carries $\kappa_m$. Writing $m^{2}$ in the box and meaning the mass ratio is the row mixture, and the missing turn is the whole of the error.

**The electromagnetic rows are the corpus's, and the charge unit carries no circle constant.** The set is unrationalized: Coulomb's law reads $F=q_1q_2/(\epsilon_0r^{2})$ and $\epsilon_0=1$, so the charge unit is $q_P=\sqrt{\epsilon_0hc}$ and the letter $q$ is the charge in those units. **$\epsilon_0$ is the anchor and $\mu_0$ is a whole number too:** $\epsilon_0=1$ and $\mu_0=1$, so $\mu_0\epsilon_0=1/c^{2}$ reads $1=1$ and $c$ needs no setting. With those settings $q_P$ reads $1$, which is the point of the unrationalized choice: nothing in the definition is a fraction and nothing in it is a circle constant. The permittivity is the unrationalized one, $\epsilon_0=1.112\,650\times10^{-10}\ \mathrm{F\,m^{-1}}$; an $\epsilon_0$ taken from a rationalized table belongs to a different law and describes a different charge. The elementary charge is the one number in the set that is not a whole one: $e/q_P=\sqrt{\alpha_u}=0.034\,079\,5$, with $\alpha_u=e^{2}/(\epsilon_0hc)=1/861.023$.

**The four components of the potential take one unit, because the corpus's temporal slot is a length.** $A_\mu$ carries $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-1}\,\mathrm{Q}^{-1}$ in all four slots — *Common Elements Conventions*, §*The Four-Vectors and the Currents* — so it is written in units of $A_P=p_P/q_P=h/(l_Pq_P)=3.478\,87\times10^{18}\ \mathrm{Wb\,m^{-1}}$. A writing that puts the scalar potential in volts and the vector potential in $\mathrm{Wb\,m^{-1}}$ carries a factor $c$ between them, and that factor stands on the page; it is not a second unit. The fields follow from the same unit: $E_{\imath P}=F_P/q_P=2.574\,30\times10^{61}\ \mathrm{V\,m^{-1}}$ and $B_{\imath P}=E_{\imath P}/c=8.586\,95\times10^{52}\ \mathrm{T}$, with $q_PE_{\imath P}=F_P$ and $q_PcB_{\imath P}=F_P$ the statements that the Planck charge in the Planck field feels the Planck force. **A field unit invented independently is the failure mode of this block:** it shows up as a coupling that is not a number.

**The constants that define the units are their own units, exactly, and the charge anchor is $\epsilon_0$.** Each of the five settings is its own Planck unit by construction:

| Constant | Dimension | Its Planck unit |
|---|---|---|
| $c$ | $\mathrm{L}\,\mathrm{T}^{-1}$ | $c_P=l_P/t_P$ |
| $h$ | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}$ | $h_P=E_Pt_P$ |
| $G$ | $\mathrm{M}^{-1}\mathrm{L}^{3}\mathrm{T}^{-2}$ | $G_P=l_P^{3}/(m_Pt_P^{2})$ |
| $k_B$ | $\mathrm{E}\,\Theta^{-1}$ | $k_{BP}=E_P/T_P$ |
| $\epsilon_0$ | $\mathrm{Q}^{2}\mathrm{M}^{-1}\mathrm{L}^{-3}\mathrm{T}^{2}$ | $\epsilon_{0P}=q_P^{2}/(hc)$ |
| $\mu_0$ | $\mathrm{M}\,\mathrm{L}\,\mathrm{Q}^{-2}$ | $\mu_{0P}=1/(\epsilon_{0P}c^{2})$ |

**Setting them to 1 is therefore a consequence, not a convention.** The units were built from these constants, so $c_P/c$, $h_P/h$, $G_P/G$, $k_{BP}/k_B$ and $\epsilon_{0P}/\epsilon_0$ each return $1.000\,000\,000\,000$; $\mu_0$ follows from $\mu_0\epsilon_0=1/c^{2}$ and reads $1$ too; and no charge constant carries a circle constant, because the charge unit is $\sqrt{\epsilon_0hc}$. **The one number in the block that is not $1$ is the elementary charge,** $e/q_P=\sqrt{\alpha_u}=0.034\,079\,5$, and it is a measured residue and not a setting.

**The turn lives in one conversion and in no equation.** A display carries $\kappa_m$ where a mass enters the box, and $\kappa_m$ is already the angular wavenumber, so the display is turn-free; the turn appears only when a reader converts $\kappa_m$ into the mass ratio or into the cyclic $\nu$. That is the whole of its effect, and it is why an equation can be turn-free while the convention is built on $h$.

## The Operation

**The substitution is trivial and what remains is the work.** With the letters already meaning the ratios, the migration has three actions and no others: convert a quoted number, delete a printed scale, and delete a unit token. What follows is where each of the three applies.

**A law loses its constants by itself.** Because $c=G=h=k_B=\epsilon_0=1$, a law written in these units carries no constant at all: $r_s=2GM/c^{2}$ is $r_s=2M$, $E=mc^{2}$ is $E=m$, and $E=k_BT$ is $E=T$. Nothing is set to one by hand; the units did it, and the constants are absent because they read $1$.

**A derivative is already per Planck length.** With $r$ measured in Planck lengths, $\partial/\partial r$ is the SI derivative multiplied by one Planck length and is a pure operator; a second derivative is pure for the same reason, so the d'Alembertian needs no factor. **Multiplying the operator by a power of $l_P$ and leaving it in front is the defect,** and it is the same defect as writing $l_P^{2}m$ for $m$: the scale was absorbed when the coordinate was chosen.

**A field's dimension is declared, not absorbed.** The canonical scalar carries $[\Xi]=\mathrm{L}^{-1}$, so its number is $\Xi$ in units of $1/l_P$. The dimension is read from the article's kinetic term, $\int d^{4}r\,\partial\Xi\,\partial\Xi$ being dimensionless in the action's units, and it is *not* inferable from a display alone: a field entering linearly and homogeneously, as in $(\Box_\Phi-\kappa_m^{2})\Xi=0$, cancels every scale put on it and the equation fixes nothing. **When an article states no field dimension and its kinetic term does not settle it, the migration stops at that article.**

**The covariant derivative is the test that the two terms agree.** Both must be pure numbers of the same kind: the derivative is pure by construction, and the potential's unit $A_P=p_P/q_P=h/(l_Pq_P)$ is the one the corpus's phase convention fixes, with the turn of phase standing in the operator's definition where the corpus writes it. **An author who invents a different $A_P$ finds $D_\mu$ split into two objects that no longer add,** and that is detected by the operator, not by inspection.

**The two halves multiply, and the product is a pure number.** The derivative and the field are each pure, so their product is pure; a vertex cannot pick up a unit from one factor and not the other.

**A gauge phase is a pure number and survives untouched.** The transformation multiplies a field by a phase, and a phase is dimensionless by construction, so the migrated field transforms by the same phase and the symmetry is preserved by the migration rather than checked after it.

**An object that is dimensionful as a whole is written as a number of its own unit and needs no factor.** A Lagrangian density, an action, an amplitude and a matrix element are single objects with a single dimension; each is written as so many Planck units of that dimension, and both sides of its equation are pure numbers. **A scale factor on the left of an equation belonged to the old notation;** here the unit is named in the sentence that quotes the number and nowhere in the algebra.

**The tilde is not a unit marker.** The tilde of the corpus marks an algebra-valued object, $\tilde Q$, $\tilde R_\Phi$, $\tilde\nabla_\Phi$; it says the value is a biquaternion and has nothing to do with units. $\tilde\nabla_\Phi$ is the biquaternionic gradient, already in Planck units, and the tilde and the units live in different alphabets.

**The operator's definition states its dimension once, and its display carries none.** An article that introduces $\Box_\Phi$ says once that its coordinate is the Planck length, and thereafter prints the operator bare.

**Everything the operation needs is stated once, elsewhere.** The constants, the units, the residues, the conversion factors and the rest-frame interlock are in *Physics Units and the Original Planck Units*, §*The Original Planck Units*; the dimension table is in its §*The Physics Dimensions*, and the glyph catalogue is in *Common Elements Conventions*. This note does not repeat them; it applies them and reports what the application finds.

## The Procedure

**Six steps, numbered from zero. The first is the field's dimension and the second is classification; those two are the hard ones, and the rest are mechanical.**

0. **Declare the field's dimension, or stop.** Read the kinetic term for the dimension of the field that appears in every display. A field whose dimension is stated nowhere and cannot be read from the kinetic term blocks the migration, because every correlator and every amplitude depends on it. Record the block and go to the next article.
1. **Classify every letter.** Read the article's symbol table and mark each letter as dimensional, dimensionless, or a constant. This is not conversion; it is the decision of what each letter *is*, and it is where the procedure can go wrong.
2. **Convert every number.** Divide each quoted value by the Planck unit of its dimension — the table of §*The Objects, and Their Units*, with the values in *Physics Units and the Original Planck Units* — and write the result as a pure number, naming the unit once in the sentence or in the column header.
3. **Delete every scale and every token.** Remove each printed $l_P$, $t_P$, $m_P$, $E_P$, $T_P$, $q_P$ from the algebra, each quotient $Q/Q_P$, and each $\mathrm{kg}$, $\mathrm{m}$, $\mathrm{s}$, $\mathrm{J}$, $\mathrm{K}$, $\mathrm{C}$.
4. **Scan.** Both scans, given under *The Audit*. Read every hit, dismiss the symbol collisions, and the surviving count must be zero.
5. **Record the doubtful cases.** Every letter that did not fall cleanly into step 1, every reading that could go two ways, every sentence whose meaning changed.

**The rule for a doubtful letter.** If it names a quantity of one dimension, its number is the value in the Planck unit of that dimension; if it is a pure number, it is left alone. There is no third case. A letter that seems to fall in a third case was misclassified in step 1, and the fix belongs in step 1, not later.

## When the Article Blocks the Migration

**Three blocks, and all three are reported rather than worked around.** A block is a statement about the article, not a licence to leave a dimensionful expression in place. The article stays as it is, the block is recorded in step 5, and the next article is taken.

**The field's dimension is undeclared.** Any article that writes a correlator, an amplitude, a vertex function or a functional integral needs the field's dimension, because those objects are built from powers of the field. If the kinetic term is present, the dimension is read from it and the block does not arise. If it is absent, the display cannot be converted and the article waits.

**The display is malformed in the source.** A matrix whose row lengths differ, a bracket that closes nothing, a sum of objects of different rank: the migration rewrites every number and cannot repair an equation that does not add up, and a migrated display of a broken one hides the break under new notation. The break is reported and the article is not touched.

**The letter is carrying two objects.** A letter that names a mass in one display and a wavenumber in the next has one dimension too many for step 1's single row. The case that recurs is $m$ inside $\Box_\Phi-m^{2}$: the box needs an angular wavenumber, so the letter there is $\kappa_m$ and not the mass ratio. The collision is recorded, and the article's own notation is repaired before the migration, not during it.

## The Audit

**The rest-frame interlock of §*The Original Planck Units* must hold, and both scans must end at zero once the symbol collisions are read and dismissed.** A zero scan without the interlock is not yet a proof, and the interlock without a zero scan is not a conversion.

**The first scan finds a markup token,** $\mathrm{kg}$, $\mathrm{eV}$, $\mathrm{J}$, $\mathrm{cm}$ and the like:

```
grep -nE '\\mathrm\{(kg|g|mg|ug|km|cm|mm|nm|pm|fm|s|ms|ns|us|ps|fs|min|yr|kyr|Myr|Gyr|pc|kpc|Mpc|Gpc|ly|AU|K|J|eV|keV|MeV|GeV|TeV|Hz|kHz|MHz|GHz|mol|C|V|W|N|Pa|Wb|dyn|rad|sr|atm|barn|nb|pb|fb|mb)\}' ARTICLE.md
```

**The second scan finds a bare word after a display,** as in `$m = 1.67\times10^{-27}$ kg`:

```
grep -nE '\$\s+(kg|g|mg|GeV|MeV|TeV|keV|eV|cm|km|mm|nm|pm|fm|Hz|kHz|MHz|GHz|mol|J|K|s|ms|ns|us|ps|fs|min|yr|kyr|Myr|Gyr|pc|kpc|Mpc|Gpc|ly|AU|Wb|dyn|rad|sr|atm|nb|pb|fb|mb)\b' ARTICLE.md
```

**The second scan is the one that is easy to forget, and it catches real cases.** A check of the corpus found an article whose units were all markup tokens except one bare `kg` after a display; the first scan alone would have certified it as converted.

**Two units escape both scans, and both are read by hand.** $m$ is the mass and the metre, so $10^{-3}$ m and $\mathrm{m}$ pass both lists; $b$ is the barn and the colour label of the $b$ quark, so the base unit stays out of the lists and only its multiples are scanned. The corpus prints no tesla, gauss, henry, farad or siemens, so $T$, $G$, $H$, $F$ and $S$ stay out of the lists and are read as letters. **A unit printed only as a multiple is scanned only as a multiple:** $nb$, $pb$, $mb$ and $fb$ are in both lists, and the tree-amplitude and precision articles print cross sections in $nb$ and $pb$ more often than any other dimensional number, so a scan built on the base units alone would pass them.

**The scans find units, and the criterion is wider than the scans.** A dimensionful object need not carry a token, and the four cases named under *Scope* carry none. The hand pass in step 4 therefore reads the article's symbol table, one row at a time, and every row that names a dimensional quantity must come out as a number of Planck units. A zero token count with a symbol table still in dimensions is a failed migration that the scans call clean.

**The first scan over-reports by design, because a unit and a letter share a symbol.** $\mathrm{C}$, $\mathrm{W}$, $\mathrm{N}$, $\mathrm{V}$ and $\mathrm{Pa}$ are also a counting constant, work, a number, a volume and a word; $K$ is also a kernel label; $rad$ is also a subscript. Every hit is read: a hit that is a letter is dismissed, and a hit that is a unit is a failure.

**The letter scan looks for what the token scans cannot see.** A printed scale is not a unit token, so a separate pass reads every display for $l_P$, $t_P$, $m_P$, $E_P$, $T_P$ and $q_P$ in any position but a table header or a sentence that names the unit:

```
grep -nE '(l_P|t_P|m_P|E_P|T_P|q_P)' ARTICLE.md
```

Every hit is read: a hit in a conversion sentence or a column header is the permitted naming of a unit, and a hit inside a display is a scale that step 3 failed to remove.

## Worked Examples

**Four cases, each chosen for a different failure mode.** Each one tests a part of the procedure the others do not.

### A Law Whose Constants Disappear

**Exercises:** a law that carried constants and now carries none. The Schwarzschild radius is $r_s=2GM/c^{2}$.

**In these units the constants are already absent,** because $G$ and $c$ read $1$:

$$
r_s=2M .
$$

**What the case shows.** Nothing was set to one by hand and no ratio of units had to cancel anything. The two constants are gone because the units were built on them, and the $2$ that remains is not a residue but the coefficient of the law. **An article that keeps $G$ or $c$ in this display has not migrated;** it has copied the SI form and left the units hidden behind the letters.

**The numbers.** For ten solar masses, $M=3.646\times10^{38}$ Planck masses and $r_s=7.291\times10^{38}$ Planck lengths; multiplying by the Planck length returns $2.954\times10^{4}\ \mathrm{m}$ for the audit, and that metre value appears in the commit message and not in the article.

### A Display Where the Letter in the Box Is an Angular Wavenumber

**Exercises:** the one letter in the corpus that does not mean what it looks like. The Klein-Gordon equation is written with an angular wavenumber in the box, $(\Box_\Phi-\kappa_m^{2})\xi=0$, where $\Box_\Phi$ is the d'Alembertian in Planck lengths and $\xi$ is the real scalar of the field family.

**The box already carries the ratio of its coordinate.** With $r$ in Planck lengths, $\Box_\Phi$ is dimensionless and needs no factor: there is no $l_P^{2}$ to print and none to absorb. Every letter that carried a dimension now carries its number, and no scale appears:

$$
\left(\Box_\Phi-\kappa_m^{2}\right)\xi=0 .
$$

**$\kappa_m$ is the angular wavenumber in Planck units, and it is a full turn times the mass ratio.** For the electron, $m=1.669\,758\times10^{-23}$, so $\kappa_m$ is a full turn times that number, which is $1.049\,140\times10^{-22}$. **The turn appears here and nowhere in an equation,** because the letter in the box is already the angular wavenumber.

**The field absorbs nothing.** $\xi$ enters linearly and homogeneously, so a unit on it multiplies both terms and cancels; it is not fixed by the equation and takes no declaration. This is the classification of step 1, and it is the only judgement in the display.

**What would have been wrong.** Two mistakes are the ones to expect here. Writing the mass ratio where the angular wavenumber belongs, $(\Box_\Phi-m^{2})\xi=0$, loses a turn and cannot be repaired by inspection. Writing $l_P^{2}\Box_\Phi$ inside the equation prints a scale in front of an operator, and a reader cannot tell it from a scale left behind by a mistake. **The first is a row mixture and the second is a notation failure, and the two need different fixes.**

### An SI Table Becoming a Table of Numbers of Planck Units

**Exercises:** the table audit. Six rows of electron quantities become six pure numbers, and the SI column is the scaffold that checks them and then leaves.

| Quantity | Letter | Number | SI value (audit only) |
|---|---|---|---|
| Mass | $m$ | $1.669\,758\times10^{-23}$ | $9.109\,384\times10^{-31}\ \mathrm{kg}$ |
| Compton length | $\lambda$ | $5.988\,892\times10^{22}$ | $2.426\,310\times10^{-12}\ \mathrm{m}$ |
| Compton time | $t$ | $5.988\,892\times10^{22}$ | $8.093\,300\times10^{-21}\ \mathrm{s}$ |
| Rest energy | $E$ | $1.669\,758\times10^{-23}$ | $8.187\,106\times10^{-14}\ \mathrm{J}$ |
| Rest temperature | $T$ | $1.669\,758\times10^{-23}$ | $5.929\,897\times10^{9}\ \mathrm{K}$ |
| Cyclic wavenumber | $\nu$ | $1.669\,758\times10^{-23}$ | $4.121\,484\times10^{11}\ \mathrm{m^{-1}}$ |

**The SI column is the step-2 scaffold and it does not survive.** It is kept here to check the row, and a migrated article prints only the number and the unit's name. **What the case shows.** Every row must equal the SI value divided by its Planck unit. The mass, the energy, the temperature and the cyclic wavenumber are one number here, which is the rest-frame interlock of §*The Original Planck Units*; the *angular* wavenumber of the same electron is that number times a full turn, and it is not this column. When the two routes disagree, the wrong unit was divided into the number.

### A Display Where No Scale Stands in Front

**Exercises:** a measure, a product of operators and a correlator in one display, all three of which the SI form writes with units. The LSZ reduction is written with $N=n+m$ external legs.

**Each factor is a pure number because its unit is named in the symbol table.** Each $d^{4}r$ is a four-volume in Planck units, each $(\Box_\Phi-\kappa_m^{2})$ is an inverse length squared in Planck units, and each field is an inverse length in Planck units; the exponential phases are numbers and take nothing. **No power of $l_P$ stands in front of an integral, an operator or a field:**

$$
\langle p_{n+1}\cdots p_{n+m}|S|p_{1}\cdots p_{n}\rangle
=\Big[\prod_{j}\int d^{4}r_j\Big]\Big[\prod_{i}\int d^{4}r_i\Big]
\Big[\prod_{k}\bigl(\Box_\Phi-\kappa_m^{2}\bigr)\Big]
\big\langle 0\big|T\,\Xi(r_1)\cdots\Xi(r_N)\big|0\big\rangle ,
$$

with $N=n+m$, $\prod_{j}$ running over the outgoing legs and $\prod_{i}$ over the incoming ones. The left side is the amplitude as a number of Planck units of the amplitude's dimension, and the sentence that quotes it names that unit once.

**What the case shows.** The three kinds of dimensionful object — measure, operator, field — are each handled by the convention and none of them needs a factor. **The old notation put $l_P^{4N}$, $l_P^{-2N}$ and $l_P^{-N}$ in front and cancelled the leftover power on the left;** here there is nothing to cancel, because there is nothing printed.

## Special Cases of Application

**Edge cases of the rule, not conventions.** Each is a decision about *applying* the convention, so it belongs here.

**An already dimensionless quantity is untouched.** The fine-structure constant, a velocity ratio the article already writes as $v/c$, an angle in radians, a mass ratio such as $m_e/m_p$, the argument of an exponential or a logarithm, and any ratio of two like quantities are numbers already. Dividing them by a unit would be an error.

**A counting unit is a number.** $\mathrm{mol}$ appears in a few articles. Amount of substance is a count of entities, so one mole is $6.022\,140\,76\times10^{23}$ entities, a pure number. No Planck unit exists for it and none is needed; the symbol is removed by multiplication by Avogadro's number.

**An angle is a ratio of lengths.** Radians are dimensionless and stay; degrees are converted to radians and then left alone.

**A product or power of units converts factor by factor.** $\mathrm{kg\,m\,s^{-1}}$ becomes a mass number times a velocity number; $\mathrm{GeV^{4}}$ becomes the fourth power of an energy number; $\mathrm{eV\,cm^{-3}}$ becomes an energy number times an inverse volume number.

**A pure number stays a pure number.** $\sqrt{2}$, $\alpha$, $e/q_P$, and the group constants of the corpus's tables carry no dimension and take no unit.

**A constant that is already a ratio needs nothing.** Where an article writes $\alpha$ or $m_e/m_p$ directly, step 1 passes over it.

## The End State

**Nothing remains in metres, seconds, joules, kelvins or kilograms.** A migrated article prints no value in a unit of measurement: $6.9556\times10^{19}$ where it said $2.818\times10^{-15}\ \mathrm{m}$, $1.1384\times10^{-34}$ where it said $3.484\times10^{-12}\ \mathrm{MeV}$, $1.6698\times10^{-23}$ where it said $9.109\,384\times10^{-31}\ \mathrm{kg}$. The unit does not become a label on a number; it disappears, because the number already carries none.

**The SI column is a scaffold and it comes down.** It checks the arithmetic at conversion time and the result goes into the commit message and the shard report, not into the article. A reader who finds $\mathrm{m}$ in a "migrated" article has found an unfinished one. The single permitted exception is a sentence that says what the article no longer does.

**The count is the meter, and the meter lives in the shard note.** The census, the token totals and the per-unit breakdown are in §*Progress* of *Migration Shards: Step One*: they are project state, not procedure, and they change every day. **The token count is a floor and not the work list.** The scan sees a markup token; it does not see a bare unit after a display, the two units that escape both lists, a table column headed "length in metres", or a number in prose written without either. The symbol table finds those, and an article with no token is not thereby an article with no dimension.

**There is no collapse, because the convention is collapsed.** A letter written bare is already the ratio, and the article has no earlier stage in which a quotient stood in its place. An article that writes $M/m_P$ has not deferred a collapse; it has printed a denominator that the convention does not print.

**The electrical setting is two rows, and it is part of the units.** The units declare $\epsilon_0=1$ together with $c$, $G$, $h$ and $k_B$, and $\mu_0=1$ follows from $\mu_0\epsilon_0=1/c^{2}$; no rationalization factor is written and none is carried in a setting. The charge unit is read from Coulomb's law written without a rationalization factor, $F=q_1q_2/(\epsilon_0r^{2})$, so $q_P=\sqrt{\epsilon_0hc}$ and it reads $1$. The one number that is not a whole one is the elementary charge, $e/q_P=\sqrt{\alpha_u}=0.034\,079\,5$, with $\alpha_u=1/861.023$.

**The norm does not change.** The temporal slot is a length because $ct$ is a length and the corpus already writes it that way; the units make $c$ read as one, they do not redefine the slot.

## Further Reading

- *Physics Units and the Original Planck Units*  -  §*The Physics Dimensions* the five dimensions, §*The Original Planck Units* the original set: the constants, the units, the rule, the residues, the conversion factors and the interlock.
- *Common Elements Conventions*  -  the glyph catalogue, the operators and the observables.
- *Norm and Pairing Conventions*  -  the four norms and the sum of four squares.
- *Audit: The SI Base Dimensions*  -  the dimension-count scan that step 1 makes unnecessary and step 2 makes coarser.
- *The Three Wavenumbers of a Particle*  -  $\lambda_m$, $\lambda_\Phi$, $\lambda_t$ and the angular wavenumber used above.
