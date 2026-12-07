# __The Complete Action of the Primordial Model: The Integral of the Density__

<!-- migration: pending, not exempt. The article's Conventions states that the constants may not be set to one, and the dimension section carries that choice through three normalisations: a mass to its wave number (c over h), a coupling to the square root of 2 pi over h c, and the phase 2 pi S over h. Migrating it means re-deriving those three in the Original Planck Units, where all three are one, and rewriting the say-not-natural-units paragraph that argues the opposite. Recorded here so the gate reports the debt instead of a clean corpus. Do not cite this page as a precedent. -->

----> <a href="../articles_physics_simplified/the-complete-action-of-the-primordial-model-the-integral-of-the-density_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The Complete Lagrangian Density of the Primordial Model Above $M_{\mathrm{VR}}$](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html) writes the phase once: eleven rows, seven vertex types, ten constants, and three entries the count excludes — the gauge fixing, its ghosts and the vacuum angle. What is added when that expression is integrated over the four coordinates of the material four-position, and in what sense does the result carry the dimension of action?

**The answer.**

$$
\boxed{\;S\equiv\frac{1}{c}\int d^{4}r_{\Phi}\;\mathcal L_{\mathrm{PMEFT}}^{(4)},\qquad [S]=\text{action}=\left[\frac{h}{2\pi}\right]=[h]\;}
$$

Three statements, and the article is their explanation. The integral is linear, so every count of the density survives it: the eleven rows, the seven vertex types and the ten constants are counts of the integrand, and not one of them is a count of the integration. The dimension is fixed twice over — by the density, which is an energy per volume, and by the measure, which is four lengths with the conversion $1/c$ beside them — so the product carries the dimension of $h$, the dimension of $\frac{h}{2\pi}$, and the ratio $2\pi S/h$ is a pure number. And the integral is not a convenience: the action is the object that is varied, exponentiated and continued, while the density is only its integrand.

One thing differs from the broken phase's version of this construction, and the difference is in the expression and not in the argument. The broken-phase density is written in unitary gauge and carries neither a fixing nor a ghost, so integrating it adds no row. **This density carries both**, because a phase with no vacuum has no field basis in which they can be dropped. So the expression inside this integral has thirteen rows where the ledger has eleven, and the two extra ones carry one parameter between them and belong to no physical count. §*Boundary Terms, the Vacuum Angle and the Zero of the Action* states why the integral is where that choice becomes unavoidable.

**Where the result sits.** The action written here is $S_{\mathrm{PMEFT}}$, the integral of the dimension-four truncation. It is the leading term of the phase's effective action and not the whole of it: the tower above dimension four adds integrals of higher-dimension operators, changes the value of $S$ and leaves its dimension alone. The word *complete* has the scope it has in the density article — complete at dimension four, for the content of the assembly, in covariant gauge — and it does not claim to be the full effective action. The general case is stated once, for any density, in [The Complete Action of a Model](the-complete-action-of-a-model-the-integral-of-any-density.html), and what is written here is $S_{\mathrm{PM}}$ as an instance of it.

What this article does not do. It does not re-derive the density, and it does not reproduce its row-by-row audit. It does not quantise the theory: the path integral is named to say what the dimension is for and why the fixing and the ghosts are inside the expression. And it does not add gravity: the measure is $d^{4}r_{\Phi}$ and not $\sqrt{|g|}\,d^{4}r_{\Phi}$, and the frame version is [The Action From the Density on a Frame: The Measure, the Boundary and the Dimension](the-action-from-the-density-on-a-frame-the-measure-the-boundary-and-the-dimension.html), whose instance for this model is [Minimal Coupling and the Total Action with the Primordial Model](minimal-coupling-and-the-total-action-with-the-primordial-model.html) and its one-loop companion [Minimal Coupling at One Loop](minimal-coupling-at-one-loop-the-primordial-model-on-a-frame-the-curvature-potential-and-the-vacuum-energy.html).

## Conventions

**Units.** Time, length and mass are kept as three separate dimensions, $M$, $L$ and $T$, and neither $c$ nor $h$ is set to one: a shortcut that puts $h$ at $2\pi$ beside $c$ at one is not allowed in this corpus, and a dimension check made with it would be checking the shortcut rather than the density. The constant of action is written $\frac{h}{2\pi}$ and is never given a private name. **The metric is the unit metric**, $\delta_{\imath\jmath}=(1,1,1,1)$, and the plain weight $\varepsilon=(1,-1,-1,-1)$ is a sign vector of the product and not a metric; the paragraph *The four index letters* below states both. Every letter of the density is the density article's.

**The measure.** $d^{4}r_{\Phi}=dr'_{t}\,dr_{x}\,dr_{y}\,dr_{z}$ is the product of the four coordinates of the material four-position

$$
\tilde R_\Phi=i r'_{t}\,e_t+\vec r_\Phi,
\qquad
\vec r_\Phi=r_x\vec e_x+r_y\vec e_y+r_z\vec e_z ,
$$

and each of the four is a length in metres. **The subscript is the sector's.** $\Phi$ stands on the measure as it stands on $\tilde\nabla_\Phi$ and $\lambda_\Phi$, because the measure is a carrier read on the material sector: it multiplies the coordinates of $\tilde R_\Phi$ and nothing else, and the informational part $\tilde H_\Psi$ is not integrated here. The temporal coordinate is the length $r'_{t}=c\,t'$ and not the time, so the measure carries $L^{4}$ and the seconds enter once, in front, as $S=(1/c)\int d^{4}r_{\Phi}\,\mathcal L$. The imaginary temporal slot $i r'_{t}$ is a convention on the components *inside* $\mathcal L$ and is not a factor in the measure: the measure multiplies four real lengths.

**The point.** The fields are read at the point $r$ — the four material coordinates $r'_{t},r_{x},r_{y},r_{z}$ that the measure integrates — so a density is $\mathcal L(r)$ and a functional derivative is taken at $r$. The corpus writes no $x$ for this point: $x$ names one space coordinate, and a four-slot label written $x$ would read as the space coordinate of that name, while the fourth slot is $r'_{t}$ and is never written $x^{0}$.

**The four index letters.** $\imath,\jmath,\kappa,\lambda$ run over the four directions of the material frame, $t,x,y,z$, and they index the components of the connection $A_{a,\imath}$ and nothing else. A derivative carries no subscript on its $\partial$: every partial derivative is a fraction that names its variable, $\frac{\partial Ξ}{\partial r_{\imath}}$ or $\frac{\partial}{\partial r_{\imath}}\bigl(\bar c_{a}D_{\imath}c_{a}\bigr)$, with the index standing on the coordinate, and the compact $\partial_{\imath}$ is written nowhere in this article. The four denominators are the four material parameters, $r'_{t}$ and $r_{x},r_{y},r_{z}$; where a sum over $\imath$ needs one letter for all four, the temporal one is written $r_{t}$ for the length $r'_{t}$, because the index names the direction and renames no coordinate. Every index is low and every sum names its index and its set, as in $\sum_{a,\imath,\jmath}$: the series raises no index, and no pair of equal indices is left to a summation convention.

