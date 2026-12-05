# __Migration to Original Planck Ratios: Step One, the Procedure__

## Status and Scope

Internal working note, 2026-12-05. **Step one only.**

**The scope.** This note is the procedure for one operation on one article: replace every dimensional quantity by the adimensional ratio to the original Planck unit of its own dimension  -  $m$ by $m/m_P$, $r$ by $r/l_P$, $\nu$ by $\nu\,l_P$, and so for every dimension. It stops there. It does not collapse a ratio to a bare symbol, does not declare an article to be *in Planck units*, and does not drop an SI column.

**The ratio must stay visible because this step does not spend the declaration.** The corpus's units conventions admit a named unit declaration (the fold and exclusive declaration of *Physics Units and the Original Planck Units*, §*The Original Planck Units*), and this step does not use it: the collapse to a bare symbol is the step that spends the declaration, and the declaration is not taken until then. The reasoning is stated once in *Physics Units and the Original Planck Units*, §*The Original Planck Units*, under *The rule*, and is not repeated here.

**The destination this step serves.** The corpus is built on adimensional ratios. Every physical quantity in it is written as a number times the Planck unit of its own dimension, and no quantity is ever stated in a dimension: there are no metres, no kilograms, no seconds and no kelvins as the subject of a sentence or the entry of an equation. The only dimensional objects left are the Planck scales themselves, and they appear only inside the ratios, where they name the unit the number is in. A dimensional object that survives in an article is a defect, and it is not a defect the token scans catch: a bare $r$, a $\Box_\Phi$ still in $\mathrm{m^{-2}}$, a table column headed "length in metres", and the phrase "one Planck length" used in place of a number are four failures that pass both scans.

**This step introduces the ratios; it does not yet spend them.** The collapse to a bare symbol and the declaration that the article is *in Planck units* are step two. Neither changes the destination: an article is not migrated until every quantity in it is a ratio, and a ratio that is written is already adimensional whether or not it is later collapsed.

**The plan.** The procedure is applied to a few articles, its doubtful cases are recorded, and only then is the propagation decided. The protocol is at the end.

## What a Dimensionless Ratio Is

**One definition, and everything below is an application of it.** A dimensionless ratio is *one* dimensional quantity divided by *the Planck unit of that quantity's own dimension*, and nothing else:

$$
\tilde Q=\frac{Q}{Q_P},\qquad [Q_P]=[Q],\qquad [\tilde Q]=1 .
$$

**It has no unit.** Write the SI units of numerator and denominator and they cancel, leaving a pure number. A quantity whose units do not cancel is not a ratio, whatever the symbols look like.

**The test is three questions, asked of every expression.** (1) Does the numerator carry exactly one dimension? (2) Does the denominator carry *that same* dimension? (3) Do they cancel? Any "no" means the expression is not a ratio, and the fix is in the numerator or the denominator, never in the answer.

| Form | Verdict |
|---|---|
| $m/m_P$, $E/E_P$, $l/l_P$, $t/t_P$, $T/T_P$, $\nu\,l_P$ | a ratio, if the symbols carry the dimension of the denominator |
| $m/E_P$, $E/m_P$ | **not a ratio**: $\mathrm{L}^{2}\mathrm{T}^{-2}$ survives |
| $m_n/m_P-m_p/m_P$ | a ratio, term by term |
| $(m_n-m_p)/m_P$ | **not a ratio of two symbols**: one quotient standing for two |
| $\dfrac{\alpha}{2\pi}\dfrac{m_P}{m_e}$ | a ratio, with a pure number outside |
| $\dfrac{\alpha\,m_P}{2\pi\,m_e}$ | **not a ratio**: the pure number is folded into both numerator and denominator |
| $\lambda_{m_e}/l_P$ | a ratio |
| $\dfrac{1}{l_P}\dfrac{\lambda_{m_e}}{2\pi}$ | **not a ratio**: a scale in front, and $2\pi$ buried inside |
| $\Box_\Phi^{\,P}=l_P^{2}\Box_\Phi$ | a ratio, absorbed into the operator's definition |
| $l_P^{2}\Box_\Phi$ inside an equation | **not a ratio**: a scale in front of an operator |
| $r_{\imath}^{\,P}=r_{\imath}/l_P$ | a ratio |
| $l_P\,r_{\imath}$ | **not a ratio**: multiplied instead of divided |

**The errors are invisible because the numbers coincide.** $E_P=m_Pc^{2}$, so $E/m_P$ and $E/E_P$ give the same digits and the wrong one passes a numeric check. Then the same author, one display later, writes a quotient whose two units do not interlock and the check fails. The dimension is the test, not the arithmetic.

**The invariant, stated once.** No dimensional object survives the migration. The only dimensional objects left in a migrated article are the Planck units themselves, and they appear only as the denominator of a ratio or inside an operator's definition, never as a factor in an expression and never as the subject of a sentence.

## The Operation

**The substitution is uniform, it changes no equation, and its goal is to propagate the dimensionless quantity through the equations rather than to name it at their edges.** The objects and their dimensionless forms are listed once in §*The Objects, and Their Dimensionless Forms*, and that list is the master; what follows is how it is applied. Every symbol that carries a dimension is divided by the scale of that dimension, and every constant *with a dimension* is replaced by its residue from *Physics Units and the Original Planck Units*, §*The Original Planck Units*, under *The residues*. Dimensionless constants are already pure numbers and are left as they are; the special cases below name them.

**Two operations and no others follow the substitution.** The exact scale identities of §*The Original Planck Units*, such as $l_P/m_P=G/c^{2}$, to cancel a constant against a scale; and the rearrangement needed to put the equation in ratio form. No term is dropped, and no form is simplified beyond what those two require. The Schwarzschild example below performs both, and it is the example that fixes what "no algebra" is allowed to mean here.

**The ratio is a name.** $\dfrac{m}{m_P}$ is read *the mass in Planck masses* and is written in full. It is never collapsed to a bare $m$ in this step, and never evaluated to a decimal inside an equation. §*What a Dimensionless Ratio Is* is the definition; what follows are its applications.

**The denominator is the Planck unit of the numerator's own dimension, and never another.** A mass is over $m_P$, an energy over $E_P$, a length over $l_P$, a time over $t_P$, a temperature over $T_P$. An energy over $m_P$ is not a ratio at all: it carries $\mathrm{L}^{2}\mathrm{T}^{-2}$ and is a velocity squared. The interlock $E_P=m_Pc^{2}$ makes the two numbers equal, and that is exactly why the error passes unnoticed, but a number that comes out right from a quotient of the wrong dimension is still the wrong quotient and it will be wrong the first time the interlock is not used.

**A sum or a difference is migrated term by term, each term over its own scale.** The rule is one symbol over one Planck unit, so $m_n-m_p$ does not become $(m_n-m_p)/m_P$ in one step; it becomes $m_n/m_P-m_p/m_P$, and only then is the difference taken. The same holds for a sum in a Lagrangian, a difference of energies, and a bracketed combination of two symbols. Combining first hides which symbols were migrated and by which scale.