There is one metric, and it is the unit metric. $\delta_{\imath\jmath}=(1,1,1,1)$ — four coefficients, all $+1$, the coefficient tuple of the interval $\sum_{\imath}Q_{\imath}^{2}$ — has four equal coefficients, nothing to sign and nothing to raise. The one minus is the square of the $i$ in the temporal coordinate: $Q_t=i r'_{t}$ with $i^{2}=-1$, written once in the coordinate and read once in the interval. The $i$ is never put into the metric, and a metric with $(1,-1,-1,-1)$ in it is not a metric of this series.

The plain weight $\varepsilon=(1,-1,-1,-1)$ is a sign vector and not a metric. It follows from the multiplication of the units, $\mathrm{Sc}(e_t^{2})=+1$ and $\mathrm{Sc}(\vec e_{\imath}^{2})=-1$, so $\mathrm{Sc}(e_{\imath}e_{\jmath})=\varepsilon_{\imath}\delta_{\imath\jmath}$, and it does the work a raising would have done: $\gamma_{\imath}\gamma_{\imath}=\varepsilon_{\imath}\mathbb 1$, and $\sum_{\imath}\varepsilon_{\imath}\frac{\partial^{2}}{\partial r_{\imath}^{2}}=\frac{\partial^{2}}{\partial {r'_{t}}^{2}}-\Delta_{\Phi}$ is the d'Alembertian with the overall sign reversed: the corpus's operator is $\Box_{\Phi}=\Delta_{\Phi}-\frac{\partial^{2}}{\partial {r'_{t}}^{2}}$, so the weighted sum is $-\Box_{\Phi}$. It rides on the contraction and on nothing else, which is why the fermion row carries it, $-i\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}D_{\imath}$, and why it never stands on a coordinate.

Two symbols share one glyph, and the rank tells them apart. $\varepsilon_{\imath}$ with one index is the plain weight, $(1,-1,-1,-1)$; $\varepsilon_{\imath\jmath\kappa\lambda}$ with four is the alternating symbol, $+1$ on an even permutation of $t,x,y,z$, $-1$ on an odd one and $0$ on a repeated index. No display mixes the two at one rank, and a contraction never carries the alternating symbol: the weight counts a direction and the alternating symbol counts a permutation of four.

The measure carries no weight at all. $d^{4}r_{\Phi}$ multiplies four real lengths, each of weight $+1$ under the unit metric, so $[d^{4}r_{\Phi}]=L^{4}$ exactly. A display that weights the measure has weighted the sum twice, and a display that writes $\varepsilon$ with two indices has put the metric's minus signs where the algebra has a multiplication.

**The superscript.** $\mathcal L_{\mathrm{PMEFT}}^{(4)}$ is the dimension-four truncation. The $(4)$ is a label and not an exponent: the object is the density, and its dimension is an energy per volume.

**The brackets.** The bracket is read from what stands inside it: $[S]$ is the dimension of the action, $[d^{4}r_{\Phi}]$ the dimension of the measure, and $[X]$ the dimension of a generic quantity $X$. The same bracket over the fields is a functional, $S[Ξ,\xi,\bar\xi,A,c,\bar c]$, and the fields are the density's own: the Hermitian $4\times4$ scalar $Ξ$, the eight Weyl fields $\xi_{f}$, the fifteen connections $A_{a,\imath}$ and the fifteen ghost pairs $c_{a}$, $\bar c_{a}$. The two uses are told apart by what stands inside the brackets.

**The region.** $S$ is written over a region $\Omega$ with boundary $\partial\Omega$. When the region is all of spacetime the boundary terms are assumed to fall off; when it is finite they are kept, and §*Boundary Terms, the Vacuum Angle and the Zero of the Action* says what they do.

## The Expression

The action is one integral of the density, and it is written here once in full.

$$
S_{\mathrm{PMEFT}}=\frac{1}{c}\int d^{4}r_{\Phi}\;\mathcal L_{\mathrm{PMEFT}}^{(4)} .
$$

The measure is four lengths, and the conversion stands once. In the older writing $d^{4}x=dt\,d^{3}x=(dr'_{t}/c)\,d^{3}r=d^{4}r_{\Phi}/c$, so the two displays are the same number: one counts a time and three lengths, the other counts four lengths and divides by $c$. **The corpus integrates in $d^{4}r_{\Phi}$**, because $r'_{t}$ is the temporal coefficient of the element and the element keeps four lengths.

The integrand is the density article's five-block writing, reproduced with the integral sign in front and with every contraction written out with its weight: $\sum_{\imath}\varepsilon_{\imath}$ wherever the density article's display leaves the weight inside the printed sum, in $\mathcal L_1$, in $\mathcal L_0$, in the fixing and in the ghost. The row numbers are the census's and are carried in the block definitions.

$$
\begin{aligned}
\mathcal L_{\mathrm{PMEFT}}^{(4)}={}&
\mathcal L_1+\mathcal L_{1/2}+\mathcal L_0+\mathcal L_{1/2\otimes0}+\mathcal L_{1,\mathrm{top}}+\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{gh}},\\
\mathcal L_1={}&-\tfrac14\sum_{a}\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath} &&(1),\\
\mathcal L_{1/2}={}&\sum_{f=1}^{8}\bar\xi_{f}\bigl(-i{\textstyle\sum_{\imath}}\varepsilon_{\imath}\gamma_{\imath}D_{\imath}\bigr)\xi_{f} &&(2),\\
\mathcal L_0={}&\sum_{\imath}\varepsilon_{\imath}\operatorname{tr}\bigl(D_{\imath}Ξ\bigr)^{\dagger}\bigl(D_{\imath}Ξ\bigr)
-\mu_{\Xi}\operatorname{tr}Ξ^{2}-\mu_{s}\bigl(\operatorname{tr}Ξ\bigr)^{2}-\lambda_{1}\operatorname{tr}Ξ^{4}-\lambda_{2}\bigl(\operatorname{tr}Ξ^{2}\bigr)^{2}-\lambda_{3}\bigl(\operatorname{tr}Ξ\bigr)^{2}\operatorname{tr}Ξ^{2}-\lambda_{4}\bigl(\operatorname{tr}Ξ\bigr)^{4} &&(3\text{-}9),\\
\mathcal L_{1/2\otimes0}={}&\sum_{\alpha,\beta}y_{\alpha\beta}\,\bar\xi_{\alpha}Ξ_{0}\,\xi_{\beta}+y'_{\alpha\beta}\bigl(\operatorname{tr}Ξ\bigr)\bar\xi_{\alpha}\xi_{\beta}+\text{h.c.} &&(10,11),\\
\mathcal L_{1,\mathrm{top}}={}&\theta_{4}\,\frac{g_{4}^{2}}{16\pi^{2}}\sum_{\imath,\jmath,\kappa,\lambda}\varepsilon_{\imath}\varepsilon_{\jmath}\varepsilon_{\kappa}\varepsilon_{\lambda}\varepsilon_{\imath\jmath\kappa\lambda}\operatorname{tr}F_{\imath\jmath}F_{\kappa\lambda} &&(\text{no row}),\\
\mathcal L_{\mathrm{gf}}={}&-\frac{1}{2\zeta}\sum_{a}\Bigl(\sum_{\imath}\varepsilon_{\imath}\frac{\partial A_{a,\imath}}{\partial r_{\imath}}\Bigr)^{2},\\
\mathcal L_{\mathrm{gh}}={}&-\sum_{a}\sum_{\imath}\varepsilon_{\imath}\,\frac{\partial}{\partial r_{\imath}}\bigl(\bar c_{a}D_{\imath}c_{a}\bigr).
\end{aligned}
$$