**A pure number stands outside the ratio, and a scale never stands in front of a symbol.** The ratio is $m/m_P$ and it is one object; $2\pi$, $\alpha$ and any other pure number multiply it from the outside and are never folded into its numerator or denominator. The rule has two faces:

- Write $\dfrac{\alpha}{2\pi}\dfrac{m_P}{m_e}$, never $\dfrac{\alpha\,m_P}{2\pi\,m_e}$. The first states a pure number times a ratio; the second states a ratio of two products and the reader cannot see which factor is the ratio.
- Write $\dfrac{\lambda_{m_e}}{l_P}$, and divide that ratio by $2\pi$ where the article's quantity is $\lambda_{m_e}/(2\pi)$. Never $\dfrac{1}{l_P}\dfrac{\lambda_{m_e}}{2\pi}$, which puts a scale in front of a symbol — the same defect as $l_P^{2}\Box_\Phi$ — and buries the pure number inside the ratio.

**A derivative absorbs the scale of its own unit, and the operator that results is a new object.** This is the one case where the substitution cannot be done by putting a denominator under a symbol, and it is the case an article fails at most often. The scale of a length is $l_P$, so

$$
\frac{\partial}{\partial r_{\imath}}=\frac{1}{l_P}\,\frac{\partial}{\partial (r_{\imath}/l_P)},
$$

and a derivative of order $n$ absorbs $l_P^{\,n}$. Multiplying the operator by a power of $l_P$ and leaving it in front is **not** the substitution: it leaves a dimensionful factor beside a dimensionless claim, which is the same defect as writing $l_P^{2}m$ for $m/m_P$. The scale is carried inside the derivative, and the operator that carries it is a new, dimensionless operator.

**The dimensionless set is built from the ratios of the coordinates, and a superscript $P$ marks it.** One symbol, one meaning, applied to every object of this kind:

| Object | Ratio | Dimensionless form |
|---|---|---|
| coordinate | $r_{\imath}/l_P$, $r'_t/l_P$ | $r_{\imath}^{\,P}$, $r_t^{\,P}$ |
| gradient | $\nabla_\Phi$, dimension $\mathrm{L}^{-1}$ | $\nabla_\Phi^{\,P}=l_P\,\nabla_\Phi=\sum_{\imath}\vec e_{\imath}\,\partial/\partial r_{\imath}^{\,P}$ |
| Laplacian | $\Delta_\Phi$, dimension $\mathrm{L}^{-2}$ | $\Delta_\Phi^{\,P}=l_P^{2}\,\Delta_\Phi=\sum_{\imath}\partial^{2}/\partial {r_{\imath}^{\,P}}^{2}$ |
| d'Alembertian | $\Box_\Phi=\Delta_\Phi-\partial^{2}/\partial {r'_t}^{2}$ | $\Box_\Phi^{\,P}=l_P^{2}\,\Box_\Phi=\Delta_\Phi^{\,P}-\partial^{2}/\partial {r_t^{\,P}}^{2}$ |
| time derivative | $\partial/\partial t$, dimension $\mathrm{T}^{-1}$ | $\partial/\partial t^{P}=t_P\,\partial/\partial t$, $t^{P}=t/t_P$ |
| measure, four-volume | $d^{4}r$, dimension $\mathrm{L}^{4}$ | $d^{4}r^{P}$, with $\int d^{4}r=l_P^{4}\int d^{4}r^{P}$ |
| measure, time | $dt$, dimension $\mathrm{T}$ | $dt^{P}$, with $\int dt=t_P\int dt^{P}$ |
| field, canonical scalar | $\Xi$, dimension $\mathrm{L}^{-1}$ | $\Xi^{P}=l_P\,\Xi$ |
| gauge potential, temporal | $A_t$, dimension $1/(q\,\mathrm{T})$ | $A_t^{P}=A_t/A_{tP}$, $A_{tP}=1/(\varkappa_P t_P)$ |
| gauge potential, spatial | $A_{\imath}$, dimension $1/(q\,\mathrm{L})$ | $A_{\imath}^{P}=A_{\imath}/A_{\imath P}$, $A_{\imath P}=A_{tP}/c$ |
| covariant derivative | $D_\mu=\partial_\mu+i\varkappa QA_\mu$, dimension of $\partial_\mu$ | $D_\mu^{P}=\partial_\mu^{P}+i\,\dfrac{\varkappa}{\varkappa_P}Q\,\dfrac{A_\mu}{A_{\mu P}}$ |
| Lagrangian density | $\mathcal L$, dimension $\mathrm{E}\,\mathrm{L}^{-3}$ | $\mathcal L^{P}=\mathcal L/(E_P/l_P^{3})$ |
| action | $S$, the dimension of $h$ | $S^{P}=S/h$ |

**Every power of $l_P$ in the table comes from the order of the derivative and from nothing else.** The gradient is first order and absorbs one power, the Laplacian and the d'Alembertian are second order and absorb two. A fourth-order operator absorbs four. An operator with a mixed order, such as $\partial_t\Delta_\Phi$, absorbs the sum.

**A measure absorbs the scale of the coordinate it integrates, and the display carries the ratio variable.** $\int d^{4}r$ is not divided by $l_P^{4}$; it becomes $\int d^{4}r^{P}$, and the four powers stay in the *definition* written once above the display, never in the display. A time integral becomes $\int dt^{P}$. The same defect appears here as on the operators: $l_P^{4}\int d^{4}r^{P}$ printed inside an equation puts a scale in front of an integral, and a reader cannot tell it from a factor left behind by a mistake.

**A field absorbs the scale of its own dimension, and the dimension must be declared before it can.** The canonical scalar carries $[\Xi]=\mathrm{L}^{-1}$, so $\Xi^{P}=l_P\Xi$. The dimension is read from the article's kinetic term, $\int d^{4}r\,\partial\Xi\,\partial\Xi$ being dimensionless in the action's units, and it is *not* inferable from the display alone: a field entering linearly and homogeneously, as in $(\Box_\Phi+m^{2})\Xi=0$, cancels every scale put on it and the equation fixes nothing. **When an article states no field dimension and its kinetic term does not settle it, the migration stops at that article.** The declaration is a physics statement and belongs to the author, not to this step.

**The covariant derivative is not a fourth rule: it is the test that the other two agree.** It has two terms, and both must carry the same absorbed power or the operator cannot be written at all. The derivative term takes the scale of its own coordinate, so the connection term must take the same one, and that fixes the Planck unit of the gauge potential with no freedom left:

$$
\varkappa_P A_{tP}=\frac{1}{t_P},\qquad \varkappa_P A_{\imath P}=\frac{1}{l_P},\qquad \frac{A_{tP}}{A_{\imath P}}=c .
$$

The mass $A_{tP}=1/(\varkappa_P t_P)=1.6603\times10^{55}$ and $A_{\imath P}=5.5381\times10^{46}$ in the corpus's Heaviside charge $\varkappa_P=\sqrt{hc}$; the ratio is $c$ exactly, because the two coordinates differ by $c$ and nothing else. An author who invents a different $A_P$ finds $D_\mu$ no longer equals $\partial_\mu^{P}$ plus a number, and the operator splits into two objects of different dimension. **That is the failure, and it is detected by the operator, not by inspection.**

**The two halves multiply, and the product is the ratio of the product's dimension.** The derivative takes one power of $l_P$ and the field takes one, so $D_\mu\Xi$ takes two and its ratio is $l_P^{2}D_\mu\Xi=(l_PD_\mu)(l_P\Xi)$. A ratio applied to each factor of a product gives the ratio of the product; this is what makes the operator and the field rules consistent instead of merely compatible, and it is why a vertex cannot pick up a scale from one factor and not the other.

**A gauge phase is a pure number and survives untouched.** The transformation multiplies a field by a phase, and a phase is dimensionless by construction, so the migrated field transforms by the same phase and the symmetry is preserved by the migration rather than checked after it. The charge $Q$ is a number for the same reason, and only $\varkappa$ and $A_\mu$ in the connection carry a dimension.

**An object that is dimensionful as a whole takes one overall ratio, and the ratio goes on the left.** A Lagrangian density, an action, an amplitude and a matrix element are not sums of independently scaled terms; they are single objects with a single dimension. Divide the whole display once, by the scale of that object, and write the result as a ratio outside. The scale factor on the left of an equation is legitimate; a power of $l_P$ on one term of a sum is not.

**The superscript $P$ is not the tilde.** The tilde of the corpus marks an algebra-valued object, $\tilde Q$, $\tilde R_\Phi$, $\tilde\nabla_\Phi$; it says the value is a biquaternion and has nothing to do with units. A superscript $P$ marks the Planck-normalised version of an object and says nothing about its algebra. $\tilde\nabla_\Phi$ is the biquaternionic gradient, still in $\mathrm{m^{-1}}$; $\nabla_\Phi^{\,P}$ is the same gradient in the ratios, dimensionless, and $\tilde\nabla_\Phi^{\,P}$ is both at once.

**The operator carries its scale in its definition, and its display carries none.** An article that introduces $\Box_\Phi^{\,P}$ writes the two lines that define it, $r_{\imath}^{\,P}=r_{\imath}/l_P$ and $\Box_\Phi^{\,P}=l_P^{2}\Box_\Phi$, once, and thereafter prints the dimensionless operator bare.

**Everything the operation needs is stated once, elsewhere.** The constants, the scales, the rule, the residues, the conversion factors and the rest-frame interlock are in *Physics Units and the Original Planck Units*, §*The Original Planck Units*; the dimension table is in its §*The Physics Dimensions*, and the glyph catalogue is in *Common Elements Conventions*. This note does not repeat them; it applies them and reports what the application finds.

## The Objects, and Their Dimensionless Forms

**The goal of the migration is to propagate the dimensionless quantity through the equations, not to decorate their edges.** A ratio declared once above a display and never used again is an annotation, not a migration. The article is migrated when every dimensional object in it has become its own ratio and the algebra that follows is an algebra of pure numbers — from the first line of a derivation to the last value printed in a table. **What is propagated is the quantity, not the label:** the symbol does not keep a dimension with a ratio parked beside it; the symbol *becomes* the ratio.

**Propagation is lawful because it is a substitution, and a substitution satisfies four rules.** For two objects of the same dimension,

$$
(AB)^{P}=A^{P}B^{P},\qquad \left(\frac{A}{B}\right)^{P}=\frac{A^{P}}{B^{P}},\qquad (A\pm B)^{P}=A^{P}\pm B^{P},\qquad \left(A^{n}\right)^{P}=\left(A^{P}\right)^{n},
$$

and a function of one dimensionful argument, $f(x)\mapsto f(x^{P})$, with the scale folded into the ratio. **The sum rule holds only because the two terms share a dimension**, which is the same reason the term-by-term rule is not a stylistic preference: a difference whose terms have different dimensions is not one object and cannot take one ratio. The derivative and the integral propagate by absorbing the scale of their own coordinate, which is why they leave the equation dimensionless and why no factor may be left in front of them.

**The test of propagation is one line long: set every scale to 1 and read the equation back.** If what comes back is the equation the article started from, the ratio has propagated. If a scale is still printed, or a display mixes a ratio with a bare dimensionful symbol, the read-back fails and the article is unfinished. This is the arithmetic check run in the other direction — the arithmetic says the number is right, the read-back says the *equation* is dimensionless — and an article needs both.

**The value column below is a scaffold.** It exists so an agent can check a conversion, and it never survives into an article: a migrated article prints $1.669\,758\times10^{-23}$, never $9.109\,383\times10^{-31}\ \mathrm{kg}$.

### Length, time, mass, motion

| Object | Dimension | Scale $Q_P$ | Value | Migrated |
|---|---|---|---|---|
| position, $r_{\imath}$ | $\mathrm{L}$ | $l_P$ | $4.051\,350\,5\times10^{-35}$ | $r_{\imath}^{\,P}=r_{\imath}/l_P$ |
| coordinate time, $r'_t$ | $\mathrm{T}$ | $t_P$ | $1.351\,385\,1\times10^{-43}$ | $r_t^{\,P}=r'_t/t_P$ |
| velocity, $v$ | $\mathrm{L}\,\mathrm{T}^{-1}$ | $c_P=l_P/t_P=c$ | $2.997\,924\,58\times10^{8}$ | $v^{P}=v/c$ |
| acceleration, $a$ | $\mathrm{L}\,\mathrm{T}^{-2}$ | $c/t_P$ | $2.218\,409\times10^{51}$ | $a^{P}=a\,t_P/c$ |
| mass, $m$ | $\mathrm{M}$ | $m_P$ | $5.455\,511\,9\times10^{-8}$ | $m^{P}=m/m_P$ |
| momentum, $p$ | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-1}$ | $p_P=m_Pc=h/l_P$ | $1.635\,521\,3\times10^{1}$ | $p^{P}=p/p_P$ |
| wave number, $k$ | $\mathrm{L}^{-1}$ | $k_P=1/l_P$ | $2.468\,312\,7\times10^{34}$ | $k^{P}=k\,l_P$ |
| frequency, $\nu$ | $\mathrm{T}^{-1}$ | $1/t_P$ | $7.399\,815\,3\times10^{42}$ | $\nu^{P}=\nu\,t_P$ |
| action, $S$ | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}$ | $h_P=E_Pt_P=h$ | $6.626\,070\,15\times10^{-34}$ | $S^{P}=S/h$ |
| angular momentum, $J$ | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}$ | $h$ | $6.626\,070\,15\times10^{-34}$ | $J^{P}=J/h$ |
| force, $F$ | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-2}$ | $E_P/l_P$ | $1.210\,256\times10^{44}$ | $F^{P}=F\,l_P/E_P$ |
| power, $\mathfrak P$ | $\mathrm{E}\,\mathrm{T}^{-1}$ | $E_P/t_P$ | $3.628\,255\times10^{52}$ | $\mathfrak P^{P}=\mathfrak P\,t_P/E_P$ |
| energy, $E$ | $\mathrm{E}$ | $E_P$ | $4.903\,170\times10^{9}$ | $E^{P}=E/E_P$ |