$Ξ_{0}=Ξ-\tfrac14(\operatorname{tr}Ξ)\mathbb 1$ is the traceless part, and $D_{\imath}$ is the one covariant derivative, $\frac{\partial}{\partial r_{\imath}}-ig_{4}\sum_{a}A_{a,\imath}t_{a}$ on the quartet and the commutator on the matrix. No row is printed in abbreviated form. The weight stands in every contraction and the sum names its index and its set, in the eleven counted rows and in the two gauge rows alike. **One rewriting is worth naming**, because it is the form the machinery uses: the ghost row printed here, $-\sum_{a}\sum_{\imath}\varepsilon_{\imath}\frac{\partial}{\partial r_{\imath}}\bigl(\bar c_{a}D_{\imath}c_{a}\bigr)$, differs from $\sum_{a}\bar c_{a}\bigl(-\sum_{\imath}\varepsilon_{\imath}\frac{\partial D_{\imath}}{\partial r_{\imath}}\bigr)c_{a}$ by the total derivative $-\sum_{a}\sum_{\imath}\varepsilon_{\imath}\frac{\partial}{\partial r_{\imath}}\bigl(\bar c_{a}D_{\imath}c_{a}\bigr)+\sum_{a}\sum_{\imath}\varepsilon_{\imath}\bar c_{a}\frac{\partial D_{\imath}}{\partial r_{\imath}}c_{a}$, and the two are the same action on a region whose boundary carries no ghost — which is the subject of §*Boundary Terms, the Vacuum Angle and the Zero of the Action*.

Two objects carry the word density, and the display carries both. **The physical density** is the eleven counted rows: it is what is varied, what the equations of motion come from, and what the ledger counts. **The gauge-fixed path-integral density** is the same eleven plus the fixing and the ghosts; it is what the exponential is built from, and it is the object a computation uses. Only the second can be put in a path integral, and only the first can be counted, because the fixing and the ghosts are the price of a representative and belong to no physical row. This article writes the second and counts the first, and every number it quotes is labelled with which of the two it belongs to.

Thirteen written rows stand inside the integral, grouped into five blocks and two gauge rows, and eleven of them are counted. The six rows the census declares at zero coefficient are absent from the display and present in the count; the fixing and the ghosts are written and not counted; the vacuum angle is a parameter that multiplies no row at all. The integral preserves every distinction and creates none: it cannot promote the two gauge rows into counted rows, it cannot write the six zeros as nonzero rows, and it cannot demote anything out of the expression.

Every row counts four in the mass grading, and the table says so row by row.

| row | operator | operator's grading | overall coefficient | where the coupling stands |
|---|---|---|---|---|
| $1$ | $\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}$ | four | $-\tfrac14$ | $g_{4}$ inside $F$ |
| $2$ | $\bar\xi\gamma_{\imath}D_{\imath}\xi$ | four | $+1$ | $g_{4}$ inside $D$ |
| $3$ | $\sum_{\imath}\varepsilon_{\imath}\operatorname{tr}(D_{\imath}Ξ)^{\dagger}(D_{\imath}Ξ)$ | four | $+1$ | $g_{4}$ inside $D$, and $g_{4}^{2}$ in the $AAΞΞ$ piece |
| $4$, $5$ | $\operatorname{tr}Ξ^{2}$, $(\operatorname{tr}Ξ)^{2}$ | two | $-\mu_{\Xi}$, $-\mu_{s}$, of grading two | — |
| $6$–$9$ | the four quartics | four | $-\lambda_{1},\dots,-\lambda_{4}$ | — |
| $10$, $11$ | $\bar\xi Ξ_{0}\xi$, $(\operatorname{tr}Ξ)\bar\xi\xi$ | four | eight numbers in $y$, $y'$ | — |

The coupling is not an overall coefficient of rows $1$–$3$, and the table says where it is. It stands inside the curvature and inside the covariant derivative, so it multiplies a row only after the row is expanded in the connection. **The distinction has content**: an overall coefficient is destroyed by a rescaling of the field and is therefore a parameter, while a coupling inside a derivative survives the rescaling and is therefore the strength of an interaction. A writing that pulls $g_{4}$ out in front — $-\frac{1}{4g_{4}^{2}}\sum F F$ with $F$ defined as $\partial A-\partial A-i[A,A]$ — is the same theory as the one printed, and the two differ by the normalisation of the connection and by nothing else. The table records where the number stands and not a factor moved to the front.

Rows $4$ and $5$ carry the only operators below four, and each row still totals four, because $\mu_{\Xi}$ and $\mu_{s}$ are dimension two themselves. The cut is a ceiling on the row and not a floor on the operator, and a mass term sits exactly at the ceiling. So every term inside the integral is a density of dimension $ML^{-1}T^{-2}$, and the integral of each is an action.

The four of the table is a grading, and a grading is not a unit system. A row counts four when four powers of mass stand in it in the count that anchors the action at $[h]$. **That count fixes no SI dimension**, because energy and momentum both carry one power of mass and different powers of $L$ and $T$; the check in $M$, $L$ and $T$ is therefore made row by row, with $c$ and $h$ carried and neither of them set to one. The fields carry

$$
[Ξ]=[A_{a,\imath}]=M^{1/2}L^{1/2}T^{-1},
\qquad
[\xi_f]=[\bar\xi_f]=M^{1/2}T^{-1},
$$

the scalar and the connection sharing one dimension because each is fixed by a kinetic row of one shape, and the spinor carrying the normalization that its kinetic row fixes.

**The curvature.** $[F_{a,\imath\jmath}]=[A]L^{-1}=M^{1/2}L^{-1/2}T^{-1}$, so the weighted square is $ML^{-1}T^{-2}$. It is the SI row with the connection divided by $\sqrt{\mu_0}$ — a normalization of the field and not a choice of units — and $\sqrt{\mu_0}=1/(\sqrt{\epsilon_0}\,c)$, with $\mu_0=1/(\epsilon_0c^{2})$: that is where the $c$ of the curvature stands.

**The scalar kinetic row.** $[D_{\imath}Ξ]^{2}=ML^{-1}T^{-2}$. The $c$ is absent because the derivative is against the length: written against the time the temporal part carries $1/c^{2}$, one $c$ per coordinate and no second one.

**The two mass rows.** $\mu_{\Xi}$ and $\mu_{s}$ are wave numbers, $[\mu]=L^{-1}$: a mass enters a quadratic row as $mc/h$, and then $\mu_{\Xi}\operatorname{tr}Ξ^{2}=L^{-1}\cdot MLT^{-2}=ML^{-1}T^{-2}$. This is where the table's two must be read as a conversion — two powers of mass in the grading, an inverse length in SI, and the difference is exactly $c$ and $h$.

The quartics and the Yukawa rows. $\operatorname{tr}Ξ^{4}$ is $M^{2}L^{2}T^{-4}$ and $\lambda$ is dimensionless, so the row is $ML^{-1}T^{-2}$. $\bar\xiΞ\xi$ is $M^{3/2}L^{1/2}T^{-3}$, so $y$ carries $[y]=M^{-1/2}L^{-3/2}T=\sqrt{\frac{2\pi}{h c}}$ — **the same value as $g_{4}$** — and the row closes on $ML^{-1}T^{-2}$. The equality of the two is not an accident of this phase: the Yukawa matrix and the gauge coupling are read from one connection.

So the expression is not written in natural units. Nothing is set to one: the three conversions a row needs are carried as symbols — a mass to its wave number $c/h$, a coupling to $\sqrt{\frac{2\pi}{h c}}$, and the derivative's $c$ in the coordinate — and every other coefficient is the quantity it is named for.

Each row is separately integrable, and that is the whole of the linearity. The integral of a finite sum is the sum of the integrals, so the action can be read as eleven integrals or as one; the sum over the sixteen fields, the six monomials and the fifteen generators commutes with the integral because each sum is finite. No coefficient is changed by the integration, and no row is added by it.

The seven vertex types are the density's, and the integral preserves them. They sit inside rows $1$, $2$, $3$, the four quartics and the two Yukawa rows: two types in the curvature, one in the fermion kinetic term, two in the covariant derivative of the scalar, one in the four quartics, one in the two Yukawa structures.

| type | row | constant | realisations |
|---|---|---|---|
| $AAA$ | $1$ | $g_{4}$ | $80$ nonzero brackets of $105$ pairs |
| $AAAA$ | $1$ | $g_{4}^{2}$ | $120$ symmetric pairs |
| $\bar\xi A\xi$ | $2$ | $g_{4}$ | $120$ entries, $60$ on each half |
| $AΞΞ$ | $3$ | $g_{4}$ | $15$ |
| $AAΞΞ$ | $3$ | $g_{4}^{2}$ | $120$ symmetric pairs |
| $ΞΞΞΞ$ | $6$–$9$ | $\lambda_{1},\dots,\lambda_{4}$ | four monomials |
| $\bar\xi\xi Ξ$ | $10$, $11$ | $y$, $y'$ | two structures |

Seven types are not seven integrals either. The realisations of the first five types sit inside three rows, and the integral of a curvature squared is one integral whatever the number of generators inside it.

## The Dimension of the Integral

What the square brackets mean. $[X]$ is the dimension of $X$ and not its value. The dimension is named after the quantity, as $[x]=\text{length}$, and the naming is exact rather than metaphorical: action is a dimension in its own right, the one in which $h$ is quoted.

**The three factors.** The measure first, one factor per coordinate of $\tilde R_\Phi$ and each of them a length, so