**The velocity is the one row whose ratio is already written in the physics.** $c_P=c$, so $v^{P}=v/c$ is the $\beta$ the relativity articles carry, and it is not touched by the migration: it was a ratio before the migration began. That single row is the model for every other — the migration does not create ratios, it makes explicit the ones the physics already had.

**A wave number and a momentum are not interchangeable rows.** $p^{P}=p/p_P$ carries no $2\pi$, $k^{P}=k\,l_P$ carries none either, but the two are related by $k\,l_P=2\pi\,(p/p_P)$ and it is the $2\pi$ that must be visible. When an article writes a mass where a wave number belongs — $\Box_\Phi-m^{2}$, with $m$ the wave number $2\pi m c/h$ — the ratio is $m\,l_P=2\pi(m/m_P)$ and the term is $4\pi^{2}(m/m_P)^{2}$. **That is the single most frequent error in this corpus**, and it is a row mixture, not an arithmetic slip.

### Energy, temperature, entropy

| Object | Dimension | Scale $Q_P$ | Value | Migrated |
|---|---|---|---|---|
| temperature, $T$ | $\Theta$ | $T_P=E_P/k_B$ | $3.551\,351\,2\times10^{32}$ | $T^{P}=T/T_P$ |
| entropy, $S_{\Theta}$ | $\mathrm{E}\,\Theta^{-1}$ | $k_B$ | $1.380\,649\times10^{-23}$ | $S_{\Theta}^{P}=S_{\Theta}/k_B$ |
| heat capacity, $C_{\Theta}$ | $\mathrm{E}\,\Theta^{-1}$ | $k_B$ | $1.380\,649\times10^{-23}$ | $C_{\Theta}^{P}=C_{\Theta}/k_B$ |
| energy density, $u$ | $\mathrm{E}\,\mathrm{L}^{-3}$ | $E_P/l_P^{3}$ | $7.373\,564\times10^{112}$ | $u^{P}=u\,l_P^{3}/E_P$ |
| pressure, $p$ | $\mathrm{E}\,\mathrm{L}^{-3}$ | $E_P/l_P^{3}$ | $7.373\,564\times10^{112}$ | $p^{P}=p\,l_P^{3}/E_P$ |
| mass density, $\varrho$ | $\mathrm{M}\,\mathrm{L}^{-3}$ | $m_P/l_P^{3}$ | $8.204\,196\times10^{95}$ | $\varrho^{P}=\varrho\,l_P^{3}/m_P$ |
| number density, $n$ | $\mathrm{L}^{-3}$ | $n_P=1/l_P^{3}$ | $1.503\,836\,2\times10^{103}$ | $n^{P}=n\,l_P^{3}$ |
| cross section, $\sigma$ | $\mathrm{L}^{2}$ | $l_P^{2}$ | $1.641\,344\,1\times10^{-69}$ | $\sigma^{P}=\sigma/l_P^{2}$ |
| decay width, $\Gamma$ | $\mathrm{E}$ | $E_P$ | $4.903\,170\times10^{9}$ | $\Gamma^{P}=\Gamma/E_P$ |
| curvature, $R$ | $\mathrm{L}^{-2}$ | $1/l_P^{2}$ | $6.092\,568\times10^{68}$ | $R^{P}=R\,l_P^{2}$ |

**A pressure and an energy density are the same row, and a mass density is not.** Three of these rows carry the same dimension $\mathrm{E}\,\mathrm{L}^{-3}$ and therefore the same scale; one carries $\mathrm{M}\,\mathrm{L}^{-3}$ and a different one. An article that puts a mass density over $E_P$ has made the energy-over-mass error in a place the eye does not expect it, because a density of matter and a density of energy are numerically related only through $c^{2}$.

**A number density with the shape $1/l_P^{3}$ is what makes the plasma and fluid articles close.** The factor $n_P$ is the only one in this note that is not built from a single letter of the alphabet plus a subscript, and it is the one an author forgets, because a density rarely looks like a length.

### Fields, potentials and sources

| Object | Dimension | Scale $Q_P$ | Migrated |
|---|---|---|---|
| scalar field, $\Xi$ | $\mathrm{L}^{-1}$ | $1/l_P$ | $\Xi^{P}=l_P\Xi$ |
| spinor field, $\psi$ | $\mathrm{L}^{-3/2}$ | $l_P^{-3/2}$ | $\psi^{P}=l_P^{3/2}\psi$ |
| gauge potential, temporal, $A_t$ | $1/(q\,\mathrm{T})$ | $A_{tP}=1/(\varkappa_Pt_P)=1.660\,284\times10^{55}$ | $A_t^{P}=A_t/A_{tP}$ |
| gauge potential, spatial, $A_{\imath}$ | $1/(q\,\mathrm{L})$ | $A_{\imath P}=A_{tP}/c=5.538\,113\times10^{46}$ | $A_{\imath}^{P}=A_{\imath}/A_{\imath P}$ |
| electric field, $E_{\imath}$ | $1/(q\,\mathrm{L}\,\mathrm{T})$ | $E_{\imath P}=1/(\varkappa_Pl_Pt_P)=4.098\,101\times10^{89}$ | $E_{\imath}^{P}=E_{\imath}/E_{\imath P}$ |
| magnetic field, $B_{\imath}$ | $1/(q\,\mathrm{L}^{2})$ | $B_{\imath P}=1/(\varkappa_Pl_P^{2})=1.366\,979\times10^{81}$ | $B_{\imath}^{P}=B_{\imath}/B_{\imath P}$ |
| charge, $q$ | $q$ | $\varkappa_P=\sqrt{hc}=4.456\,956\,2\times10^{-13}$ | $q^{P}=q/\varkappa_P$ |
| charge density, $\varrho_q$ | $q\,\mathrm{L}^{-3}$ | $\varkappa_P/l_P^{3}$ | $\varrho_q^{P}=\varrho_q\,l_P^{3}/\varkappa_P$ |
| current density, $J_{\imath}$ | $q\,\mathrm{L}^{-2}\,\mathrm{T}^{-1}$ | $\varkappa_P/(l_P^{2}t_P)$ | $J_{\imath}^{P}=J_{\imath}\,l_P^{2}t_P/\varkappa_P$ |

**The temporal and the spatial components take different scales, and the ratio between those scales is $c$.** $A_{\imath P}=A_{tP}/c$ and $E_{\imath P}/B_{\imath P}=c$: in each case the two components differ by exactly the factor that separates $t$ from $r$. This is not an artefact of the notation. It is the same asymmetry that makes $\partial_t$ and $\partial_{\imath}$ absorb different powers, and an author who uses one potential scale for all four components finds the temporal one right and the spatial one wrong by $c$.

**A field dimension must be declared before the field can be migrated.** The scalar's $\mathrm{L}^{-1}$ is read from the kinetic term, the spinor's $\mathrm{L}^{-3/2}$ from its own; neither is inferable from a display in which the field enters linearly and homogeneously. **When an article states no dimension and no kinetic term settles it, the migration stops there.** That is a physics declaration and it belongs to the author.

**The spinor is the row that blocks most often, and it is worth naming why.** A bilinear $\bar\psi\psi$ has $\mathrm{L}^{-3}$ and takes one ratio, $n_P\bar\psi\psi$; the two factors separately carry $\mathrm{L}^{-3/2}$ each. An article that writes the pair as one object and the object as a field has already merged two rows, and the migration cannot tell which ratio was meant. Half-integer powers in a table are the signature.

### The constants that define the units

| Constant | Dimension | Its own Planck unit | Ratio |
|---|---|---|---|
| $c$ | $\mathrm{L}\,\mathrm{T}^{-1}$ | $c_P=l_P/t_P$ | $1$ |
| $h$ | $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}$ | $h_P=E_Pt_P$ | $1$ |
| $G$ | $\mathrm{M}^{-1}\mathrm{L}^{3}\mathrm{T}^{-2}$ | $G_P=l_P^{3}/(m_Pt_P^{2})$ | $1$ |
| $k_B$ | $\mathrm{E}\,\Theta^{-1}$ | $k_{BP}=E_P/T_P$ | $1$ |

**These four ratios are exactly 1, to every digit computed, and that is the whole content of "setting the constants to 1".** Nothing is imposed on the theory: the scales were built from these constants, so each constant is its own Planck unit by construction. $c_P/c$, $h_P/h$, $G_P/G$ and $k_{BP}/k_B$ each return $1.000\,000\,000\,000$.

**What is not 1 is the reduced constant, and that residue is physical.** The corpus writes $h$ and never the reduced constant as one glyph. In these units $h=1$ while $h/(2\pi)=1/(2\pi)=0.159\,155\ldots$, so the $2\pi$ does not cancel and must appear wherever a reduced quantity is used:

$$
k\,l_P=2\pi\,\frac{p}{p_P},\qquad \omega^{P}=2\pi\,\nu^{P},\qquad m\,l_P=2\pi\,\frac{m}{m_P}\ \text{for a mass read as a wave number}.
$$

**The ratio that closes without a $2\pi$ is the pair that share the same convention.** $E^{P}=\nu^{P}$ exactly, because $E=h\nu$ and $h=E_Pt_P$; the $2\pi$ appears only when the same energy is written on an angular frequency, $\omega^{P}=2\pi\,\nu^{P}$, and it appears on every wave number for the same reason. **A single glyph for the reduced constant would hide whether a given $2\pi$ belongs to the ratio or to the bookkeeping of angles**, and the interlock would stop being checkable. Written as $h$ with the $2\pi$ explicit, the pure number stays outside the ratio and stays visible.

### What propagation forbids in practice

**Six failures, each one visible without recomputing the physics.**

- **A ratio declared and not used.** The definition above the display is right and the display still carries $m$. The article has been annotated, not migrated.
- **A scale printed in front of a symbol.** $l_P^{2}\Box_\Phi$, $l_P^{4}\int d^{4}r^{P}$, $\frac{1}{l_P}\lambda$. The scale is in the wrong place: it belongs inside the operator, the measure and the ratio.
- **A quotient of two different dimensions.** $E/m_P$, $\delta m/m_P$ before the difference is split, $k/m_P$.
- **A display that mixes the two languages.** One term a ratio, the next a dimensionful symbol. The read-back fails on that term alone.
- **A table column headed by a unit.** A "length in metres" column is a table that has not been migrated, whatever its numbers.
- **A symbol that keeps its old meaning.** $m$ as a mass and $m$ as a wave number in the same article. The ratio cannot be assigned until the two are told apart, and this is the third block.

**The order is fixed: declare the dimension, name the ratio, substitute, cancel, read back.** Every worked example below is that sequence, and the failures above are the points at which the sequence was skipped.

## The Claim Being Tested

**For every quantity of theoretical physics there is a Planck scale of the same dimension, so every dimensional quantity becomes a pure number.** If that is true, step one cannot fail on a physics ground; it can fail only on a bookkeeping ground, and a bookkeeping failure is worth recording.

## The Procedure

**Eight steps. The first is the field's dimension and the second is classification; those two are the hard ones, and the rest are mechanical.**

0. **Declare the field's dimension, or stop.** Read the kinetic term for the dimension of the field that appears in every display. A field whose dimension is stated nowhere and cannot be read from the kinetic term blocks the migration, because every correlator and every amplitude depends on it. Record the block and go to the next article.
1. **Classify every symbol.** Read the article's symbol table and mark each symbol as dimensional, dimensionless, or a constant. This is not conversion; it is the decision of what each symbol *is*, and it is where the procedure can go wrong.
2. **Build the substitution list.** One row per dimensional symbol from the dimension table of §*The Physics Dimensions*, and one row per constant from the residue table of §*The Original Planck Units*.
3. **Substitute in every display.** Replace each symbol by its ratio, keep the ratio visible, replace each dimensional constant by its residue, and keep the $2\pi$ written out. A derivative is the exception and takes the treatment above: it absorbs the scale of its coordinates and becomes the dimensionless operator of the table, never a scale in front. Then use the two operations above and nothing else.
4. **Convert every table.** Multiply each value by its conversion factor, name the scale in the column header, and keep the SI column beside it.
5. **Convert the prose.** A value with a unit becomes a ratio plus the scale name: "the mass is $9.1\times10^{-31}\ \mathrm{kg}$" becomes "the mass is $1.670\times10^{-23}$ Planck masses", the number the table below computes exactly.
6. **Scan for unit tokens.** Both scans, given under *The Audit*. The count must be zero.
7. **Record the doubtful cases.** Every symbol that did not fall cleanly into step 1, every reading that could go two ways, every sentence whose meaning changed.

**The rule for a doubtful symbol.** If it has a dimension, it takes a ratio; if it has none, it does not. There is no third case. A symbol that seems to fall in a third case was misclassified in step 1, and the fix belongs in step 1, not later.

## When the Article Blocks the Migration

**Three blocks, and all three are reported rather than worked around.** A block is a statement about the article, not a licence to leave a dimensionful expression in place. The article stays as it is, the block is recorded in step 7, and the next article is taken.