$$
[d^{4}r_{\Phi}]=[dr'_{t}]\,[dr_{x}]\,[dr_{y}]\,[dr_{z}]=L^{4},
$$

and the speed of light is what turns the temporal length into a time, $[1/c]=TL^{-1}$. Then the density: an energy per unit volume, and an energy is a mass times a velocity squared, so

$$
[\mathcal L]=\frac{ML^{2}T^{-2}}{L^{3}}=ML^{-1}T^{-2}.
$$

Therefore

$$
[S]=[1/c]\,[\mathcal L]\,[d^{4}r_{\Phi}]=TL^{-1}\cdot ML^{-1}T^{-2}\cdot L^{4}=ML^{2}T^{-1},
$$

which is a joule-second: an energy times a time, a momentum times a length. The exponents add, and that is the whole of the dimension. The conversion and the measure together are $L^{4}\cdot TL^{-1}=L^{3}T$, a volume times a time — the four-volume of the older writing, $d^{4}r_{\Phi}/c$ — and it meets the density as the four-volume did: the $L^{-1}$ of the density and the $L^{3}$ leave $L^{2}$, the $T^{-2}$ of the density and the $T$ leave $T^{-1}$, and the mass is untouched because neither factor carries one.

The same identity in SI units. With the joule, the metre and the second,

$$
[\mathcal L]=\mathrm{J\,m^{-3}},\qquad
[d^{4}r_{\Phi}]=\mathrm{m^{4}},\qquad
[1/c]=\mathrm{s\,m^{-1}},\qquad
[S]=\mathrm{J\,s},
$$

and the four-volume of the older writing is recovered as $\mathrm{m^{4}}\cdot\mathrm{s\,m^{-1}}=\mathrm{m^{3}\,s}$, one measure in two units, as $r'_{t}$ and $t'$ are one coordinate in two units. **The joule-second is the unit** in which both $h$ and $\frac{h}{2\pi}$ are quoted, differing by the $2\pi$ and by nothing else. The statement $[S]=\text{action}=\left[\frac{h}{2\pi}\right]=[h]$ is an identity of dimensions and not a convention of units.

The integral before the division by $c$. The $1/c$ stands in front of the action and is not part of the measure, so it is worth reading the integral without it, because that is the object four lengths and a density produce on their own:

$$
\int_{\Omega}d^{4}r_{\Phi}\,\mathcal L=c\,S,
\qquad
\left[\int d^{4}r_{\Phi}\,\mathcal L\right]=[c]\,[S]=LT^{-1}\cdot ML^{2}T^{-1}=ML^{3}T^{-2}.
$$

That is the dimension of an action times a velocity, $[h]\,[c]$, and the same exponent is reached three other ways: as an **energy times a length**, $ML^{2}T^{-2}\cdot L$; as a mass times a velocity squared times a length, $M\cdot L^{2}T^{-2}\cdot L$; and in SI units as a **joule-metre**, $\mathrm{J\,s}\cdot\mathrm{m\,s^{-1}}=\mathrm{J\,m}$. The three readings are one exponent written three ways, and none of them needs a new unit: the joule-metre is a joule-second with a length in place of a time. The velocity in it is the speed of light and nothing else, and that is what the division by $c$ removes: $c$ is what turns the temporal coordinate $r'_{t}$ into a time, so integrating over four lengths gives an action times the very velocity that would have converted the fourth one. Divided by $hc$ the integral is $S/h$, a pure number, which is the statement $[S]=[h]$ with the velocity cancelled above and below.

The two constants of action differ by $2\pi$ and by nothing else. Both $h$ and $\frac{h}{2\pi}$ carry $ML^{2}T^{-1}$, so

$$
[S]=\left[h\right]=\left[\frac{h}{2\pi}\right],
\qquad
\left[\frac{2\pi S}{h}\right]=1,
\qquad
\left[\frac{S}{h/2\pi}\right]=1 .
$$

The ratio is written twice because the two writings are the same number: $2\pi S/h$ is the action measured in units of $h$, and $S/(h/2\pi)$ is the action measured in units of $\frac{h}{2\pi}$. Which of the two is used is a choice of display and not a choice of physics, and the corpus carries both, with $\frac{h}{2\pi}$ where a radian is meant and $h$ where a count of cycles is meant.

The exponent, and the only place the constant is needed. The path integral weights a configuration by

$$
Z=\int\mathcal DΞ\;\mathcal D\xi\;\mathcal D\bar\xi\;\mathcal D A\;\mathcal D c\;\mathcal D\bar c\;e^{2\pi iS[Ξ,\xi,\bar\xi,A,c,\bar c]/h},
$$

and the exponent must be a pure number. That is the operational content of $[S]=[h]$: the ratio $2\pi S/h$ is an angle measured in radians, and a large action is a rapidly oscillating phase. The classical limit is the stationary-phase limit, in which the dominant configurations satisfy

$$
\delta S=0 ,
$$

so the classical equations of motion are the stationarity conditions of the integral and not of the density. Nothing in this paragraph adds a term to the density. It says which object the quantum weight and the classical limit are built from, and it says why the integrand must carry a fixing: a measure on field space without a representative is a measure on gauge orbits, and the orbit is not what the exponential is evaluated on.

The same dimension in another place. The canonical commutator multiplies a length by a momentum, and a momentum times a length is an action: $[q\,p]=L\cdot MLT^{-1}=ML^{2}T^{-1}$. [Similitudes Between the Poisson Bracket and the Quantum Commutator](similitudes-between-the-poisson-bracket-and-the-quantum-commutator.html) reads the product $q_{i}p_{j}$ the same way. The identity $[S]=[h]$ is therefore not special to field theory: it is the dimension of the phase-space cell, written as an integral over spacetime.

Where the constant enters, and where it does not. No row is proportional to $h$ and no row is proportional to $c$. But three kinds of coefficient carry them as conversions. A mass enters a quadratic row as its wave number $mc/h$; a coupling enters a cubic row as $g_{4}\sqrt{\frac{h}{2\pi}\,c}$, dimensionless; and the derivative's $c$ stands in the coordinate $r'_{t}=ct'$. The parameters themselves — the coupling, the two mass coefficients read as wave numbers, the four quartics and the eight Yukawa numbers — are free of both, and the density is a classical object. This is the corpus's statement that $h$ and $c$ are constants and not parameters: a parameter is a number that multiplies a row, and neither multiplies one. The constant of action enters when the density is integrated and the result is compared with a phase, and it enters again when loops are counted — where the phase's own first correction is $\frac{\alpha_{4}}{\pi}$, $1.85\%$ at $M_{X}$ and $0.53\%$ at $M_{P}$; neither entry changes a row.

## What the Integral Adds

Four things, and none of them is a row.

A functional rather than a function. $\mathcal L(r)$ depends on the fields and their first derivatives at one point; $S$ depends on the field configuration over the whole region. Two configurations that agree at a point and differ elsewhere have the same density there and different actions. The density is local and the action is global, and every statement about a functional — stationarity, convexity, the Legendre transform — belongs to the integral.

**A variational principle.** The equations of motion are the stationarity conditions of $S$ under variations that vanish on the boundary:

$$
\frac{\delta S}{\delta A_{a,\imath}(r)}=0,
\qquad
\frac{\delta S}{\delta Ξ(r)}=0,
\qquad
\frac{\delta S}{\delta\bar\xi_{f}(r)}=0 .
$$

Three examples and not three equations. The first is the Yang--Mills equation with the current of the sixteen and of the matrix on its right-hand side; the second is a matrix equation, one line index up and one down; the third is the Weyl equation. Each is a differential equation at a point, and each is the stationarity condition of an integral: the functional derivative on the left is an integral and the expression it equals on the right is local. The density alone can be differentiated to the same expressions, but only the action states what is held fixed at the boundary and why the boundary term is allowed to be dropped.

A coupling to the phase. The action is what the path integral exponentiates. No local density is exponentiated, and no local density has a stationary-phase limit in the sense above. This is the one place where the dimension of the action becomes a physical statement rather than a bookkeeping one: the ratio $2\pi S/h$ must be an angle.

A global object with boundary data. The value of $S$ depends on the region and on the boundary conditions; the density does not. Two Lagrangians that differ by a total derivative give the same equations of motion and different actions on a region with a boundary. The vacuum angle is the case where the difference is a parameter rather than a nuisance, and the next section reads it.

What the integral does not add. No parameter, because the integral is linear and carries no coefficient. No vertex, because the vertices are inside the rows. No field, because the measure integrates the fields the density is built from. And no row, because the only local term that integrates to something with no density counterpart is a total derivative. The fixing and the ghosts are not added by the integral either: they are already in the density article's expression, and the integral is where their necessity becomes visible. The path-integral measure is a separate object: it is a measure on field space, not the spacetime measure, and the Jacobian of a field redefinition in that measure is not a term of this article.

## Boundary Terms, the Vacuum Angle and the Zero of the Action

A total derivative integrates to a surface term. For any vector $V_{\imath}$ — the weight riding on the contraction —

$$
\frac{1}{c}\int_{\Omega}d^{4}r_{\Phi}\,\sum_{\imath}\varepsilon_{\imath}\frac{\partial V_{\imath}}{\partial r_{\imath}}=\oint_{\partial\Omega}\sum_{\imath}\varepsilon_{\imath}d\Sigma_{\imath}\,V_{\imath},
$$

so a term that is a total derivative contributes nothing to the equations of motion in the interior and contributes a boundary term to the action. The density's fourth census condition excludes such terms before the row count begins, and this is the reason: they add no piece to the physics of the interior. The action is where the exclusion becomes visible as a boundary condition rather than as a deletion.

The one parameter that has no row is a property of the integral. The vacuum angle multiplies the topological density,

$$
\mathcal L_{\theta_{4}}=\theta_{4}\,\frac{g_{4}^{2}}{16\pi^{2}}\sum_{\imath,\jmath,\kappa,\lambda}\varepsilon_{\imath}\varepsilon_{\jmath}\varepsilon_{\kappa}\varepsilon_{\lambda}\varepsilon_{\imath\jmath\kappa\lambda}\operatorname{tr}F_{\imath\jmath}F_{\kappa\lambda},
$$

and the normalisation is the topological one, stated rather than assumed. $\operatorname{tr}$ is the trace normalised by $\operatorname{tr}(t_{a}t_{b})=\tfrac12\delta_{ab}$, and with that trace the factor $g_{4}^{2}/(16\pi^{2})$ is exactly what makes $\frac{g_{4}^{2}}{16\pi^{2}}\int\operatorname{tr}(F\tilde F)$ an integer — the normalisation [The $\mathrm{SU}(4)$ Instanton](the-su4-instanton-a-matrix-transcription-outside-the-algebra.html) fixes and uses, in the form $\frac{g_{4}^{2}}{32\pi^{2}}\int F_{a}\tilde F_{a}\in\mathbb{Z}$. Without the factor the integral is $16\pi^{2}/g_{4}^{2}$ times the integer and the angle is not quantised in units of $2\pi$. The four-index sum already carries the $\tfrac12$ of the dual: $\tilde F_{\imath\jmath}=\tfrac12\varepsilon_{\imath\jmath\kappa\lambda}F_{\kappa\lambda}$, so writing the sum over all four indices with $\varepsilon_{\imath\jmath\kappa\lambda}$ and no $\tfrac12$ is the same density and not twice it.

and the density is a total derivative, $\operatorname{tr}(\mathbb F\wedge\mathbb F)=\mathrm{d}\,\mathrm{CS}(A)$ with $\mathrm{CS}$ the Chern--Simons three-form. So it is absent as a row, exactly as the census says, and present as a parameter. **But its integral need not vanish.** Under standard boundary conditions and normalisation the integral is quantised: on a configuration of finite action it is an integer $n$ times the quantum of the topological charge, so in the standard normalisation

$$
S_{\theta_{4}}=\frac{h}{2\pi}\,\theta_{4}\,n,
\qquad
e^{2\pi iS_{\theta_{4}}/h}=e^{i\theta_{4}n}.
$$

The parameter is therefore an angle, and the period that matters is the one the sixteen's chiral rotation supplies and not $2\pi$ by assumption.

Above $M_{\mathrm{VR}}$ the angle is removable, and that is a statement about the action and not about the density. The sixteen are massless by declaration, so a common chiral rotation of all of them shifts $\theta_{4}$ and multiplies both Yukawa matrices by one phase — and [the Yukawa block](the-yukawa-block-above-m-c-two-matrices-eight-numbers-and-no-phase.html) has eight numbers and no phase, so nothing invariant moves. The assumption is the load-bearing one and it is stated: the removal holds precisely when the two Yukawa matrices carry **no relative phase**, so that the invariant combination is $\theta_{4}-\arg\det y$ and moves with $\theta_{4}$ alone. A block with a physical phase would make that combination the observable and the angle would not be removable by itself, because the rotation would move a piece of $\theta_{4}$ into $\arg\det y$ and leave the sum fixed — the usual statement that only $\bar\theta=\theta_{4}-\arg\det y$ is physical. The phase's content is that above $M_{\mathrm{VR}}$ the block's theorem makes $\arg\det y$ a convention, so $\theta_{4}$ alone can be rotated away; below $M_{\mathrm{VR}}$ the fermions are massive and the same rotation moves a physical phase, which is why the corpus says the strong $CP$ problem is created by the restructuring. [The fluid article](su4-fluid-equations-from-the-primordial-action.html) states the redundancy and prices it. So the density carries a parameter the action can rotate away, and only the action knows it. That is the sharpest illustration of the difference between the two objects, and it is the opposite of what the broken phase does: there the fermions are massive, the angle is physical, and the corpus says so — [the strong $CP$ problem is created by the restructuring rather than inherited](the-particular-cases-above-m-c-one-constant-inside-a-row-fourteen-rows-and-the-difference-from-a-regime.html).

The zero of the action is not fixed by the density. Adding a constant $\mathcal C$ to $\mathcal L$ changes the action by $\mathcal C\int_{\Omega}d^{4}r_{\Phi}/c$ and changes no equation of motion. The density's enumeration does not contain such a term, because the term is built from no field. In flat space the constant is a convention for the zero of energy; coupled to gravity it is the cosmological constant and it gravitates. [Minimal Coupling and the Total Action with the Primordial Model](minimal-coupling-and-the-total-action-with-the-primordial-model.html) gives the ledger of what the frame does and does not fix. So "the complete action" means complete at dimension four in the fields, and not complete in the zero. The letter $\Lambda$ is the corpus's for the cut-off, and the constant added here is written $\mathcal C$ so that the two are never confused.

The fixing and the ghosts are inside the expression, and the integral is why. The density is covariant: it fixes nothing about the representative of a gauge orbit. A path integral over the connection therefore integrates over orbits, and the exponential is constant along each orbit, so the integral diverges. The repair is the Faddeev--Popov construction: insert unity as $1=\int\mathcal D\omega\;\delta(F_{a}-\omega_{a})\det\frac{\delta F_{a}}{\delta\alpha_{b}}$ with $F_{a}=\sum_{\imath}\varepsilon_{\imath}\frac{\partial A_{a,\imath}}{\partial r_{\imath}}$, average over $\omega$ with a Gaussian of width $\zeta$, and represent the determinant by fifteen Grassmann pairs in the adjoint. The first factor is the fixing row, the second is the ghost row, and the expression the density article prints is the result. [The machinery article](the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop.html) derives the three steps in the block's notation.

The choice is forced here and available below $M_{\mathrm{VR}}$. A broken phase has a physical field basis, the Goldstones are eaten, and unitary gauge exists; [the broken-phase expression](the-complete-lagrangian-density-of-the-standard-model.html) takes it and therefore carries neither row. A phase with no vacuum has no such basis, so its action carries the fixing and its ghosts or it cannot be used. That is the one line on which the two complete expressions differ, and the difference is a property of the vacuum the theory does not have — not a difference of counting convention.

One parameter and one sector, and neither is physical. $\zeta$ cancels from every observable, and the ghosts contribute minus two degrees of freedom per generator in a loop and nothing on shell. The fifteen ghosts are complex Grassmann scalars in the adjoint, thirty real components, and the pair subtracts exactly what a first-class constraint removes. A reader who counts them among the fields of the phase has counted the gauge choice and not the content.

## The Action of the Truncation and the Tower

$S_{\mathrm{PMEFT}}$ is the leading term of an effective action and not the whole of it. The statement holds with the phase's own scale, which the phase does not name:

$$
S_{\mathrm{PMEFT}}=\frac{1}{c}\int d^{4}r_{\Phi}\left[\mathcal L_{\mathrm{PMEFT}}^{(4)}
+\sum_{d\ge5}\sum_i\frac{C_i}{\Lambda^{d-4}}\,\mathcal O_i^{(d)}\right].
$$

The first four excluded operators, and each is one a reader of the broken phase recognises.

| operator | dimension | what it would do |
|---|---|---|
| $\bar\xi\,\sigma_{\imath\jmath}\xi\,F_{\imath\jmath}$ | $5$ | an anomalous moment of a massless fermion |
| $\bar\xi\xi\,\operatorname{tr}Ξ^{2}$ | $5$ | a mass generated by the scalar's own bilinear |
| $(\bar\xi\xi)^{2}$ | $6$ | a four-fermion contact term |
| $\operatorname{tr}F_{\imath\jmath}F_{\jmath\kappa}F_{\kappa\imath}$ | $6$ | a third-order gauge self-coupling |

The tower leaves the dimension of the action alone. An operator $\mathcal O_i^{(d)}$ has mass dimension $d$; its coefficient $C_i/\Lambda^{d-4}$ has dimension $4-d$; the product carries four powers in the grading, like every row of $\mathcal L_{\mathrm{PMEFT}}^{(4)}$. So every term inside the bracket is a density of dimension four and the integral of each has the dimension of $h$. The tower changes the value of $S$, not its dimension.

The scale is the phase's one unnamed quantity. In the broken phase the tower's scale has a floor, $\Lambda>M_W$, because the $W$ is in the content. Above $M_{\mathrm{VR}}$ the content is complete by construction, so nothing bounds $\Lambda$ from below, and the error is a ratio with no value:

$$
\frac{\delta\mathcal L}{\mathcal L}\ \sim\ \Bigl(\frac{E}{\Lambda}\Bigr)^{d-4},
\qquad\text{so the first excluded dimension, } d=5,\ \text{gives}\ \frac{E}{\Lambda} .
$$

[The derivative cut](../articles_internal/archives/Approximations/the-derivative-cut-above-m-c-eleven-rows-as-the-dimension-four-truncation-and-a-scale-the-phase-does-not-name.html) states the two ends of the ignorance: $\Lambda=M_{P}$ makes the cut invisible, $\Lambda=M_{X}$ makes it fail at the very scale the coupling is matched at, and $\Lambda>M_{X}$ is a requirement the phase cannot quantify. **$M_{\mathrm{VR}}$ is not $\Lambda$**: one is where the description ends from below, the other where it ends from above.

The truncation has an error, and the error is an integral. The difference between the effective action and $S_{\mathrm{PMEFT}}$ is the integral of the tower; the first neglected term is dimension five, so the action of the truncation is the leading term of a series of actions, and the series is in the operators and not in the dimension.

The loop expansion is an expansion in the constant of action, and its terms carry that dimension. The effective action begins

$$
\Gamma=S+\frac{h}{2\pi}\,\Gamma_1+\left(\frac{h}{2\pi}\right)^{2}\Gamma_2+\cdots,
$$

with $\Gamma_1$ dimensionless, so every term has the dimension of $h$. The phase's own zeroth term is the tree-level corner: eleven rows at loop order zero, with $\frac{\alpha_{4}}{\pi}=1.85\%$ at $M_{X}$ and $0.53\%$ at $M_{P}$ as the correction it leaves out, and no row, vertex or field removed — [the tree-level article](../articles_internal/archives/Approximations/tree-level-above-m-c-eleven-rows-at-loop-order-zero-and-the-error-alpha-four-over-pi.html) makes that count. **And the first correction is computed**: [the machinery article](the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop.html) gives the one-loop master formula and the determinants, which is where the ghosts of the expression finally do their work.

The other actions of the corpus are the same construction. [The $\mathrm{SU}(4)$ action of the relativistic quantum case](the-su4-action-of-the-relativistic-quantum-case-eleven-pmeft-rows-at-the-traceless-vacuum-and-three-scalar-masses.html) integrates the same density at the traceless vacuum and in the polar chart: one expression, one point of field space, one set of variables, and the same $d^{4}r_{\Phi}$. The frame actions replace $d^{4}r_{\Phi}$ by $\sqrt{|g|}\,d^{4}r_{\Phi}$, and $\sqrt{|g|}$ is dimensionless, so the replacement leaves the dimension of the measure at $L^{4}$. What differs between them is the integrand and the measure, not the definition of $S$.

## What the Integral Does Not Change

Every count of the density is a count of the integrand, and the table says so line by line.

| quantity | in the density | in the action | why the number is the same |
|---|---|---|---|
| rows | $11$ | $11$ | the integral of a sum of eleven rows is a sum of eleven integrals |
| vertex types | $7$ | $7$ | the types are read off the rows, and the integral changes no row |
| constants | $15$ | $15$ | the integral carries no coefficient |
| parameters | $17$ | $17$ | fifteen in the rows, one in the fixing, one in no row |
| rows the count excludes | $2$ | $2$ | the fixing and the ghosts are in the expression in both readings |
| candidates | $19=11+6+1+1$ | $19$ | the ladder is the density's |
| rows counted | $19=11+6+2$ | $19$ | the two additions are the same two |
| integrals | — | $1$, or $11$ by row | linearity: one integral of the sum, or the sum of eleven integrals |
| measure | — | one factor $d^{4}r_{\Phi}/c$ | one integration over one region, four lengths divided by $c$ |
| dimension of each row | $ML^{-1}T^{-2}$ | $ML^{2}T^{-1}$ | the measure contributes $L^{4}$ and the conversion $TL^{-1}$, so $L^{3}T$ |

The one entry that changes is a dimension, and it changes by the measure. Everything that counts pieces is untouched; the only thing the integral does is multiply by $d^{4}r_{\Phi}/c$ and sum, and the only consequence is that a density becomes an action, which is the density times $L^{3}T$.

The row count is closed under integration. A closed list of eleven rows whose pieces all carry the density's dimension integrates to a closed list of eleven integrals; there is no term of the action that is not the integral of a row or of a total derivative. A reader who wants to enumerate the action enumerates the density and writes an integral sign in front.

## Five Checks

**1. The counting check.** Eleven rows in the display, seven vertex types read off them, ten constants, and the ladder $19=11+6+1+1$ against the row count $19=11+6+2$. Integrate term by term, and the same numbers come out. Any integration that changed one of them would have to add or remove a term, and linearity forbids both.

**2. The dimensional check.** $[\mathcal L]=ML^{-1}T^{-2}$, $[d^{4}r_{\Phi}]=L^{4}$ and $[1/c]=TL^{-1}$, so $[S]=ML^{2}T^{-1}=\left[\frac{h}{2\pi}\right]=[h]$ and the exponent $2\pi S/h$ is a pure number. Read without the $1/c$, the integral is $ML^{3}T^{-2}$: an action times a velocity, an energy times a length, a mass times a velocity squared times a length. If any row totalled three or five the check would fail and the truncation would not be dimension four, which is the same statement the census makes by counting.

**3. The invariance check.** The eleven rows are gauge scalars, so their integrals are scalars over a region with a fixed metric. The fixing and the ghosts are not scalars individually, and that is why they are two rows and not eleven: the fixing breaks the invariance by construction, the ghost restores the count, and the two together are closed under the BRST variation — which is what the path integral needs and what the on-shell theory does not. **Global symmetries integrate the same way**: a total derivative of a current integrates to a surface term, and that is Noether's theorem read as a statement about the action.

**4. The boundary check.** Two densities that differ by $\sum_{\imath}\varepsilon_{\imath}\frac{\partial V_{\imath}}{\partial r_{\imath}}$ have the same equations of motion and different actions on a bounded region. So the action is the object that carries the boundary data, and the density is not. The vacuum angle is the case where the difference is a parameter: its structure is a total derivative, it is absent as a row, and its integral counts a winding.

**5. The reproduction check.** The action reproduces the density's own results: the eleven rows integrate to the phase's action whose Feynman rules are the seven vertex types, whose parameters are the fifteen, and whose zeroth-order term in the constant of action is the tree-level corner. The ten constants reach the seven types by the union $\{g_{4}\}\cup\{\mu_{\Xi},\mu_{s}\}\cup\{\lambda_{1},\dots,\lambda_{4}\}\cup\{y,y'\}=15$, which is what [the audit](the-audit-above-m-c-every-constant-against-every-piece.html) checks, and the integral neither adds a member nor removes one.

## Summary

**The answer, once more.**

$$
S\equiv\frac{1}{c}\int d^{4}r_{\Phi}\,\mathcal L,
\qquad
[S]=\text{action}=\left[\frac{h}{2\pi}\right]=[h],
\qquad
[\mathcal L]=ML^{-1}T^{-2},
\qquad
[d^{4}r_{\Phi}]=L^{4},
\qquad
ML^{-1}T^{-2}\cdot L^{3}T=ML^{2}T^{-1}.
$$

The density is the integrand and the action is the integral, and the difference is exactly the density times a four-volume, divided by $c$, over one region. The counts belong to the density: eleven rows, seven vertex types and ten constants, with nineteen candidates against nineteen rows. **The dimension belongs to the action**: the action is the quantity quoted in the unit of $h$, the exponent of the path integral is $2\pi S/h$, and the classical limit is $\delta S=0$.

What the integral adds is a functional, a variational principle, a phase and a boundary; what it does not add is a row. It does not remove one either. But the expression it integrates carries two rows the ledger does not, and that is this phase's own feature: a covariant density with no vacuum to furnish a physical basis, so the fixing and its ghosts are written, the one parameter $\zeta$ cancels from every observable, and the eleven stay eleven.

The tower above dimension four adds integrals of operators of dimension $d$ with coefficients of dimension $4-d$, so it changes the value of the action and leaves its dimension alone; its scale is the one quantity the phase does not name. The vacuum angle adds no row, its integral counts a winding, and above $M_{\mathrm{VR}}$ a chiral rotation of the sixteen removes it. The zero of the action is fixed by no density term at all.

**One sentence.** The phase's content is the density, and the phase's physics is the action — eleven rows and two gauge rows inside one integral, raised to a phase.

## Summary of Notation

| symbol | meaning |
|---|---|
| $S$ | the action, $\frac{1}{c}$ times the integral of the density over a region $\Omega$ |
| $S_{\mathrm{PMEFT}}$ | the action of the dimension-four truncation, in covariant gauge |
| $\mathcal L_{\mathrm{PMEFT}}^{(4)}$ | the eleven rows plus the fixing, the ghosts and the vacuum angle; dimension $ML^{-1}T^{-2}$ |
| $d^{4}r_{\Phi}$ | the measure read on the material sector, $dr'_{t}\,dr_{x}\,dr_{y}\,dr_{z}$, the four coordinates of $\tilde R_\Phi$, dimension $L^{4}$; $d^{4}r_{\Phi}/c$ is a volume times a time |
| $\int d^{4}r_{\Phi}\,\mathcal L$ | the integral before the $1/c$, equal to $c\,S$; dimension $ML^{3}T^{-2}$, an action times a velocity |
| $\tilde R_\Phi$ | the material four-position, $i r'_{t}\,e_t+\vec r_\Phi$, four lengths; $r'_{t}=c\,t'$ is the temporal coordinate |
| $r$ | the point the fields are read at, the four material coordinates the measure integrates; the label of a density $\mathcal L(r)$ and of a functional derivative |
| $\frac{\partial f}{\partial r_{\imath}}$ | the derivative of $f$ against the material coordinate $\imath$ names, $r'_{t}$ or $r_{x},r_{y},r_{z}$; the index stands on $r$ and never on the $\partial$, $r_{t}$ is the length $r'_{t}$, and no compact $\partial_{\imath}$ is written |
| $\delta_{\imath\jmath}$, $\varepsilon$ | the unit metric, $(1,1,1,1)$, which raises nothing; and the plain weight, $(1,-1,-1,-1)$, a sign vector of the product that rides on a contraction |
| $c$ | the local speed of light, $TL^{-1}$; the conversion between $r'_{t}$ and $t'$, and the factor in front of the integral |
| $Ξ$, $Ξ_{0}$ | the Hermitian $4\times4$ scalar, sixteen real components, and its traceless part |
| $\xi_{f}$, $\xi_{\alpha}$ | the eight Weyl fields; $\alpha$ the copy index |
| $A_{a,\imath}$, $F_{a,\imath\jmath}$ | the fifteen connections and their curvatures; $t_{a}$ the generators |
| $g_{4}$ | the one coupling, in rows $1$, $2$ and $3$; $M^{-1/2}L^{-3/2}T$, and $g_{4}\sqrt{\frac{h}{2\pi}c}$ is dimensionless |
| $\mu_{\Xi}$, $\mu_{s}$ | the two mass coefficients: two powers of mass in the grading, and the wave numbers $mc/h$, $L^{-1}$, in SI |
| $\lambda_{1},\dots,\lambda_{4}$ | the four quartics |
| $y$, $y'$ | the traceless and trace Yukawa matrices, eight numbers between them |
| $\zeta$ | the gauge parameter of the fixing; cancels from every observable |
| $c_{a}$, $\bar c_{a}$ | the fifteen ghost pairs, complex Grassmann, adjoint |
| $\theta_{4}$ | the vacuum angle, a parameter with no row |
| $n$ | the integer the integral of the topological density counts |
| $\alpha_{4}$ | $g_{4}^{2}/4\pi$; $\alpha_{4}/\pi$ is the loop-order-zero error, $1.85\%$ at $M_{X}$ |
| $\Lambda$ | the cut-off of the tower, which the phase does not name |
| $\mathcal C$ | a constant added to $\mathcal L$; it shifts the action and no equation |
| $\Gamma$ | the effective action, $S+\frac{h}{2\pi}\Gamma_{1}+\cdots$ |
| $h$, $\frac{h}{2\pi}$ | the constants of action, $ML^{2}T^{-1}$ each; $[S]=\left[\frac{h}{2\pi}\right]=[h]$; neither is set to one and neither is given a private name |

## Further Reading

- [The Complete Lagrangian Density of the Primordial Model Above $M_{\mathrm{VR}}$](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html). The integrand, written once and counted.
- [The Audit Above $M_{\mathrm{VR}}$](the-audit-above-m-c-every-constant-against-every-piece.html). The same content read by rows, with the three failure modes.
- [The Census Above $M_{\mathrm{VR}}$](the-census-above-m-c-nineteen-structures-eighteen-admissible-eleven-written.html). The ladder that produces the eleven.
- [The Derivative Cut Above $M_{\mathrm{VR}}$](../articles_internal/archives/Approximations/the-derivative-cut-above-m-c-eleven-rows-as-the-dimension-four-truncation-and-a-scale-the-phase-does-not-name.html). The tower the census excludes, and the scale the phase does not name.
- [The Boundary of the List Above $M_{\mathrm{VR}}$](the-boundary-of-the-list-above-m-c-the-bare-mass-the-cubics-and-theta-four.html). The six zeros, the cubics and $\theta_{4}$.
- [The Machinery Under the Primordial Action](the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop.html). The trace, the curvature, the ghosts and the one-loop master formula.
- [The Feynman Rules of the Primordial Model](the-feynman-rules-of-the-primordial-model-the-vertices-of-the-fifteen-and-the-sixteen.html). The seven types expanded into rules.
- [The $\mathrm{SU}(4)$ Action of the Relativistic Quantum Case](the-su4-action-of-the-relativistic-quantum-case-eleven-pmeft-rows-at-the-traceless-vacuum-and-three-scalar-masses.html). The same integral at one point of field space.
- [Minimal Coupling and the Total Action with the Primordial Model](minimal-coupling-and-the-total-action-with-the-primordial-model.html). The measure with $\sqrt{|g|}$, and the ledger the frame does not fix.
- [Tree Level Above $M_{\mathrm{VR}}$](../articles_internal/archives/Approximations/tree-level-above-m-c-eleven-rows-at-loop-order-zero-and-the-error-alpha-four-over-pi.html). The zeroth term of the loop expansion, and its error.
- [The Particular Cases Above $M_{\mathrm{VR}}$](the-particular-cases-above-m-c-one-constant-inside-a-row-fourteen-rows-and-the-difference-from-a-regime.html). The four absences, the scale among them.
- [The Complete Action of the Standard Model](the-complete-action-of-the-standard-model-the-integral-of-the-density.html). The same construction in the broken phase, where the fixing and the ghosts are absent.