**The field's dimension is undeclared.** Any article that writes a correlator, an amplitude, a vertex function or a functional integral needs the field's dimension, because those objects are built from powers of the field. If the kinetic term is present, the dimension is read from it and the block does not arise. If it is absent, the display cannot be migrated and the article waits.

**The display is malformed in the source.** A matrix whose row lengths differ, a bracket that closes nothing, a sum of objects of different rank: the migration multiplies every symbol by a scale and cannot repair an equation that does not add up, and a migrated display of a broken one hides the break under new notation. The break is reported and the article is not touched.

**The symbol is carrying two objects.** A letter that names a mass in one display and a wave number in the next has one dimension too many for step 1's single row. The case that recurs is $m$ inside $\Box_\Phi-m^{2}$: the box needs $m$ in $\mathrm{L}^{-1}$, so the letter there is the reduced wave number $2\pi mc/h$ and not the mass in kilograms. The ratio is then $m\,l_P$ and not $m/m_P$, and the two differ by $2\pi$. The collision is recorded, and the article's own notation is repaired before the migration, not during it.

## Worked Examples

**Four cases, each chosen for a different failure mode.** Each one tests a part of the procedure the others do not.

### A Display Where a Scale Ratio Cancels the Constants

**Exercises:** substitution in a display that carries constants. The Schwarzschild radius is $r_s=2GM/c^{2}$.

**The substitution uses an exact ratio of scales,** $l_P/m_P=G/c^{2}$, so

$$
r_s=\frac{2GM}{c^{2}}=2M\,\frac{l_P}{m_P}\qquad\Longrightarrow\qquad \frac{r_s}{l_P}=2\,\frac{M}{m_P}.
$$

**What the case shows.** The constants did not have to be set to one by hand; the ratio of two scales removed them. The residues of $c$ and $G$ are both $1$, and the remaining $2$ is not a residue but the coefficient of the law.

**The numbers.** For ten solar masses, $M/m_P=3.646\times10^{38}$ and $r_s/l_P=7.291\times10^{38}$; multiplying by $l_P$ returns $2.954\times10^{4}\ \mathrm{m}$.

### A Display Where the Action Anchor Cancels

**Exercises:** the bookkeeping of the action anchor, and the error of inserting a $2\pi$ that belongs to the other Planck set. The Compton length is $\lambda_m=1/\nu_m=h/(mc)$, and the wave number is $\nu_m=mc/h$.

**The substitution divides $h$ by the action anchor, which is the same $h$, and divides $mc$ by $m_Pc$:**

$$
\frac{\lambda_m}{l_P}=\frac{h/(mc)}{l_P}=\frac{h}{h}\cdot\frac{m_Pc}{mc}=\frac{m_P}{m}.
$$

**The wave number is the exact reciprocal.** Since $m_Pc\,l_P=h$,

$$
\nu_m l_P=\frac{mc}{h}l_P=\frac{m}{m_P}.
$$

**What the case shows.** No residue appears in either direction, and the product is $1$ because it is $1$, not because two $2\pi$'s cancelled. The common error runs the other way here: an author who has internalised the reduced set inserts a $2\pi$ at one of the two lines and the pair stops being reciprocal. The residue $1/(2\pi)$ appears only where a display is written through $h/(2\pi)$, and *The residues* of *Physics Units and the Original Planck Units* says where that is.

### A Display With No Numbers

**Exercises:** the absorption of a scale into a differential operator, which is the one case the bare ratio rule does not cover. The Klein-Gordon equation is $(\Box_\Phi-4\pi^{2}\nu_m^{2})\xi=0$, with $\Box_\Phi$ in $\mathrm{m^{-2}}$, $\nu_m=mc/h$ in $\mathrm{m^{-1}}$, and $\xi$ the real scalar of the field family.

**The operator takes the ratio of its coordinates, not a factor in front.** With $r_{\imath}^{\,P}=r_{\imath}/l_P$ and $r_t^{\,P}=r'_t/l_P$, each derivative brings $l_P^{-1}$ and the second-order box brings $l_P^{-2}$:

$$
\Box_\Phi^{\,P}=l_P^{2}\,\Box_\Phi=\Delta_\Phi^{\,P}-\frac{\partial^{2}}{\partial {r_t^{\,P}}^{2}},
\qquad
\nabla_\Phi^{\,P}=l_P\,\nabla_\Phi=\sum_{\imath}\vec e_{\imath}\,\frac{\partial}{\partial r_{\imath}^{\,P}} .
$$

**The wave number absorbs one power of $l_P$ and leaves the equation**, since $\nu_m l_P=m/m_P$ exactly. Every symbol that carried a dimension now carries the $P$, and no scale appears:

$$
\left(\Box_\Phi^{\,P}-4\pi^{2}\left(\frac{m}{m_P}\right)^{2}\right)\xi=0 .
$$

**The field absorbs nothing.** $\xi$ enters linearly and homogeneously, so a scale on it multiplies both terms and cancels; it is not fixed by the equation and takes no ratio. This is the classification of step one, and it is the only judgement in the display.

**What would have been wrong.** $l_P^{2}\Box_\Phi$ printed inside the equation, with the scale still visible in front of the operator, is the failure the table above exists to prevent: it is dimensionless, but it is not substituted, and a reader cannot tell it from a scale left behind by a mistake.

### A Display Where the Scales Do Not Stand in Front

**Exercises:** a measure, a product of operators and a correlator in one display, all three dimensionful, plus a $2\pi$ hidden by a reduced wave number. The LSZ reduction is written with $N=n+m$ external legs.

**The source display carries three kinds of dimensionful object.** Each $d^{4}r$ is a four-volume, each $(\Box_\Phi-m^{2})$ is an inverse length squared, and each field is an inverse length; the exponential phases are numbers and take nothing. Writing what each absorbs and leaving it in front is the failure, not the substitution:

$$
\int d^{4}r_j=l_P^{4}\int d^{4}r_j^{P},
\qquad
\Box_\Phi-m^{2}=\frac{1}{l_P^{2}}\Bigl(\Box_\Phi^{P}-4\pi^{2}\Bigl(\frac{m}{m_P}\Bigr)^{2}\Bigr),
\qquad
\Xi=l_P^{-1}\Xi^{P}.
$$

**These three lines are the definitions, and they belong above the display, once.** The display itself carries only the ratio variables, so no scale stands in front of an integral, an operator or a field:

$$
\frac{\langle p_{n+1}\cdots p_{n+m}|S|p_{1}\cdots p_{n}\rangle}{l_P^{\,N}}
=\Big[\prod_{j}\int d^{4}r_j^{\,P}\Big]\Big[\prod_{i}\int d^{4}r_i^{\,P}\Big]
\Big[\prod_{k}\bigl(\Box_\Phi^{P}-4\pi^{2}\bigl(\tfrac{m}{m_P}\bigr)^{2}\bigr)\Big]
\big\langle 0\big|T\,\Xi^{P}(r_1)\cdots\Xi^{P}(r_N)\big|0\big\rangle ,
$$

with $N=n+m$ and $\prod_{j}$ running over the outgoing legs and $\prod_{i}$ over the incoming ones.

**The leftover power is one overall factor and it is placed on the left.** With $[\Xi]=\mathrm{L}^{-1}$ the exponents are $+4N$ from the measure, $-2N$ from the boxes and $-N$ from the fields, so the display is homogeneous of degree $N$ and its ratio is the amplitude in Planck lengths. An overall factor is legitimate because it divides the whole object; a factor on one term of a sum is not.

**The $4\pi^{2}$ is the tell that the source wrote $h/(2\pi)$ and called it $1$.** The box needs $m$ in $\mathrm{L}^{-1}$, so the letter in $\Box_\Phi-m^{2}$ is the reduced wave number $2\pi mc/h$ and not the mass. Its ratio is $m\,l_P=2\pi\,m/m_P$, and the square brings $4\pi^{2}$. An author who migrates the term as $(m/m_P)^{2}$ has lost a $2\pi$ and cannot say where.

### A Table Where Every Row Must Reproduce the Division

**Exercises:** the table audit. An SI table of electron quantities becomes a table of ratios.

| Quantity | Ratio to its scale | Value | SI value |
|---|---|---|---|
| Mass | $m/m_P$ | $1.669\,758\times10^{-23}$ | $9.109\,384\times10^{-31}\ \mathrm{kg}$ |
| Compton length | $\lambda_m/l_P$ | $5.988\,892\times10^{22}$ | $2.426\,310\times10^{-12}\ \mathrm{m}$ |
| Compton time | $t/t_P$ | $5.988\,892\times10^{22}$ | $8.093\,300\times10^{-21}\ \mathrm{s}$ |
| Rest energy | $E/E_P$ | $1.669\,758\times10^{-23}$ | $8.187\,106\times10^{-14}\ \mathrm{J}$ |
| Rest temperature | $T/T_P$ | $1.669\,758\times10^{-23}$ | $5.929\,897\times10^{9}\ \mathrm{K}$ |
| Wave number | $\nu_m l_P$ | $1.669\,758\times10^{-23}$ | $4.121\,484\times10^{11}\ \mathrm{m^{-1}}$ |

**What the case shows.** Every converted row must equal the SI value times the conversion factor, and equal the direct division. The mass, the energy, the temperature and the wave number are one number here, which is the rest-frame interlock of §*The Original Planck Units*; the reduced set would have put the wave number at that number over $2\pi$. The two routes are the audit; when they disagree, the factor was applied to the wrong unit.

## Special Cases of Application

**Edge cases of the rule, not conventions.** Each is a decision about *applying* the substitution, so it belongs here.

**An already dimensionless quantity is untouched.** The fine-structure constant, a velocity ratio the article already writes as $v/c$, an angle in radians, a mass ratio such as $m_e/m_p$, the argument of an exponential or a logarithm, and any ratio of two like quantities are numbers already. Dividing them by a scale would be an error.

**A counting unit is a number.** $\mathrm{mol}$ appears in a few articles. Amount of substance is a count of entities, so one mole is $6.022\,140\,76\times10^{23}$ entities, a pure number. No Planck scale exists for it and none is needed; the symbol is removed by multiplication by Avogadro's number.

**An angle is a ratio of lengths.** Radians are dimensionless and stay; degrees are multiplied by $\pi/180$ and then left alone.

**A product or power of units converts factor by factor.** $\mathrm{kg\,m\,s^{-1}}$ becomes the product of a mass ratio and a velocity ratio; $\mathrm{GeV^{4}}$ becomes the fourth power of an energy ratio; $\mathrm{eV\,cm^{-3}}$ becomes an energy ratio times an inverse volume ratio. The scale table of §*The Original Planck Units* applies to each factor.

**A pure number stays a pure number.** $4\pi$, $\sqrt{2}$, $\alpha$, and the group constants of the corpus's tables carry no dimension and take no scale.

**A constant that is already a ratio needs nothing.** Where an article writes $\alpha$ or $m_e/m_p$ directly, step one passes over it.

## The Audit

**The rest-frame interlock of §*The Original Planck Units* must hold, and both scans must return zero.** A zero scan without the interlock is not yet a proof, and the interlock without a zero scan is not a conversion.

**The first scan finds a markup token,** $\mathrm{kg}$, $\mathrm{eV}$, $\mathrm{J}$, $\mathrm{cm}$ and the like:

```
grep -nE '\\mathrm\{(kg|g|mg|km|cm|mm|nm|fm|s|ms|ns|K|J|eV|keV|MeV|GeV|TeV|Hz|MHz|GHz|mol|C|V|W|N|Pa)\}' ARTICLE.md
```

**The second scan finds a bare word after a display,** as in `$m = 1.67\times10^{-27}$ kg`:

```
grep -nE '\$\s+(kg|GeV|MeV|TeV|keV|eV|cm|km|mm|Hz|MHz|GHz|mol|J|K|s)\b' ARTICLE.md
```

**The second scan is the one that is easy to forget, and it catches real cases.** A check of the corpus found an article whose units were all markup tokens except one bare `kg` after a display; the first scan alone would have certified it as converted.

**Six units are invisible to both scans, in both forms.** $m$, $W$, $N$, $Pa$, $C$ and $V$ are omitted from every list because each collides with a symbol: $m$ is the mass and the metre, $C$ is a counting constant, and $W$, $N$, $Pa$ and $V$ are short words that also name objects. So $10^{-3}$ m and $\mathrm{m}$ both pass, and so does $\mathrm{Pa}$. Those six are read by hand in step 6, and the hand pass is checked against the article's own list of dimensions rather than left to attention.

**The scans find units, and the criterion is wider than the scans.** A dimensionful object need not carry a token, and the four cases named under *The destination this step serves* carry none. The hand pass in step 6 therefore reads the article's symbol table, one row at a time, and every row that names a dimensional quantity must come out as a ratio. A zero token count with a symbol table still in dimensions is a failed migration that the scans call clean.

**Both scans over-report, and that is intended.** $\mathrm{T}$ and $\mathrm{m}$ also name a matrix and a symbol; those hits are read by hand and dismissed. Every other hit is a unit that survived, and a surviving unit is the failure the test looks for.

## The Test Protocol

**Three articles for the first test.** They differ in how much dimensionful content they carry. A fourth candidate, the collision-threshold exercise, is listed because it is the hardest and the most informative; whether it joins this test or waits for the second is decided once the first three are recorded.

| Candidate | What it exercises |
|---|---|
| The hierarchy article | a single ratio already written, plus the Planck scale quoted once |
| The entropy article | a table of dimensionful values, and a temperature column |
| The non-quantum limit | an equation of motion with no numbers, and a limit taken on a ratio |
| The collision-threshold exercise | a numeric computation in $\mathrm{MeV}$ and $\mathrm{kg}$, with a bare unit after a display |

**Why the fourth is the candidate.** It carries threshold energies, masses and a ratio, and it contains both forms of unit token, so it would test the audit as well as the conversion. It is the case most likely to break the procedure, which is why it is named before it is used.

**What to record for each.** The number of displays converted, the number of table rows converted, the unit-token count before and after step 6, the symbols that were doubtful in step 1, and any sentence whose meaning changed.

**What the test decides.** Whether the working table covers the corpus's symbols; whether the residue rule keeps the Compton and Klein-Gordon forms recognisable; whether the prose conversion is mechanical or needs judgement; and whether step two is safe to attempt at all.

**The result is reported in the chat, not written into the article.** The test is evidence for the propagation decision, and the decision is taken on the evidence.

## What This Step Leaves for Later

**The collapse is not here.** Step one leaves the ratio visible: $M/m_P$, not $M$. The article is not declared to be in Planck units, though the corpus now admits that declaration; the declaration belongs to step two.

**The SI column is a scaffold and it comes down.** While an article is being converted the SI value is the check on the arithmetic — $r_e/l_P=\alpha m_P/(2\pi m_e)=6.9556\times10^{19}$ is wrong if the metre column disagrees — but the check is done at conversion time and its result goes into the commit message and the shard report, not into the finished article. A migrated article prints no metre, second, joule, kelvin, kilogram, eV or GeV anywhere: not in a table, not in a caption, not in a parenthetical after a display. **The column does not survive the article;** leaving it behind is the defect the end-state section names, and a reader who finds $\mathrm{m}$ in a "migrated" article has found an unfinished one. The only place a unit may still be written is a sentence that says what the article no longer does, such as this one.

**The Coulomb fold is not here.** Charge is divided by $q_P$ and nothing more; the residue $\sqrt{\alpha/(2\pi)}$ stays visible, and the fine-structure constant $\alpha$ appears only as its square. Setting $4\pi\epsilon_0$ to one is a separate declaration, admitted from the head of an article and taken in step two or not at all, and it deletes the dimension label of charge without changing any ratio of this step.

**The norm does not change in this step.** The temporal slot is a length because $ct$ is a length and the corpus already writes it that way, not because $c$ is set to one; this step sets nothing to one. The four coefficients of the material position were four lengths before and after.

## The End State, and the Size of the Job

**Nothing remains in metres, seconds, joules, kelvins or kilograms.** A migrated article prints no value in a unit of measurement. Every value is a pure number, and that number is the value of the adimensional Planck ratio: $6.9556\times10^{19}$ where the article said $2.818\times10^{-15}\ \mathrm{m}$, $1.1384\times10^{-34}$ where it said $3.484\times10^{-12}\ \mathrm{MeV}$, $1.6698\times10^{-23}$ where it said $9.109\times10^{-31}\ \mathrm{kg}$. The unit column does not become a label on a number; it disappears, because the number already carries no unit.

**The census, taken 2026-12-05.**

| Count | Value |
|---|---|
| Articles in the physics menu (`physics.md`) | $1046$ |
| Menu links | $1061$ |
| Article files in `articles_physics/` | $1046$ |
| Files with no menu entry | $0$ |
| Articles carrying at least one `\mathrm{unit}` token | $200$ |
| Total token occurrences in those articles | $1779$ |

**The $1061$ is not a duplicate count.** Fifteen articles are linked a second time from a child model section, and every one of those second links carries a comment beginning "the parent's" — it cites the parent rather than restating it. Both menus agree: $1046$ articles, $1061$ links, no broken link, no orphan. Before the repair the count was $1045$ over $1060$ with one article written and reachable only by URL; the tree-level quantum apparatus of the classical limit is now in both menus, after the tree-level action.

**The tokens, by unit.** `GeV` $426$, `kg` $253$, `TeV` $229$, `MeV` $200$, `m` $175$, `s` $143$, `eV` $69$, `K` $62$, `J` $54$, `T` $54$, `C` $50$, `keV` $14$, `MHz` $10$, `cm` $8$, and the remainder single digits. The five worst articles carry $135$, $69$, $66$, $62$ and $53$ tokens.

**Zero is the target and the count is the meter.** The $1779$ is the progress reading: it goes to zero or the migration is not done. Step 6 counts it, and the count is reported per article and in total.

**The $200$ is a floor and not the work list.** The scan sees a markup token; it does not see a bare unit after a display, the six units that collide with symbols, a table column headed "length in metres", or a number in the prose written without either. The remaining $845$ articles still have to pass the symbol-table pass, because an article with no token is not thereby an article with no dimension.

**The order follows the count.** The $200$ articles carry every token the scan can see; they are migrated first and they set the notation. The rest are read by the symbol table, article by article, until the whole menu of $1045$ has been passed once.

## Summary

**The destination is adimensional ratios, and the corpus is built on them.** Every quantity becomes a ratio to the original Planck unit of its dimension, no quantity is stated in a dimension, and a dimensional object is a defect whether or not it carries a unit token: the scans find units, the symbol table finds dimensions.

**This note establishes a procedure, not a set of conventions.** The conventions are in *Physics Units and the Original Planck Units*, §*The Original Planck Units*, and are not repeated here.

**Classification comes first.** Deciding what each symbol is, in step 1, is the hard part; steps 2 to 6 are mechanical once it is done.

**A derivative is the one substitution that is not a denominator.** It absorbs the scale of its coordinates - one power of $l_P$ per order - and yields a new dimensionless operator, the gradient $\nabla_\Phi^{\,P}$, the Laplacian $\Delta_\Phi^{\,P}$ and the d'Alembertian $\Box_\Phi^{\,P}$. A power of $l_P$ left in front of an operator is the failure, because it is indistinguishable from a scale left behind by a mistake, and because it is the same defect as writing $l_P^{2}m$ for $m/m_P$.

**Each worked example tests a different failure mode.** A scale ratio that cancels constants, a $2\pi$ residue that must stay written, an operator that absorbs the scale of its coordinates, a measure and a correlator that each absorb their own, and a table that must reproduce its own division.

**The audit is two scans, a hand pass and the interlock.** A surviving unit token is a failure; six bare units are invisible to the scans and are read by hand; a zero scan without the interlock is not yet a proof.

**The test is three articles, then a decision on propagation;** the fourth candidate is decided with it.

## Further Reading

- *Physics Units and the Original Planck Units*  -  §*The Physics Dimensions* the five dimensions, §*The Original Planck Units* the original set: the constants, the scales, the rule, the residues, the conversion factors and the interlock.
- *Common Elements Conventions*  -  the glyph catalogue, the operators and the observables.
- *Norm and Pairing Conventions*  -  the four norms and the sum of four squares.
- *Audit: The SI Base Dimensions*  -  the dimension-count scan that step one makes unnecessary and step two makes coarser.
- *The Three Wavenumbers of a Particle*  -  $\lambda_m$, $\lambda_\Phi$, $\lambda_t$ and the $2\pi$ bookkeeping used above.
